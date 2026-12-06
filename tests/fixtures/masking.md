---
title: We delve into tapestry — a frontmatter test
tags: [robust, pivotal]
---
# Masking check

Every flagged word below sits inside something the linter must ignore. Test it. The word `delve` and the dash in `a — b` are inline code, which I checked on 14 April 2025 with Python 3.12 after a long afternoon of fiddling with regular expressions.

Here is a link with a [plain label](https://example.com/delve-into-the-tapestry--page—really) and a bare address https://example.com/robust—pivotal/landscape to skip. Both are masked. Anything else counts as ordinary prose, and in Lisbon the same rule held for 3 more samples that I ran through the checker during a very slow train ride to Porto.

```python
# delve into a tapestry — leverage everything
print("furthermore, moreover, additionally — not just a test, it's a realm")
```

~~~
Certainly! TODO [NEED: nothing] — — —
~~~

<!-- delve — TODO — a hidden comment -->

The fence above closed cleanly. Short one. Done. After it, the prose resumes with a sentence long enough to push past the twenty five word mark, because the paragraph rule wants one long sentence next to one short one.
