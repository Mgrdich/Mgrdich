---
name: cv
description: Builds, updates, tailors and versions the user's CV in the CV/ folder, as a full CV and as a short one-page Provectus card, in Markdown and HTML. Use when the user mentions their CV, resume, profile card or consultant profile; adds a job, project, skill or certification; wants a version for a specific client, role or proposal; asks to save or export a version; or asks what changed between versions.
---

# CV

Everything is in `CV/` at the repo root.

| File | Role |
| --- | --- |
| `CV/profile.md` | All the facts. The only place new facts are recorded. |
| `CV/full.md` | The big CV. |
| `CV/short.md` | The one-page Provectus card. |
| `CV/full-technical.md` | The full CV plus a complete Technical skills section (languages, frameworks, data, AI, tooling) before Open source. For technical screens. |
| `CV/versions/<cv>/<date>.md` | Saved versions, Markdown only. Written only by `build.py save`. |
| `CV/preview/` | Generated HTML and PDF. Git-ignored; safe to delete. |
| `CV/build.py` | The only way to build. Never write the HTML or PDF by hand. |

## Workflow

1. **New fact?** Add it to `CV/profile.md` first.
2. **Edit** `CV/full.md` and/or `CV/short.md`.
3. **Build** with `build` (below) and look at the result.
4. **Save only when the user says so** ("save", "snapshot", "this is the one") with `save`. Report the paths it prints.

Iterating is steps 2–3 in a loop. Do not save on every edit.

## Building

Run from the repo root. Needs only Python 3; no install step.

| Goal | Command | Output |
| --- | --- | --- |
| HTML of every CV's working copy | `python3 CV/build.py build` | `CV/preview/<name>.html` |
| One CV, with PDF, opened in the browser | `python3 CV/build.py build short --pdf --open` | `CV/preview/short.html`, `.pdf` |
| Without Provectus branding | `python3 CV/build.py build full --no-provectus --pdf` | `CV/preview/full-no-provectus.html`, `.pdf` |
| Save a dated version | `python3 CV/build.py save short -m "what changed / who for"` | `CV/versions/short/<YYYY-MM-DD>.md` and a `CV/CHANGELOG.md` line |
| HTML and PDF of a saved version | `python3 CV/build.py build short --version 2026-12-08 --pdf` | `CV/preview/short-2026-12-08.html`, `.pdf` |
| What exists | `python3 CV/build.py list` | CV names and their saved dates |

- **Only Markdown is the source and only Markdown is versioned.** Edit one `.md`; HTML and PDF are always generated from it and never committed. Do not add generated files to git.
- The script turns Markdown into HTML with `CV/templates/short.html` (names starting with `short`) or `CV/templates/full.html` (everything else).
- `save` uses today's date. A second save the same day becomes `<date>-2`; an unchanged CV is not saved again. After `save`, offer to commit.
- A saved version rebuilt later uses the templates, photo and brand pack as they are then. Its text is frozen; its look is not. If the user needs the exact file that was sent, tell them to keep that PDF themselves.
- **With or without Provectus:** the default output carries the Provectus wordmark and, on the short card, the Provectus footer. `--no-provectus` leaves both out and writes `<name>-no-provectus.html`. Layout, fonts and colours stay the same, and the text is not touched: Provectus still appears wherever the Markdown names it as an employer. Use the default for anything sent on behalf of Provectus and `--no-provectus` for personal use (job applications, a personal site); ask if it is not clear which one is wanted.
- **Photo and no-photo:** when `CV/assets/photo.(jpg|png|webp)` exists, every build writes two files per CV, `<name>.html` with the photo and `<name>-no-photo.html` without it, and the same pair of PDFs with `--pdf`. With no photo file there is one output. Nothing in the Markdown changes between them.
- **Email:** a CV shows an address only where its Markdown has `{{email}}`. Add `--email work`, `personal`, `both` or `none` to `build` to choose which address from `profile.md` (`Work email`, `Personal email`) fills it; the default is `work`. A missing address is left out and the build says so. Ask which one to use before building a file to send.
- PDFs are printed by headless Chrome (or Chromium, Edge, Brave). If none is installed the script says so and still writes the HTML; tell the user to open it and print.
- **Check the result after building.** Read the script's output for errors, then confirm the short PDF is exactly one page (build with `--pdf` and read the PDF, or open the HTML). If it spills to a second page, shorten the text in `short.md`; do not shrink the fonts.

## Rules

- **Never invent facts.** Titles, dates, employers, numbers, tools and certifications come from `profile.md` or from the user in this conversation. No number available means no number in the bullet.
- **`TODO` in the profile means unknown.** Leave it out of the CV and tell the user what is missing.
- **Client names are confidential.** Use the descriptions in `profile.md` ("a global live-entertainment company").
- **A change the user makes to one CV** usually belongs in the other too. Apply it to both when it is a fact; ask when it is a wording choice.
- This is the user's public GitHub profile repo. Do not commit or push `CV/` unless asked.

## The two CVs

**`short.md`** must fit one 1280×720 card. After every edit, build it and check nothing overflows.

- Above the first `##`: name, bold title, optional tagline paragraph, then a one-item list with the featured certification.
- `## Relevant experience`: at most 7 bullets, at most two lines each, third person, outcome first, year in parentheses at the end.
- `## Certifications`: at most 4, written `- **Name** *Level · Year*`.
- `## Expertise`: 6 high-level groups, written `- **Group:** three or four items`. Keep it high level; no long tool lists.

**`full.md`** is the detailed CV.

- Above the first `##`: name, bold title line, contact line.
- `## Summary`, `## Experience` (`### Role or project — Company` then an all-italic line for dates and place, then bullets), `## Certifications`, `## Expertise` or `## Skills` (detailed), `## Education`.
- Recent work gets 3–5 bullets, older work 1–2.
- `full-technical.md` is `full.md` with two differences: a `## Technical skills` section (from the detailed list in `profile.md`) sits between Experience and Open source, there is no Expertise section (spoken languages are the last line of Technical skills), and Certifications is one sentence instead of chips, so it stays at two pages. Everything else, tags included, matches `full.md`; when a fact changes there, make the same change here.
- Voice: standard CV style. No "he" and no "I" as a subject; start bullets with a verb, past tense for finished work, present for ongoing. The short card stays in the third person ("He takes teams…").
- Wherever React is listed, list TypeScript right next to it.
- Technology tags: after a job's or project's bullets, add one line made only of code spans, such as `` `React` `TypeScript` `Kafka` ``. The template shows it as a row of small tags. List only the technologies recorded for that project in `profile.md`; no tags line when none are recorded.
- Employer as `###`, each client or project under it as `####` with its own italic dates line. Every client engagement sits under **Provectus**; EveryMatrix is a separate employer and has no clients under it.

## Tailored versions

For "a CV for client X" or "for role Y", copy the closest file to `CV/short-<slug>.md` or `CV/full-<slug>.md`, reorder and reword for that audience, then build and save as usual. Any name starting with `short` uses the card template.

## Comparing versions

`python3 CV/build.py list`, then `diff` two files in `CV/versions/<cv>/` and summarize the differences in plain words.

## Markdown the renderer supports

`#` to `####`, paragraphs, `-` lists (nest with two spaces), `---`, `**bold**`, `*italic*`, `` `code` ``, `[text](url)`, trailing backslash for a line break. A paragraph made only of code spans becomes a tags row. HTML comments are dropped. No tables, images or numbered lists.

## Design: the Provectus design system

Both templates follow the Provectus design system, and `build.py` takes the brand values from its source rather than from copies:

- At build time it finds the brand pack of the installed `provectus-brand-voice` plugin (or `$BRAND_PACK`), reads `tokens.json`, `brand.json` and the wordmark, and embeds the palette, Plus Jakarta Sans, JetBrains Mono and the logo into the HTML. Each build prints a `Brand: Provectus design system from …` line; check it is there.
- If it prints `Brand pack not found`, the output falls back to the token snapshot in the templates, system fonts and a text wordmark. Tell the user; do not send out a file built in that state unless they accept it.
- What the templates apply: ink-900 panel and headings, sage-600 accents, sage-tone chips for certifications, em-dash lists, mono uppercase labels for section headings and dates, 12px radius, Lucide icons at stroke 1.5 on the short card's section headings.

When changing the look (`CV/templates/full.html`, `CV/templates/short.html`):

- Load the `provectus-brand-voice:design-build` skill first and follow its reference for tokens and rules. Use `var(--pv-*)` tokens only: no new colours, no other typefaces, no emoji or non-Lucide icons, no indigo.
- Do not recolour or redraw the wordmark. `CV/assets/logo.svg` overrides the pack's wordmark only if the user supplies one.

For wording, the `provectus-brand-voice:voice` skill checks text against the Provectus voice. Use it when the user asks how the CV reads; do not rewrite their text unasked.

## Importing from LinkedIn

LinkedIn blocks automated reads (HTTP 999), so do not try to fetch the profile URL. Ask the user for the PDF export (profile page → Resources → Save to PDF) or pasted text, then extract education, roles with dates, languages and skills into `CV/profile.md`.
