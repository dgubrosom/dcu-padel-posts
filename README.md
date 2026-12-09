# dcu-padel-posts

A Claude skill and CLI that turns one photo into DCU Padel Club Instagram posts in six brand styles.

| Style | Personality |
|---|---|
| `a-members-club` | Quiet, premium, editorial |
| `b-matchday` | Loud and competitive |
| `c-scrapbook` | Friendly and welcoming to beginners |
| `d-court-lines` | Clean, modern and graphic |
| `e-wrapped` | Year-in-review: big stats, loud colour blocks |
| `f-glow` | Wrapped-style: black, purple/lime/coral glow, one huge stat |

```bash
python3 render.py --photo team.jpg --kicker "9 Nov · Dublin Sports Dome" \
  --headline "The First|Serve" --sub "48 tickets gone in 20 minutes" \
  --sub2 "Thanks to everyone who came" --big 48 --out out/first-serve
```

The output is six 1080×1350 JPGs (PNG off macOS).

- **Batch mode:** `--batch posts.json` (see `examples/example.json`)
- **Self-test:** `--check`

**Requirements:** Python 3 (stdlib only), Google Chrome, and an internet connection for Google Fonts.

## Use as a Claude or Codex skill
Clone into your skills folder:
```bash
git clone https://github.com/dgubrosom/dcu-padel-posts ~/.claude/skills/dcu-padel-posts
```
For **Codex**, clone into `~/.codex/skills/dcu-padel-posts` instead. It uses the same `SKILL.md` format. Any other agent, or a person, can run `render.py` directly.

Then ask for "a DCU Padel post from this photo". The rules the agent follows are in `SKILL.md`.

## Change a style
Each style is one HTML file in `templates/`. Text fields are filled by `data-f="k|h|h1|s|s2|big"` and the photo by `data-img`. Edit the CSS and re-run.

The crest in `assets/` belongs to DCU Padel Club. Check with DCU's Office of Student Life before using DCU branding commercially.
