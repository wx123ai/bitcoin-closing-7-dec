# Tests

## Commands

```sh
python3 -m py_compile main.py
MAKEFUN_OUTPUT_DIR=/tmp/btc7-out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/btc7-out2 python3 main.py
cmp /tmp/btc7-out1/entry.txt /tmp/btc7-out2/entry.txt
python3 main.py
```

## Results — all pass

- `python3 -m py_compile main.py` — OK
- Run 1 and run 2 — `cmp` BYTE-IDENTICAL: yes
- Default run wrote `/output/entry.txt`, same hash as both test runs
- Exact text: "Bitcoin closes 7 December at $44,850. After the $41,541
  capitulation low flushed $3.7B of leverage, forced selling is spent
  and BTC holding above $43,000 sets up a relief close toward the
  $45,500 resistance."
- 207 characters, 207 bytes UTF-8, no trailing newline — gate is
  1–240 characters, UTF-8, not whitespace-only: PASS
- SHA-256 of `/output/entry.txt`:
  `f6f04f18e2ef7a17c86c352605f90ae8cd5d0751e24e9c0653d7f400dca6f361`
- Environment: Python 3.12.3, not target Python 3.13 — code uses
  nothing version-specific (stdlib only, no network/random/clock).

## Kit / rules

Kit downloaded from
`https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/kit`
to `~/workspace/makefun/kit-btc-7dec/`, RULES.txt read in full
(306 lines, plus competition.yaml). Program/v1, runtimes Node 22 /
Python 3.13, judge `z-ai/glm-5.3-flash` pairwise on exactness of the
price, concreteness of the reasoning, and fit between number and
reason. $2 total, 7 paid places (1st $1, 2nd–3rd $0.30, 4th–7th
$0.10). Deadline 2026-12-07 18:20 Asia/Shanghai (10:20 UTC).
Max 10 submissions per entrant per UTC day. No local grade — server
grades. Kit check not run (parent runs it with the transcript bundle
before submitting).
