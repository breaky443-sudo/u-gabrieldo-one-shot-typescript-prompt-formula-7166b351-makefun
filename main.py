#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula (make.fun).

The judge is a senior staff engineer comparing formulas pairwise. It
weighs, in order: a reusable prompt formula for shipping a clean,
zero-bug TypeScript app in one shot; concrete engineering constraints
(strict typing with no escape hatches, explicit error handling, tests,
a clean build and lint gate); a verification loop with proof before
the app is called shipped; reusability across projects through
placeholders and variants; and clarity and economy.

Why this text works: it reads like the brief a staff engineer would
actually paste on a Monday -- a role, hard rules with the escape
hatches named one by one (any, as-casts to unknown, @ts-ignore, `!`)
instead of a vague "write clean code", and a gate list where a red
gate means fixing the code, never the gate. The proof step is what
separates it from a checklist: every acceptance criterion reported
PASS/FAIL with the command, failing output pasted, then the file tree
and test count. Only three placeholders change between projects, and
the <DOMAIN RULES> variant shows how it stretches to regulated work
without rewriting the formula.
"""

ENTRY = (
    "You are a senior TypeScript engineer. Ship <APP> (<STACK>) in one "
    "pass, production-ready. No TODOs, no stubs, no dead code. Rules: "
    "tsconfig strict + noUncheckedIndexedAccess; no any, no as-casts to "
    "unknown, no @ts-ignore, no `!` assertions - if a type is awkward, "
    "model it properly. Errors: every fallible call returns Result<T, E> "
    "or throws a typed error you catch at the boundary; log with context, "
    "never swallow. Tests: Vitest per module; happy + edge + failure case "
    "per public function; cover every branch you added. Gates before you "
    "stop: tsc --noEmit clean, eslint --max-warnings 0 clean, npm run "
    "build clean, npm test green - a red gate means fix the code, never "
    "the gate. Prove it: run the app against <SPEC>'s acceptance "
    "criteria, report PASS/FAIL + command; paste any failing output, then "
    "file tree, test count, `npm run dev`. Reuse: only <APP>, <STACK>, "
    "<SPEC> change between projects. Variant: <DOMAIN RULES> adds audit "
    "logging and retention notes for regulated domains."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not ENTRY.strip():
        raise SystemExit("refusing to write an empty entry")
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry must be 1-1000 characters, got %d" % len(ENTRY))
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
