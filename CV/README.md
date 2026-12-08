# CV

One profile, two CVs, dated versions.

| File | What it is |
| --- | --- |
| `profile.md` | Every fact about my career. Edit this first. |
| `full.md` | The big CV (A4, as long as it needs). |
| `short.md` | The one-page Provectus card: experience, certifications, high-level expertise. |
| `versions/<cv>/<date>.md` + `.html` + `.pdf` | Saved versions. Never edited by hand. |
| `CHANGELOG.md` | One line per saved version. |
| `assets/` | Optional `photo.jpg`. With it, every build writes a with-photo and a `-no-photo` file. |

## With Claude Code

Just ask. The `cv` skill (`.claude/skills/cv/`) handles it:

- "add my new project to my CV"
- "rebuild the short CV" / "make the full CV more about AI"
- "save this version"
- "make a short CV for the Acme proposal"
- "what changed since the last version?"

## By hand

```sh
python3 CV/build.py preview --open            # render both drafts into CV/preview/ (add --pdf for PDFs)
python3 CV/build.py save short -m "added X"   # versions/short/<today>.md + .html + .pdf
python3 CV/build.py preview full --email personal   # work (default), personal, both or none
python3 CV/build.py list
```

PDFs are printed with headless Chrome when it is installed; otherwise open the HTML and print it.

## Design

Both CVs use the Provectus design system. `build.py` reads the palette, fonts (Plus Jakarta Sans, JetBrains Mono) and wordmark from the installed `provectus-brand-voice` plugin's brand pack at build time and embeds them, so each HTML file is self-contained. Without the plugin it falls back to system fonts and a text wordmark and says so.
