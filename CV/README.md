# CV

One profile, two CVs, dated versions.

| File | What it is |
| --- | --- |
| `profile.md` | Every fact about my career. Edit this first. |
| `full.md` | The big CV (A4, as long as it needs). |
| `short.md` | The one-page Provectus card: experience, certifications, high-level expertise. |
| `full-technical.md` | The full CV plus a complete Technical skills section, for technical screens. |
| `versions/<cv>/<date>.md` | Saved versions, Markdown only. Never edited by hand. |
| `preview/` | Generated HTML and PDF. Git-ignored. |
| `CHANGELOG.md` | One line per saved version. |
| `assets/` | Optional `photo.jpg`. With it, every build writes a with-photo and a `-no-photo` file. |

## How it works

```mermaid
flowchart TD
    A["Step 1: Add or change a fact<br/>profile.md"] --> B["Step 2: Edit the CV<br/>full.md, full-technical.md or short.md"]
    B --> C["Step 3: Build<br/>build.py build --pdf"]
    T["templates/ and Provectus brand pack<br/>optional assets/photo.jpg"] -.-> C
    C --> D["Generated HTML and PDF<br/>preview/ (git-ignored)"]
    D --> E{"Step 4: Happy with it?"}
    E -- no --> B
    E -- yes --> F["Step 5: Save<br/>build.py save NAME -m note"]
    F --> G["versions/NAME/DATE.md<br/>and a line in CHANGELOG.md"]
    G --> H["Step 6: Commit and push"]
    G -. any time later .-> I["Rebuild an old version<br/>build.py build NAME --version DATE --pdf"]
    I --> D
```

In order:

1. **Facts first.** New job, project, skill or certificate goes into `profile.md`.
2. **Edit the CV** that should show it. Each CV is its own Markdown file.
3. **Build.** The script turns Markdown into HTML and PDF in `preview/`. Flags choose the output: `--no-provectus`, `--email`, and a photo if `assets/photo.jpg` exists.
4. **Look and repeat** steps 2 and 3 until it is right.
5. **Save** to freeze that Markdown as a dated version. This is the only step that writes to `versions/`.
6. **Commit and push** so the version is in git.

Only steps 1, 2 and 5 change files that git tracks. Everything in `preview/` can be deleted and regenerated.

## With Claude Code

Just ask. The `cv` skill (`.claude/skills/cv/`) handles it:

- "add my new project to my CV"
- "rebuild the short CV" / "make the full CV more about AI"
- "save this version"
- "make a short CV for the Acme proposal"
- "what changed since the last version?"

## By hand

```sh
python3 CV/build.py build --pdf --open                      # working copies -> CV/preview/*.html + .pdf
python3 CV/build.py build full --no-provectus --pdf         # same CV without the Provectus wordmark and footer
python3 CV/build.py build full --email personal             # work (default), personal, both or none
python3 CV/build.py save short -m "added X"                 # versions/short/<today>.md
python3 CV/build.py build short --version 2026-12-08 --pdf  # HTML + PDF of a saved version
python3 CV/build.py list
```

Only the Markdown is in git. HTML and PDF are generated whenever you need them, so there is one file to edit and one file per version. PDFs need Chrome installed; otherwise open the HTML and print it.

## Design

Both CVs use the Provectus design system. `build.py` reads the palette, fonts (Plus Jakarta Sans, JetBrains Mono) and wordmark from the installed `provectus-brand-voice` plugin's brand pack at build time and embeds them, so each HTML file is self-contained. Without the plugin it falls back to system fonts and a text wordmark and says so.
