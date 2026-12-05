# SWRPG GM Wiki

The [SWRPG GM Vault](https://github.com/Doghouse-Mike/SWRPG-GM-Vault) (Star Wars RPG (FFG)
rules and gear plus Wookieepedia planet cheatsheets and lore) published as a website with
[Quartz](https://quartz.jzhao.xyz/), in the [Phosphor CRT](https://github.com/jaminbrazil2/phosphor-crt) theme, recoloured cyan
(`quartz/styles/custom.scss`) to tell it apart from the green SWRPG and amber Kashyyyk sites.

**Site:** https://doghouse-mike.github.io/swrpg-gm-wiki/

Content is from the contributors of the [Star Wars RPG (FFG) wiki](https://star-wars-rpg-ffg.fandom.com/)
and [Wookieepedia](https://starwars.fandom.com/), licensed under
[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The Quartz code is MIT
(see `LICENSE.txt`). Unofficial fan project, not affiliated with Lucasfilm, Disney,
Fantasy Flight Games, Edge Studio or Fandom.

## How it works

This repo holds only Quartz and its config. `.github/workflows/deploy.yml` checks the
vault repo out into `content/`, runs `tools/prepare.py` (homepage from `GM Vault.md`, page
dates from each note's `archived` property, drops the Obsidian-only Planet lookup Base),
builds and deploys to GitHub Pages. It rebuilds on a push here, a manual run, nightly at
04:17 UTC, or a `vault-updated` `repository_dispatch` from the vault repo.

The site is ~840 MB, close to GitHub Pages' 1 GB limit; the deploy fails above 950 MB.
Social preview images and the inline external-link icons are off to keep it under.
External links open in a new tab.

## Differences from upstream Quartz (keep these on upgrade)

| What | Where | Why |
| --- | --- | --- |
| `.bases-table { position: static }` | `quartz/styles/custom.scss` | The theme layer ships Obsidian's Bases CSS, whose `position: absolute` (for virtual scrolling) makes every Base table invisible. |
| Explorer scroll fix | `quartz/plugins/emitters/componentResources.ts` (`Fork (swrpg-quartz)` comment, inherited from the SWRPG site) | `@quartz-community/explorer` 1.1.1 `scrollIntoView`s the active note on first load, which scrolls the whole page down on deep links. |

Upgrade with `npx quartz upgrade` (pulls upstream `v5`), then re-check both patches.

## Building locally

```bash
git clone --depth 1 https://github.com/Doghouse-Mike/SWRPG-GM-Vault content
python3 tools/prepare.py content
npm ci && npx quartz plugin install
npx quartz build --serve     # http://localhost:8080
```

A full build of the ~15,000 notes takes about 8 minutes.
