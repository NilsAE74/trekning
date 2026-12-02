# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A team draw (lagtrekning) for the office Christmas party quiz, shown live on a big screen. UI text is Norwegian (bokmål); keep it that way. No build step, no dependencies, no tests.

## Files

- `index.html`: the main app, Christmas-themed (snow canvas, light garland, gift-wrapped stage, team emoji icons, WebAudio bell sounds with M to mute). HTML, CSS and JS in one self-contained file. No external scripts or fonts, so it works offline from a USB stick.
- `vanlig.html`: the plain, unthemed version. The draw logic is duplicated, not shared: a fix to setup, `makePlan()` or the reveal flow must be applied to both files.
- `ansatte.txt`: the name list, one person per line, `#` starts a comment line. The user edits it by hand (also directly on GitHub). The names came from the `Ansatte` table in the sibling project `vinlotteri` (Supabase), but this file is now the source of truth; it is not synced.
- `trekning.py`: terminal fallback that does the same split. Python 3.10+, stdlib only. Kept as a backup if the big screen fails.

## Running

- Open `index.html` in a browser. Served over HTTP (GitHub Pages or any static server) it fetches `ansatte.txt` itself. Opened via `file://` the fetch is blocked, so the page shows a drop zone / file picker for `ansatte.txt` instead. Both paths must keep working.
- Python fallback: `python trekning.py [--lag 4] [--ikke "Navn" ...] [--seed N] [--sakte]`

## How the draw works (index.html and vanlig.html)

- Two views toggled with `.hidden`: `#setup` (tick who is present, team count 2–8, team names, captain mode) and `#draw` (stage + team columns + controls).
- `makePlan()` decides the full result when the draw starts: crypto-shuffled people, plus a shuffled team order so the teams that get the extra person are random too. Person `i` goes to `teamOrder[i % teamCount]`, so sizes never differ by more than one. With captain mode the first `teamCount` entries are flagged as captains. Animation only reveals `state.plan`; never let animation code pick names.
- Randomness uses `crypto.getRandomValues` with rejection sampling (`randInt`), not `Math.random` (confetti excepted). Keep it that way so the draw can be called fair.
- Reveal: `rollTo` cycles names on the stage and slows down, then `flyToTeam` animates a clone into a hidden placeholder `<li>` in the team column (Web Animations API). `prefers-reduced-motion` skips both.
- Keys: Space/Enter next, A auto-draw the rest, F fullscreen. Ignored while focus is in an `<input>`.
- Team colours are CSS tokens `--team-0` … `--team-7`, hence the max of 8 teams.

## Repo and deployment

- GitHub: `NilsAE74/trekning`, branch `main`, private. GitHub Pages (main, root) must be enabled by the owner in repo settings; on a free account Pages needs the repo to be public, which would expose `ansatte.txt`.
