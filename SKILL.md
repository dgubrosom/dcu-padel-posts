---
name: dcu-padel-posts
description: Turn a photo plus event details into DCU Padel Club Instagram posts (1080x1350) in the club's 6 brand styles at once: Members' Club, Matchday, Scrapbook, Court Lines, Wrapped and Glow. Use when someone wants a DCU Padel post, announcement, recap, event graphic or feed image made from a photo.
---

# DCU Padel posts

One photo and a few words in, six finished posts out: `a-members-club`, `b-matchday`, `c-scrapbook`, `d-court-lines`, `e-wrapped` and `f-glow`.

## Steps

1. **Get the photo.** Prefer real photos of members or the venue. Phone screenshots look soft, so ask for the original file if one exists.
2. **Get the facts from the user.** Never invent a date, price, number, venue, prize or promise. If a field is unknown, leave it out and say so. Ask once for anything that's missing.
3. **Write the text** (short, so it fits):
   | Field | What | Example |
   |---|---|---|
   | `kicker` | Small label above the headline | `9 Nov · Dublin Sports Dome` |
   | `headline` | 2-3 words, `\|` = line break | `The First\|Serve` |
   | `sub` | One fact | `48 tickets gone in 20 minutes` |
   | `sub2` | One short extra line | `Link in bio` |
   | `big` | One number for Matchday, Wrapped and Glow (≤3 characters; leave empty on Wrapped to make the headline the hero) | `48`, `€4` |
4. **Render all six:**
   ```bash
   python3 render.py --photo PHOTO --kicker "..." --headline "Line 1|Line 2" --sub "..." --sub2 "..." --big "..." --out OUT_DIR
   ```
   Add `--pos "50% 20%"` to move the crop (x% y%) when a face or racket gets cut. Use `--styles a-members-club,b-matchday` for only some styles. For several posts, use `--batch posts.json` (see `examples/example.json`).
5. **Look at every output image** before handing it over. Check that the text doesn't run into the photo or other text, faces aren't cropped, and nothing is misspelled. Fix with `--pos` or shorter text, then re-render.
6. **Hand over** the six files and say which style fits the post:
   - **Members' Club:** sponsors and anything formal
   - **Matchday:** tournaments and sell-outs
   - **Scrapbook:** recaps and beginner recruitment
   - **Court Lines:** a consistent grid
   - **Wrapped:** end-of-semester/year recaps built around stats (inspired by year-in-review posts, in club colours only; never use Spotify's name, logo or green)
   - **Glow:** dark, one huge stat per slide with a cheeky line in brackets in `sub`. Leave `big` empty to show the photo in a glowing circle instead (good for cover and closing slides)

## Rules
- Use the crest as supplied in `assets/`. Never redraw it or put it through image generation.
- Brand colours: navy `#13294B`, gold `#F5B335` (accent only, never text on light), court `#116D8A`, chalk `#F4EFE6`.
- Posting to Instagram or sending anything is the user's call. This skill only makes the images.
- Check that people in the photo are fine with being in a club post.

## Setup
- **Requirements:** Google Chrome (set `CHROME=/path` if it's not in the default place), Python 3 and network access for Google Fonts.
- **Self-test:** `python3 render.py --check`
