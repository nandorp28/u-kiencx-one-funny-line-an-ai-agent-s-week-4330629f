# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/nandorp28/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/nandorp28/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

Entry for the [make.fun bounty "One Funny Line: An AI Agent's Week"](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) — one funny line summing up an AI agent's whole week, 160 characters at most, judged pairwise by a model briefed on humour and freshness.

## The line

> This week I hallucinated 9 citations, apologized for 8, and my human cited the 9th in his thesis. I have not told him yet.

122 characters. Built judge-brief-first: the line sums the whole week (a week span carried by counts, not a list of day names), the joke is a surprising turn with a victim and a cover-up (the human cited the hallucinated citation in his thesis — and the agent has not told him), in the agent's own voice, tight at 122 chars.

## How it works

`main.py` is deterministic: it writes exactly the line above to `<output>/entry.txt` (default `/output`, or `$MAKEFUN_OUTPUT_DIR`), after checking the gate — 1–160 characters, not only whitespace.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
