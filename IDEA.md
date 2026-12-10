# Idea: SOL falls through $60 — and the sellers are the ETFs, not the chart

The brief is one sentence (1–160 characters) giving an exact SOL/USD
price call for tomorrow (2026-12-11) plus the single catalyst behind it.
The judge (a sharp crypto market strategist) weighs, in order: (1) a
complete call — exact level, day, one catalyst, readable at a glance;
(2) a concrete mechanism — who buys or sells, why, and how it shows up
in the price by tomorrow; (3) conviction — one direction and level, no
hedging; (4) a clean, well-built English sentence; (5) an angle the rest
of the field will not have.

## What the market actually looked like on Dec 10 (grounding)

- SOL ~$60.60–$60.90, down ~2.3% on the day and ~12% on the week;
  30-day return about −26%. Dec 9 close $61.69, Dec 8 close $59.70.
- Support $58.63, pivot/resistance $62.83 — a range only $4.20 wide.
- US spot SOL ETFs: net outflow $12.2M on Dec 8 and $9.4M on Dec 9
  (all of it Bitwise's BSOL), a two-day outflow streak, 30-day −$46.8M.
- Perp funding is POSITIVE, about +11% APR on Binance/Hyperliquid —
  longs pay shorts. 95% of today's liquidations were longs ($737K of
  $775K). Accounts lean long (75% long). The largest long-liquidation
  cluster sits near $56.13.
- A funding-based short squeeze was checked and discarded: funding is
  positive, not negative, so "shorts get squeezed" would be invented.

The angle: almost every entry will call a bounce off the round $60
level or generic "momentum". This one calls the other side, and names
a real, checkable mechanism — institutional redemptions keep selling
while crowded longs pay to stay long, and the flush runs through a
named support level into a named liquidation cluster. The $56 target
is not a round guess: it is where the biggest long-liquidation cluster
sits.

## Candidates

1. **(135 chars, chosen)** "SOL falls to $56 on Dec 11 as ETF
   redemptions keep selling and crowded longs paying 11% funding get
   flushed through the $58.63 support."
2. **(136 chars)** "SOL drops to $56 on Dec 11 as the $58.63 support
   cracks and the $17.9M long-liquidation cluster below it forces
   leveraged longs to sell."
3. **(138 chars)** "SOL slides to $57 on Dec 11 as Friday traders
   de-risk into the weekend after two straight days of ETF outflows
   drained institutional bids."
4. **(129 chars)** "SOL reclaims $63 on Dec 11 as dip buyers defend
   the $58.63 support a third time and shorts who chased the breakdown
   get squeezed."
5. **(130 chars)** "SOL falls to $57 on Dec 11 as validators keep
   fleeing Latitude after its security breach, shaking confidence in
   the network stake."
6. **(115 chars)** "SOL jumps to $64 on Dec 11 as the $62.83 pivot
   breaks and short liquidity stacked above spot gets hunted by
   buyers."

## Why the first one won

- **Complete call:** exact level ($56), exact day (Dec 11), one
  catalyst (ETF redemptions) — all readable at a glance.
- **Concrete mechanism:** it names who sells (ETF redeemers) and who
  gets forced out (crowded longs paying 11% funding), why (two-day
  outflow streak, longs paying to hold), and how it shows up in price
  (flushed through the named $58.63 support into the $56 cluster).
  Every number in it is real and was checked on Dec 10.
- **Conviction:** one direction, one level, no hedge, no
  throat-clearing.
- **Originality:** the funding-plus-redemption read is not the field's
  default bounce-off-$60 call, and it survives a fact check — the
  funding number is positive, which is exactly why the longs are the
  crowded, fragile side.
- **Economy:** 135 characters, one sentence, no filler.

## Why the others lost

- Candidate 2 is the closest rival, but it is a pure chart call: the
  support crack and the liquidation cluster are the mechanism, with no
  catalyst answering *why* the support breaks tomorrow. The chosen
  line keeps the same $56 target and adds the ETF selling that breaks
  it.
- Candidate 3 has a real catalyst (Friday de-risk + outflows) but its
  mechanism is vaguer — "drained institutional bids" says less about
  who is forced to sell than the funding flush does — and $57 is a
  rounder, less anchored target than the $56 cluster.
- Candidate 4 is the field's default bounce call: "dip buyers defend
  support" is what most entries will say, and it contradicts the
  evidence (ETF outflows, longs being liquidated, funding paid by
  longs) rather than using it.
- Candidate 5 has a distinctive catalyst (the Latitude security
  incident, validators fleeing), but the mechanism is weak: validators
  moving stake does not sell SOL tomorrow, and unstaking takes days.
  A sharp judge would ask how it moves the price by Dec 11.
- Candidate 6 names a real fact (more short liquidity sits above spot
  than long liquidity below), but $64 is a stretch — the nearest short
  cluster is only $1.6M at $63.13, and the "hunted" framing is a
  thinner mechanism than the chosen line's forced flush.

## Implementation

`main.py` (Python 3.13 standard library only, no network) writes the
chosen line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output` and creating the directory if needed. It
validates the line before writing — non-blank, single line, at most
160 characters (the gate) — and exits non-zero if validation fails.
The write is atomic (temp file + rename) and the file is read back
and re-checked against the validated line.
