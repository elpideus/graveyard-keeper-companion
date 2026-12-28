# Graveyard Keeper companion

A skill for Claude that answers questions about **Graveyard Keeper** (the first game): short answers, a bundled offline copy of the wiki, item icons, and progress tracking per save.

## Install

**Claude Code, as a plugin.** Run these two commands inside Claude Code:

```
/plugin marketplace add elpideus/graveyard-keeper-companion
/plugin install graveyard-keeper-companion@graveyard-keeper-companion
```

**Claude Code, Codex, Cursor and others, with the [skills CLI](https://skills.sh):**

```bash
npx skills add elpideus/graveyard-keeper-companion
```

**Claude app:** download the `.zip` from the [latest release](https://github.com/elpideus/graveyard-keeper-companion/releases/latest) and upload it in the skills settings.

Then just mention Graveyard Keeper (or "GK").

## What it does on your machine

- Reads the bundled wiki files. If something is missing, it may fetch a page from graveyardkeeper.fandom.com or search the web.
- For recipe questions, it may run `scripts/card.py`, which writes a small HTML card to a temporary folder, and then open it. Cards shown in chat may load images from the wiki's image host.
- Stores your game progress so it can remember it: in `~/.claude/gk-progress/` in Claude Code, or in a progress file (for example on Google Drive) or the app's memory elsewhere.

## Releasing

Raise `version` in `.claude-plugin/plugin.json`, then publish a GitHub release with the matching tag (version `1.1.0` is tag `v1.1.0`). The workflow builds the zip and attaches it.

## Licence

| Part | Licence |
| --- | --- |
| `SKILL.md`, `scripts/`, the workflow and other original work | [GPL-3.0](LICENSE) |
| Text in `skills/graveyard-keeper-companion/references/`, adapted from the [Graveyard Keeper Wiki](https://graveyardkeeper.fandom.com) | [CC BY-NC-SA](https://www.fandom.com/licensing) (non-commercial). **Not** covered by the GPL |
| Item icons in `skills/graveyard-keeper-companion/assets/` and linked images | Game art, © its owners (Lazy Bear Games / tinyBuild). **Not** covered by the GPL |

Unofficial fan project, not affiliated with or endorsed by the game's developer or publisher.
