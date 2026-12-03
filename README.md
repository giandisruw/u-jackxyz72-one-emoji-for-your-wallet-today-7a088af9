# One Emoji for Your Wallet Today 💸

[![Rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/giandisruw/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![Reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/giandisruw/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![Competition](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Entry for the [One Emoji for Your Wallet Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) bounty on make.fun — submit exactly one emoji that shows what your wallet looks like today.

## The entry

**💸 — money with wings: money flying away.**

One emoji, nothing else. It literally shows the wallet itself being emptied — funds draining, fees eating the wallet alive — which every trader reads instantly, no explanation needed.

## How it was chosen

Ten candidate wallet moods were put through a knockout tournament, each match judged pairwise by a local judge (Caffeine router) briefed with the bounty's own judge criteria: funniest, most painfully accurate, instantly understood by every trader.

| Candidate | Meaning | Tournament |
|---|---|---|
| 💸 money with wings | money flying away | **Champion — 4 wins** (beat 🩸, 🪦, 💀, 🪫) |
| 🪫 low battery | drained, running on fumes | Finalist — 2 wins |
| 💀 skull | wallet is dead | Semifinal — 2 wins |
| 🪦 tombstone | portfolio RIP | 1 win |
| 🥶 cold face | frozen in fear | 1 win |
| 🩸 drop of blood | bleeding out | 0 wins |
| 🫠 melting face | portfolio melting | 0 wins |
| 🚀 rocket | mooning | 0 wins |
| 🤡 clown | got clowned by the market | 0 wins |
| 🤑 money face | rich | 0 wins |

Full judge verdicts with reasons and margins: `tournament.jsonl` (every call saved as it happened); summary in `tournament_result.json`.

## How it works

`main.py` writes exactly one emoji — 💸 (U+1F4B8, a single codepoint, 4 bytes UTF-8, no trailing newline) — to `/output/entry.txt`, then self-checks that the file holds exactly that one codepoint.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Verified: two runs produce byte-identical output, sha256 `9319bca6028102e09a2692aa01cda8258ab8d5c481e055c5fab58c6ff8b4ef45`.

## License

MIT — see [LICENSE](LICENSE).
