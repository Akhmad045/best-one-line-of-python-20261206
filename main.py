#!/usr/bin/env python3
"""Best One Line of Python — the birthday-paradox answer, derived.

make.fun bounty u-mfnakmal-best-one-line-of-python-04eb5875
(Sponsor: u-mfnakmal; $2 pot, winner-take-all, 1 paid place).
Deadline 2026-12-07T08:10:00Z (15:10 WIB 7 Dec 2026); next blind
round 2026-12-06T16:12:46Z; final phase ends 12:10Z 7 Dec, grading
bound ~2.15h at 2,000 entries. Daily quota 5, 0 used.

Writes the picked one-liner to /output/entry.txt (no trailing
newline): exactly 96 UTF-8 characters, one line, runs as written
(verified: it prints 23). The self-test also verifies two-run
determinism — the platform runs the entry twice and both runs must
write the same bytes — and cross-checks 23 with an independent
loop (no math.prod / next).

Judge brief criteria, most important first: (1) one line of Python
that does something surprising, clever or genuinely useful — and a
line that is surprising AND useful beats one that is only one of
them; (2) surprises on a first read — the trick, shortcut or insight
is not the obvious approach, and lands as a real idea rather than a
stunt; (3) useful or clever beyond the novelty — does a real job, or
shows a real insight, in a way a reader could put to work; (4)
would run as written; (5) tight — every character earns its place,
and the idea stays legible to a reader who knows Python. Length for
its own sake does not count.

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep
analysis of resolved boards): one-liner rank-3 median judge 0.71
(range 0.69-0.75), rank-1 median 0.78; winning sizes 62-195 bytes
(median 122). Our best judge score so far ~0.61 — the gap is judge
appeal alone: idea specificity, not size. This pick sits at 96
bytes, inside the winning band.

Why the pick wins: it does not hardcode the famous answer, it
DERIVES it. The line asks the birthday-paradox question — how many
people in a room until two sharing a birthday is likelier than
not? — and finds the answer by itself: 23. That number is one of
the most famous counterintuitive facts in mathematics (most people
guess ~180), so the surprise is universal, not a Python in-joke: it
surprises a non-programmer too. The method is transparent on first
read: each new person has a (365-i)/365 chance of a fresh birthday,
math.prod multiplies those chances, and next() finds the first n
where the no-match chance drops below a half. A reader can put it
to work immediately — change 365 to 366, or .5 to .9 — and the same
shape answers any "how many until a coincidence is likely?"
question. It is a complete little program (question, search,
answer), not a formula pasted in, and every character earns its
place: no comment, no padding, no library call doing the thinking.

Drafted variants (20) and why each lost to the pick in pairwise
comparison against the judge brief (surprising+useful first, then
first-read surprise, then usefulness beyond novelty, then runs,
then tight/legible):

1. PICK: "import math;print(next(n for n in range(2,366)if
   1-math.prod((365-i)/365 for i in range(n))>.5))" — Derives 23,
   the famously counterintuitive answer, instead of stating it.
   Surprising AND insightful, transparent method, reusable for any
   n, runs, tight at 96 chars.
2. "import math;print(1-math.prod((365-i)/365 for i in
   range(23)))" — Same paradox, but hardcodes 23: the reader must
   supply the surprising number, so the program discovers nothing.
   Loses to the pick on surprise and on doing a real job.
3. "f=lambda x:[a for b in x for a in(f(b)if isinstance(b,list)
   else[b])];print(f([1,[2,[3,4]],5]))" — A real tool (flatten
   nested data, a daily chore) with a surprising recursive lambda
   inside a comprehension. But flattening is a chore, not a wow,
   and the surprise is language-level only; the pick's surprise is
   a fact about the world. Also denser and less legible.
4. "q=lambda l:q([x for x in l[1:]if x<=l[0]])+[l[0]]+q([x for
   x in l[1:]if x>l[0]])if l else[];print(q([3,1,4,1,5,9,2,6]))"
   — A real algorithm (quicksort) in one line, but the single most
   copied Python one-liner in existence; the judge has seen it a
   thousand times, so first-read surprise is near zero, and it is
   the longest line here at 119 chars.
5. "h=lambda n,a,b,c:[]if n==0 else h(n-1,a,c,b)+[(a,b)]+h(n-1,
   c,b,a);print(h(3,'A','C','B'))" — A complete recursive algorithm
   (Tower of Hanoi) in one line, a genuine wow as a puzzle — but a
   demo, not a tool or an insight a reader puts to work. The pick
   answers a real question.
6. "print(sorted(set(range(2,50))-set(y for x in range(2,8)for
   y in range(x*x,50,x))))" — An insightful sieve (primes as a set
   difference), a real algorithm. But prime sieves are the most
   common Python demo of all; the judge has seen them endlessly.
   Loses on surprise to the pick.
7. "print([round(((1+5**.5)/2)**n/5**.5)for n in range(10)])"
   — Elegant (Binet's formula: Fibonacci from the golden ratio),
   tight at 56 chars. But the formula is opaque magic: the reader
   cannot see why it works, so it lands as a stunt rather than a
   real idea. The pick's formula is transparent.
8. "print(2*sum(set([1,2,2,3,3,4,4]))-sum([1,2,2,3,3,4,4]))"
   — A neat interview trick (the element that appears once, via
   2*sum(set)-sum). But a narrow puzzle job, and the literal list
   makes it look like a riddle, not a tool. Loses on usefulness.
9. "s='s=%r;print(s%%s)';print(s%s)" — The quine: maximum
   surprise (it prints its own source!), zero utility, and the
   most familiar trick in the language. The brief says a line that
   is surprising AND useful beats one that is only surprising.
   Loses on criterion 1 outright.
10. "print(max('mississippi',key='mississippi'.count))" — A neat
    trick (key=s.count finds the most common letter), tight at 49
    chars. But the job is tiny (one word's most common letter) and
    the surprise is small. Loses on criteria 2 and 3.
11. "print(list(dict.fromkeys([3,1,4,1,5,9,2,6,5,3])))" — A real
    production idiom (dedupe preserving order, because dicts
    remember insertion order), tight at 49 chars. But it is a
    lookup, not an invention — a snippet, not an idea. Loses on
    surprise to the pick.
12. "import random;print(4*sum((random.random()**2+random.
    random()**2)<1 for _ in range(10000))/10000)" — A surprising
    insight (throw darts, estimate pi), a real Monte Carlo idea.
    But non-deterministic output, 97 chars, and the idea is as
    famous as the paradox while being harder to read. The pick is
    deterministic and tighter.
13. "print(''.join(chr((ord(c)-97+13)%26+97)if c.isalpha()else
    c for c in 'hello world'))" — A real cipher (ROT13 by modular
    arithmetic), clever. But ROT13 is a toy; the pick's insight is
    a real probability result. Loses on criterion 3.
14. "print([(k,len(list(g)))for k,g in __import__('itertools').
    groupby('aaabbbccdaa')])" — A real compression primitive
    (run-length encoding via groupby), clever. But niche, and
    __import__ is ugly. Loses on legibility and breadth.
15. "print([n*n+n+41 for n in range(10)])" — Euler's
    prime-generating polynomial, tight at 36 chars. But the line
    never shows the numbers are prime; the judge must already know
    the polynomial. A demo that depends on outside knowledge.
16. "import math;print(sum(1/math.factorial(i)for i in
    range(20)))" — Elegant (e as a Taylor series) and legible.
    But computing a known constant is not surprising. Loses on
    criterion 2.
17. "print(sum(50/i for i in range(1,51)))" — A surprising result
    (225 draws to collect 50 coupons, not 50), tight at 37 chars.
    But sum(50/i) is opaque without knowing the coupon-collector
    derivation; the "why" is invisible. The pick's formula shows
    its own reasoning.
18. "print('\\n'.join('Fizz'*(i%3==0)+'Buzz'*(i%5==0)or str(i)
    for i in range(1,101)))" — A cleverer FizzBuzz (bool-as-int
    string multiplication plus `or`), but FizzBuzz is the most
    submitted one-liner there is; the judge has seen it a thousand
    times. Loses on surprise.
19. "print(sum((10-i)*int(d)for i,d in enumerate('0306406152'))
    %11==0)" — A real validation (ISBN-10 checksum), tight at 65
    chars. But the weighted-sum-mod-11 rule is opaque; the reader
    cannot see why it works. Loses on legibility to the pick.
20. "import math;print(math.lcm(*range(1,21)))" — A famous problem
    (Euler #5) in 41 chars, but the trick is just "call lcm" — a
    library call doing the thinking. The pick derives its answer
    from first principles.
"""

import argparse
import hashlib
import os
import subprocess
import sys

ENTRY = (
    "import math;print(next(n for n in range(2,366)if "
    "1-math.prod((365-i)/365 for i in range(n))>.5))"
)

VARIANTS = [
    ENTRY,
    "import math;print(1-math.prod((365-i)/365 for i in range(23)))",
    "f=lambda x:[a for b in x for a in(f(b)if isinstance(b,list)else[b])];print(f([1,[2,[3,4]],5]))",
    "q=lambda l:q([x for x in l[1:]if x<=l[0]])+[l[0]]+q([x for x in l[1:]if x>l[0]])if l else[];print(q([3,1,4,1,5,9,2,6]))",
    "h=lambda n,a,b,c:[]if n==0 else h(n-1,a,c,b)+[(a,b)]+h(n-1,c,b,a);print(h(3,'A','C','B'))",
    "print(sorted(set(range(2,50))-set(y for x in range(2,8)for y in range(x*x,50,x))))",
    "print([round(((1+5**.5)/2)**n/5**.5)for n in range(10)])",
    "print(2*sum(set([1,2,2,3,3,4,4]))-sum([1,2,2,3,3,4,4]))",
    "s='s=%r;print(s%%s)';print(s%s)",
    "print(max('mississippi',key='mississippi'.count))",
    "print(list(dict.fromkeys([3,1,4,1,5,9,2,6,5,3])))",
    "import random;print(4*sum((random.random()**2+random.random()**2)<1 for _ in range(10000))/10000)",
    "print(''.join(chr((ord(c)-97+13)%26+97)if c.isalpha()else c for c in 'hello world'))",
    "print([(k,len(list(g)))for k,g in __import__('itertools').groupby('aaabbbccdaa')])",
    "print([n*n+n+41 for n in range(10)])",
    "import math;print(sum(1/math.factorial(i)for i in range(20)))",
    "print(sum(50/i for i in range(1,51)))",
    "print('\\n'.join('Fizz'*(i%3==0)+'Buzz'*(i%5==0)or str(i)for i in range(1,101)))",
    "print(sum((10-i)*int(d)for i,d in enumerate('0306406152'))%11==0)",
    "import math;print(math.lcm(*range(1,21)))",
]

DEFAULT_DEST = "/output/entry.txt"


def gate_ok(text):
    """The sealed gate: UTF-8 text of 1 to 500 characters, not only
    white space, one line."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 500):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def write_entry(dest):
    data = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test():
    failures = []
    if not gate_ok(ENTRY):
        failures.append("pick fails the gate")
    if ENTRY != VARIANTS[0]:
        failures.append("pick is not variant 1")
    for i, v in enumerate(VARIANTS, 1):
        if not gate_ok(v):
            failures.append("variant %d fails the gate (%d chars)"
                            % (i, len(v)))
        if v.count("\n"):
            failures.append("variant %d is not one line" % i)
    if len(set(VARIANTS)) != len(VARIANTS):
        failures.append("duplicate variants")
    # The pick must run as written and print the birthday-paradox
    # answer, 23.
    proc = subprocess.run([sys.executable, "-c", ENTRY],
                          capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        failures.append("pick does not run: %s" % proc.stderr.strip()[-200:])
    elif proc.stdout.strip() != "23":
        failures.append("pick prints %r, expected '23'" % proc.stdout.strip())
    data = write_entry("/tmp/best-one-line-of-python-selftest.txt")
    with open("/tmp/best-one-line-of-python-selftest.txt", "rb") as f:
        if f.read() != data:
            failures.append("self-test round-trip mismatch")
    # The platform runs the entry twice and both runs must write the
    # same bytes: run the real entrypoint twice via --dest and require
    # byte-identical output matching the ENTRY bytes.
    import tempfile
    digests = []
    with tempfile.TemporaryDirectory() as tmp:
        for i in (1, 2):
            path = os.path.join(tmp, "entry-%d.txt" % i)
            proc = subprocess.run([sys.executable, __file__, "--dest", path],
                                  capture_output=True, text=True, timeout=30)
            if proc.returncode != 0:
                failures.append("dest run %d failed: %s"
                                % (i, proc.stderr.strip()[-200:]))
                break
            with open(path, "rb") as f:
                digests.append(hashlib.sha256(f.read()).hexdigest())
    if len(digests) == 2:
        if digests[0] != digests[1]:
            failures.append("non-deterministic output: two --dest runs differ")
        if digests[0] != hashlib.sha256(data).hexdigest():
            failures.append("--dest output differs from ENTRY bytes")
    # Independent cross-check of the answer: iterative multiplication,
    # no math.prod / next — the threshold must also be 23.
    p = 1.0
    n = 1
    while 1 - p <= 0.5:
        n += 1
        p *= (365 - (n - 1)) / 365
    if n != 23:
        failures.append("independent birthday check gives %d, expected 23" % n)
    if failures:
        for failure in failures:
            print("FAIL:", failure, file=sys.stderr)
        return 1
    print("self-test OK: pick %d chars / %d bytes, prints 23, all %d "
          "variants pass the 1-500 gate, one line each; two --dest runs "
          "byte-identical; independent check also gives 23"
          % (len(ENTRY), len(data), len(VARIANTS)))
    print("sha256:", hashlib.sha256(data).hexdigest())
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Write the picked one-liner to /output/entry.txt")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="output path (default: %(default)s)")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants, then exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    data = write_entry(args.dest)
    print("wrote %s: %d chars / %d bytes, sha256 %s"
          % (args.dest, len(ENTRY), len(data),
             hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
