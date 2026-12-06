#!/usr/bin/env python3
"""Pubcraft prose linter: deterministic checks from references/style-guide.md.

Usage: python3 lint.py PATH|- [--json] [--skip rule1,rule2] [--strict]

Exit codes: 0 = no errors, 1 = at least one error (or any warning with
--strict), 2 = usage or IO error. Standard library only, Python 3.9+.
"""
import argparse
import bisect
import json
import math
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.realpath(__file__))

PATTERN_RULES = [
    "banned-tier1", "banned-metaphor", "banned-tier2", "contrast-formula",
    "contrast-generic",
    "not-only-but-also", "stacked-negation", "placeholder", "chatbot-artifact",
    "filler", "copula-avoidance", "promo-language",
]
RULE_IDS = PATTERN_RULES + [
    "transition-cluster", "em-dash", "burstiness", "burstiness-doc",
    "specifics", "invisible-unicode", "exotic-space",
]
# --skip aliases: skipping the parent id also skips these.
SKIP_ALIASES = {"burstiness": ["burstiness-doc"]}

WORD_RE = re.compile(
    r"[^\W_]+(?:(?:['’\-]|(?<=\d)[.,](?=\d)|(?<=[A-Za-z])\.(?=[A-Za-z]))[^\W_]+)*"
)
HEADING_RE = re.compile(r"^[ \t]{0,3}#{1,6}(?:[ \t]|$)")
LIST_RE = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+")
TABLE_RE = re.compile(r"^[ \t]*\|")
FLAGS = re.I | re.M


def load_rules(path=None):
    path = path or os.path.join(HERE, "rules.json")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------- masking

def _blank(chars, start, end):
    for i in range(start, end):
        if chars[i] != "\n":
            chars[i] = " "


def _blank_matches(text, pattern, flags=0, group=0):
    chars = list(text)
    for m in re.finditer(pattern, text, flags):
        _blank(chars, m.start(group), m.end(group))
    return "".join(chars)


def mask(text):
    """Blank (with spaces, keeping newlines) everything that is not prose."""
    chars = list(text)
    # YAML frontmatter at file start.
    m = re.match(r"\ufeff?---[ \t]*\r?\n.*?\r?\n(?:---|\.\.\.)[ \t]*(?:\r?\n|$)", text, re.S)
    if m:
        _blank(chars, 0, m.end())
    # Fenced code blocks (unclosed fence runs to end of file).
    pos = 0
    fence = None
    for line in text.split("\n"):
        fm = re.match(r"[ \t]*(`{3,}|~{3,})(.*)$", line)
        if fence is None:
            if fm:
                fence = (fm.group(1)[0], len(fm.group(1)))
                _blank(chars, pos, pos + len(line))
        else:
            _blank(chars, pos, pos + len(line))
            if (fm and fm.group(1)[0] == fence[0] and len(fm.group(1)) >= fence[1]
                    and not fm.group(2).strip()):
                fence = None
        pos += len(line) + 1
    # Indented code blocks: 4+ spaces or a tab after a blank line, outside lists.
    pos = 0
    prev_blank, in_code, in_list = True, False, False
    for line in "".join(chars).split("\n"):
        stripped = line.strip()
        if not stripped:
            prev_blank = True
        else:
            indented = re.match(r"(?: {4}|\t)", line) is not None
            if indented and (in_code or prev_blank) and not in_list:
                in_code = True
                _blank(chars, pos, pos + len(line))
            else:
                in_code = False
                if re.match(r"[ \t]*(?:[-*+]|\d+[.)])[ \t]", line):
                    in_list = True
                elif not indented:
                    in_list = False
            prev_blank = False
        pos += len(line) + 1
    s = "".join(chars)
    s = _blank_matches(s, r"<!--.*?-->", re.S)
    s = _blank_matches(s, r"(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n).)+?(?<!`)\1(?!`)", re.S)
    s = _blank_matches(s, r"<[A-Za-z/][^<>]{0,500}>")
    # Reference-style link definitions: [id]: target "title"
    s = _blank_matches(s, r"^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*\S+.*$", re.M)
    s = _blank_matches(
        s, r"\](\((?:[^()\s]|\([^()]*\))*(?:\s+\"[^\"]*\"|\s+'[^']*')?\s*\))",
        group=1)
    s = _blank_matches(s, r"\b(?:https?://|www\.)[^\s<>]*[^\s<>.,;:!?'\")\]]")
    # Bare domains, with or without a path.
    s = _blank_matches(
        s, r"\b(?:[a-z0-9-]+\.)+(?:com|org|net|io|dev|ai|co|gov|edu|app|so|sh|me"
           r"|info|uk|de|fr|eu|us|ca|au)\b(?:/[^\s<>]*[^\s<>.,;:!?'\")\]])?", re.I)
    return s


def classify_lines(masked):
    kinds = []
    for line in masked.split("\n"):
        if not line.strip():
            kinds.append("blank")
        elif HEADING_RE.match(line):
            kinds.append("heading")
        elif TABLE_RE.match(line):
            kinds.append("table")
        elif LIST_RE.match(line):
            kinds.append("list")
        else:
            kinds.append("prose")
    return kinds


def plainify(masked):
    """Strip markdown syntax characters, preserving offsets."""
    out = []
    for line in masked.split("\n"):
        line = re.sub(r"^([ \t]*>)+", lambda m: " " * len(m.group(0)), line)
        line = re.sub(r"^[ \t]{0,3}#{1,6}(?=[ \t]|$)", lambda m: " " * len(m.group(0)), line)
        line = re.sub(r"^[ \t]*(?:[-*+]|\d+[.)])(?=[ \t])", lambda m: " " * len(m.group(0)), line)
        line = re.sub(r"[*~|]", " ", line)
        line = re.sub(r"(?<!\w)_|_(?!\w)", " ", line)
        out.append(line)
    return "\n".join(out)


def flow_text(plain, kinds):
    """Join soft-wrapped lines (newline -> space) so phrases span line breaks."""
    chars = list(plain)
    pos = 0
    lines = plain.split("\n")
    for i, line in enumerate(lines[:-1]):
        pos_nl = pos + len(line)
        if kinds[i] in ("prose", "list") and kinds[i + 1] == "prose":
            chars[pos_nl] = " "
        pos = pos_nl + 1
    return "".join(chars)


# ---------------------------------------------------------------- helpers

class Doc(object):
    def __init__(self, text):
        self.text = text
        self.starts = [0]
        for m in re.finditer("\n", text):
            self.starts.append(m.end())

    def pos(self, off):
        line = bisect.bisect_right(self.starts, off)
        return line, off - self.starts[line - 1] + 1


def count_words(s):
    return len(WORD_RE.findall(s))


def py_round_half_up(x):
    return int(math.floor(x + 0.5))


def short(s, n=60):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 3] + "..."


def split_sentences(p, abbrs):
    out = []
    start = 0
    for m in re.finditer(r"[.!?]+[\"'”’)\]]*(?:\s+|$)", p):
        end = m.end()
        rest = p[end:]
        if rest and not re.match(r"[\"“‘'(\[]*[A-Z0-9]", rest):
            continue
        punct = m.group(0).lstrip()
        if punct.startswith("."):
            chunk_m = re.search(r"(\S+)$", p[start: m.start() + 1])
            if chunk_m:
                chunk = chunk_m.group(1).lstrip("(\"'“‘[").lower()
                if chunk in abbrs or re.fullmatch(r"[a-z]\.", chunk):
                    continue
        out.append(p[start:end])
        start = end
    tail = p[start:]
    if WORD_RE.search(tail):
        out.append(tail)
    return [s for s in out if WORD_RE.search(s)]


# ---------------------------------------------------------------- linting

def lint_text(text, rules=None, skip=()):
    rules = rules or load_rules()
    skip = set(skip)
    for k, v in SKIP_ALIASES.items():
        if k in skip:
            skip.update(v)
    doc = Doc(text)
    findings = []

    def add(rule, off, match, message, severity):
        if rule in skip:
            return
        line, col = doc.pos(off)
        findings.append({"rule": rule, "severity": severity, "line": line,
                         "col": col, "match": short(match), "message": message})

    masked = mask(text)
    kinds = classify_lines(masked)
    plain = plainify(masked)
    base = flow_text(plain, kinds)
    words_total = count_words(plain)
    wstarts = [m.start() for m in WORD_RE.finditer(plain)]

    # 1. pattern rules
    spans = {}
    for rid in PATTERN_RULES:
        cfg = rules["rules"][rid]
        flags = FLAGS if cfg.get("ignorecase", True) else re.M
        hits = []
        for entry in cfg["patterns"]:
            pat, hint = (entry, "") if isinstance(entry, str) else (entry[0], entry[1])
            for m in re.finditer(pat, base, flags):
                hits.append((m.start(), m.end(), m.group(0), hint))
        hits.sort()
        last_end = -1
        for s, e, g, hint in hits:
            if cfg.get("dedupe_overlap") and s < last_end:
                continue
            if any(s < pe and ps < e
                   for other in cfg.get("suppressed_by", [])
                   for ps, pe in spans.get(other, [])):
                continue
            last_end = max(last_end, e)
            spans.setdefault(rid, []).append((s, e))
            msg = cfg["message"] + (" (%s)" % hint if hint else "")
            add(rid, s, g, msg, cfg["severity"])

    # 2. transition clusters
    tcfg = rules["transition"]
    tpat = r"\b(?:%s)\b" % "|".join(tcfg["words"])
    prev_idx = None
    for m in re.finditer(tpat, base, re.I):
        idx = bisect.bisect_left(wstarts, m.start())
        if prev_idx is not None and idx - prev_idx <= tcfg["window_words"]:
            add("transition-cluster", m.start(), m.group(0), tcfg["message"], tcfg["severity"])
        prev_idx = idx

    # 3. em-dash cap
    ecfg = rules["em_dash"]
    dashes = []
    for pat in ecfg["patterns"]:
        for m in re.finditer(pat, base):
            dashes.append((m.start(), m.group(0)))
    dashes.sort()
    allowed = max(ecfg["min_allowed"], py_round_half_up(words_total / float(ecfg["per_words"])))
    if len(dashes) > allowed:
        lines = sorted(set(doc.pos(o)[0] for o, _ in dashes))
        msg = "%d em-dashes, cap is %d for %d words (~1 per %d); %s; lines: %s" % (
            len(dashes), allowed, words_total, ecfg["per_words"],
            rules["messages"]["em-dash"].split(": ", 1)[1],
            ", ".join(str(n) for n in lines))
        off, g = dashes[allowed]
        add("em-dash", off, g, msg, ecfg["severity"])

    # 4. burstiness
    bcfg = rules["burstiness"]
    stat_chars = list(plain)
    pos = 0
    for i, line in enumerate(plain.split("\n")):
        if kinds[i] != "prose":
            for j in range(pos, pos + len(line)):
                stat_chars[j] = " "
        pos += len(line) + 1
    stat_text = "".join(stat_chars)
    abbrs = set(bcfg["abbreviations"])
    lengths = []
    first_sentence_off = None
    for pm in re.finditer(r"\S(?:.|\n(?![ \t]*(?:\n|\Z)))*", stat_text):
        sents = split_sentences(pm.group(0), abbrs)
        lens = [count_words(s) for s in sents]
        if first_sentence_off is None and lens:
            first_sentence_off = pm.start()
        lengths.extend(lens)
        if len(lens) >= bcfg["min_sentences_per_paragraph"]:
            has_short = any(n < bcfg["short_lt"] for n in lens)
            has_long = any(n > bcfg["long_gt"] for n in lens)
            if not (has_short and has_long):
                missing = " and ".join(
                    x for x, ok in (("under %d words" % bcfg["short_lt"], has_short),
                                    ("over %d words" % bcfg["long_gt"], has_long)) if not ok)
                msg = "flat cadence: no sentence %s; vary lengths (now: %s)" % (
                    missing, ", ".join(str(n) for n in lens))
                add("burstiness", pm.start(), "", msg, bcfg["severity"])
    mean = sd = cv = 0.0
    if lengths:
        mean = statistics.mean(lengths)
        sd = statistics.pstdev(lengths)
        cv = sd / mean if mean else 0.0
    if len(lengths) >= bcfg["doc_min_sentences"] and cv < bcfg["doc_cv_lt"]:
        msg = ("sentence lengths too uniform: mean %.1f, sd %.1f, cv %.2f "
               "(threshold provisional, not calibrated); vary cadence" % (mean, sd, cv))
        add("burstiness-doc", first_sentence_off or 0, "", msg, bcfg["severity"])

    # 5. specifics
    scfg = rules["specifics"]
    spec_chars = list(base)
    pos = 0
    for i, line in enumerate(base.split("\n")):
        if kinds[i] == "heading":
            for j in range(pos, pos + len(line)):
                spec_chars[j] = " "
        pos += len(line) + 1
    spec_text = "".join(spec_chars)
    for pat in rules["rules"]["placeholder"]["patterns"]:
        spec_text = _blank_matches(spec_text, pat)
    specifics = count_specifics(spec_text, set(scfg["months"]))
    required = int(math.ceil(scfg["required_per_block"] * words_total / float(scfg["per_words"])))
    if specifics < required:
        msg = ("%d falsifiable details for %d words, want %d (heuristic: counts numbers, "
               "months, mid-sentence proper nouns); add names, dates, figures"
               % (specifics, words_total, required))
        add("specifics", 0, "", msg, scfg["severity"])

    # 6. invisible and exotic characters (raw text)
    icfg = rules["invisible"]
    ichars = [chr(int(c, 16)) for c in icfg["chars"]] + [chr(int(icfg["bom"], 16))]
    cls = "".join(re.escape(c) for c in ichars)
    for lo, hi in icfg["ranges"]:
        cls += "%s-%s" % (chr(int(lo, 16)), chr(int(hi, 16)))
    bom = chr(int(icfg["bom"], 16))
    for m in re.finditer("[%s]+" % cls, text):
        s, run = m.start(), m.group(0)
        if s == 0 and run[0] == bom:
            s, run = 1, run[1:]
        if run:
            add("invisible-unicode", s, describe_run(run), icfg["message"], icfg["severity"])
    xcfg = rules["exotic_space"]
    xcls = "".join(re.escape(chr(int(c, 16))) for c in xcfg["chars"])
    for m in re.finditer("[%s]+" % xcls, text):
        add("exotic-space", m.start(), describe_run(m.group(0)), xcfg["message"], xcfg["severity"])

    seen = set()
    uniq = []
    for f in sorted(findings, key=lambda f: (f["line"], f["col"], f["rule"])):
        key = (f["rule"], f["line"], f["col"], f["match"])
        if key not in seen:
            seen.add(key)
            uniq.append(f)
    errors = sum(1 for f in uniq if f["severity"] == "error")
    warnings = sum(1 for f in uniq if f["severity"] == "warn")
    return {
        "words": words_total,
        "sentences": len(lengths),
        "stats": {"mean": round(mean, 2), "sd": round(sd, 2), "cv": round(cv, 3)},
        "findings": uniq,
        "summary": {"errors": errors, "warnings": warnings},
    }


def describe_run(run):
    parts = ["U+%04X" % ord(c) for c in run[:4]]
    return " ".join(parts) + (" ... (%d chars)" % len(run) if len(run) > 4 else "")


_NUM_RE = re.compile(r"(?<![\w.])[$€£]?\d[\d,]*(?:\.\d+)?%?")
_CAP_RE = re.compile(r"(?<![\w'’-])[A-ZÀ-Þ][\w'’-]*(?:[ \t]+[A-ZÀ-Þ][\w'’-]*)*")
_I_WORDS = {"I", "I'm", "I’m", "I'd", "I’d", "I'll", "I’ll", "I've", "I’ve"}


def count_specifics(text, months):
    n = len(_NUM_RE.findall(text))
    for m in _CAP_RE.finditer(text):
        words = [w for w in m.group(0).split() if w not in _I_WORDS]
        i = m.start() - 1
        while i >= 0 and text[i] in " \t":
            i -= 1
        at_start = i < 0 or text[i] == "\n" or text[i] in ".!?" or (
            text[i] in "\"'”’)]" and i > 0 and text[i - 1] in ".!?")
        if at_start and words and m.group(0).split()[0] in words:
            first = words[0]
            words = words[1:]
            tail = text[m.end():m.end() + 6]
            if first in months or (first == "May" and re.match(r"\s*\d", tail)):
                n += 1
        if words:
            n += 1
    return n


# ---------------------------------------------------------------- CLI

def format_text(path, res):
    lines = []
    for f in res["findings"]:
        tail = ' "%s"' % f["match"] if f["match"] else ""
        lines.append("%s:%d:%d: %s %s: %s%s" % (
            path, f["line"], f["col"], f["severity"], f["rule"], f["message"], tail))
    st = res["stats"]
    lines.append("%s: %d words, %d sentences, %d errors, %d warnings; "
                 "sentence length mean %.1f, sd %.1f, cv %.2f" % (
                     path, res["words"], res["sentences"], res["summary"]["errors"],
                     res["summary"]["warnings"], st["mean"], st["sd"], st["cv"]))
    return "\n".join(lines)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(prog="lint.py", description="Pubcraft prose linter.")
    ap.add_argument("path", help="markdown file, or - for stdin")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--skip", default="", help="comma-separated rule ids to skip, e.g. em-dash,burstiness")
    ap.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    args = ap.parse_args(argv)
    skip = [s.strip() for s in args.skip.split(",") if s.strip()]
    bad = [s for s in skip if s not in RULE_IDS]
    if bad:
        ap.error("unknown rule id(s): %s (known: %s)" % (", ".join(bad), ", ".join(RULE_IDS)))
    try:
        if args.path == "-":
            text = sys.stdin.buffer.read().decode("utf-8")
            name = "<stdin>"
        else:
            with open(args.path, "rb") as fh:
                text = fh.read().decode("utf-8")
            name = args.path
        rules = load_rules()
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        sys.stderr.write("lint.py: %s\n" % exc)
        return 2
    res = lint_text(text, rules, skip)
    if args.json:
        out = {"file": name, "words": res["words"], "sentences": res["sentences"],
               "stats": res["stats"], "findings": res["findings"], "summary": res["summary"]}
        sys.stdout.write(json.dumps(out, indent=2) + "\n")
    else:
        sys.stdout.write(format_text(name, res) + "\n")
    s = res["summary"]
    if s["errors"] or (args.strict and s["warnings"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
