# Family Tree Viewer

A private, read-only visualisation of the structured genealogy data in this repository.

The viewer is fully static. It reads the canonical YAML entities directly in the browser and does not run an application server, maintain a second genealogy dataset or modify any source, person, family, event or place record.

## Run locally

Browsers block local `fetch()` calls from `file://`, so serve the repository with any static file server.

From the repository root:

```console
python3 -m http.server 8765
```

Then open:

```text
http://127.0.0.1:8765/family-tree-viewer/
```

Stop the static server with `Ctrl+C`.

No Python application or API is involved. The command above only serves repository files over HTTP.

## Static hosting

The directory can be hosted by GitHub Pages or another static host. The viewer loads:

```text
family-tree-viewer/index.html
family-tree-viewer/styles.css
family-tree-viewer/app.js
family-tree-viewer/i18n.js
family-tree-viewer/static-api.js
family-tree-viewer/data-loader.js
data/**/*.yaml        (a local checkout)
data/bundle.json      (the deployed site)
```

Do not publish the site publicly while it contains private family data. GitHub Pages access control depends on the account and organisation plan.

## Behaviour

- Starts with `P-0001` when that person exists.
- Allows any structured person to become the tree root; double-click a card to re-centre on that person.
- Renders ancestors recursively from family relationship entities.
- Marks co-parents who share a family with a marriage marker (`⚭` and year) on the lineage junction.
- Prevents recursive loops and marks repeated ancestors as references.
- Distinguishes confirmed, strong-evidence, hypothesis and rejected relationships, and matches the connector line style to the legend.
- Hides rejected relationships by default; a rejected parent link never joins two people in the relationship path or a biography.
- For someone no proven link connects to the archive's owner, shows their `connection` note ("Connection to … — not proven", e.g. a family tradition) instead of a relationship.
- Limits the displayed number of generations for usability.
- Auto-fits the tree to the viewport, with manual zoom (buttons, `Ctrl`/`⌘`+scroll) and drag-to-pan.
- Links each non-private evidence file and external record from the detail panel, and surfaces each source's form, quality, transcription, abstract and reliability limitations.
- Opens a record in a reader: the scan beside its transcription. A multi-page record shows every page in a scrolling column (tap a page to enlarge it); a page that fails to download is retried once, then offers a tap to try again. The deployed site renders a multi-page PDF into page images, because an iPhone shows only a PDF's first page — every page of a short PDF, and for a book or thesis the pages its record lists in `show_pages` (the cover, then the cited pages, captioned "p. 312"). The PDF itself stays downloadable.
- Lists the FAN / context references a person appears in (witness, appraiser, creditor, attorney, party or co-owner), with the person's role, record category, place, image link and transcription.
- Shows each person's nationality on the card (a flag after the name, above the lifespan and birthplace) and in the details overview, from the person record's `nationality` field. Tree cards are slim (name, years, place, evidence and source count), so four generations fit a 1440-pixel screen at about 90% zoom; a living person is a one-line "Private living person" placeholder.
- On desktop the masthead is one slim bar (title, tagline, the archive's people, families and sources counts, logo) above a one-row toolbar, so the tree fills the rest of the screen.
- Keeps What's new entries short: each starts with a 4-line headline and its first three links (a record link leads with its ID, clipped to one line), and "Read more" opens the whole entry. The button appears only when something is actually cut.
- Encodes the current root, generation depth, hypothesis toggle and selected person in the URL hash, so a view is bookmarkable and shareable.
- Minimises details shown for living people, and never lists a living person's sources.
- Lets a viewer follow one family branch, several, or everything ("the four rivers": each of the subject's four grandparents heads a branch of their ancestors, plus the deceased children of every couple in it and those children's spouses). A first-visit question offers Everything first and pre-selected; afterwards a chip (beside the search box on a phone, in the toolbar on desktop) opens a sheet to switch branches; its one "Share this view" button opens the browser's share sheet with a link (`#branch=muniz,bohrer`) and a short message in the app's language naming the families, how many people and how far back — or, with no share sheet, copies the link. The choice scopes search (with a count of matches elsewhere), the tree's starting person, the phone home screen and its surname index, What's new and the Family Story's chapter order. The branch roots, labels and colours live in `branches.js`; membership is derived from the tree.
- On a phone, every screen shares one frame: a top bar (the logo and title on a main screen — tapping them reopens the family question — or ‹ Back once you go deeper; ? explains the screen on top; the family question adds EN | PT) and a bottom tab bar (Family · What's new · Story · Ask AI) with an unread count on What's new for curated entries. Pages open between the two bars and have no × of their own; the families chip sits beside the search box. Person pages, the portrait, the story and the assistant keep their desktop design. In code, one `LAYERS` table in `app.js` decides which screen is on top (for ‹ Back, Escape, ? and the active tab); in `styles.css`, one phone section places every page between the bars, controls marked `desktop-only` / `phone-only` show on one layout only, and stacking follows the `--z-*` scale.
- Keeps every control at least 2.75rem tall (the logo, ?, ‹ Back, EN | PT, chips, scope switches, record buttons; inline links get the height from padding without loosening the line) and interface text at 0.75rem (12 px) or more outside the zoomed tree. Record IDs never split across lines and "great-grandmother" never breaks at its hyphen.
- Writes each event as "Birth · 27 February 1929 · place" in the active language, followed by its evidence badge, and leaves out an Overview row that would say nothing (privacy for the deceased, zero context references). The masthead's people count never includes the living (`publicPeopleCount` in `branches.js`), and the Start person box shows names without IDs.
- Has a light (parchment) and a dark theme. It follows the device's light or dark setting (Auto, the default) unless the visitor chooses Light or Dark under Appearance — three icons beside the logo on desktop, a labelled switch at the foot of the phone's home screen; the choice is kept on this device (localStorage), never in the URL. A short script in `index.html` draws the theme before the first paint, so a dark page never flashes light; `terms.html` follows the same choice, and print always uses the light theme. Every colour is a `:root` variable with a value for each theme (`design/UI-STANDARDS.md`).
- Is checked with axe-core (WCAG 2.2 AA plus best practice) on the main screens in both themes: tree cards are named by their own text, the record reader is a labelled dialog whose scrolling panes take keyboard focus, headings do not skip levels, and family-colour text uses `--bc-ink` to read at 4.5:1. On desktop the install offer is a round button above "?", and the search box falls back to its short hint when the full one would not fit.
- Offers the interface in English and Brazilian Portuguese (pt-BR), defaulting to the browser language and falling back to English; the choice persists (localStorage) and is encoded in the URL hash. Only the UI chrome and controlled labels (event types, statuses, privacy) are translated — record content (names, transcriptions, places, record types) always displays exactly as recorded.

## Architecture

```text
data/**/*.yaml (data/bundle.json on the deployed site)
      ↓
data-loader.js (read-only browser projection; parses YAML with the vendored js-yaml)
      ↓
branches.js (family branches, scopes, surname index — pure, tested under Node)
      ↓
app.js + index.html + styles.css
```

The browser builds the presentation model in memory. YAML remains the sole persistent source of truth. `js-yaml` is vendored locally in `vendor/js-yaml.mjs`, so the viewer makes no external network requests and works fully offline.

## Entity discovery

The loader reads `entity-index.json`, which enumerates every entity ID. Regenerate it from the canonical directories with `python3 scripts/build_viewer_index.py`. `tests/test_viewer_index.py` fails the build if the committed index drifts from the YAML files in `data/`.

The deployed site loads the archive in one request instead: the site build writes every published entity to `data/bundle.json` and points the loader's `DATA_BUNDLE` at it (a local checkout leaves it `null` and reads the index and the YAML files). The per-entity YAML files still ship beside it. `tests/test_pages_site.py` checks that the bundle holds exactly the published YAML.

## Security

The repository and the deployed site are public. The site build (`scripts/build_pages_site.py`) reduces living people to stubs, withholds records that name them or that the owner restricts, scrubs living people's names from published text, and never copies the private store (`private/`). Run locally against a checkout that holds the private store, the viewer can link files only that machine has; never serve such a checkout on an untrusted host.
