# Variants — draft formulas and ranking

Gate: entry.txt must be UTF-8 text of 1–280 characters, not only whitespace.
All three drafts fit the gate. Judge: free Gemini key, model
`gemini-flash-lite-latest`, pairwise on the competition's 5 judge criteria
(formula completeness > hook lock > caption system > retention map >
tool chain). Each pair was judged in both orders (6 calls total).

## Draft A — 275 chars

> 0-2s:alarm 06:00,bal UP;VO'My AI farmed while I slept-how much?' CAP w-by-w Anton yel low;$+times red=proof. MAP 2-9 02:00/03:30/05:00 1ln ea,10 rehook'broke',11-19 fail,20-30 bal now+Q'repeat?'loop>0s. TOOLS CapCut caps,11Labs Adam.7,9:16 30fps. SERIES same locks,new night.

Strengths: explicit open-loop question in the hook ("-how much?"),
most specific tool settings (ElevenLabs Adam 0.7), red highlight with a
reason ("=proof").

## Draft B — 278 chars (CHOSEN)

> 0-2s alarm 06:00+bal moved;VO'I slept,my AI farmed-did it pay?'Loop:$ hid till 24s. CAP w-by-w Anton yel $/times low,1-2w/frame. MAP 2-10 02:00/03:30/05:00,11 rehook'one broke',12-20 fail,21-30 bal+Q'tomorrow?'loop. TOOLS CapCut,11Labs,9:16 30fps. SERIES same 3 locks,new night.

Strengths: the loop is a mechanism, not just a question — the $ amount
is explicitly hidden until 24s, so the payoff lands at the climax;
caption rule adds "1-2 words/frame"; re-hook is named ("one broke").

## Draft C — 274 chars

> 0-2s:alarm 06:00,bal UP,VO'My AI farmed while I slept.'Loop:$ till end. CAP w-by-w Anton yel low;$+times red=proof. MAP 2-10 02:00/03:30/05:00,11 rehook'broke',12-20 fail,21-30 bal now+Q tomorrow,loop. CHAIN CapCut caps/11Labs Adam.7/9:16 30fps. SERIES same locks,new night.

Strengths: same caption/tool detail as A, shortest text. Weakness: the
hook states no open-loop question and no explicit loop mechanics — the
loop ("$ till end") is asserted, not built.

## Pairwise results (Gemini, both orders)

| Pair | Winner | Margin | Deciding reason (paraphrased) |
|------|--------|--------|-------------------------------|
| A vs B | B | 2 | B's explicit "$ hidden till 24s" loop beats A's question-only loop |
| B vs A | B | 4 | B's loop mechanics / pacing (judge also misattributed A's red-highlight rule to B here — see note) |
| B vs C | B | 3 | B hides the $ until the climax; C reveals too early |
| C vs B | B | 4 | B closes the loop it planted; C spoils the ending up front |
| A vs C | A | 2 | A plants an explicit open loop ("-how much?"); C has none |
| C vs A | A | 2 | A has a clean loop ending and tighter pacing |

Tally: **B 4–0**, A 2–0 vs C, C 0–4. **B is the strongest draft and is
baked into `main.py`.**

Note on judge noise: in the B-vs-A call the Gemini judge's reason
credited B with the "red for proof" highlight rule, which is actually
Draft A's text (B says "yel $/times"). The verdict still went to B in
both orders and on B's genuine features ("$ hid till 24s", named
re-hook, 1-2w/frame) in the other three B games, so the ranking stands.
