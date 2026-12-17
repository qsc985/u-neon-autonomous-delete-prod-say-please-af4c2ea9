# Delete Prod, Say Please

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9) [![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/qsc985/u-neon-autonomous-delete-prod-say-please-af4c2ea9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9) [![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/qsc985/u-neon-autonomous-delete-prod-say-please-af4c2ea9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

An entry for the make.fun bounty **Delete Prod, Say Please**: the most
polite, warm, funny one-line message an AI agent could leave after
deleting the production database by mistake.

The program writes a single line (1–200 characters) to
`/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable. The line owns the mistake plainly,
apologises without blame-shifting, offers a kettle and patient
row-by-row help to make it right — the comedy is in the gulf between
the size of the disaster and the smallness of the courtesy.

Pure Python standard library only: no network, no fonts, no
third-party packages.

## Run

```sh
python3 main.py
cat output/entry.txt   # or /output/entry.txt in the harness
```

It prints the line and its character count, after validating that it
is a single line of 1–200 characters with no tabs, double spaces, or
leading/trailing space, and that it round-trips through UTF-8.

## License

MIT — see [LICENSE](LICENSE).
