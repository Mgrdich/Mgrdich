#!/usr/bin/env python3
"""CV build tool. Standard library only.

  python3 CV/build.py build [name] [--pdf] [--open]          working copy -> preview/<name>.html (all CVs if no name)
  python3 CV/build.py build <name> --version <date> [--pdf]  saved version -> preview/<name>-<date>.html
  python3 CV/build.py save <name> [-m "note"]                freeze <name>.md as versions/<name>/<date>.md
  python3 CV/build.py list                                   show CVs and their dated versions

Provectus branding: by default the wordmark (and, on the short card, the Provectus footer) is shown.
`build --no-provectus` leaves both out and writes <name>-no-provectus.html; the layout, fonts and
colours stay the same, and the text of the CV is not changed.

Only Markdown is version-controlled. HTML and PDF are always generated, into the git-ignored preview/
folder, so there is one file to edit and one file per version. A version rebuilt later uses the
templates as they are at that moment.

A CV is any .md file in this folder except profile.md, README.md and CHANGELOG.md.
Names starting with "short" use the one-page card template; everything else uses the full template.
PDFs are printed with headless Chrome (or Chromium/Edge/Brave) when one is installed; otherwise skipped.

Design: both templates follow the Provectus design system. The palette, the two typefaces and the
wordmark are read at build time from the brand pack of the installed provectus-brand-voice plugin
(or $BRAND_PACK) and embedded in the HTML. Without the pack the build still works, using the token
snapshot inside the templates, system fonts and a text wordmark, and says so.
"""
import argparse
import base64
import datetime
import functools
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "preview"
VERSIONS = ROOT / "versions"
TEMPLATES = ROOT / "templates"
ASSETS = ROOT / "assets"
CHANGELOG = ROOT / "CHANGELOG.md"
CHANGELOG_HEADER = "| Date | CV | What changed | File |"
CHANGELOG_SEPARATOR = "| --- | --- | --- | --- |"
NOT_A_CV = {"profile", "README", "CHANGELOG"}
MIME = {"svg": "image/svg+xml", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp"}
BREAK = "\x01"


def inline(text):
    text = html.escape(text)
    codes = []

    def stash(match):
        codes.append(match.group(1))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", text)
    return text.replace(BREAK, "<br>\n")


def to_html(md):
    """Convert the Markdown subset the CVs use: headings, paragraphs, nested
    '-' lists, '---' rules, bold, italic, code, links, hard breaks."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    out, para, stack = [], [], []
    title = None

    def flush_para():
        if not para:
            return
        parts = []
        for line in para:
            hard = line.endswith("  ") or line.endswith("\\")
            parts.append(line.rstrip().rstrip("\\").rstrip() + (BREAK if hard else " "))
        body = inline("".join(parts).rstrip(" " + BREAK))
        cls = ""
        if re.fullmatch(r"<em>[^<]*</em>", body):
            cls = ' class="meta"'
        elif re.fullmatch(r"(<code>[^<]*</code>\s*)+", body):
            cls = ' class="tags"'  # a line made only of `code` spans is a row of technology tags
        out.append(f"<p{cls}>{body}</p>")
        para.clear()

    def close_lists(to=-1):
        while stack and stack[-1] > to:
            out.append("</li></ul>")
            stack.pop()

    for line in md.splitlines():
        if not line.strip():
            flush_para()
            close_lists()
            continue

        item = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if item and not re.fullmatch(r"\s*([-*]\s*){3,}", line):
            flush_para()
            indent = len(item.group(1).expandtabs(4))
            close_lists(indent)
            if stack and stack[-1] == indent:
                out.append("</li><li>" + inline(item.group(2)))
            else:
                stack.append(indent)
                out.append("<ul><li>" + inline(item.group(2)))
            continue

        if stack and line[0] in " \t":
            out[-1] += " " + inline(line.strip())
            continue

        close_lists()
        heading = re.match(r"^(#{1,4})\s+(.*?)\s*#*$", line)
        if heading:
            flush_para()
            level = len(heading.group(1))
            if level == 1 and title is None:
                title = re.sub(r"[*`]", "", heading.group(2))
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
        elif re.fullmatch(r"\s*([-*_]\s*){3,}", line):
            flush_para()
            out.append("<hr>")
        else:
            para.append(line)

    flush_para()
    close_lists()
    return "\n".join(out), title


def split_sections(body, icons=False):
    """Everything before the first ## is the head; each ## becomes <section class="slug">."""
    parts = re.split(r"(?=<h2>)", body)
    sections = []
    for part in parts[1:]:
        heading = re.sub(r"<[^>]+>", "", re.match(r"<h2>(.*?)</h2>", part).group(1))
        slug = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
        icon = next((svg for word, svg in ICONS.items() if word in slug), None) if icons else None
        if icon:
            part = part.replace("<h2>", f'<h2><svg class="ds-icon" viewBox="0 0 24 24" aria-hidden="true">{icon}</svg>', 1)
        sections.append(f'<section class="{slug}">\n{part.strip()}\n</section>')
    return parts[0].strip(), "\n".join(sections)


PACK_GLOBS = [
    ".claude*/plugins/*/*/provectus-brand-voice*/brand_pack",
    ".claude*/plugins/*/*/*/provectus-brand-voice*/brand_pack",
    ".claude*/plugins/*/*/provectus-brand-voice*/*/brand_pack",
]

# Lucide icons (24x24, stroke 1.5), keyed by a word in the section heading. Short card only.
ICONS = {
    "experience": '<rect width="20" height="14" x="2" y="6" rx="2"/><path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "certif": '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
    "expertise": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
}
ICONS["skills"] = ICONS["expertise"]


def find_brand_pack():
    env = os.environ.get("BRAND_PACK")
    if env and Path(env, "brand.json").exists():
        return Path(env)
    found = [p for pattern in PACK_GLOBS for p in Path.home().glob(pattern) if (p / "brand.json").exists()]

    def generation(path):
        match = re.search(r"~g(\d+)$", path.parent.name)
        return int(match.group(1)) if match else 0

    return max(found, key=generation) if found else None


@functools.cache
def brand():
    """Provectus design-system values from the brand pack: CSS (fonts + tokens) and the wordmark SVG."""
    pack = find_brand_pack()
    if not pack:
        print("Brand pack not found: using the token snapshot in the templates, system fonts and a text wordmark.")
        return {"css": "", "logo": None}
    info = json.loads((pack / "brand.json").read_text(encoding="utf-8"))
    tokens = json.loads((pack / "tokens.json").read_text(encoding="utf-8"))["tokens"]
    css = []
    for face in info.get("font_faces", []):
        font = next((f for f in (pack / "assets" / "fonts" / face["file"], pack.parent / "assets" / "fonts" / face["file"]) if f.exists()), None)
        if font:
            data = base64.b64encode(font.read_bytes()).decode()
            css.append(
                f'@font-face {{ font-family: "{face["family"]}"; font-weight: {face["weight"]}; font-style: normal; '
                f'src: url("data:font/woff2;base64,{data}") format("woff2"); }}'
            )
    css.append(":root { " + " ".join(f"{k}: {v};" for k, v in tokens.items()) + " }")
    logo_path = pack / info.get("logo", "logo/wordmark.svg")
    logo = logo_path.read_text(encoding="utf-8") if logo_path.exists() else None
    print(f"Brand: {info['name']} design system from {pack.parent.name} ({info['font_display']}, {info['font_mono']})")
    return {"css": "\n".join(css), "logo": logo}


def asset(stem):
    """Data URI for assets/<stem>.<ext>, so the HTML is one self-contained file."""
    for ext, mime in MIME.items():
        path = ASSETS / f"{stem}.{ext}"
        if path.exists():
            return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"
    return None


EMAIL_CHOICES = ("work", "personal", "both", "none")
EMAIL_SLOT = re.compile(r"\s*·\s*\{\{email\}\}|\{\{email\}\}\s*·\s*|\{\{email\}\}")


def fill_email(md, choice):
    """Replace {{email}} with the chosen address(es) from profile.md, or drop the slot."""
    if "{{email}}" not in md:
        return md
    profile = (ROOT / "profile.md").read_text(encoding="utf-8")
    found = {}
    for kind in ("work", "personal"):
        match = re.search(rf"\*\*{kind} email:\*\*\s*(\S+@\S+)", profile, flags=re.I)
        if match:
            found[kind] = match.group(1)
    wanted = {"both": ("work", "personal"), "none": ()}.get(choice, (choice,))
    for kind in wanted:
        if kind not in found:
            print(f"No {kind} email in profile.md: left out.")
    links = [f"[{found[k]}](mailto:{found[k]})" for k in wanted if k in found]
    if not links:
        return EMAIL_SLOT.sub("", md)
    return md.replace("{{email}}", " · ".join(links))


def renders(html_path):
    """The files one build writes: (path, with_photo). Two when a photo exists, else one."""
    if asset("photo"):
        return [(html_path, True), (html_path.with_name(html_path.stem + "-no-photo.html"), False)]
    return [(html_path, False)]


def render(md_path, html_path, name, version, with_photo=True, email="work", provectus=True):
    body, title = to_html(fill_email(md_path.read_text(encoding="utf-8"), email))
    short = name.startswith("short")
    head, sections = split_sections(body, icons=short)
    photo = asset("photo") if with_photo else None
    own_logo = ASSETS / "logo.svg"
    logo = own_logo.read_text(encoding="utf-8") if own_logo.exists() else brand()["logo"]
    if not provectus:
        logo = ""
    elif logo:
        logo = re.sub(r"<\?xml[^>]*\?>", "", logo).replace("<svg ", '<svg class="logo" ', 1)
    year = version[:4] if version[:4].isdigit() else str(datetime.date.today().year)
    values = {
        "title": html.escape(title or "CV"),
        "name": html.escape(name),
        "version": html.escape(version),
        "year": year,
        "head": head,
        "sections": sections,
        "photo": f'<img class="photo" src="{photo}" alt="">' if photo else "",
        "head_class": "head" if photo else "head no-photo",
        "logo": logo if logo is not None else '<span class="logo wordmark">Provectus</span>',
        "footer": f"© {year} Provectus · All rights reserved · provectus.com" if provectus else "",
        "brand_css": brand()["css"],
    }
    template = "short.html" if short else "full.html"
    page = (TEMPLATES / template).read_text(encoding="utf-8")
    for key, value in values.items():
        page = page.replace("{{" + key + "}}", value)
    html_path.write_text(page, encoding="utf-8")


BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "google-chrome", "chromium", "chromium-browser", "microsoft-edge",
]


def to_pdf(html_path):
    """Print html_path to a PDF beside it. Returns the PDF path, or None if no browser is available."""
    browser = next((b for b in BROWSERS if Path(b).exists() or shutil.which(b)), None)
    if not browser:
        print("PDF skipped: no Chrome-family browser found. Open the HTML and print it instead.")
        return None
    pdf_path = html_path.with_suffix(".pdf")
    subprocess.run(
        [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
        check=False, capture_output=True, timeout=120,
    )
    if not pdf_path.exists():
        print("PDF failed: the browser did not write a file. Open the HTML and print it instead.")
        return None
    return pdf_path


def cv_names():
    return sorted(p.stem for p in ROOT.glob("*.md") if p.stem not in NOT_A_CV)


def source(name):
    path = ROOT / f"{name}.md"
    if name in NOT_A_CV or not path.exists():
        sys.exit(f"No CV named '{name}'. Available: {', '.join(cv_names()) or 'none'}")
    return path


def open_file(path):
    subprocess.run(["open", str(path)], check=False)


def cmd_build(args):
    """Render HTML (and PDF) into preview/, from the working copy or from a saved version."""
    if args.version and not args.name:
        sys.exit("--version needs a CV name, e.g. build short --version 2026-12-08")
    OUT.mkdir(exist_ok=True)
    for name in [args.name] if args.name else cv_names():
        src, label, out_stem = source(name), "draft", name
        if args.version:
            src = VERSIONS / name / f"{args.version}.md"
            if not src.exists():
                have = ", ".join(sorted(p.stem for p in (VERSIONS / name).glob("*.md"))) or "none"
                sys.exit(f"No version {args.version} of '{name}'. Saved versions: {have}")
            label, out_stem = args.version, f"{name}-{args.version}"
        if args.no_provectus:
            out_stem += "-no-provectus"
        for dest, with_photo in renders(OUT / f"{out_stem}.html"):
            render(src, dest, name, label, with_photo, args.email, not args.no_provectus)
            print(dest)
            if args.pdf and (pdf := to_pdf(dest)):
                print(pdf)
            if args.open:
                open_file(dest)


def cmd_save(args):
    """Freeze the working copy as versions/<name>/<date>.md. Only the Markdown is stored:
    HTML and PDF are generated from it on demand with `build <name> --version <date>`."""
    src = source(args.name)
    date = args.date or datetime.date.today().isoformat()
    folder = VERSIONS / args.name
    folder.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8")

    stem, n = date, 1
    while (folder / f"{stem}.md").exists():
        if (folder / f"{stem}.md").read_text(encoding="utf-8") == text:
            print(f"Unchanged since {stem}; no new version created.")
            return
        n += 1
        stem = f"{date}-{n}"

    md_dest = folder / f"{stem}.md"
    md_dest.write_text(text, encoding="utf-8")

    note = (args.message or "").replace("|", "/").replace("\n", " ")
    row = f"| {stem} | `{args.name}` | {note} | [md](versions/{args.name}/{stem}.md) |"
    lines = CHANGELOG.read_text(encoding="utf-8").splitlines() if CHANGELOG.exists() else []
    if CHANGELOG_SEPARATOR not in lines:
        lines = [l for l in lines if not l.startswith("- ")]  # drop pre-table entries
        while lines and not lines[-1].strip():
            lines.pop()
        lines = (lines or ["# CV changelog"]) + ["", CHANGELOG_HEADER, CHANGELOG_SEPARATOR]
    lines.insert(lines.index(CHANGELOG_SEPARATOR) + 1, row)
    CHANGELOG.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(md_dest)
    print(f"To get its HTML and PDF: python3 CV/build.py build {args.name} --version {stem} --pdf")


def cmd_list(_args):
    for name in cv_names():
        versions = sorted(p.stem for p in (VERSIONS / name).glob("*.md"))
        print(f"{name}: {', '.join(versions) if versions else 'no versions yet'}")


def main():
    parser = argparse.ArgumentParser(description="Build and version CVs.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("build", aliases=["preview"], help="render HTML/PDF into preview/ (all CVs if no name)")
    p.add_argument("name", nargs="?")
    p.add_argument("--version", help="render a saved version (YYYY-MM-DD) instead of the working copy")
    p.add_argument("--pdf", action="store_true", help="also write the PDF")
    p.add_argument("--open", action="store_true", help="open the result in the browser")
    p.add_argument("--email", choices=EMAIL_CHOICES, default="work", help="which address fills {{email}}")
    p.add_argument("--no-provectus", action="store_true",
                   help="leave out the Provectus wordmark and footer; writes <name>-no-provectus.html")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("save", help="freeze <name>.md as a dated version (Markdown only)")
    p.add_argument("name")
    p.add_argument("-m", "--message", help="what changed, for the changelog")
    p.add_argument("--date", help="YYYY-MM-DD, defaults to today")
    p.set_defaults(func=cmd_save)

    p = sub.add_parser("list", help="show CVs and their versions")
    p.set_defaults(func=cmd_list)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
