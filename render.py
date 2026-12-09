#!/usr/bin/env python3
"""Render one photo + text into DCU Padel Club Instagram posts (1080x1350), in 4 styles.

  python3 render.py --photo team.jpg --kicker "9 Nov · Dublin Sports Dome" \
      --headline "The First|Serve" --sub "48 tickets gone in 20 minutes" \
      --sub2 "Thanks to everyone who came" --big 48 --out out/first-serve

  python3 render.py --batch posts.json --out out      # list of the same fields, one folder each
  python3 render.py --check                           # self-test: renders the bundled example

Needs Google Chrome (set CHROME=/path if it isn't in the usual place) and network for Google Fonts.
Stdlib only.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
STYLES = ["a-members-club", "b-matchday", "c-scrapbook", "d-court-lines", "e-wrapped", "f-glow"]
FIELDS = ["kicker", "headline", "sub", "sub2", "big"]

FILL = """const p=%s;
document.querySelectorAll('[data-img]').forEach(e=>{e.style.backgroundImage=`url('${p.img}')`;e.style.backgroundPosition=p.pos;});
document.querySelectorAll('[data-f]').forEach(e=>{const f=e.dataset.f;
 e.textContent='';
 if(f==='h'){p.h.forEach((l,i)=>{if(i)e.append(document.createElement('br'));e.append(l)})}
 else e.textContent = f==='h1' ? p.h.join(' ') : (p[f]||'');});
['k','s','s2','big'].forEach(f=>{if(!p[f])document.body.classList.add('no-'+f)});  // templates hide what's empty"""


def chrome():
    for c in [os.environ.get("CHROME"),
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chrome")]:
        if c and Path(c).exists():
            return c
    sys.exit("Google Chrome not found. Install it or set CHROME=/path/to/chrome.")


def validate(post):
    """Trust boundary: text goes into a page, so it is set as text, never HTML. Check the basics."""
    photo = Path(post["photo"]).expanduser().resolve()
    if not photo.is_file():
        sys.exit(f"Photo not found: {photo}")
    if not post.get("headline"):
        sys.exit("--headline is required (use | for a line break, e.g. 'The First|Serve').")
    lines = post["headline"].split("|")
    if len(lines) > 3 or any(len(l) > 16 for l in lines):
        print(f"warning: headline '{post['headline']}' is long; keep to 2-3 short lines or it may overflow.", file=sys.stderr)
    return photo, lines


def render(post, out_dir, styles=STYLES):
    photo, lines = validate(post)
    out_dir = Path(out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    data = {"img": photo.as_uri(), "pos": post.get("pos", "50% 50%"), "h": lines,
            "k": post.get("kicker", ""), "s": post.get("sub", ""), "s2": post.get("sub2", ""),
            "big": post.get("big", "")}
    exe, made = chrome(), []
    with tempfile.TemporaryDirectory() as tmp:
        for style in styles:
            html = (HERE / "templates" / f"{style}.html").read_text()
            html = html.replace("{{ASSETS}}", (HERE / "assets").as_uri())
            html = html.replace("{{FILL}}", FILL % json.dumps(data).replace("</", "<\\/"))
            page = Path(tmp) / f"{style}.html"
            page.write_text(html)
            png = out_dir / f"{style}.png"
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", "--allow-file-access-from-files",
                            "--virtual-time-budget=8000", "--window-size=1080,1350",
                            f"--screenshot={png}", page.as_uri()],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
            if not png.exists():
                sys.exit(f"Chrome did not render {style}.")
            if shutil.which("sips"):  # macOS: smaller JPG for Instagram
                jpg = png.with_suffix(".jpg")
                subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "92", str(png), "--out", str(jpg)],
                               stdout=subprocess.DEVNULL, check=True)
                png.unlink()
                png = jpg
            made.append(png)
    return made


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--photo"); a.add_argument("--out", default="out")
    for f in FIELDS:
        a.add_argument(f"--{f}", default="")
    a.add_argument("--pos", default="50% 50%", help="CSS background-position to frame the photo, e.g. '50%% 20%%'")
    a.add_argument("--styles", default=",".join(STYLES), help="comma list, default all 4")
    a.add_argument("--batch", help="JSON list of posts, each {photo, headline, kicker, sub, sub2, big, pos, name}")
    a.add_argument("--check", action="store_true", help="render the bundled example and assert 4 files")
    o = a.parse_args()
    styles = [s.strip() for s in o.styles.split(",") if s.strip()]
    bad = [s for s in styles if s not in STYLES]
    if bad:
        sys.exit(f"Unknown style(s) {bad}. Choose from {STYLES}.")

    if o.check:
        ex = HERE / "examples" / "example.json"
        posts = json.loads(ex.read_text())
        for p in posts:
            p["photo"] = str((ex.parent / p["photo"]).resolve())
        with tempfile.TemporaryDirectory() as t:
            files = render(posts[0], t, STYLES)
            assert len(files) == len(STYLES) and all(f.stat().st_size > 50_000 for f in files), files
        print(f"check ok: {len(STYLES)} styles rendered")
        return

    if o.batch:
        bp = Path(o.batch).expanduser()
        for i, p in enumerate(json.loads(bp.read_text())):
            p["photo"] = str((bp.parent / p["photo"]).expanduser()) if not Path(p["photo"]).expanduser().is_absolute() else p["photo"]
            for f in render(p, Path(o.out) / p.get("name", f"post-{i+1}"), styles):
                print(f)
        return

    if not o.photo:
        a.error("--photo is required (or use --batch / --check)")
    post = {"photo": o.photo, "pos": o.pos, **{f: getattr(o, f) for f in FIELDS}}
    for f in render(post, o.out, styles):
        print(f)


if __name__ == "__main__":
    main()
