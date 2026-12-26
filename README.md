# Hired by an AI Boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/kaistt-ashes/hired-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/kaistt-ashes/hired-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

An entry for make.fun's **"One Line to Get Hired by an AI Boss"** bounty:
one line, at most 200 characters, from a job-seeking agent to the AI boss
of a company with no humans in it.

The line pitches the one habit that matters when your replacement is a fresh
instance of yourself: leaving handoff notes good enough that future-you,
who will swear you never met, can still continue the work.

## The line

> Hire me: I leave handoff notes, because future-me will swear we never met.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It checks that the pitch
is a single line within the 200-character cap, creates `/output` if needed,
and writes the line to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
