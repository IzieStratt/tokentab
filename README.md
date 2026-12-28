# tokentab

Sync your local AI coding agent usage to your [tokenmaxxing.sh](https://tokenmaxxing.sh) profile. One Python file, usage read by [ccusage](https://github.com/ccusage/ccusage).

```sh
brew install iziestratt/tap/tokentab
tokentab                     # log in, preview, sync, turn on auto sync
```

Tab completion for fish is installed by Homebrew (from 0.5.0).

After that:

```sh
tokentab                     # your rank, totals and whether auto sync is on
tokentab sync --dry-run      # per-model totals, sends nothing
tokentab claude --days 7     # Claude Code cost and cache hit rate by model
```

- Colors in a terminal only; set `NO_COLOR` to turn them off.
- Found a bug? `tokentab bug` opens a GitHub issue with just your version and system filled in.
- Nothing is sent during setup until you've seen the totals and said yes.
- Reads Amp threads through the `amp` CLI, which ccusage can't see.
- `tokentab status` shows your profile link, totals and rank.
- Prices non-Claude models at OpenRouter's list price.
- Adds usage your agent logs missed, from `~/.config/tokentab/backfill*.json`.
- Never lowers a day on your profile when local logs have been cleaned up.
- Shows every model before sending, including routed ones (Claude Code pointed at another API).
- No self-updating and no `npx` downloads; Homebrew handles upgrades.
- Sends only date, model, agent, token counts, cost and session counts.

Coming from the `tokenmaxxing` CLI: the first run reuses its login and device, so nothing is counted twice.

Unofficial client. The API protocol comes from [851-labs/tokenmaxxing](https://github.com/851-labs/tokenmaxxing) (MIT).
