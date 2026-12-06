"""Tests for skills/pubcraft/scripts/lint.py. Run: python3 -m unittest discover tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "skills", "pubcraft", "scripts")
FIXTURES = os.path.join(ROOT, "tests", "fixtures")
LINT = os.path.join(SCRIPTS, "lint.py")
sys.path.insert(0, SCRIPTS)
import lint  # noqa: E402


def fixture(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as fh:
        return fh.read()


def check(text, skip=()):
    return lint.lint_text(text, skip=skip)


def rule_ids(res):
    return [f["rule"] for f in res["findings"]]


def run_cli(*args, **kw):
    return subprocess.run([sys.executable, LINT] + list(args), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True, **kw)


def filler_words(n):
    return " ".join(["lorem"] * n)


class FixtureTests(unittest.TestCase):
    def test_clean_has_no_findings(self):
        res = check(fixture("clean.md"))
        self.assertEqual(res["findings"], [])
        self.assertEqual(res["summary"], {"errors": 0, "warnings": 0})

    def test_slop_triggers_every_rule(self):
        got = set(rule_ids(check(fixture("slop.md"))))
        self.assertEqual(set(lint.RULE_IDS) - got, set())

    def test_masking_fixture_has_no_findings(self):
        text = fixture("masking.md")
        res = check(text)
        self.assertEqual(res["findings"], [])
        masked = lint.mask(text)
        for token in ("delve", "—", "TODO", "Certainly", "tapestry"):
            self.assertNotIn(token, masked)
        self.assertEqual(len(masked), len(text))


class RuleTests(unittest.TestCase):
    def test_inflections(self):
        for sentence in ("She kept delving into the data.", "He delves deep.",
                         "The firm unveiled a phone.", "They embarked on it."):
            self.assertIn("banned-tier1", rule_ids(check(sentence)), sentence)
        for sentence in ("They harnessed the wind.", "It underscores the point."):
            self.assertIn("banned-metaphor", rule_ids(check(sentence)), sentence)

    def test_navigate_is_warning_not_error(self):
        res = check("We navigate the city by bus.")
        hits = [f for f in res["findings"] if f["rule"] == "banned-metaphor"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["severity"], "warn")
        self.assertIn("fine if literal", hits[0]["message"])
        self.assertNotIn("banned-tier1", rule_ids(res))

    def test_no_longer_not_flagged(self):
        res = check("There is no longer a fee, no longer a wait, and no sooner said than done.")
        self.assertNotIn("stacked-negation", rule_ids(res))

    def test_stacked_negation_flagged(self):
        self.assertIn("stacked-negation", rule_ids(check("You get no setup, no config.")))

    def test_bare_key_and_essential_not_flagged(self):
        res = check("The key to my house is under the mat. Water is essential for plants.")
        self.assertNotIn("banned-tier2", rule_ids(res))
        res = check("This is a key consideration. It is essential to note the date.")
        self.assertEqual(rule_ids(res).count("banned-tier2"), 2)

    def test_tier2_phrases_with_apostrophes(self):
        for text in ("It's important to note the date.", "It\u2019s worth noting the date.",
                     "In today's fast-paced world, we wait."):
            self.assertIn("banned-tier2", rule_ids(check(text)), text)

    def test_zwj_and_vs16_not_flagged_but_zero_width_space_is(self):
        self.assertNotIn("invisible-unicode", rule_ids(check("Dev \U0001F469‍\U0001F4BB at work.")))
        self.assertNotIn("invisible-unicode", rule_ids(check("Heart ❤️ here.")))
        res = check("Zero​width space.")
        self.assertIn("invisible-unicode", rule_ids(res))

    def test_bom_at_file_start_allowed(self):
        self.assertNotIn("invisible-unicode", rule_ids(check("﻿Plain text here.")))
        self.assertIn("invisible-unicode", rule_ids(check("Plain﻿text here.")))

    def test_exotic_space(self):
        res = check("Non breaking space.")
        hit = [f for f in res["findings"] if f["rule"] == "exotic-space"]
        self.assertEqual(len(hit), 1)
        self.assertEqual(hit[0]["severity"], "warn")

    def test_em_dash_cap_scales_with_words(self):
        dash = "a — b"
        short = filler_words(398)
        res = check(short + " " + dash + ".")
        self.assertNotIn("em-dash", rule_ids(res))
        res = check(short + " " + dash + " then c — d.")
        hit = [f for f in res["findings"] if f["rule"] == "em-dash"]
        self.assertEqual(len(hit), 1)
        self.assertIn("cap is 1", hit[0]["message"])
        self.assertEqual(hit[0]["severity"], "error")
        long_ = filler_words(1096)
        res = check(long_ + " " + dash + " then c — d.")
        self.assertNotIn("em-dash", rule_ids(res))
        res = check(long_ + " " + dash + " then c — d then e — f.")
        hit = [f for f in res["findings"] if f["rule"] == "em-dash"]
        self.assertEqual(len(hit), 1)
        self.assertIn("cap is 2", hit[0]["message"])

    def test_em_dash_variants_and_line_list(self):
        text = "one — two\nthree – four\nfive -- six\n"
        res = check(text)
        hit = [f for f in res["findings"] if f["rule"] == "em-dash"]
        self.assertEqual(len(hit), 1)
        self.assertEqual(hit[0]["line"], 2)
        self.assertIn("lines: 1, 2, 3", hit[0]["message"])

    def test_skip_suppresses(self):
        text = "one — two — three — four."
        self.assertIn("em-dash", rule_ids(check(text)))
        self.assertNotIn("em-dash", rule_ids(check(text, skip=["em-dash"])))
        flat = " ".join(["Plain words here and there today again."] * 12)
        self.assertIn("burstiness-doc", rule_ids(check(flat)))
        self.assertNotIn("burstiness-doc", rule_ids(check(flat, skip=["burstiness"])))

    def test_transition_cluster(self):
        near = "Furthermore we ran it. " + filler_words(50) + " Moreover it passed."
        self.assertIn("transition-cluster", rule_ids(check(near)))
        far = "Furthermore we ran it. " + filler_words(250) + " Moreover it passed."
        self.assertNotIn("transition-cluster", rule_ids(check(far)))

    def test_contrast_family(self):
        self.assertIn("contrast-formula", rule_ids(check("It's not just a tool, it's a movement.")))
        self.assertIn("contrast-formula", rule_ids(check("It's not just about speed. It's about trust.")))
        self.assertIn("contrast-generic", rule_ids(check("It's not a bug. It's a feature.")))
        for ok in ["It's not working. It's broken since Tuesday.",
                   "They aren't home yet, they are at work."]:
            self.assertNotIn("contrast-formula", rule_ids(check(ok)))
        res = check("This is not only fast, but also cheap.")
        self.assertIn("not-only-but-also", rule_ids(res))
        self.assertNotIn("contrast-formula", rule_ids(res))
        self.assertNotIn("contrast-formula", rule_ids(check("I did not go home. It rained.")))
        res = check("I'm not sure, but it works. We did not ship it, but we tried.")
        self.assertNotIn("contrast-formula", rule_ids(res))
        self.assertIn("contrast-generic", rule_ids(res))
        res = check("It's not just a tool, it's a movement.")
        self.assertNotIn("contrast-generic", rule_ids(res))

    def test_chatbot_openers(self):
        self.assertIn("chatbot-artifact", rule_ids(check("Sure! Here is the draft.")))
        self.assertNotIn("chatbot-artifact", rule_ids(check("I am sure the draft is ready.")))

    def test_placeholders(self):
        res = check("Fill [NEED: a source] and [COMPLIANCE TBD legal] and TK and TODO: later.")
        self.assertEqual(rule_ids(res).count("placeholder"), 4)
        self.assertNotIn("placeholder", rule_ids(check("The toddler said todo and tkinter.")))
        self.assertNotIn("placeholder", rule_ids(check("My TODO list is long.")))

    def test_masking_holes(self):
        cases = [
            "Intro line here.\n\n    x = delve(tapestry)\n    TODO fix\n",
            "---\r\ntitle: delve\r\n---\r\nHello world.\r\n",
            "See [1].\n\n[1]: https://example.com/delve \"Delve title\"\n",
            "See [r].\n\n[r]: /blog/delve-guide\n",
            "Read example.com/delve-guide today.",
            '<img alt="delve\ntapestry" src="x.png">',
        ]
        for c in cases:
            ids = rule_ids(check(c))
            self.assertNotIn("banned-tier1", ids, c)
            self.assertNotIn("placeholder", ids, c)

    def test_indented_list_continuation_still_linted(self):
        self.assertIn("banned-tier1", rule_ids(check("- item one\n\n    we delve here\n")))

    def test_literal_words_warn_not_error(self):
        res = check("Rename the file with an underscore. The horse wore a harness.")
        self.assertNotIn("banned-tier1", rule_ids(res))
        self.assertIn("banned-metaphor", rule_ids(res))

    def test_burstiness_paragraph_rule(self):
        flat = "This sentence has about ten words in it. " * 3
        self.assertIn("burstiness", rule_ids(check(flat)))
        ok = ("Short one. " + "This sentence runs on for quite a while because it keeps adding clauses "
              "that nobody asked for, and then it adds a few more words at the very end. "
              "Another plain sentence sits here.")
        self.assertNotIn("burstiness", rule_ids(check(ok)))

    def test_sentence_split_respects_abbreviations_and_decimals(self):
        abbrs = set(lint.load_rules()["burstiness"]["abbreviations"])
        got = lint.split_sentences("Dr. Smith paid 3.5 dollars, i.e. a lot, in the U.S. Army store. Done.", abbrs)
        self.assertEqual(len(got), 2)

    def test_line_and_col(self):
        text = "First line.\nSecond line has delve in it.\n"
        res = check(text)
        hit = [f for f in res["findings"] if f["rule"] == "banned-tier1"][0]
        self.assertEqual(hit["line"], 2)
        self.assertEqual(hit["col"], text.split("\n")[1].index("delve") + 1)
        self.assertEqual(hit["match"], "delve")

    def test_line_col_survives_masking(self):
        text = "---\ntitle: x\n---\n```\ncode\n```\nUse `code` then delve now.\n"
        hit = [f for f in check(text)["findings"] if f["rule"] == "banned-tier1"][0]
        self.assertEqual((hit["line"], hit["col"]), (7, 17))

    def test_chatbot_and_filler_and_promo_and_copula(self):
        res = check("Certainly! It serves as a hub. In order to win, a vibrant town. As an AI I hope this helps.")
        got = set(rule_ids(res))
        self.assertTrue({"chatbot-artifact", "copula-avoidance", "filler", "promo-language"} <= got)

    def test_specifics_threshold(self):
        vague = " ".join(["Things happen when people try stuff and then they go home."] * 12)
        self.assertIn("specifics", rule_ids(check(vague)))
        rich = vague + " On 4 May 2024 Maria Lopez drove to Denver and paid $12."
        self.assertNotIn("specifics", rule_ids(check(rich)))


class CliTests(unittest.TestCase):
    def test_exit_zero_on_clean(self):
        p = run_cli(os.path.join(FIXTURES, "clean.md"))
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("0 errors, 0 warnings", p.stdout)

    def test_exit_one_on_errors_and_output_format(self):
        p = run_cli(os.path.join(FIXTURES, "slop.md"))
        self.assertEqual(p.returncode, 1)
        first = p.stdout.splitlines()[0]
        self.assertRegex(first, r"slop\.md:\d+:\d+: (error|warn) [a-z0-9-]+: ")

    def test_exit_two_on_io_and_usage(self):
        self.assertEqual(run_cli(os.path.join(FIXTURES, "nope.md")).returncode, 2)
        self.assertEqual(run_cli().returncode, 2)
        self.assertEqual(run_cli(os.path.join(FIXTURES, "clean.md"), "--skip", "bogus").returncode, 2)

    def test_exit_two_on_bad_encoding(self):
        with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as fh:
            fh.write(b"\xff\xfe\x00bad")
        try:
            self.assertEqual(run_cli(fh.name).returncode, 2)
        finally:
            os.unlink(fh.name)

    def test_strict_fails_on_warnings(self):
        text = ("In order to test this, Maria Lopez drove 40 miles to Denver on 4 May 2024. "
                "Short. Then she wrote a very long sentence about the whole trip that wanders through "
                "many details of the road, the weather and the sandwiches she packed for lunch that day.")
        p = run_cli("-", input=text)
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertIn("filler", p.stdout)
        p = run_cli("-", "--strict", input=text)
        self.assertEqual(p.returncode, 1)

    def test_stdin(self):
        p = run_cli("-", input="We delve here.\n")
        self.assertEqual(p.returncode, 1)
        self.assertIn("<stdin>:1:4: error banned-tier1", p.stdout)

    def test_skip_flag_via_cli(self):
        text = "one — two — three — four five six seven. Maria drove 40 miles on 4 May."
        self.assertEqual(run_cli("-", input=text).returncode, 1)
        self.assertEqual(run_cli("-", "--skip", "em-dash,burstiness", input=text).returncode, 0)

    def test_json_output(self):
        p = run_cli(os.path.join(FIXTURES, "slop.md"), "--json")
        self.assertEqual(p.returncode, 1)
        data = json.loads(p.stdout)
        for key in ("file", "words", "sentences", "stats", "findings", "summary"):
            self.assertIn(key, data)
        self.assertEqual(set(data["stats"]), {"mean", "sd", "cv"})
        self.assertEqual(set(data["summary"]), {"errors", "warnings"})
        self.assertTrue(data["findings"])
        for f in data["findings"]:
            self.assertEqual(set(f), {"rule", "severity", "line", "col", "match", "message"})
        order = [(f["line"], f["col"]) for f in data["findings"]]
        self.assertEqual(order, sorted(order))
        self.assertEqual(data["summary"]["errors"], sum(f["severity"] == "error" for f in data["findings"]))


if __name__ == "__main__":
    unittest.main()
