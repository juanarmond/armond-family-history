# Changelog

All notable repository changes are recorded here. Genealogical conclusions must
also remain traceable through source records and research logs.

## Unreleased

### Changed — Rulings on the drop fe29857b identifications; clean-up of the drop's records (2026-12-22)

- **Identification rulings** (owner: "please for those decisions do your recommendation"), each checked against the
  evidence policy and, for the key entries, on the image. **Raised to confirmed** where a coherent body of independent
  records now exists: the Fernandes line in Barcelos (E-0237, E-0240, E-0241; F-0072, F-0074, F-0075, F-0109–F-0112 —
  each couple's own marriage plus their child's baptism), the upper Gueifães couples (F-0094, F-0095), Roza Maria
  Angélica's 1773 baptism and parents (E-0210, E-0211, F-0092 child links — a full read of the couple's baptisms has
  one Roza), the unions of Justino's and Maria Angélica's parents (F-0088, F-0089), and deaths naming a matching spouse
  or son (E-0208, E-0245–E-0249; Amaro Nunes × Anna Fernandes, F-0086). **Kept at strong-evidence:** the 1753 baptism
  of "Joaquim" (PAR-0181, forename only), the Gueifães ↔ Nova Friburgo link (one 1859 record) and the line above it,
  the Azorean links (they hang on the 1796 marriage, E-0156), the 1659 Ruivães marriage, and every couple named in a
  single act. **Lowered:** E-0219 (Maria da Silva's 1794 death; surname faint, no lugar). Old wording is marked
  superseded, not deleted.
- **Conflicts assessed:** Amaro Nunes's wife "Ana gonçalves" (PAR-0275) is a slip in a duplicate burial entry —
  resolved; the two Joaquims of Justino × Maria Angélica are both their sons, and the 1836–1849 baptism book settles
  whether there were two (F-0055); Maria de Medeiros's burial age is an informant's estimate, and the requested 1791
  inventário would settle her identity (E-0229).
- **Portuguese degree terms** were one generation off in eleven older profiles and F-0086 (e.g. "hexavô" for a
  6×-great-grandparent, which is "heptavô"); corrected. New test `tests/test_kinship_labels.py` checks every English
  and Portuguese "… of Juan" label against the family graph.
- **Clean-up of the drop's records:** `transcription_pt` removed from the 104 new Portuguese-language records (the
  2026-08-12 rule: it only re-localised the editorial brackets); the per-source transfer note dropped and
  `catalogue_reference` and inventory `provenance` cut back to the archival citation (the transfer block keeps the
  authorisation); transcription headers use three fixed phrasings without the producer's role names; the hand-written
  "chain Juan < …" removed from 52 profiles; template placeholders ("sister/brother", "filho(a)", "filho/filha", "that
  marriage") filled in; nationality set to Portuguese for the four new people whose Portuguese baptism is held (data
  README item 4) and the duplicated "nationality deliberately unset" sentences removed; spouse omissions recorded in
  `deliberate_omissions` (P-0200, P-0203, P-0223); drift fixed in P-0036 (age at death, sibling count), P-0093,
  P-0143, P-0157, P-0160, P-0170, P-0171, P-0200, E-0189, FAN-0027, PAR-0220 and the record-coverage request state.
- **Build:** the Pages build publishes JPEGs without the zero-byte padding some archive downloads carry after the end
  marker (28 scans, about 5 MB; site 796 MB); `build_updates.py` dates a not-yet-committed source today instead of
  leaving it undated at the foot of the feed (33 entries were).

### Added — Ruivães (1637–1679) and Viana (1690–1732) (2026-12-22)

- Drop `fe29857b…`, streams lineA, lineA2 and deepADB: 38 producer scans value-gated — 34 promoted, 1 FAN (FAN-0028,
  Madalena Gonçalves as godmother, 1657), 3 reviewed-lead (the 1637 candidate baptism of the 1659 bride; the 1698
  candidate baptism, two pages); and the 1659 marriage, held since drop dfb7e146 as a lead, promoted (PAR-0247).
  Evidence transfer authorised by the owner; copies SHA-256-checked.
- PAR-0247–PAR-0273 (ADB, São Martinho de Ruivães): the 1659 marriage decided as Gonçalo Jorge × Maria Gonçalves's
  (E-0242) by the 1655 candidate bride's death (PAR-0250); the 1637 exchange marriage of João Gonçalves Golespa ×
  Madalena Gonçalves (E-0243); deaths of Pedro Gonçalves Golespa (1650), Pedro Francisco (1654), Vicente Ferreira da
  Botica and Catarina Dias (1658); nineteen collateral baptisms (F-0079, F-0080, F-0113).
- PAR-0274–PAR-0281 (ADVCT, Santa Maria Maior, Viana): Amaro Nunes's death entered twice (1724; the second entry calls
  his wife "Ana gonçalves" — conflict noted), Anna Fernandes's (1731), their son the priest Antonio Nunes (1690), and
  four children of Domingos Rodrigues Lima × Maria Nunes (1711–1732).
- New ancestors P-0221–P-0225, families F-0113–F-0115, events E-0242–E-0249; deliberate omissions withdrawn where the
  records now exist (P-0157 parents; deaths of P-0160, P-0162, P-0163, P-0170, P-0171); family story (EN/PT); one
  What's-new entry.

### Added — The Azorean Muniz/Amaral and Minho Fernandes lines, 1726–1804 (2026-12-22)

- Drop `fe29857b…`, streams lineC, lineC2, deepAz and deepADB: 31 producer scans value-gated — 29 promoted, 1 FAN
  (FAN-0027, the 1773 baptism where João Moniz de Bitancurt and Maria de Medeyros stood godparents), 1 duplicate (the
  Culturaçores master of the 1796 marriage, PAR-0144); evidence transfer authorised by the owner, copies SHA-256-checked.
- PAR-0220–PAR-0240 (Culturaçores / BPARPD; Mãe de Deus and Maia, São Miguel): the elder Manoel's baptism (1776) and
  Tereza do Amaral's (1764); their parents' marriages (1761, 1758), baptisms (1738, 1735, 1728) and burials (1790); the
  1790 remarriage of his widowed mother to her widowed father (F-0104); the grandparents' marriages (1734, 1726, and
  Mattheus de Medeiros's second, 1730); seven siblings as documented children (F-0077, F-0078).
- PAR-0241–PAR-0246 (Arquivo Distrital de Braga; Salvador da Lama and Santa Eulália de Oliveira, Barcelos): the 1804
  marriage of Manoel Fernandes × Jozefa Maria, her 1780 baptism, the 1770 and 1773 marriages of both parent couples,
  two sisters' marriages.
- New ancestors P-0198–P-0220 (23), families F-0100–F-0112 (13), events E-0220–E-0241; record-coverage P-0082/P-0083;
  profile open questions marked resolved; family story (EN/PT); one What's-new entry.

### Added — Antonio da Silva Ferreira's Gueifães family, 1742–1860 (2026-12-22)

- Drop `fe29857b…`, Gueifães streams (lineD, lineD2, deepD): 41 producer scans value-gated, 38 promoted and 3 reviewed-lead
  (the two baptisms of the favoured but unproven candidate for Justino's father); evidence transfer authorised by the
  owner, every copy SHA-256-checked.
- PAR-0185–PAR-0219 (Arquivo Distrital do Porto, parishes of São Faustino de Gueifães and São Gonçalo de Mosteiró):
  Antonio's baptism, 31 August 1828 (P-0036; strong-evidence; birth E-0106 dated, baptism E-0200); his parents' 1824
  marriage (E-0201); Justino's (1806) and Maria Angélica's (1802) baptisms; ten siblings of Antonio, three of Justino and
  three of Maria Angélica as documented children; the 1770 marriage of Jerónimo Martins Pereira × Maria da Silva with all
  four grandparent couples; baptisms and burials of the generation above.
- New ancestors P-0174–P-0197 (24) and families F-0088–F-0099 (12), events E-0200–E-0219. All new links strong-evidence
  except the 1770 marriage (confirmed). Corrections from the retrieval side: Justino's mother is Quitéria (Guiteria), not
  "Victoria"; Maria Angélica's paternal grandparents are unknown and Jerónimo × Maria da Silva her maternal ones.
- Profiles P-0036 (targeted), P-0111 and P-0112 (rewritten, EN/PT); family story (EN/PT); one What's-new entry.

### Added — Joaquim José Ferreira de Toledo's baptism, 8 January 1753 (2026-12-22)

- Retrieval drop `fe29857b…` (generated 2026-12-22) pinned; its São João del-Rei stream (fs2) value-gated: 5 producer
  scans, 4 promoted and 1 FAN; evidence transfer authorised by the owner ("please do your work"), every copy
  SHA-256-checked against the producer file.
- PAR-0181: "Joaquim filho legitimo de Gaspar Francisco Ferreira e de Getrudes Maria de Tolledo", Capela de Nazaré, 8
  January 1753 — very probably P-0057's own baptism (strong-evidence: forename only). New baptism event E-0199; birth
  window E-0189 narrowed from c.1739–1765 to late 1752 / early January 1753.
- PAR-0182–PAR-0184: the baptisms of Maria (1741), Manoel (1743, probably Manoel Francisco de Tolledo) and Inocente José
  (1750), documented children of F-0045 — seven children of the couple are now held.
- FAN-0026: the 1749 baptism of Lucas, son of Ignacia crioula "[de] Gaspar Francisco Ferreyra" — the household's
  enslaved woman and child, context only.
- Profiles (P-0057, P-0092, P-0093, EN/PT), F-0045, record-coverage (P-0057), the family story (EN/PT) and one What's-new
  entry follow.

### Added — Two Lisbon cases of the Ruivães heirs; whole-entry re-readings of the colonial records (2026-12-21)

- Retrieval drop `70e95afa…` value-gated (320 producer scans: 308 promoted, 12 reviewed); evidence transfer authorised
  by the owner ("please do your work"), every copy SHA-256-checked against the producer file.
- New sources PRB-0023 (ANTT, Juízo da Índia e Mina, Justificações Ultramarinas, mç. 148 n.º 7: the 1783–1786
  justificação of the Ruivães heirs of Alferes Inácio Rodrigues Guimarães, 102 pages) and PRB-0024 (mç. 187 n.º 10: the
  1805–1808 habilitação of the heirs of Manoel Rodrigues Valle, d. Barbacena 1793, with his will, 206 pages), each with
  one page-by-page transcription made from the images. The companion 1808 justificação (Terras Diversas mç. 5 n.º 3) was
  read and not promoted.
- From them: João Rodrigues Valle's sister Anna (b. 1724) and four more collaterals as documented children (F-0039,
  F-0043, F-0079); the name form "João Rodrigues da Euzebia" (P-0080); Domingos Gonçalves's death narrowed to before 25
  November 1714 (E-0176); Gonçalo Jorge probably dead by 1699 (P-0156, inference).
- Re-read on the images against the drop's whole-entry readings (22 held records): Eusébia Francisca made a deed to her
  son and daughter-in-law, not a will (PAR-0155, E-0174, P-0089); Ignacio Rodrigues Valle was born on 22 (not 24)
  November 1754 (PAR-0166, F-0038); the 1764 Nazaré marriage was licensed by the pároco, at midday (PAR-0174); GOV-0014
  and GOV-0015 transcribed in full; "Domingos Pires Lima" (P-0168); the 1821 Carolina possibly Carolina Leopoldina
  Marques (P-0056, P-0027, F-0027, hedged). record-coverage (P-0078, P-0079, P-0016), STATUS, LOG, the family story
  (EN/PT) and one What's-new entry follow.

### Changed — The Pages site publishes reduced copies of oversized scans (2026-12-21)

- The built site had grown to about 1.07 GB, past GitHub Pages' 1 GB limit, almost all of it full-resolution scans.
  A JPEG longer than 2400 px on its long side is now published as a reduced copy (quality 80) under the same path, so the
  viewer's links still resolve; the repository keeps the archive's bytes unchanged. The site is now about 0.75 GB.
  Reductions are cached by SHA-256 in the gitignored `.pages-scan-cache/`, so a rebuild (and `make check`) takes
  seconds, and the build fails if the site would still exceed 1 GB.

### Added — The colonial ancestors above Ladisláo × Mathilde; Júlia's 1903 inventário; conflict 15 resolved (2026-12-21)

- Retrieval drop `dfb7e146…` value-gated (110 producer scans: 105 promoted, 4 reviewed-lead, 1 FAN); evidence transfer
  authorised by the owner ("please do your work"), every copy SHA-256-checked against the producer file.
- New sources: PRB-0020 (the 1884 accounts of Mathilde's estate, 61 pages), PRB-0021 (the 1903–1908 inventário of Júlia
  Ferreira Armond's husband, Muriaé; 20 of 108 pages extracted losslessly), PRB-0022 (Joaquim José Ferreira de Toledo's
  inventário, one page); PAR-0151–PAR-0180 (Ruivães, Borda do Campo, Rosais, São João del-Rei, Carrancas, Viana do
  Castelo and Manga registers, 1650–1792); GOV-0014 and GOV-0015 (AHU sesmaria of 1773 and tutela of 1785, held as PDFs).
- New people P-0156–P-0173 (eighteen ancestors: the Rodrigues Valle of Ruivães two generations further up, the Machado
  Pestana and Garcia Fontoura grandparents of Izabel Ribeira, the Viana parents and grandparents of João Rodrigues de
  Mello, and Francisco Leme do Prado × Francisca Cordeira de Godoy of Itu), families F-0079–F-0087, events E-0164–E-0198.
- Raised to confirmed: Francisco Leocádio's parent links in F-0027 (STATUS conflict 15 resolved: son, not son-in-law),
  F-0039, F-0043, F-0044, F-0045, F-0046 and E-0072.
- Corrected, old readings kept as superseded: Joaquim José born at São João del-Rei, not Vila Rica, and dead on 11 May
  1837; P-0092 Gaspar Francisco Ferreira ("natural do Reino"); P-0094 Manoel Machado Pestana (not "Nado"), of Rosais;
  P-0095 born in Minas, not the Azores; P-0079 Izabel Ribeira; P-0089 Eusébia Francisca (not "Elebia"); P-0088 of
  Ruivães (not "de Frades"); P-0064 "Tenente"; P-0066's 1715 Viana baptism found.
- Júlia Ferreira Armond added to F-0006 as a documented child of Simplício (her mother is not named).
- PRB-0009 gains seven Ladisláo-inventário pages (the 1880 embargos and the 1882 judgment), extracted losslessly from the
  producer's PDF; FAN-0025 (a 1731 Rosais marriage witnessed by João Machado Pestana, context only); record-coverage
  entries for P-0061, P-0062, P-0078, P-0079, P-0092 and P-0093 and refreshed next actions for the drop's people.
- Profiles and notes (EN/PT) of the affected people, families and events; the document inventory and triage index;
  STATUS (conflict 15, next steps); LOG; the family story (EN/PT: the Toledo apex at São João del-Rei, Gaspar's and
  Gertrudes's origins, the colonial lines, Simplício's 1881 receipt, Júlia; the "Estou sciente" quote removed — it is not
  on PRB-0002); four What's-new entries.

### Fixed — The desktop toolbar keeps one row down to 1280px (2026-12-20)

- At 1280px "Family Story" wrapped onto a row of its own (and at 1366px in Portuguese). Below
  1440px the toolbar now tightens slightly (gaps, button padding and tracking, the search box's
  starting width), so it stays one row from 1280px up in both languages. Narrower, Reset view ·
  What's new · Family Story wrap together as one right-aligned group under the fields, so no button
  is left alone on a line. The Portuguese reset button reads "Redefinir" (it was "Redefinir
  visualização"), and the Generations field is never narrower than its label, which touched the
  next one.

### Changed — Engracio's family colour is plum; Ask AI is a round button (2026-12-20)

- The Engracio line is drawn in plum (`#6f458c`, lilac in the dark theme) instead of gold (`#b07d2b`),
  which was nearly the "hypothesis" evidence gold (`#ab7526`; OKLab distance 0.02). Plum is the one
  free hue: terracotta and copper sit as close to the conflict red and hypothesis gold (0.03–0.05),
  while plum is at least 0.10 from every evidence colour and every other family colour in both themes.
  Family-colour text still meets 4.5:1. The branch-picker mockup follows.
- Desktop: Ask AI is a round green robot button the size of "?" and the install button, at the
  bottom-right. The labelled pill covered the bottom-right tree card (Celina Bohrer) at 1024–1600px
  wide, because the tree fits itself to the window's width. At nine common window sizes no button now
  covers any text on a card. The help text names it "the Ask AI robot button" (EN/PT); its hover text
  is dark on gold (`--on-gold`).

### Fixed — Viewer accessibility and two layout defects (2026-12-20)

- Desktop: the install offer is a round icon button the size of "?", stacked just above it, instead
  of a wide pill that covered the bottom-left tree card; the welcome page's install button uses the
  same icon instead of an emoji. The search box shows its full hint only when it fits whole, else
  "Search…" / "Buscar…" — no more "Buscar por nom" cut off in Portuguese.
- An axe-core audit (WCAG 2.2 AA plus best practice) of 24 screens on desktop and phone, in both
  themes, now finds no violations except one best-practice note (the phone's person focus view has
  no level-one heading). Fixed: family colour as text (`--bc-ink`, Engracio's gold was 3.1:1) and the
  terms page's stale grey (3.5:1) now meet 4.5:1; tree cards take their visible text as their
  accessible name; the record reader is a labelled dialog whose scrolling panes take keyboard focus;
  the source list's group titles are valid list items; story and phone headings no longer skip a
  level; the families panel is a `div` dialog; the phone's Appearance switch and the terms page sit in
  landmarks, and the terms page marks its Portuguese half `lang="pt-BR"`.

### Added — Light and dark themes in the viewer (2026-12-20)

- The viewer and the terms page follow the device's light or dark setting (Auto, the default); Appearance (Auto ·
  Light · Dark) lets a visitor choose — three icons beside the logo on desktop, a labelled switch at the foot of the
  phone's home screen — and the choice is kept on the device. A pre-paint script draws the theme before the first
  paint; print stays light.
- The dark theme is a warm, ink-dark palette with parchment text; brand, evidence and family colours are lifted so
  text meets WCAG AA (4.5:1). Every hard-coded colour that had to change is now a `:root` variable with a value for
  each theme (fills and the text on them, badge and caution panels, research tags, the tree canvas, overlays); family
  colours are drawn through `--bc` (the same hue at one even lightness in dark) and the logo follows the theme.
- Small fixes on the way: text on a gold hover is now dark (`--on-gold`) for contrast; the masthead hides its tagline
  below 1440px (rather than cutting it short beside Appearance) and its counts below 860px, so the title, Appearance
  and logo keep one row. Help (EN/PT) gains a "Light or dark" step;
  `resolveTheme` and the shared storage key are tested; `design/UI-STANDARDS.md` and the viewer README describe it.

### Fixed — Simplício's and Eliza's parentage swapped on new court records; PRB-0007 redated (2026-12-19)

- STATUS conflict 16 resolved on the 2026-12-19 retrieval drop (`0abec5f7…`, 221 scans value-gated): Simplício
  (P-0016) is now a child of José Cezário de Toledo Lima × Claudina Brandina de Jesus (F-0026, strong-evidence) and Eliza
  (P-0017) of Francisco Leocádio de Toledo × Maria Joaquina de Jesus (F-0030, strong-evidence, five siblings as documented
  children); her F-0026 links are kept as rejected; the documented child "Simplício José Ferreira de Toledo" folded into
  P-0016; two misread documented children removed from F-0026.
- New sources PRB-0017 (the 1876–1877 divisão of the Fazenda do Retiro, 20 pages), PRB-0018 and PRB-0019 (COARPE
  38406677 and 38408625, 12 and 10 pages extracted losslessly from the archive PDFs); PRB-0006 (+19 pages, the 1885
  partilha) and PRB-0009 (+9 pages, the 1873 circular and the 1880 hearing) extended; DOC-0190–DOC-0192.
- PRB-0007 redated 1862 → 1872 (its image is fl. 82 of PRB-0017); Ladisláo's "d. before 2 Aug 1862" bound withdrawn
  wherever it was used. Claudina's death event narrowed to 1876–1879.
- Profiles and notes (EN/PT): P-0016, P-0017, P-0054, P-0055, P-0061, P-0062, P-0056, P-0027, P-0059, P-0060; F-0006,
  F-0026, F-0027, F-0030; GOV-0003; record coverage; STATUS (conflict 16 resolved, objective now the surname and
  Liliosa); the family story (EN/PT) and a What's-new correction; LOG.

### Fixed — Eliza Balbina de Toledo's parentage lowered to hypothesis; PRB-0006 re-read on the images (2026-12-18)

- On the owner's approval, F-0026's child links for Eliza (P-0017) to José Cezário (P-0054) and Claudina (P-0055)
  lowered from confirmed to hypothesis (STATUS conflict 16). No restructure: Eliza stays on F-0026, Simplício (P-0016)
  in no birth family, F-0030 without children, pending the owner.
- PRB-0006 checked on the images: heir #4's representante #5 is Simplício ("cazado com D. Eliza Balbina de Tolledo",
  pencilled "N"); the 7 Aug 2026 "legal representative" reading withdrawn. The 1885 partilha of the same process, read in
  the producer's copy (not held), names Simplício among José Cezário's eight children and Eliza the fourth of Francisco
  Leocádio × Maria Joaquina's six; Ladisláo's inventário fl.129 (PRB-0009 process) agrees. Transcription, abstract,
  assessment and notes corrected; the pages are listed as the next transfer to authorise.
- PRB-0011 identified as a later extract of the couple's 1885 folha (same figures), not a c.1919 estate.
- Notes and profiles (EN/PT) updated where they called the parentage confirmed or rested on the withdrawn readings:
  P-0016, P-0017 (new name variant "Elisa Baldoina de Toledo"), P-0054, P-0055, P-0061, P-0056, P-0027, P-0004 (PRB-0011
  passage), F-0026, F-0027, F-0030, PRB-0004, PRB-0008, PRB-0009, CIV-0060, PAR-0143, the document inventory, record
  coverage, STATUS, the family story and a What's-new correction.

### Fixed — The family assistant answers in the question's language (2026-12-18)

- A question asked in Portuguese could be answered in English: the reply language was left to the model, which drifted
  into the language of the ~80k-token English family data. The Worker now decides the question's language from its
  Portuguese or English function words (never names or record IDs) and states it after the question; a question with
  no clear signal (names only) is answered in the site language the browser sends. Answer cache version 22 → 23, so
  earlier wrong-language answers are not served again. Tested; not deployed.

### Fixed — PRB-0008 (José Cezário's inventário) re-read in full and corrected (2026-12-18)

- On the owner's approval, PRB-0008 re-read on the images with the producer's full re-read as a draft, and extended by
  33 pages (the 1859 crédito, the May 1869 summons and sign-off, the Auto de Partilha of 20 Sep 1869, the ten folhas,
  the sentença of 28 May 1870 and the intimação; DOC-0058, change set `prb-0008-corrections-2026-12-18`). One
  continuous transcription replaces the 2026-08/09 readings. Corrected: Claudina was alive through 1870 (not dead by
  1867); JC died 2 Sep 1866 "sem testamento" (no testament, year written); judge Dr. Martiniano de Souza Lintz;
  partidores Angelo Lopes dos Reis and Antonio Felicio de Miranda Ribeiro; the 3:885$000 is Francisco Leocádio's debt
  TO the estate ("meu Irmão"); heir 6 takes his own legítima; Eliza is named nowhere in the inventário.
- The two "1889" pages filed under PRB-0009 (fl61-p1/p2) are fl. 60v–61 of JC's inventário, 29 May 1869: renamed and
  moved to PRB-0008. The "1889 partilha audiência" / "twenty-two years of litigation" claims in P-0027, P-0054, P-0056,
  P-0057, P-0061, P-0063 and the family story corrected (fifteen years, 1867–1882).
- E-0161 (Claudina's death, 1870–1879). P-0054, P-0055, P-0061 profiles rewritten where they rested on the wrong
  readings (EN/PT); P-0016, P-0017, F-0026, E-0054, PRB-0006, PRB-0009, record coverage, STATUS (conflicts 15, 16),
  the family story and a What's-new correction updated.

### Added — The elder Muniz couple's burials and a third child; FAN-0003 corrected (2026-12-18)

- PAR-0148 (Tereza do Amaral's burial, 6 Oct 1818; E-0159, strong-evidence), PAR-0149 (Manoel Muniz Bitancurt's burial,
  23 Dec 1819, "viuvo de Tereza do Amaral"; E-0160, confirmed) and PAR-0150 (Roza's baptism, 1802; a documented child of
  F-0040), promoted from the retrieval agent's answer to this repository's 2026-12-18 request. P-0082/P-0083 profiles
  (EN/PT), F-0040, record coverage, the family story and What's new updated; the 13 new producer scans triaged.
- FAN-0003: Simplício was an instrumentary witness to the 1889 Muriaé deed, not a party (witness clause checked on the
  image); title, date, abstract and P-0016's profile corrected.
- Intake: accepted the producer's revised intake instructions (promotion-ready dossiers).

### Changed — Simplify pass over the 2026-12-18 changes (2026-12-18)

- Viewer CSS: the desktop header and toolbar values live in the base rules (the two `min-width: 701px` override
  blocks are gone; the one remaining desktop block is the exact complement of the phone query, so a fractional width
  such as 700.5px is no longer in neither); `--tap` and `--text-min` tokens hold the 2.75rem touch target and the
  12 px text floor; the round close buttons and the "Read more"/"More details" links share one rule each; the hidden
  header eyebrow and leftover avatar-grid rules are removed. Screens pixel-identical at nine widths and in every panel.
- Viewer JS: one `addReadMore` helper owns What's new's clamp; it watches the headline instead of the entry (no more
  ResizeObserver loop errors), measures before it writes, is disconnected on every re-render, and the chip limit lives
  only in `CLAMPED_CHIPS`. `data-loader.js` shares one fetch-and-check helper; dates format through one `formatYmd`.
- family-assistant: a bad key is recognised from Google's structured `API_KEY_INVALID` reason, not message text.
  Not deployed.

### Changed — Viewer: touch targets, readable text, one Share button (2026-12-18)

- Every phone control is now at least 2.75rem (44 px), as `design/UI-STANDARDS.md` requires: the logo, ?, ‹ Back,
  EN | PT, surname chips, the scope switch, "Select both", "More details", relationship links, reader tabs, record
  buttons and the panel and zoom buttons on desktop (were 22–38 px). Interface text outside the zoomed tree is at least
  0.75rem (12 px; tab labels, family tags, record IDs and section headings were 9–11 px).
- The masthead's people count no longer includes the three living people (`publicPeopleCount`, tested). The families
  sheet's share box (about 400 px with the full link, which pushed Bohrer off a phone screen) is one "Share this view"
  button. Events read "Birth · 27 February 1929" with their evidence badge (were "birth · 1929-02-27 · Strong
  evidence"); the Overview drops "Privacy: deceased" and a zero "Context references". "Full details" is the standard
  green pill, record IDs no longer split across lines, "great-grandmother" no longer breaks at the hyphen, and the
  Start person box shows names without IDs.
- `design/mockups/capture.mjs` opens a person with a public scan for the record-reader screen (P-0004's records no
  longer have one), and the reference screens are recaptured.

### Changed — Viewer: room for the tree, readable colours, one data file (2026-12-18)

- Desktop: the masthead is one slim bar (title, tagline, the people/families/sources counts, logo) and the toolbar one
  row in English and Portuguese, so at 1440×900 the tree starts about 200 px down instead of 490 px. The "visible
  nodes" tile is gone. Tree cards are slimmer (no initials circle), so four generations fit at about 88% zoom instead
  of 57% (names about 15 px instead of 10 px); a living person is a one-line placeholder.
- Contrast: `--muted` and `--faint` darkened and a new `--gold-ink` for gold text, all at least 4.5:1 (WCAG AA) on
  every background (were 3.3–3.9, 2.1–2.6 and 2.7–3.4:1); `--gold` stays for rules and frames.
- What's new: each entry starts with a 4-line headline and its first three links (record links lead with their ID,
  on one line); "Read more" opens the rest. Long entries went from up to 780 px to about 310 px on a phone.
- The deployed site loads every entity from one `data/bundle.json` (about 1.8 MB gzipped) instead of one request
  per YAML file (667 requests on a cold load, now 13); `tests/test_pages_site.py` checks it matches the published YAML.

### Changed — Family assistant models and free-tier personalisation (2026-12-18, not deployed)

- `workers/family-assistant`: pinned free-tier models `gemini-helium` → `gemini-3.8-flash` → `gemini-3.5-flash-lite`
  (replacing the `gemini-flash-latest` / `gemini-flash-lite-latest` aliases, the second no longer in Google's docs), at
  thinking level `low`; a 400 or 404 now falls through to the next model like a 429/503, and the final error names each
  model's failure. Answer and suggestion caches bumped so cached answers regenerate on the new models.
- Personalised answers (`VIEWER_REGISTRY`) now require the plain variable `GEMINI_PAID_TIER = "true"`: Google may use
  free-tier prompts to improve its products, so a living relative's context is no longer sent on the free tier. Without
  it a viewer token is ignored and the answer is the shared anonymous one.

### Added — The Muniz records of 1796–1876 (2026-12-18)

- PAR-0144 (the 1796 Mãe de Deus marriage of the elder Manoel Muniz Bitancourt × Tereza do Amaral), PAR-0145 (P-0048's
  probable 1797 baptism), PAR-0146 (a daughter Maria, 1799) and PAR-0147 (P-0048's 1876 death) promoted through a change
  set, with events E-0156–E-0158, four new ancestors P-0152–P-0155 and their families F-0077/F-0078 (strong-evidence);
  E-0108 dated from the baptism; profiles, F-0040, coverage, family story and What's new updated.

### Changed — Retrieval intake (2026-12-18)

- `scripts/intake.py` accepts the producer's optional `privacy_screen` summary (redaction counts only) in v0
  manifests; any other unexpected key is still refused. The 2026-12-18 handoff (`3b518023…`) was pinned and its 592 new
  producer scans value-gated (`data/triage-index.yaml`). PAR-0143 (the 1871 Rio marriage dispensation of P-0016 × P-0017)
  promoted through a change set with E-0155.

### Changed — Whole-repository simplify pass (2026-12-17)

- Python tooling: one owner each for YAML loading (libyaml C loader/dumper when available), entity loading, evidence
  file records, SHA-256, atomic writes, the source-kind union, identifier lookup and the publication privacy predicates
  (`scripts/validation/model.py`, `identifiers.py`); `SOURCE_KINDS` and the ID patterns derive from `ENTITY_CONFIGS`.
  Duplicated validator, builder, audit and change-set code folded into shared helpers; messages and outputs unchanged.
  `validate` ~3.9 s → ~2.4 s, site build ~14 s → ~7 s, GEDZIP ~18 s → ~3 s (scans stored, not deflated).
- Schemas share `sha256`, `evidencePath`, `evidencePage`, `isoDate` and `year` definitions; the triage index refs the
  common ID patterns (now also rejecting `-0000`); `tests/test_schema_parity.py` keeps schema ID patterns in step with
  `ENTITY_CONFIGS`.
- Viewer: the tree loads before `app.js` is imported and is handed over without a JSON round trip; the entity index is
  fetched once and data files are revalidated (`no-cache`) rather than re-downloaded; living people get an explicit
  allow-list view; one rule each for who is living, visible relationships, source-ID routing and entity links; dead
  projection fields, strings and helpers removed; `app.js` ~400 lines shorter.
- Workers (not deployed): shared JSON/cache helpers; cached answers no longer download the knowledge base; source IDs
  match any known prefix; `tests/js/worker-parity.test.mjs` holds the per-Worker copies of the origin/secret helpers,
  `NOTIFY_API` and the branch list in step. The service worker uses navigation preload.

### Fixed — Whole-repository code review (2026-12-17)

- Validator: living-person privacy rules now follow the full citation graph and FAN participants; duplicate source IDs
  are caught across category directories, and a reclassified source keeps its ledger number; `held_privately` requires
  `withhold_from_site`; a malformed inventory no longer crashes the triage checks; promoted triage entries must name a
  holder; `url` fields must be http(s).
- Change sets: evidence transfers must be referenced by the staged inventory or a source, and public destinations need a
  cleared, living-person-free inventory record; `private/evidence/` destinations are allowed. `reserve` no longer
  re-issues the ID of a reclassified source. The triage migration refuses to overwrite later dispositions; lock and
  temp-file handling fixed.
- GEDCOM backup: rejected/hypothesis child links are no longer exported as fact; every source and every scan page is
  included; marriages unlisted on their family are found; 5.5.1 line splitting keeps spaces and the byte limit.
- Site and knowledge base fail closed on `privacy` other than deceased and on `held_privately`; the What's-new guard
  checks `primary`; the pre-commit privacy audit scans staged content; the ancestors audit reads notes only.
- Viewer: years come only from structured dates (no years parsed from free-text notes), with c./bef./aft. qualifiers;
  links to withheld records no longer open a broken reader; page order, help text, reset and paternal/maternal side
  fixed; the terms page describes the assistant and visitor counter accurately.
- Workers: the family assistant no longer unlocks personal context by name (per-viewer tokens only, never cached),
  refuses foreign origins and oversized input, and supports an optional rate limiter; prompts no longer hard-code wrong
  kinship; the notifier retries only temporarily failed devices. Not deployed.
- Data: F-0014 lists its 1884 marriage (E-0085); ten people declare their unlocated parents in
  `deliberate_omissions`; the 2026-10-08 What's-new entry no longer links the withheld CIV-0003.

### Fixed — Code review of the unpushed branch (2026-12-17)

- `ancestor_gap_audit.py`: the phrase fallback no longer searches `deliberate_omissions` reasons, so a declared
  omission of another field cannot silence a parentage gap (regression test added).
- Privacy: a FamilySearch index identifier and image pinpoint for a probably living person's birth record are removed
  from STATUS, record-coverage and the 2026-07-28 log (the identifiers stay with the retrieval side); the name and
  identifier are added to the private redaction list so `make privacy-audit` catches them. Earlier Git history still
  holds the log text.

### Added — Structured deliberate omissions (2026-12-17)

- `deliberate_omissions` (optional) on persons: a field left unset on purpose, with its reason (EN/PT). The ancestors
  audit reads it first and labels each acknowledged person "declared" or "note phrase"; the phrase list stays as a
  fallback for older records. Tests added; documented in `data/README.md` (checklist item 10) and AGENTS.md. P-0151 is
  the first person to use it.

### Added — Place PL-0010, São Sebastião (Terceira) (2026-12-17)

- The ten São Sebastião events of the Terceira trunk now carry `place_id: PL-0010` (their place_text kept), and the
  ten parish sources behind them list it in `linked_places`. E-0138 keeps only its church-specific place_text.

### Changed — Nationality rule for the Portuguese islands (2026-12-17)

- `data/README.md` checklist item 4 (owner-approved wording): a person born in mainland Portugal, the Azores or
  Madeira is recorded as Portuguese, not separately "Azorean" or "Madeiran", unless a record says otherwise. P-0123,
  P-0131 and P-0136 now point to the rule instead of re-arguing it.

### Changed — triage-audit totals; four flagged corrections; GOV-0007 re-read (2026-12-17)

- `scripts/triage_audit.py` prints the index's totals by disposition (from the index alone) and lists the
  candidates for promotion with `--candidates`; test added.
- GOV-0007: the Fundação D. João VI digitisations (owner-authorised) replace the low-resolution blog crops as its
  images (the crops kept as additional pages); both openings re-transcribed in full (EN/PT). House 73 / lot 86 is the
  Wehrli household — "Jean Jacques Verhly · 70" and "Elis Borer sa fem. · 59" (P-0072, P-0073), "Anne Marie fille ·
  26" (P-0069), with "Laurent Borher · 18" (P-0068) inside it; house 70 / lot 56 is headed by Victor Propst, with
  "Jacques Borrher · 17" (P-0050). Superseded readings kept in a dated note; P-0068, P-0050, P-0069, P-0072 and P-0073
  synced (name variants, sources held). Inventory DOC-0181; triage entries now promoted.
- FAN-0011: dated 29 May 1917 (the "c.1917 … 1907 debt … indexed 1919" was unsupported); the despacho's "Março" is
  marked [sic]; the case is an arrecadação, not an inventário; "E. R. J." read. FAN-0012: the creditor is Euchario
  Alves Godinho ("Eucario" as written in the rateio).
- P-0067: the proposed 1737 Itu baptism is dated 20 March, as the register reads, not 30 March (EN/PT).

### Added — Owner-approved promotions: the Itaboraí set, the 1892 Aurora birth; E-0137 confirmed (2026-12-17)

- Itaboraí (one change set): PAR-0138–PAR-0142 (baptisms of Joaquim 1822 [late entry 1861], Joaquina 1823, Manoel
  1831, Procopio 1840, Joaquina Ribeiro 1840) and FAN-0019–FAN-0024 (the Lemos and Campello couples as godparents
  1821–1856 and Estevão, enslaved by Manoel de Lemos Pereira, 1824); DOC-0175–DOC-0179. F-0025 gains four documented
  children (Joaquim, Joaquina, Manoel, Emerenciana) and three partner sources; F-0067 gains PAR-0141 and a documented
  child (Manoel Campello de Morais), status unchanged. P-0052, P-0053, P-0134, P-0135 synced EN/PT.
- CIV-0060 (Aurora's civil birth, Boa Família, 1892; DOC-0180), with births of Simplício (c.1852) and Eliza (c.1857) at
  Tebas as hypotheses (E-0153, E-0154), occupations, and Aurora and Venancio as documented children of F-0006. Its
  grandparent clause conflicts with F-0026; recorded on P-0016, P-0017, F-0006, F-0026, F-0030 and STATUS conflict 16,
  not applied.
- E-0137 (Gaspar's 1727 death) raised to confirmed on the chain PAR-0099 → PAR-0104 → PAR-0136 → PAR-0137 → PAR-0100.
- Family Story (EN/PT): the 1892 registration added to the Simplício passage. What's new: two editorial entries.

### Changed — Cleanup of the 2026-12 changes (2026-12-17)

- Triage index sorted by SHA-256 again (the 2026-12 additions had been appended), and the validator now rejects an
  unsorted index (test added).
- The 1694 witness reasoning and the 1693 death-day reasoning each live in one place (PAR-0137's and PAR-0136's notes);
  PAR-0105, F-0068, P-0136, E-0151 and the PAR-0137 abstract point to them. P-0131 points to P-0151 for Maria's parents.
- The open question of raising E-0137 to confirmed is recorded on E-0137 itself; P-0131's profile refers to it.
- STATUS: the drop procedure points to AGENTS.md, and the stale hand-kept scan list and count give way to the triage
  index. Family Story: the 1694 marriage is no longer stated twice.

### Fixed — Review of the Terceira change (2026-12-17)

- E-0137 (Gaspar's 1727 death) now lists P-0151 as spouse, with the reciprocal event on P-0151.
- Family Story (EN/PT): Margarida's death and the 1694 marriage are in two different books, not "the same register".
- P-0131, P-0151 and F-0076: the 33-year marriage and the witness's surnames are tagged as inferences, not [PROVEN].
- P-0131, P-0136: a stray ")" after the BPAR map link in the English profiles removed.

### Changed — Triage backlog cleared (2026-12-17)

- Triage index: 282 producer scans gain a disposition (value-gate-2026-12-17): 45 candidate-for-promotion, 76
  reviewed-lead, 95 reviewed, 38 duplicate, 12 namesake, 10 bounded-negative, 5 fan, 1 noise. `make triage-audit`
  reports 0 untriaged. Narrative in the private ledger; nothing promoted.
- record-coverage P-0016: the 1892 Aurora civil birth (candidate) recorded as a lead bearing on conflict 16.
- STATUS: backlog blocker replaced by the candidate count.

### Added — Terceira: Margarida's 1693 death and Gaspar's 1694 second marriage (2026-12-17)

- Sources PAR-0136 (São Sebastião deaths O-1642-1696 p.0080: D. Margarida, wife of Gaspar de Souto M[…]or, April
  1693) and PAR-0137 (São Sebastião marriages C-1673-1766 p.0044: Gaspar de Souto Major, widower of D. Margarida, ×
  Maria Mendes Borba, 8 February 1694), promoted on the owner's instruction of 2026-12-17 through one change set;
  evidence copies and inventory entries DOC-0173/DOC-0174 with transfer provenance.
- New events E-0151 (Margarida's death, dated to the month; the day reads 13 [uncertain], so Lacerda's 9 April is
  not supported) and E-0152 (the 1694 marriage); new person P-0151 (Maria Mendes Borba, parents named but not
  modelled, with the reason) and family F-0076.
- P-0131, P-0136 (EN/PT profiles, notes, name variants), F-0069, F-0068, PAR-0105, PAR-0100, PUB-0005 and the P-0016
  trunk-window note updated; superseded statements kept with dated brackets.
- The 1694 witness "M.el Machado Armonde" does not settle whether the 1661 Manuel (PAR-0105) is the "Alferes Manoel
  Machado Ermonde": no title, age, parents or kinship. Identity stays open.
- Family Story (EN/PT): both Terceira marriages are now from the original acts. What's new: one editorial entry.
  updates.json and entity-index.json regenerated.

### Changed — Intake of the 2026-10-13 handoff; STATUS refreshed (2026-12-03)

- Intake log: generation `8f74dcc0…` accepted. It is an echo of the 2026-10-12 re-reads, with no drift.
- Triage index: two new producer scans recorded as reviewed-lead (the 1901 Mar de Espanha electoral roll). The
  narrative is in the private ledger.
- record-coverage: P-0016 gains the electoral-roll result; P-0009's Maria Aparecida lead gains its FamilySearch
  identifiers.
- STATUS: new current objective, corrected ledger path, and two new blockers (handoff sync lag; triage backlog).
- Triage index: the 11 Itaboraí Lemos/Campello scans are recorded as candidate-for-promotion, awaiting authorisation.

### Changed — Thereza's parentage confirmed on re-verification (2026-10-12)

- After re-reading the key records on the images at the owner's request, Thereza's parent links (F-0070), her
  baptism and birth events (E-0144, E-0145) and the Secundino × Thereza partnership (F-0018) move from strong
  evidence to **confirmed**. They rest on a coherent body of primary evidence: PAR-0108, PRB-0013, PRB-0014 and
  PAR-0012.
- The profiles of P-0013, P-0038, P-0039, P-0139 and P-0140, the family story (English and Portuguese), STATUS and
  record-coverage are reworded to match.
- The notes on E-0142 ("Joanna Maria") and P-0143 (the 1839 namesake) record what the images show. Both stay open.

### Added — Thereza Fernandes de Azevedo's Portuguese family and the sibling records (2026-10-12)

- Retrieval cycle 2026-10-12, owner-authorised: 95 scans became 39 records in one `new_entity.py apply` transaction:
  - 30 Barcelos parish entries (PAR-0106–PAR-0135);
  - Manoel João Fernandes da Cruz's will and inventário, and his brother Domingos's will and estate division
    (PRB-0013–PRB-0016);
  - a FAN land record (FAN-0018);
  - four sibling civil records (CIV-0056–CIV-0059).
- New ancestors P-0139–P-0150, families F-0070–F-0075 and events E-0140–E-0150. Thereza (P-0039) now has her 1864
  Pousa baptism, Portuguese nationality and a parent family. Her parent links are strong evidence.
- Updated:
  - P-0038, P-0039 and P-0013: profiles rewritten; new name variants and a FAN reference.
  - P-0012: new citations.
  - F-0018: partnership recorded as strong evidence.
  - F-0001: Rozalina added; Aristides dated.
  - F-0006: Marfiza's husband recorded.
- Liliosa (P-0009): the Muriaé "Paz" lead is ruled out; record-coverage, STATUS, the family story (English and
  Portuguese) and the "What's new" feed are updated.

### Added — the owner's parents' birth and marriage certificates, held privately (2026-10-12)

- CIV-0052–CIV-0055 are four owner-supplied civil records of the living parents:
  - two birth certificates;
  - the marriage certificate issued on the day;
  - a later certified copy of the same marriage entry.
  Scans, full records and transcriptions are in the private repository; the public stubs are `held_privately`.
  DOC-0131–DOC-0134 are public-safe inventory entries. Applied as one `new_entity.py apply` change set.
- P-0002's and P-0003's parent links (F-0002, F-0004) are now **confirmed**, and the couple's marriage (F-0011)
  is confirmed. The grandparent links gain a citation and keep their status.
- New name forms: "Luís Carlos Igracio Armond", "Lucinéa Aparecida Muniz", "Lucinéa Aparecida Muniz Armond",
  "Antonio Igracio", "Maria Aurora Igracia". Twelve deceased relatives' profiles gain a cited entry, in English and
  Portuguese.

### Changed — the 1661 Manuel baptism's identity is recorded as open (2026-10-11)

- The intake-reference refresh found no change: the producer's intake text still matches the accepted SHA-256.
- PAR-0105, DOC-0130, F-0068, P-0136, P-0137 and P-0138 now state, by owner instruction, that whether the Manuel
  baptised in 1661 is the "Alferes Manoel Machado Ermonde" is unresolved. The baptism is not attributed to him,
  and the person notes stop a profile sync from carrying the research profiles' attribution in. Neither the
  scan's producer filename (unchanged since promotion) nor its earlier labels count as identity evidence.
- The correspondence log's 2026-10-08 BPAR entries are superseded by a dated note: both scans are now
  catalogued (PAR-0099, PAR-0105), and the archivist's label is not an identification.
- STATUS names Gaspar's 1694 marriage witnesses as the record most likely to settle the question.

### Changed — retrieval integration: verified intake, hash-keyed triage, atomic change sets (2026-10-11)

- **Instruction authority (owner decision O4).** AGENTS.md no longer pastes the producer's intake text. It points
  at the synced `INTAKE-FOR-GENEALOGY-REPO.md` and pins its SHA-256 in `research/integration/accepted-intake.json`;
  `make intake` reports any change as drift for review. The producer text governs intake procedure only, and
  producer tiers never set consumer statuses. Tests enforce it (`tests/test_instruction_authority.py`).
- **Intake (Channel A).** `make intake` (`scripts/intake.py`) snapshots the drop and verifies it against
  `SYNC-MANIFEST.json`: sizes, SHA-256, content digest, path confinement, no symlinks, and Markdown/UTF-8 only.
  It retries a torn snapshot, pins the generation by content digest, handles replays and stale generations, and
  logs each accepted generation in `research/integration/intake-log.yaml`. It never promotes anything.
  By owner decision (O10) the producer keeps its legacy manifest, so intake verifies it itself: its own hashes,
  plus the size and mtime of every live file before and after the copy. Contract v1
  (`research/integration/schemas/`) is accepted too and is ready if the owner reopens producer work.
- **Triage.** The narrative value-gate ledger moved to the private repository. The new public, hash-keyed
  `data/triage-index.yaml` (schema and validator) holds 857 entries, migrated from its 453 rows and backfilled from
  holdings; 51 rows without file identity are reported privately, none discarded. An earlier note called the
  ledger "regenerable": it is not. It records judgments, which is why it is now migrated and backed up.
- **Audits.** `triage-audit`, `drop-pages-audit` and `profiles-audit` now read the producer's scans by path, by
  SHA-256, grouped per producer record, and the pinned snapshot. They no longer read the retired drop layout, and
  under `--strict` they fail when their inputs are missing instead of printing "Nothing to check".
- **Promotion (Channel B).** `scripts/new_entity.py apply <change set>` applies drafts, replacements of live files
  (each guarded by its base SHA-256) and owner-authorised evidence copies in one transaction:
  - staged validation, failing on any new warning;
  - a journal of original bytes, exact rollback and `recover`;
  - an exclusive lock and idempotent re-runs.
  Inventory entries gain an optional `transfer` provenance block, which requires an owner authorisation reference.
- Stale producer paths in data, docs, the Makefile and .gitignore are corrected. Pages now deploys only through
  GitHub Actions, which removes the failing legacy branch build.

### Security — the public repository no longer holds living people's documents (Batch P, 2026-10-11)

- Owner decisions: the repository stays public. Exactly three people in the tree are living (P-0001–P-0003);
  everyone else is deceased. Four privacy categories are now distinct: living-person privacy, incidental private
  information about people outside the tree (the owner's spouse), source/evidence restrictions, and deceased-person
  genealogy, which is public. Canonical rules: `research/README.md`, "Living people and private material".
- The owner's birth certificate and four marriage documents (CIV-0008–0012) are **held privately**
  (`held_privately: true`): full originals and scans moved to the gitignored private store (`private/`), every
  SHA-256 verified, scans renamed to carry no names, dates or places; the tracked files are citation stubs. Their
  five inventory entries keep only public-safe fields.
- The six records whose scans are restricted to private storage (CIV-0001–0005, CIV-0013): scans moved to the
  private store, records withheld from the site; their deceased-person transcriptions stay in the repository.
- The owner's roster (REC-0001) stays in the repository: only his own birthplace and year are withheld. The living
  declarant in CIV-0003 keeps his name; his nationality, age, profession and residence are withheld. Both originals
  are kept privately.
- The full-backup GEDCOM is no longer tracked: `make export` writes it locally and, where the private store is
  present, includes the privately held originals. `test_gedcom_export` now checks the export is reproducible.
- Site and assistant: a record naming a living person no longer publishes its date; a family with a living partner
  publishes no notes; living people's full names are scrubbed from every published record and the knowledge base;
  the family story no longer names the owner's parents.
- Checks: `make check` fails when a record held privately carries a transcription, date or place, when the scan
  of a record naming a living person (or held privately) is outside the private store, when a privately held scan
  is not withheld from the site, or when a private-store file or a GEDCOM export is tracked. Private-store files are
  checksum-verified where the store is present; a missing one is then an error. `make privacy-audit` (also run by
  the pre-commit hook on every commit) checks tracked files and the built site against the private list of strings.
- Living people's identifiers, dates and the spouse's name are redacted in three session logs and one entry
  below; the originals are kept privately. A test fixture no longer uses the owner's real name. Docs and docstrings
  now say the repository is public.
- Git history still holds the earlier copies. Their cleanup is prepared but not performed (owner approval).

### Added — Margarida das Candeias Machado and her Ermonde parents (2026-10-10)

- From three newly promoted São Sebastião (Terceira) records — Margarida's 1667 baptism (PAR-0103), her 1690 marriage to Gaspar
  de Souto Maior (PAR-0104) and her brother Manuel's 1661 baptism (PAR-0105) — Margarida (P-0136) and her parents Francisco
  Ferreira de Ermonde (P-0137) and Ana Machado (P-0138) join the Terceira trunk (F-0068, F-0069, E-0138, E-0139), shown as a
  family tradition, not a proven ancestry. Her baptism writes her father "Fr.co Fer.a Ermonde" — the Ermonde form of the
  name on a held original record.

### Changed — the two Gaspars separated; Rosa Eugenia de Lemos's grandparents added; the 1879 will (2026-10-10)

- Owner decision: Gaspar Ferreira (P-0092, Vila Rica) and Gaspar de Souto Maior (new P-0131, Terceira) are two men. P-0131's
  baptism (PAR-0099, BPAR 300-dpi TIFF, 23 Dec 1657) and death (PAR-0100, São Sebastião 1727, reduced-resolution copy) are
  catalogued; P-0092's F-0062 links are rejected. Belchior, Mariana and the Terceira line (P-0123–P-0131) are no longer shown
  as the owner's ancestors: each carries a new `connection` note — a family tradition reaching him only through Simplício's
  unknown parents. Armond now counts 33 people with records from 1716 (was 41, from 1615); Everything 123.
- Four new ancestors: José Henriques de Mattos, Anna Joaquina da Conceição, José Campello de Moraes ("natural do Porto") and
  Emerenciana Maria de Jesus, Rosa's grandparents, from two Itaboraí baptisms (PAR-0101, PAR-0102), at strong-evidence; three
  more Lemos siblings; Rosa as godmother 1858–59 (FAN-0014–0016).
- Francisco José Bohrer's will is dated 27 June 1879 (registered 1888); PRB-0005 now holds all 8 pages of its certificate and
  PRB-0012 the 1890 proceedings, in which the estate went to creditors and his widow, who could not write, was exonerated.
- Simplício's 1905 Muriaé witness entry, "natural de Barbacena, commerciante", is held (FAN-0017).
- Viewer: rejected parent links no longer feed the relationship path or biographies; a person the tree does not connect shows
  "Connection to {name} — not proven" (EN/PT; help updated). Validator reads TIFF dimensions; the site build renders TIFF scans
  to JPEG. AGENTS.md carries the retrieval intake block (Part A), the synced copy winning.

### Changed — retrieval drop of 2026-10-10 (text only): corrections applied from held scans (2026-10-10)

- Lemos baptisms re-read on our own scans (PAR-0016, PAR-0030–0033): every reading the retrieval side
  disputed is confirmed — Rosa Eugenia de Lemos baptised 12 Oct 1835 (E-0049 now exact), Anna 11 Feb
  1834, Thomaz 13 Jun 1836, Polidoro 18 Mar 1838 (the August change to November was the error); the
  father is "Manoel de Lemos Pereira" where written in full; "Maria Nunes de Jesus" and the two-wives
  hypothesis were misreadings, now retired; a Capitão stood godfather twice. F-0025's union is upgraded
  to confirmed on the five legitimate-child baptisms.
- PAR-0002: the 1879 registration of Francisco José Bohrer × Rosa's justified marriage was entered in
  Itaboraí's marriage book, not Nova Friburgo's (P-0034, P-0035, E-0026 follow).
- GOV-0010 (1792 sesmaria of Marianno José Ferreira Armonde) transcribed in full, seven pages:
  "Escolástico Armonde" was a misreading of "Joze Ferreira Armonde"; the other neighbours, place,
  jurisdiction and dates corrected; the Câmara notes the land was farmed by the petitioner's father.
- Recorded as leads (images not delivered): Simplício (P-0016) witnessed a 1905 Muriaé will as "natural
  de Barbacena, commerciante"; Rosa's four grandparents named in 1821/1841 Itaboraí baptisms; the
  retrieval side's Terceira primaries, which give Gaspar's baptism as 23 Dec 1657 and his death on
  Terceira in 1727 and would make the P-0092 identification untenable (owner decision pending).
- Census citations corrected: Meia Pataca 1838 = APM MP-CX.03-DOC.18, 120 fogos; Kágado 1831 = 90 fogos.

### Fixed — review of the transcription pass (2026-10-09)

- PUB-0002 f. 56 transcribed in full: the patriarch's paternal grandparents (Belchior × Mariana) and
  maternal grandparents (Capitão Francisco Ferreira Ermonde/Armonde × Ana Machado), after a private 2008
  typescript — a lead, now recorded in P-0092, P-0016, the coverage ledger, the Story and STATUS 18 with
  the 1690 marriage image (read 2026-09-01, uncatalogued) as the record to catalogue next.
- F-0062: the documented child "Gaspar" (a 2,200-character paragraph in a name field, shown as a sibling
  and written to the GEDCOM as a name, duplicating P-0092) becomes a family note citing PUB-0005 and
  PUB-0002. E-0126 names Belchior's parents (PAR-0087) and notes the 9-or-10 January reading.
- Remnants of today's corrections: ten children (not nine) and baptism wording across P-0123, P-0125,
  P-0126, P-0127, P-0129, P-0130, STATUS and the inventory; eleven-or-twelve heirs in P-0068/P-0069;
  Grindel as Anna Maria's and Laurent's stated origin, not a stated birthplace (E-0111, P-0068, P-0069,
  PUB-0003); F-0033's resolved child count; F-0035 keeps both of PUB-0003's hedges on Catherine Wehrli's
  husband; PUB-0004/0005 reliability text matches the held originals and the strong-evidence policy.
- Validator: a baptism now bounds a birth from above (and a burial a death), so a person known by
  baptism is still checked against a parent's birth. `replaces` in the What's new feed accepts a list of
  earlier titles. Today's correction entry now also reports the transcription corrections — still one
  entry, no new notification.

### Changed — the five published works' cited pages transcribed in full, and what that corrected (2026-10-09)

- Owner directive, now in research/README.md: for a book or thesis, "full" means every line of each
  cited page. PUB-0001 (contents + ff. 151–156, the whole of section 4.6), PUB-0002 (ff. 54–55,
  150–155, 218), PUB-0003 (pp. 300–303 + three Casa Suíça entries), PUB-0004 (pp. 312–313) and PUB-0005
  (pp. 257–261) are transcribed verbatim against the page images, EN/PT at parity; `show_pages` lists the
  same pages so the reader shows what the transcription covers.
- Corrections the full text forced: E-0132 (Pedro Lourenço Machado, 1571) and E-0135 (Gaspar de
  Souto-Maior, 1657) are baptisms, not births ("b." in these books); Gaspar's 1727 death has no place
  printed, the captaincy and 1687 marriage were a cousin's, and his 1694 remarriage and 1698–1701
  baptisms on Terceira make the P-0092 identification weaker; Mariana's cross-reference is SOUTO-MAIOR
  § 1º, not § 5º; Pedro had ten children, not nine; in F-0033 a phantom "José Joaquim Borer" is removed
  (BORER III's grandson, misread), Thereza is n. 25/09/1838 and Justina n. 04/06/1827; BORER III is not
  "unrelated" (Johann Borer married Anna Maria's sister); PUB-0001's and PUB-0002's abstracts now say
  what the pages say.
- Lead restated (not modelled; recorded since 2026-08-10): Lacerda quotes the Barbacena patriarch
  Francisco Ferreira Armonde's 1751 will naming his parents Gaspar de Souto Maior and Margarida das
  Candeyas of São Sebastião, Terceira; his footnote 74 (citing an online list post) makes her the first
  wife of Vol. IX's Gaspar b.1657.

### Changed — strong evidence must rest on a record; 12 compiled conclusions are now hypotheses (2026-10-09)

- `make check` now rejects a strong-evidence conclusion whose only sources are published or authored
  narratives (a published genealogy, like a tree or a recollection, may corroborate but not carry it);
  the policy line is in research/README.md. Tests cover both sides of the rule.
- Twelve conclusions resting on PUB-0003, PUB-0004 or PUB-0005 alone are downgraded to hypothesis with
  dated notes: E-0066, E-0067, E-0111, E-0131, E-0133, E-0134, E-0135, the F-0062 and F-0065 parent
  links and the F-0065 partnership. Dates and links are kept, not deleted.
- F-0035 (Elisabetha Borer's maternity) stays strong evidence: its reasoning already rested on the
  parents' original 1782 marriage act (PAR-0029), now cited on the link.
- Profiles (P-0069, P-0072, P-0073), the Family Story, STATUS, the GEDCOM and the What's new feed follow.
  Today's correction is reworded to cover all 13 and carries `replaces`, a new optional feed field that
  stops a reworded same-day entry from notifying subscribers twice.

### Fixed — records open fully on an iPhone, and books open on the cited pages (2026-10-09)

- A book or thesis held as a whole PDF opened on its cover only: an iPhone draws just the first page of a
  PDF shown inside a page. The site build now renders the pages to show into images (pypdfium2 +
  Pillow): for PUB-0001, PUB-0002, PUB-0004 and PUB-0005 the cover or title page, then the cited pages,
  captioned with their printed numbers (PUB-0004 now shows pp. 312–313, Pedro Lourenço Machado's
  entry). The new optional `show_pages` on a file reference lists them by PDF page; a short PDF
  (GOV-0002, NWS-0001, PRB-0008) shows every page. A PDF over 40 pages without the list fails the build.
- Scans left half-drawn (PAR-0087): the files and the live server are intact, so the fault is in the
  phone. The likely cause is the service worker relaying every download — it now answers only page
  loads, and images load directly. Pages no longer sit on a white box while arriving; a failed page is
  retried once and then offers "Tap to try again"; the first three pages load at once. Not reproduced
  on a device: to be confirmed on the owner's iPhone after deploy.
- In the reader's page column, tapping a page enlarges it; tapping again fits it back.
- `tests/test_pages_site.py` builds the site once (was once per test) and checks every published
  multi-page PDF ships its page images. Mockups gain "A record from a book".

### Changed — viewer code simplified, no new features (2026-10-09)

- One `LAYERS` table in `app.js` now drives ‹ Back, Escape, the context ? and the active tab, in place
  of four hand-kept lists; help pages come from one `GUIDES` table; What's new is fetched once and
  reused; storage, focus and segmented-control helpers replace repeated code. Fixed a crash in the
  Ask AI person questions (a variable shadowed `firstName`).
- `styles.css`: the six appended phone blocks are one phone section with a single rule placing every
  page between the bars; `desktop-only` / `phone-only` classes replace per-button hiding; a `--z-*`
  stacking scale and `--field` / `--badge` colours replace raw values; dead rules (old floating
  buttons, the person page's hidden Back, unused row classes) are gone.
- Visible effects are fixes only: the family question's footer (and Install the app) no longer runs
  below the screen, the record reader's title has the full width, and help's last lines are no longer
  hidden under the tab bar. The mockup capture waits for the archive to load instead of fixed pauses, and reuses
  `isCurated` / `updateKey`. UI-STANDARDS points new screens at `LAYERS` and the shared page rule.

### Changed — E-0132 downgraded to hypothesis (2026-10-09)

- Pedro Lourenço Machado's 1571 birth (E-0132, P-0129) rests only on PUB-0004, a published genealogy,
  so it is now a hypothesis rather than strong evidence — the policy in research/README.md and the
  reasoning that downgraded E-0060. The date is unchanged; a 1571 Santa Bárbara baptism image would
  restore it. His profile already called it [COMPILED]; What's new carries a correction.

### Fixed — the share message claims only what the evidence supports (2026-10-09)

- The "back to" year (and each family card's "since" year) now counts only confirmed or
  strong-evidence events resting on an original record: Armond moves from 1571 (a birth known only from
  a published genealogy) to 1615. The message no longer says every person is "traced to original
  records" — it reads "75 people, with original records back to 1751".
- Everything counts the families' 127 people, not the archive's 130 (which include the living subject
  and parents), on the family question, its button and the message.
- The message logic moves to a tested `shareSummary()` in `branches.js`; a family with no record year
  drops the clause instead of breaking the sentence; the app name and "all four" come from the data;
  English lists use the app's British style ("Armond, Muniz and Bohrer").
- The message preview appears only where Send… exists; the link text is back to a readable colour.
- Concept mockup: the Brazilian flag has its arc, the link follows the app's order and language, stale
  styles are removed; the desktop gallery caption mentions the message. UI-STANDARDS records the rule.

### Added — a message with every shared link (2026-10-09)

- Send… on the families sheet now shares a short message with the link, in the app's language and
  built from the data — e.g. "Explore the Muniz and Bohrer families — 75 people traced to original
  records, back to 1751 — in Four Rivers, our family history." The sheet previews it; Copy link still
  copies only the link.
- Concept mockup, per review: the search shows the 12 results the app lists, in one results card with
  the switch at its top and no count line; flags are sized like the app's (one width, height from each
  flag's shape, never shrinking) and the Portuguese flag has its shield; screens 2 and 3 use the app's
  date format ("1892–", "1894–1970"); one shared flag rule uses a theme variable instead of a raw
  colour. Earlier the search rows gained their flags and dates (56f752b). The design README now says
  the concept is hand-maintained and the generated screens are the authority.

### Changed — flags and family tags aligned on the right (2026-10-09)

- Person rows (phone lists and search results) keep the name across the full width and line up the
  flag (on the name line) and the family tag (on the years line) on the right, so they read as two
  columns down a list; each line has its own space, so long names still fit on one line.
  `design/UI-STANDARDS.md` records the new rule (owner-approved); headers and What's new keep their
  tags beside the dates or in the entry's meta line.

### Added — UI & layout standards (2026-10-09)

- `design/UI-STANDARDS.md` records the viewer's rules — the phone frame, the desktop layout, theme
  variables, components, bilingual text, what needs the owner's approval, and the checks before a UI
  commit. AGENTS.md routes every viewer or mockup change to it.

### Changed — one frame for every phone screen (2026-10-09)

- Every phone screen now shares the same top bar and bottom bar. The top bar shows the logo and the
  title on a main screen, or ‹ Back once you go deeper (person view, person page, More details, a
  record, help, a surname list); its ? explains whichever screen is on top. The family question gets
  the same bar, with EN | PT beside ?. Pages open between the bars; their own ×, ? and Ask AI buttons
  give way, so More details now has ‹ Back instead of ×. Help and records keep the bottom bar.
- The families chip moves beside the search box, so the full title fits on every phone and long
  choices such as “Armond + Muniz + Bohrer” are no longer cut; the phone search placeholder is
  “Search…”, and the results list spans the whole row.
- The in-page ‹ Back / ⌂ Home pills are gone: ‹ Back is in the top bar, and Family in the bottom bar
  goes home. Help texts follow.
- Design: the concept mockup adopts the frame and adds screen 9 (More details); 36 screens recaptured.

### Changed — every help page revised against the current app (2026-10-09)

- Corrected: flags show recorded nationality, not birthplace; the story's names are not links;
  relatives on a person's page are not clickable (the help now says how to reach them on each layout);
  the phone has no robot buttons; a coloured edge on a phone row means the family, not evidence
  strength (the evidence legend is now layout-specific).
- Added: the family colours to the legend; ‘More details’, the family tag, occupations/names/notes and
  context references (FAN) to the person-page help; [CONTEXTUAL] and the place-precision tags
  ([RESOLVED], [APPROX], [UNLOCATED], [DOCUMENTED]) to the portrait help; NEW, the red number, the
  families switch and the iPhone install requirement to What's new; the families-first order to the
  story; double-click and + in the desktop tree; a new ? help page for Ask AI (what it knows, how to
  ask, telling it who you are, links, limits, where the question goes).
- One place for install steps: How to explore links to them in "How the app works".
- Design: two more screens (help on a person's page, help for Ask AI); 36 in all.

### Added — "How the app works" on the family question (2026-10-09)

- A ? beside EN | PT on "Which family are you exploring?" opens a short guide: the layout (this page,
  the top bar, the bottom bar, records behind every fact) and how to install Quatro Rios as an app —
  iPhone/iPad (Safari → Share → Add to Home Screen, Open as Web App on iOS 26+) and Android (Install app,
  not a shortcut). The reader's own platform comes first; the page notes when it is already installed.
- The install button now reads "Install the app" / "Instalar o app".
- Design mockups: the concept's logo and title lead back to the family question, and the galleries add
  the new help screens (34 screens).

### Changed — back to the start from the logo; calmer person rows (2026-10-09)

- Tapping the logo or the title reopens "Which family are you exploring?" with the current choice
  selected; that page now has an EN | PT switch at the top and, on Android, Add to Home Screen at
  the foot. The emblem menu is gone — families, help and language each have their own place.
- Person rows (phone lists and search results) put the name across the full width, the flag kept
  with the last word, and the years and family tag on a small second line.

### Added — viewer mockups in the repository; phone layout fixes (2026-10-09)

- `design/mockups/`: mobile and desktop galleries of every screen (31 screenshots from the
  privacy-filtered build), the interactive concept mockup updated to the shipped design, and
  `capture.mjs` to regenerate the screenshots (blocks the visitor counter, analytics and the AI Worker).
- Phone: a help (?) button in the header; no robot buttons above the tab bar (Ask AI lives in the bar,
  and keeps the person page underneath for person-specific suggestions); a full-width families sheet;
  long evidence tags wrap so More details no longer scrolls sideways; a tighter header on 360px phones.
- Families are grouped by side through the tree rather than a parent's sex (the public site withholds
  a living parent's sex, which had put all four families under the Armond side).
- Desktop: the search results list keeps a usable width beside the narrower toolbar search box.

### Added — follow a family branch, and a phone app layout (2026-10-09)

- **Family branches ("the four rivers"):** a viewer can follow one grandparent's branch, several,
  or everything. A first-visit question offers Everything first and pre-selected; a chip switches
  branches later and copies a share link (`#branch=…`). Search, the tree's starting person, the phone
  home screen, a surname index, What's new and the Family Story's chapter order all follow the choice.
  Membership is derived from the tree (`family-tree-viewer/branches.js`, unit-tested): 41 / 11 / 23 / 52
  people; only the three living people sit outside every branch.
- **Phone layout:** compact header with the families chip, an emblem menu (families, help, language,
  install), and a bottom tab bar — Family · What's new · Story · Ask AI — with an unread count on What's
  new (curated entries only, the notification rule) and a dot on the installed app's icon after a push.
  Person pages, the story and the assistant keep their design; the person page gets ‹ Back.
- **Fixed:** "Relationship to Private" — the owner's name is withheld on the public site, so the heading
  now reads "Relationship to the archive's owner" (PT "Parentesco com o dono do arquivo"); the assistant
  no longer suggests "How is X related to Private?". Search results no longer pick up the toolbar's
  green button style.

### Fixed — push notifications: code-review findings and Apple delivery (2026-10-09)

- **Apple delivery:** iPhone pushes failed with `{"reason":"BadWebPushTopic"}`; the Worker no
  longer sends a `Topic` header (regression-tested). Verified: a live test reached the owner's iPhone.
- **What counts as new:** a reworded or re-dated old entry is no longer re-announced; documents
  match by record id; malformed feed entries are ignored.
- **Safe retries:** each summary has an id; the Worker skips pages already sent for it, and the
  sender retries transient errors, so re-running a failed deploy never notifies twice. The live feed
  is fetched without cache, and the optional preparation step can no longer block publishing.
- **Worker:** 20 devices per call with one VAPID signature per push service (CPU limit); subscriptions
  ride in KV list metadata; a broken read no longer fails a page; invalid keys return 400 with CORS;
  devices failing with other client errors are dropped after three attempts; replaced subscriptions
  keep their language.
- **Viewer:** no duplicate buttons from overlapping renders; a failed `/health` is not cached; no
  hang if the service worker is not ready; daily re-sync of the subscription; the service worker
  handles `pushsubscriptionchange` and only reuses an app window on tap.
- Terms page and Worker README now describe exactly what is stored.

### Changed — push notifications deployed (2026-10-09)

- Deployed the `family-notify` Worker with its KV namespace and secrets, and set the GitHub
  secrets, so publishing curated What's new entries now sends a notification.
- `scripts/push_new_updates.py` sends an explicit User-Agent: Cloudflare rejects Python's default
  `Python-urllib` agent with error 1010, which would have blocked every deploy notification.

### Added — "What's new" push notifications for the installed app (2026-10-09)

- New zero-dependency Cloudflare Worker `workers/family-notify/`: stores anonymous push
  subscriptions in KV (origin-checked, real push services only) and sends Web Push messages,
  encrypted per RFC 8291 and signed with VAPID per RFC 8292; expired devices are removed, and
  it pages through subscribers to stay under the free plan's request cap.
- Viewer: an opt-in bar in the What's new panel (EN/PT), shown only when the Worker is up;
  explains the iPhone requirement (Home Screen, iOS 16.4+). The service worker shows the
  notification, and a tap opens the site on What's new (`?open=updates`).
- Deploy workflow: `scripts/push_new_updates.py` compares the live feed with the new one and
  sends ONE bilingual summary per publish, only when curated entries are new (documents only
  add a count). Skipped until the `NOTIFY_ENDPOINT` / `NOTIFY_TOKEN` secrets exist.
- Keys generated by `workers/family-notify/generate-keys.mjs` (public key in `wrangler.toml`,
  private key and token in the gitignored `_local/`). Tests: `tests/js/push-crypto.test.mjs`,
  `tests/js/push-worker.test.mjs`, `tests/test_push_new_updates.py`. Terms page updated.

### Changed — only P-0001–P-0003 are living; privacy omissions of the dead restored (2026-10-08)

- Recorded the owner's rule in `research/README.md` and `data/README.md`: only the owner and his
  parents are living; everyone else in the family tree or its records is deceased; outsiders in his
  own documents stay protected.
- Reverted the day's "possibly living" redactions and NWS-0001's site withholding; restored
  privacy omissions of deceased people from the images across 18 sources, and updated the people,
  families, Family Story and STATUS that referred to them.

### Added — `withhold_from_site` for records naming an unmodelled living person (2026-10-08)

- New optional boolean on sources and FAN references. When true, the Pages build publishes display
  metadata only (no scan, transcription or link) and the assistant knowledge base skips the record.
  `private` keeps its existing meaning. Regression test in `tests/test_pages_site.py`. Applied to
  NWS-0001, whose banns page names a presumed-living bride.

### Fixed — second review: carry-through of the day's corrections (2026-10-08)

- Antonio Zeferino's relationship, the Villa Rica misreading, NWS-0004's depositário, P-0016's custodian
  sentence, STATUS's superseded facts, F-0062's child name field, CIV-0045's title, P-0103/P-0104
  occupations and nationality, P-0106/P-0107 name forms, P-0047's 1872 hedge, P-0015's child-count
  explanation, E-0029's ARK, and the Family Story on Mariana Fagundes's parentage.

### Fixed — image audit of the 2026-09-23 batch, source corrections, correspondence log (2026-10-08)

- Re-read the 2026-09-23 batch's changes against the scans and corrected the wrong values (CIV-0026,
  CIV-0031, CIV-0016, CIV-0038, CIV-0039, CIV-0045, PAR-0063, PAR-0082, PAR-0084, GOV-0008 and the
  people and families that carry them), tagging unheld claims as [LEAD].
- Catalogued civil birth Nº 235 from the CIV-0045 scan (Antonio Ramos Klein, 1891) as a documented
  child on F-0051, with life bounds for P-0103–P-0105.
- Corrected PRB-0008's superseded parentage text, five stale coverage rows, the NWS-0004
  "father-in-law", F-0025's place, P-0064's rank and P-0103's residence; recorded new leads.
- Brought `logs/correspondence-log.md` up to date (10 entries updated, C-016–C-029 added) and
  removed a possibly-living person's name from STATUS, LOG and CHANGELOG.
- Curated "What's new" entries for the corrections and the new record; feed and GEDCOM regenerated.

### Fixed — code-review findings, Geraldo's will, and a 28-ancestor profile sync (2026-10-08)

- Fixed the review findings on the day's commits: the "couple left Meia Pataca" inference
  (reopened by an 1856 land declaration, recorded as a lead), the false "transcription lost"
  claim for Cágado (re-swept at 44 variants), the custodian text left in the Family Story's
  Open Questions, C-004's header, Juiz de Fora's Taruaçu holdings, the marriage row's status
  (`inaccessible`), the restored paid-search authorisation rule, the GOV-0013 variant list, the
  inventário conflict notes, and P-0019's unsupported 1866 claim.
- Corrected two errors introduced on 2026-09-23, both checked against the images: Geraldo Paz
  Armond left no will (CIV-0003), and Celina Bohrer died on 19 Feb 1977 as a doméstica (CIV-0015;
  `occupations`, notes, Family Story, STATUS). Four curated corrections were added to "What's
  new", and the GEDCOM export was regenerated.
- Synced `profile`/`profile_pt` for 28 ancestors from the retrieval drop's research profiles,
  with reported-only facts tagged [LEAD] and several narrative errors corrected from held
  sources.

### Changed — São Paio lead retired on P-0023; Muniz inventários recorded as located (2026-10-08)

- P-0023's profile (EN and PT) and coverage now record the AMAP São Paio hypothesis as
  retired, on the archive's bounded negative. New correspondence entry C-015.
- `located` probate rows for P-0042 (1867) and P-0084 (1819, new coverage entry) carry the
  BPARPD inventários reported by the retrieval side. The 1867 heir list's conflict with the
  held roster is preserved pending the images. C-008 and STATUS updated.

### Fixed — stale P-0016 priority and archive custodian; 2026-09-25 retrieval cycle folded in (2026-10-08)

- Withdrew the 1839 Meia Pataca map as P-0016's top ask, which the previous entry had promoted
  (that map was already read and negative). P-0016's birth and marriage `next_action`s, STATUS,
  C-013 and the Cágado session log now carry the current actions; earlier notes are marked
  superseded, not erased.
- Corrected the marriage-book custodian (Argirita parish, not the Juiz de Fora archive) in
  STATUS, record-coverage, the correspondence log (C-002, C-004, new C-014) and the Family Story
  (EN and PT).
- GOV-0013 records Projeto Compartilhar's published transcription ("Almondes") as a third reading,
  verified from the public PDF. P-0050's Beinwil baptism is `located`, with its date conflict
  preserved. R-only surname negatives are marked as such, and `research/README.md` states the
  L↔R variant rule.

### Changed — STATUS stops hand-keeping counts; P-0016's next ask has one owner (2026-10-08)

- `STATUS.md`'s repository snapshot now points to `make check` for counts instead of a hand-kept table. That table had already drifted: its "Retained evidence scans" row actually tracked the *published* count. AGENTS.md Definition of Done item 11 no longer asks for counts. Removed two STATUS sentences that pointed elsewhere or repeated what was already said.
- The 1839 Meia Pataca map request lives in P-0016's birth `next_action` (it was in three places, and the field was stale). The Cágado 1831 bounded negative's provenance moved to `logs/2026-09-25-cagado-1831-bounded-negative.md`, and the coverage note keeps only the negative and its limits. GOV-0013 now owns the caution about the drop's "Armendes" reading, and C-013 lists the 1839 map as ask (5).

### Fixed — relationship links were under-cited: sources held but never cited at the assertion (2026-09-24)

An audit found parent-child links and partner unions marked `strong-evidence` while the archive
already held sources naming both people that were not cited on the link. The repo's rule is *"cite
each source at the assertion it supports, not only in `linked_people` or prose"*, and `make check`
cannot catch a violation — a missing citation is not a broken link, so these had accumulated
silently. The viewer paints its confidence badge from the link status, so the tree was
**understating evidence it already had**.

Four agents worked disjoint family files, reading each candidate source before citing it.

| | before | after |
| --- | ---: | ---: |
| parent links `confirmed` | 46 | **67** |
| parent links `strong-evidence` | 85 | 64 |
| partner unions `confirmed` | 24 | **31** |
| partner unions `strong-evidence` | 28 | 21 |

**The upgrade rate split sharply by record era, and the reason is the finding.** Group B (parish
registers) upgraded 11 of 11; Group C (Azorean parish acts) 8 of 10; Group A (20th-century civil
records) only **2 of 14**. Twentieth-century Brazilian civil records recycle each other — `CIV-0028`
names Antenor's parents but its own averbação records that the declarant produced the 1949 marriage
certificate at the counter, so it is a copy of the source already cited, not a second witness.
`CIV-0016` and `CIV-0038` were both declared by João Gonçalves Bohrer himself. `CIV-0001` and
`CIV-0006` are two certificates of the *same* civil act, with `PAR-0012` its same-day religious
counterpart — one fact, not three proofs. Nineteenth-century parish acts from different parishes and
decades genuinely are independent witnesses. The older parts of the tree are now better evidenced
than the recent parts.

**Unions where the couple's own marriage act was held but never cited at the union** — the worst
shape of this defect: `F-0033` (PAR-0060, 1820), `F-0034` (PAR-0062, 1864) and `F-0054` (PAR-0076,
1840) each cited only the published compilation `PUB-0003` while their own parish marriage register
sat in `data/sources/parish/`. All three now cite the act, with PUB-0003 kept as corroboration.
Likewise `F-0034`'s Valentim→Vicente parentage rested on PUB-0003 while four primary records said
the same thing.

**The audit heuristic over-reached five times, each recorded as a deliberate omission in the
relationship notes** so a later audit does not re-propose them: `CIV-0002` lists Aristão but the
document is torn exactly where his father's name was; `CIV-0048` states a *different* man's
filiation; `PAR-0045` names no grandparents at all; `PAR-0006` shows a pair only as co-godparents
(superseding an existing note that wrongly called it corroboration); and `REC-0001`, an owner-supplied
roster whose own terms disclaim substituting for evidence.

**Upgrades declined on judgement, not on tooling.** Three agents independently noted the validator is
*more permissive* than the repo's written rules — it would have accepted `confirmed` on a single
source in several cases. They declined on substance: two João Rodrigues Valle links where the parents
are named but the names ("João Rodrigues", "Joanna Gonçalves") cannot be distinguished from any other
couple in the parish, and `F-0042` where only one record actually states a marriage and the rest is
one household re-attesting joint parentage. The prose standard being stricter than the code is the
safe direction, but it means the tool cannot be relied on alone.

Also fixed: `CIV-0038.linked_families` now lists F-0013 (family↔source reciprocity is unvalidated),
and an F-0034 note calling PAR-0062 a "civil marriage" — an 1864 act can only be a parish record,
since Brazil had no civil registration until 1889.

### Added — 2026-09-24 retrieval drop: Terceira óbitos, two 1831 population maps, and three corrections (2026-09-24)

Processed the drop synced 2026-09-24 (1,026 images; handoff plan
`plans/PLAN-promotion-handoff-2026-09-24.md`). Three agents worked disjoint packages with
pre-allocated IDs; document-inventory entries were routed through scratch files and merged
centrally to avoid a shared-ledger collision (both agents independently proposed DOC-0119/0120;
G1's were renumbered to DOC-0121/0122).

**New sources.** `PAR-0097` (óbito of Manuel da Ponte Cardoso, 19 Aug 1652) and `PAR-0098` (óbito of
Maria da Costa Leonardes, 27 Dec 1654), both from `TER-AH-SAOSEBASTIAO-O-1642-1696`. These upgrade
Belchior's parents from compiled-only to **primary**, and upgrade events E-0129/E-0130 from
`strong-evidence` to `confirmed`. `GOV-0012` (APM Mapa de População, Juiz de Fora 1831 — 26 PDFs,
Cx 07 Doc 04) and `GOV-0013` (Mapa de População de Santa Rita do Meia Pataca 1831, fls. 16), both
census/`context_only`. +4 sources, +29 evidence files.

**★ Mariana Fagundes's parentage: `[LEAD]` → `[PROVEN]`** — from `PAR-0086`, a record held since
22 September. It required magnification, not acquisition. The clause reads *"Mariana Fagunda filha
do [illegible] Ant.º Machado e de sua m[ulhe]r C.ta Machada"*. Mendes & Forjaz Vol. IV §6° is
thereby **confirmed at primary level, not replaced**. P-0127/P-0128 are upgraded narrowly — attested
as Mariana's parents and as a couple; their own births, deaths and parentage remain unknown.

**★ New fact: Belchior was a widower.** The right margin of that same 1650 act reads *"Melchior de
Ponte Cardo[so] viuvo [de] Barbora G[a]tta com Mariana Fagund[a]"* — a first wife no part of this
archive had recorded.

**Corrections.**
- **"Manuel da Ponte Valadão" → "Manuel da Ponte Cardoso"** (P-0125). The surname rested solely on
  `PUB-0005`; the primary baptism `PAR-0087` reads *"Manoell de Ponte"* and the 1652 óbito reads
  *"m.el de Ponte Cardozo"*. Valadão is retained as an `other` variant cited to the compilation — it
  is the compiler's headline form, derived from his mother Catarina Valadão. Propagated through
  P-0123, P-0125, P-0126, F-0063, PAR-0087, `STATUS.md` and the Family Story in both languages.
- **The handoff plan's own vicar identification was wrong** and was not adopted. It named the priest
  son "Manoel Coelho Souto Maior", taking "M.el" from the 1652 margin — but that is the *deceased
  father's* forename. Neighbouring entries read *"o Vig.º Ant.º Coelho Sotto[ma]yor"*, PAR-0089 gives
  "Antônio Coelho Sotomayor", and PUB-0005 lists one priest son, **António** (b.1619, d.1686), and no
  Manoel. He was already a `documented_children` entry on F-0063, so no duplicate was minted. The
  sonship itself is proven by two first-person attestations; the onward claim that Gaspar took the
  surname from this uncle stays `[STRONG LEAD]` — Gaspar's own baptism is illegible at 383×527.
- **Juiz de Fora 1831 totals**: 118 fogos · 586 livres · 833 captivos · 1,419 habitantes (the
  original writes "1:419"). Readings of 616, 419 or 1,449 are rejected.

**Bounded negative.** All 26 pages / 52 sheets of the Juiz de Fora map were re-swept: **no Armond in
any spelling**, no Souto Maior or Ponte Cardoso, no militia rank in the district. Recorded on P-0016
so the search is not repeated. *"Amada"* (fogo 3) is not an Armond variant. Two Toledo households
(fogos 109, 110) are recorded as `[LEAD]` on P-0056 — José Antonio de Toledo is **not** José
Cesário's father.

**Nilza's Santa Rita folio (C-013).** Entry no. 68's first two tokens read **"An.to Ferr.a"**
(António Ferreira) under magnification — correcting this archive's own earlier "Ferd[o?]". **The
surname remains unread**: a looped capital A and a terminal "-ndes" across ~60 px for eight-plus
letters, an optical limit. Armendes, Armonde and Almendes cannot be distinguished, and it is
recorded `[uncertain]` rather than resolved in the direction the research would prefer. C-013 and the
draft reply to Nilza are updated accordingly.

Inventory note: `resolution_status` on the two new government documents was corrected from
`working-copy` to `highest-authorised`, following the precedent of PAR-0094 — "working-copy" denotes
a derivative we made, not the best copy available to us.

### Rewritten — the Family Story, from the enriched portraits, in both languages (2026-09-24)

`family-tree-viewer/family-story.yaml` rebuilt section by section against the 127 rewritten
profiles: EN 37,965 → 76,685 chars, PT 40,100 → 80,331, with 27 headings at exact EN/PT parity.
Four subagents drafted one river each into scratch files; the Prologue and the three closing
sections were written centrally, since those synthesise all ten profile passes. No evidence tags
or entity IDs appear in the prose — the essay carries uncertainty in the sentence, per its own
standing convention.

Substantive narrative corrections, all of which the old text asserted more confidently than the
records allow:

- **Volta Redonda.** The old text and an intermediate draft had Juan's grandfather Geraldo ending
  his working life as a baker in the steel city. `P-0004` says otherwise: his adult working life
  was in **Irajá**, Rio's Zona Norte — "Volta Redonda was where he died, not his lifelong home".
  The real and sharper symmetry is his father **Aristão**: a district police authority in Muriaé
  by state gazette in 1931, registered *"de profissão padeiro"* at Volta Redonda by 1957. The
  line's whole fall completes inside one lifetime, in twenty-six years, opposite Antenor Muniz
  rising to a plumber's trade and the first estate in his line since 1866.
- **"Out of the Minho"** was removed from River Two's heading, the Prologue and both closing
  sections. Vicente José de Carvalho Guimarães is recorded only as *portuguez*; Minho exists in
  this archive as hypothesis. (The Minho *is* documented elsewhere in the tree — João Rodrigues
  do Valle, "natural da freguesia de São Martinho de Ruivães, Arcebispado de Braga" — so the
  reference survives where a record supports it.)
- **"Out of Switzerland and Hessen"** likewise. Every Hessen reference in `data/` is tagged
  `[LEAD]`, resting on a blog and a secondary transcription; the records say only *"na Allemanha"*.
  River Four is now "out of Switzerland and Germany".
- **River One retitled** "the Armond **and the Toledo**". The Terceira headwater reaches the
  family through Gaspar Ferreira into the Ferreira de Toledo line and only meets the Armond
  surname when Eliza married Simplício — whose own parentage remains unknown. The old framing
  credited Terceira to the Armond line directly.
- **The Fazenda da Concórdia** is no longer the ancestral seat: a 1862 purchase, undivided from
  its 1856 registration, mortgaged at 3:885$000, sold by about 1880.
- Other old-text errors dropped or fixed by the drafting agents: two Borer brothers did **not**
  marry two Wehrli sisters (Salomea married Luiz Nicolão Vilette); Jacob Bohrer was not a
  documented orphan; Gloria Lacerda died in **1960**, not 1900 (an index misparse); the
  "sixteen-years-late baptism as poverty marker" reading is better explained by Sapucaia only
  becoming a freguesia in 1871; the 1819 Lomba do Botão inventário is a Ponta Delgada **catalogue
  entry**, not a held record.

The closing sections gain two throughlines the documents earned: **office is not an asset**,
traced from Simplício's unpaid `cargo gratuito` down to Joseph Borer's undecipherable
*"fusemnistr"* village duty three rungs below; and a passage on the archive correcting itself,
naming the Houver, "9br", Moser and Concórdia errors in the text rather than burying them.

Six curated "What's new" entries added for this pass, including a visible retraction of the
withdrawn given-name claim, phrased so it names no living person.

### Retracted — P-0103's birth was never "16 October 1844"; the register reads November (2026-09-24)

The 2026-09-23 entry below records "P-0103 (Jacob Klein) birth date corrected 16 November →
16 October 1844". That correction was itself the error, and it was never applied to the data —
`PAR-0066`'s transcription, its abstract and event `E-0090` all correctly carried 16 November
throughout.

The register writes the month as **"9br"**, the standard early-modern abbreviation for
*Novembris*, not a reference to the ninth month: the series runs 7br = September, 8br = October,
9br = November, Xbr = December, inherited from the Roman year that began in March. Reading "9br"
as September or October is a well-known trap in early-modern dating.

The claim reached P-0103's `profile`/`profile_pt` during the 2026-09-24 enrichment pass, because
the coordinator passed it to the subagent as an established fact. Both are now back to
16 November, with the abbreviation explained in place so the mistake is not repeated. Nothing in
`data/events/` or `data/sources/` ever had to change.

### Retracted — P-0010's "given name is Houver" correction was wrong, and named a possibly-living person (2026-09-24)

The 2026-09-23 profile sync concluded that Antonio Engracio Filho's (P-0010) given name was proven
to be "Houver Engrácio Guimarães" from a declarant signature, and published that as a curated
"What's new" correction. It was wrong on two counts, both now undone:

- **Wrong person.** CIV-0017 is the death registration *of* P-0010. The signature belongs to the
  **declarant** — an adult son, solteiro, 32, comerciário — not to the deceased. The earlier entry
  conflated the two.
- **Not proven, and not publishable.** CIV-0017's own record still reads the informant's given name
  as "an uncertain H-initial read … possibly-living, name withheld pending a clearer image". The
  profile asserted `[PROVEN]` against its own source and disclosed a name the source deliberately
  withholds. Born c.1932, that person may well be living.

Actions: name redacted from `P-0010`'s `profile` and `profile_pt` (now describing the informant as
CIV-0017 does, tagged `[uncertain]`); the erroneous curated entry removed from `updates.yaml`;
`STATUS.md` retracted. `CHANGELOG`/`LOG` history entries are left standing as the record of what was
concluded and when — this entry supersedes them.

### Fixed — a living third party was named in P-0018's profile (2026-09-24)

`P-0018`'s profile and `profile_pt` named José Olavo Armond's 1975 intended bride and both her
parents, while the source record `NWS-0001` redacts exactly those as `[omitido — privacidade]`. She
was recorded *maior* in 1975 and is presumed living. Redacted to match the source, keeping the
detail the source itself keeps (*natural de Conselheiro Lafaiete, maior, professora*). José Olavo's
own details, including his 1975 address, are unchanged — he is deceased and NWS-0001 publishes them.

### Fixed — "What's new" feed dated records by catalogue date, not by when readers could see them (2026-09-24)

`scripts/build_updates.py` dated every document entry from the commit that first added the
file. Two consequences, both visible in the viewer's feed:

- **Records opened to the public long after cataloguing were filed under the wrong month.**
  The 24 pre-1900 parish/probate records freed in `8950e44` (2026-09-14) sat under July and
  August — dates on which no reader could open them — a month away from the milestone that
  announced them, which therefore had nothing to click through to. Entries are now dated by
  the later of the add commit and the commit that cleared `private` (`git_public_dates`).
- **Reclassified sources lost their date entirely.** `--diff-filter=A` finds nothing for a
  path created by a rename, so NWS-0001, PRB-0001, PRB-0002 (renamed out of the old flat
  `SRC-####` scheme) and PAR-0001 rendered undated at the foot of the feed. `git_add_dates`
  now follows renames, which matters because recategorising a source is a documented
  operation that moves its file between category directories.

Feed is now fully dated (0 undated entries, previously 8). `updates.yaml`: the "two dozen
oldest records" milestone moved to 2026-09-14 so it heads the 24 records it announces, and
the 2026-09-11 portraits milestone gained links to one ancestor per family line (it
previously offered the reader nothing to click).

### Added — Terceira Azorean line extended three generations (2026-09-23)

New sources: PUB-0004 (Mendes Forjaz, Genealogias da Ilha Terceira Vol.IV), PUB-0005 (Vol.IX), PAR-0086 (Santa Bárbara casamentos 1650, primary marriage act). New people: Belchior da Ponte Cardoso (P-0123) × Mariana Fagundes (P-0124, F-0062); Belchior's parents Manuel da Ponte Valadão (P-0125) × Maria da Costa Leonardes (P-0126, F-0063); Mariana's parents António Martins Fagundes (P-0127) × Catarina Machado de Faria (P-0128, F-0064); Mariana's grandparents Pedro Lourenço Machado (P-0129) × Maria Fernandes da Costa (P-0130, F-0065). Gaspar Ferreira (P-0092) linked to F-0062. Total: +8 people, +4 families, +11 events, +3 sources, +5 evidence files.

### Corrected — Jakob Borer (P-0050) baptized in Beinwil, not Erschwil (2026-09-23)

Staatsarchiv Solothurn confirmed Erschwil parish holdings searched (bounded negative). FS tree (L85Q-RY2) confirms Beinwil, Canton Solothurn. The 1825 NF marriage register's "Erswill" is a misread of "Beinwil". record-coverage updated; next action is Beinwil parish books.

### Added — S. Sebastião primary records intake + profile sync batch 2 (2026-09-23)

**Terceira S. Sebastião parish intake — 10 new primary sources (PAR-0087–0096):**
- PAR-0087: Belchior da Ponte Cardoso (P-0123) baptism 1615, S. Sebastião batismos B-1611-1687 p.0037 (2 images); upgrades E-0126 to confirmed; date reads ~9 Jan (PUB-0005 gives 10 Jan — 1-day scribal discrepancy noted)
- PAR-0088: Belchior's death 26 Jun 1687, S. Sebastião óbitos O-1642-1696 p.0068 (1 image); upgrades E-0127 to confirmed
- PAR-0089: Mariana Fagundes (P-0124) death 7 Jul 1684, O-1642-1696 p.0062 (1 image); upgrades E-0136 to confirmed
- PAR-0090–0096: Seven F-0062 children's baptisms held as primary (14 images): Maria 1651 (p.0281), Manuel 1652 (p.0287), António Coelho Souto-Maior 1654 (p.0298), Manuel 1656 (p.0313), Maria 1662 [PROBABLE — child name uncertain] (p.0352), Belchior filho 1664 (p.0365), Isabel de Souto-Maior 1666 [PROVEN with caveat on father name] (p.0379)
- Santa Bárbara casamentos pp.0097–0099 searched for Pedro × Maria 1598 marriage: **BOUNDED NEGATIVE**; noted in E-0134
- Toledo inventário: DOC-0059/DOC-0102 reorganised — 1889 audiência (fl61-p1/p2) moved to DOC-0102; DOC-0059 holds 20 pages of the 1867 inventário proper

**Profile sync batch 2 — 28 entities (2026-09-23):**
Notable corrections: P-0024 (Maria Tertuliana) death status OPEN (not PROVEN) and Rio Claro origin INFERRED (not PROVEN); P-0073 (Elisabetha Borer) death date PROVEN from NF-Catedral Óbito L1 f.82, refuting "10 December 1832" blog variant; P-0103 (Jacob Klein) birth date corrected 16 November → 16 October 1844; P-0119 (Frédéric Rutschmann) origin corrected — Bergöschingen, Klettgau, Baden-Württemberg (not Fribourg/Alsace); P-0104 (Maria Luiza Schenkel) death retracted from "before 1889" to "after 1896". Notable enrichments: P-0014 siblings (9 named), P-0037 (Maria Joanna) NF placement and sibling set, P-0054 heir-6 contest documented, P-0066/P-0067 five-child list from Paracatú (LEAD), P-0070 (Vicente Borer) major upgrade to PROVEN from primary records, P-0100 (Jacob Borer of Grindel) enriched from stub.

### Corrected/enriched — Profile sync batch, 26 entities (2026-09-23)

Parallel four-agent profile sync covering all major lines. Critical corrections:

- **P-0004 (Geraldo Paz Armond):** "left no will" corrected to "left a will" in four places (profile EN + PT); Irajá (Zona Norte, RJ) confirmed as primary adult residence; three children documented.
- **P-0010 (Antonio Engracio Filho):** Given name proven as **"Houver Engrácio Guimarães"** [PROVEN from declarant signature on held image]; siblings Teodolina and Hermogenes added.
- **P-0015 (Celina Bohrer):** Death date corrected **19 Feb → 15 Feb 1977**; occupation corrected **doméstica → costureira** (both fields, all from CIV-0015).
- **P-0028 (Valentim Martinho Bohrer) + E-0064:** Birth date corrected **14 Sep → 14 Nov 1868**. PAR-0063 reads "nascido a quatorze de Novembro" — the prior September reading was an error; PUB-0003 "14/11/1868" is confirmed by the primary record, not superseded.
- **P-0038/P-0039 (José Secundino / Thereza Azevedo):** Gloria Lacerda de Azevedo death corrected **~1900 → 9 May 1960, Niterói** [PROVEN]; Alcida Fernandes de Azevedo (CIV-0051) added as proven daughter.

Notable enrichments: P-0006 sibling set expanded (6 siblings); P-0007 naturalidade discrepancy flagged; P-0008 Muriaé appearances (1903/1917/1922); P-0009 children expanded to 6; P-0018 bride particulars from 1975 banns; P-0021/P-0022 three children confirmed; P-0029 children expanded to 7 [PROVEN]; P-0030/P-0031 two additional children (PAR-0078/0079); P-0032/P-0033 minimum 3 children (Teodolina, Hermogenes [PROVEN]); P-0036 infant daughter Isabel added; P-0042/P-0047 children roster completed at 8 surviving; P-0056 seven enslaved persons named from 1867 inventário; P-0057 "morador na Villa Rica" added; P-0092 Azorean origin section added; F-0062 Terceira Gaspar documented.

Gap noted: P-0037 (Maria Joanna da Silva Ferreira) profile not yet synced; P-0046/P-0062 identity mismatches confirmed (different people from research profiles).

### Added — APM sesmaria sources (GOV-0009/0010/0011) and PRB-0009 certidão extension (2026-09-22)

Full data intake of the 2026-09-19/22 FamilySearch retrieval drop (55 images):

- **GOV-0009** (APM SG-Cx.21-Doc.08, 7 pp, 1791): sesmaria to José Ferreira Armonde,
  Ribeirão da Barra. Northern boundary names Francisco as an adjacent (distinct) landowner —
  PRIMARY evidence Francisco ≠ José. `context_only`, linked P-0016.
- **GOV-0010** (APM SG-Cx.23-Doc.05, 7 pp, 1792/1794): sesmaria to Marianno José Ferreira
  Armonde, Borda do Campo, Barbacena. New name found: Escolástico Armonde (southern boundary).
  `context_only`, linked P-0016.
- **GOV-0011** (APM SG-Cx.65-Doc.49, 3 pp, 1805): Capitão José Ferreira Armonde complaint,
  Barbacena. Confirms rank and Barbacena residency through 1805. `context_only`, linked P-0016.
- **PRB-0009 extension** (14 new pp): certidão de herdeiros folio 181r (Oct 1881) names
  "Simplício José Ferreira Armond casado com Dona Elisa Balbina de Toledo" — most explicit
  surviving statement of the Simplício × Eliza marriage. Also names two new documented
  Toledo siblings: Cesário José de Toledo and Antonio Ladislau de Toledo (both added as
  `documented_children` on F-0026). Nov-1880 and Aug-1881 audiências transcribed.
- **Document-inventory:** DOC-0059 extended (13 new probate pages), DOC-0102 created
  (reviewed placeholder, fl186-p4), DOC-0103/0104/0105 for GOV sources.
- **P-0016 profile:** "Sources held" updated with PRB-0009 folio 181r and GOV context
  sources; documented-span corrected to c.1875–1921; Regional context adds sesmaria note.
- 6 triage-ledger LEADs logged for future sessions.

### Research — COARPE batch (55816018 + 39807751) received and value-gated (2026-09-18)

Two long-awaited COARPE/TJMG records arrived and were value-gated. Neither promotes to a
data-layer entity (both are functional-role/creditor records with no modelled participant):

- **COARPE 55816018** — Lino José Ferreira Armonde × Fortunato de Oliveira Silva, ação de
  cobrança de dívida, Rio Pomba 1841–42. Key finding: Lino commercially active in the Zona
  da Mata / Rio Pomba corridor 1834–42, the same region where Simplício (P-0016) later lived.
  Geographically consistent with the natural-son hypothesis; no child named. Filed in research
  layer; key facts noted in record-coverage.yaml P-0016 notes.
- **COARPE 39807751** — Mello & Armond × Matheus de Aquino Nogueira, carta de sentença, Mar
  de Espanha 1863. Key finding: confirms "Mello & Armond" as an active Rio de Janeiro
  commercial house trading with Mar de Espanha coffee farmers. The "Armond" partner is not
  individually named; no connection to P-0016 or Juan's direct line. Filed in research layer.

Both records received full transcription in the retrieval agent receipts. Triage ledger updated.

### Added — Bilingual profiles for the four Rutschmann/Storck 3×-great-grandparent stubs (2026-09-14)

Closed the profiles-audit "no EN profile" gap: wrote bilingual `profile`/`profile_pt` for
P-0119 (Frédéric Rutschmann), P-0120 (Jeanne Germaine Caroline), P-0121 (Jacob Storck) and
P-0122 (Anna Clara) — the 2×-great-grandparents' parents named in the 1840 Rutschmann×Storck
marriage (PAR-0076), i.e. Iris Bohrer Muniz's ancestors five generations up. Each states the
verified generational chain, the held source (PAR-0076 only), and open questions (own vital
records; Jeanne's maiden surname; Anna Clara's "Reheis" surname kept as a [LEAD]). Narrative-only.

### Changed — Opened 24 pre-1900 parish + probate records to public view (2026-09-13)

Resolving the audit's flagged owner-decision: the ~24 pre-1900 records that were
`private: true` are now `private: false` (owner confirmation — their subjects and
everyone named on those 18th–19th-century register pages are long deceased, so the
"deceased → display everything" convention applies). Flipped: PAR-0001, 0002, 0004,
0005, 0006, 0009, 0010, 0011, 0015, 0016, 0017, 0018, 0019, 0020, 0021, 0030, 0031,
0032, 0033; PRB-0005, 0006, 0008, 0009; GOV-0002 (1831 census). Their register-page
scans now ship to the public site and the records enter the "What's new" feed (dated
from their original git add). The **post-1900** records stay private — PAR-0003 (1922),
0007 (1915), 0008 (1912), 0012/0013 (1916), 0014 (1917), and GOV-0001 (1926 ID doc) —
since those can still name living descendants. **Note:** three of the newly-public
probates (PRB-0006/0008/0009, 1867/1879 inventários) name enslaved people; publishing
them follows the deceased-display convention and matches the already-public PRB-0010,
but flag if you'd prefer those handled differently.

### Fixed — Repository-wide audit: privacy hardening + evidence/degree/doc corrections (2026-09-13)

Six parallel read-only auditors swept the whole repo (markdown docs, all 122 person
portraits, all 162 source transcriptions + 13 FAN); findings were verified against the
files and fixed centrally across 61 files. `make check` green (489 entities, 75 tests).

**Privacy hardening** — redacted to `[omitido — privacidade]`, repo-wide (verified by
grep): government/financial ID numbers (GOV-0001 identity+prontuário; CIV-0025 RG+CPF+bank
account; CIV-0008 two CTPS numbers; CIV-0010 clergy registration); and possibly-living
third parties' names/addresses/phones/DOBs (NWS-0001 bride; CIV-0009/0010/0011/0012 the
living ex-spouse's PII + name; CIV-0031/0025 surviving spouses; CIV-0014/0018/0040/0026
declarants; F-0005 two surviving-spouse names; document-inventory.yaml subject-name lists).

**Evidence integrity** — removed a fabricated inheritance figure ("≈1:539$781") presented
as documented across P-0027/P-0054/P-0056 (no held source supports it); downgraded two
overclaims (P-0016 court-appointed arbitrador [PROVEN]→[LEAD]; P-0032 citizenship
[PROVEN—GOV-0008]→[INFERRED], added GOV-0008 to its Sources held).

**Relationship-degree corrections** (verified against the family_ids chain, EN+PT):
P-0042/P-0047 (great-great→great-grand re Antenor), P-0082/P-0083/P-0084 (Muniz trisavô→
bisavô / bisneto→neto), P-0038/P-0039 ("Antenor's maternal grandparents"), P-0004
(great-grandfather→grandfather), PAR-0054 (3×-great→great-grandfather re Iris), PAR-0056
(maternal great-grandparents→grandparents).

**Stale-profile resyncs** (EN+PT): P-0034 (to held PAR-0054/0055, birth 9 Jul 1832, death
1888), P-0068/P-0069 (to PAR-0060 — father F-0049/P-0100 now PROVEN, marriage PROVEN),
P-0103 (Brazilian nationality established by PAR-0066), P-0015 (PT synced to EN, PAR-0057),
P-0012 (Muniz Azorean origin now documented), P-0005 (documented occupation).

**Data/doc corrections**: João Muniz Bittencourt's baptism date reconciled 24 Oct→**24 Mar
1845** (E-0053, F-0020, STATUS, per E-0051); FAN-0004 date 1904→1900 (per its own folio);
parish transcription nits (PAR-0004/0018/0044/0051/0055/0059/0077/0082); `family-story.yaml`
"twins" claim hedged to a joint same-day baptism (EN+PT); README/data-README fixed the
invalid `reserve source` command + "kinds" list; templates' obsolete `SRC-` prefix →
`CIV-`; STATUS now records the contested 1867 heir-6 (#16) and the resolved Alcida conflict
(#17), resume date refreshed.

Flagged for the owner, not changed: ~19 pre-1900 parish + several probate `private:true`
flags (flipping could expose deliberately-withheld register-page scans — needs a decision).
Deferred minors: PRB-0008 PT-transcription parity, P-0119–P-0122 missing profile stubs,
README/viewer-README layout omissions, and a tail of name-variant/"Sources held" completeness nits.

### Resolved — Alcida Fernandes de Azevedo father-name conflict; sister catalogued (CIV-0051) (2026-09-13)

Resolved the held Alcida 1975-death conflict via a dedicated read-only investigation. The
image genuinely reads the father "Ascendino Maria de Azevedo", but the modelled father
**José Secundino de Azevedo (P-0038)** is attested three times in near-contemporary acts with
his own daughter Luiza as informant — "Secundino Maria de Azevedo" (CIV-0001 civil + PAR-0012
parish, 1916) and "José Secundino de Azevedo" (PAR-0003, 1922) — versus one 1975 reading by a
**non-relative** declarant 59 years later (with the clerk's own "digo" hesitation). Verdict:
keep P-0038; the 1975 "Ascendino" is a low-reliability variant.

- **P-0038** keeps its preferred name; "Ascendino Maria de Azevedo" added to `name_variants`
  (source CIV-0051) with the conflict explained in the notes (EN+PT) — preserved, not laundered.
- **CIV-0051** (Alcida's 1975 Mesquita death) catalogued as a **private** source (declarant, the
  ten surviving children and addresses redacted), linking the parents P-0038 × P-0039.
- **Alcida Fernandes de Azevedo** added as a documented collateral child on **F-0018** — a sister
  of the great-grandmother Luiza (P-0013), on the exact mother-name match plus the father's
  matching middle name/surname and the shared Azevedo×Muniz Bittencourt endogamy [STRONG-EVIDENCE,
  not proven]. Bilingual "What's new" entry added.

### Fixed — 2026-09-13 drop correction layer: Eunir Bohrer is male; Antonio José Bohrer flagged borderline (2026-09-13)

Applied the §5 correction layer of the 2026-09-13 handoff where it touched held entities:
- **Eunir Bohrer is male** (a brother of Iris, P-0007), not female. His held 1924 Nova
  Friburgo birth (CIV-0016) records "do sexo masculino, filho legítimo". Corrected the
  stray "granddaughter/daughter/neta/filha" descriptors in the profiles of P-0014 (his
  father), P-0030 and P-0031 (his maternal grandparents), in both EN and PT (P-0028 and
  P-0029 were already corrected in a prior wave; the F-0005 documented-child entry was
  already correct).
- **Antonio José Bohrer** (F-0014 documented child) flagged **[BORDERLINE]**: his only
  source, the 1899 A Sentinella death notice (NWS-0006), names only the father ("Joaquim
  Bohrer"), so he falls below the strict both-parents bar; retained as a documented lead,
  not asserted as strictly proven.

Other §5 items were already satisfied in the data (Mercedes' marriage already dated 1917;
Anna Muniz already on F-0007 = João Jr × Suzana; the 1914 death already attributed to
Antonio da Silva Ferreira Sr) or target only the retrieval agent's registry leads
(Julia, Hoare, Hermogenes, "Lina" Rita Brandão), which are not modelled here.

### Added — 2026-09-13 retrieval drop: 11 collateral-sibling records catalogued (Bohrer, Muniz-Azores, Guimarães) (2026-09-13)

Value-gated the 2026-09-13 sync (four parallel read-only agents opened and transcribed
every candidate image before promotion). Thirteen documented collateral children were
established from **11 new source records** (PAR-0078…PAR-0085, CIV-0048…CIV-0050), each
naming both parents; two of the eleven are **evidence-attachments** to children already
listed, not new adds:

- **Bohrer re-pulled baptisms** (closing a prior re-pull loop): **PAR-0078** Joaquim Carlos
  (1896, fl.73) + **PAR-0079** Renato (1898, fl.129) → F-0014 (Joaquim José Bohrer ×
  Lucinda); **PAR-0080** the twin sisters **Adelaide + Carolina** (b.1899, bapt.1900,
  Lumiar, fl.79-80, 2 pp) → F-0013 (Valentim × Carolina Klein). All confirmed as children
  of modelled couples — *not* the previously-rejected Vicente-Jr collateral branch.
- **Bohrer collateral:** **PAR-0081** Maria Elizabeth's 1867 baptism (upgrades the existing
  F-0034 entry from the secondary Imigrantes compilation to a primary record); **CIV-0048**
  José Maria Bocher's 1913 Bom Jardim marriage → F-0034 (Valentim signs it — corroboration);
  **PAR-0082** the infant Isabel da Silva Ferreira (1860) → F-0017.
- **Muniz (Azores):** **PAR-0083** Anna Maria (1878 marriage), **PAR-0084** Claudina (1872
  marriage; father "já defunto", corroborating Manoel's held 1866 óbito) and **PAR-0085**
  the infant Claudina (1854) → F-0020 (Manoel Muniz Byttencourt × Francisca Roza, N.S. Mãe
  de Deus, Povoação, São Miguel).
- **Guimarães:** **CIV-0049** (José, †1964 Califórnia PR) and **CIV-0050** (Sebastião, †1982
  Jacarezinho PR) — both **private** (recent deaths; declarants, spouse, children and
  addresses redacted) — attached to Maria Aurora's brothers already registered on F-0008
  (from the 1915 CIV-0007), correcting the drop's mis-stated parentage and adding their death
  dates. The mother's full name "Emmerenciana Maria de Jesus" is confirmed.

Held back, not promoted: **Maria José Bittencourt's 1943 death** (a re-sync duplicate of the
held CIV-0034); **Alcida Fernandes de Azevedo's 1975 death** (identity and mother match, but
the father reads "Ascendino Maria de Azevedo", conflicting with the modelled father José
Secundino de Azevedo — held for reconciliation); and the **contested 1867 José Cesário
partilha "heir 6"** (kept out pending owner adjudication — see STATUS/next actions).

### Added — Home-screen app icon (iOS "Add to Home Screen" + Android install) (2026-09-13)

Added a proper opaque PNG **apple-touch-icon** (180×180) so saving the site to an
iPhone home screen shows the family emblem — the gold-ringed family-tree seal with
its star — on the deep-green brand field, instead of a blank/screenshot tile (iOS
ignores the SVG favicon and needs an opaque PNG). Also added a `site.webmanifest`
with 192/512 (incl. maskable) icons for Android/Chrome install, an
`apple-mobile-web-app-title` ("Quatro Rios") for the tile label, and a
`theme-color` (#2f5d43). Source SVG kept in `assets/app-icon.svg` (not shipped).
Viewer assets only; no genealogical data touched.

### Added — Home-page visitor greeting: live flag + running count (2026-09-12)

The home page can now greet each visitor with their country flag and a running
visitor number ("Welcome — you're visiting from 🇧🇷 Brazil · you are visitor
#N"), bilingual (EN/PT). Because a static GitHub Pages site cannot hold a running
count, this is powered by a small **Cloudflare Worker + KV** (`workers/visitor-counter/`,
not part of the Pages build): the country comes from Cloudflare's edge
(`request.cf.country`) — no third-party geo-IP service — and the number from a KV
counter, with the visitor's own number remembered in `localStorage` so reloads
never re-increment it. Cookieless, country-level only, nothing identifying stored.

Front-end is gated on `VISITOR_API` in `family-tree-viewer/app.js`. The owner
deployed the Worker (`family-visitor-counter.juan-armond.workers.dev`, KV binding
`COUNTER` → `family-visitors`) and the URL is wired in, so the greeting is live
once Pages redeploys. Verified: the endpoint returns `{"country":…,"total":…}`.
Viewer + infra only; no genealogical data touched.

### Added — Cloudflare Web Analytics (cookieless visitor stats) on the public site (2026-09-12)

Added a privacy-first, cookieless analytics beacon to the viewer so the owner can
see **total visitors and their country** without cookies, consent banners, or any
personal data being stored — consistent with the project's privacy posture. A
bilingual footer line discloses it (EN/PT). The owner created the free Cloudflare
Web Analytics property (hostname `juanarmond.github.io`) and the live
`data-cf-beacon` token is wired in, so analytics is active once Pages redeploys;
total visitors + country appear in the Cloudflare dashboard (Analytics → Web
Analytics). Viewer-only (`index.html`, `i18n.js`); no data touched.

### Added — Five proven great-grandparent-siblings catalogued from the 2026-09-11 drop (2026-09-11)

Four parallel agents (one per family, disjoint ID blocks) value-gated the drop's
"great-grandparent siblings" — **opening each image and confirming both parents are named**
before promoting. Five held up and were catalogued as new sources + `documented_children`;
five were rejected because the images didn't support the manifest's "PROVEN" label:

- **CIV-0041** Ritta Muniz Bittencourt (1890 birth, Sapucaia — names both parents + all four
  grandparents) → F-0007. **CIV-0042** Ana dos Santos Ferreira (1950 óbito, private) → *updated*
  the existing "Anna" entry (same woman). **CIV-0043** Teodolina Engracia de Souza (1962 óbito,
  private) → F-0015. **CIV-0045** Maria Felomena Bohrer (1891 birth, 2 pp; both parents + four
  grandparents) → F-0013. **CIV-0047** Maria Bohrer Teixeira (2003 death, private) → F-0013.
- **Rejected (kept as leads / re-pull targets):** Alcida (1975 — father recorded "Ascendino Maria
  de Azevedo" ≠ José Secundino P-0038; mother matches → father-name conflict); Joaquim Carlos
  (1896) & Renato (1898) baptisms (wrong-folio crops); João-infant 1891 (name off-frame, = held
  CIV-0020); Adelaide+Carolina twins (image is a 1900 folio — mismatch).

Recent-death sources are `private` with declarants/surviving-children/ID numbers redacted.
CIV-0044/0046 (pre-allocated, unused) retired in the id-ledger. P-0012 profile synced EN/PT;
curated "What's new" milestone added. GEDCOM/updates/index regenerated. `make check` green.


### Fixed — Sources panel: order each group by life event (birth/baptism → marriage → death) (2026-09-11)

Within a person's **Fontes** panel, the three groups now sort by the certificate's own
life-event type — **birth/baptism → marriage → death** — in both *own records* and
*records that mention this person*, and *context records* get a defined order (probate →
government → official index → census → … → newspaper → published genealogy → collaborative
tree → family recollection). The previous logic ranked a source by the *minimum* rank of
its linked events, so a death certificate linked to a corroborating birth event — or a
baptism modelled internally as a "birth" event — mis-sorted; ranking now uses the record's
own type (`vitalFromText` on `record_type`/title), falling back to events then category.
Viewer-only (`data-loader.js`).


### Fixed — Viewer mobile: float the person-panel "?"/× while scrolling (2026-09-11)

On the full-screen mobile person page, the header (with the "?" *About this card* and the
× close) scrolled out of view. Its action cluster now floats fixed top-right while the page
scrolls — the same treatment the Story/Novidades panels use — so help and close stay reachable.


### Added — Three proven Bohrer siblings of Iris (P-0007) catalogued from the 2026-09-11 drop (2026-09-11)

Value-gated (opened + read each image) and catalogued three new held sources naming
*"filho/a de João Gonçalves Bohrer × Celina"*, then added each as a `documented_children`
entry on F-0005 so they display as Iris's siblings:

- **CIV-0038** — Senira Bohrer, 1923 Nova Friburgo civil **birth** (public). Also names both
  grandparent couples (P-0028×P-0029; P-0030×P-0031), so it is a further primary corroborating
  those direct ancestors (linked to all four).
- **CIV-0039** — Alício Borher, 2005 Volta Redonda **death** (`private`; a stated birth 26 Jul
  1924 that conflicts with Eunir's held birth act is flagged; living descendants + ID numbers
  redacted).
- **CIV-0040** — Ivanyr Borher, 1992 Barra Mansa **death** (`private`; declarant ID redacted).

Iris now shows **six** documented siblings (was three). Profiles synced EN/PT (P-0007, P-0014,
P-0015); the F-0005 roster note updated (6 of 15 named). **Not promoted** (kept as leads):
Houver Engrácio (his record — nephew Frank's óbito — proves his marriage but not his parents,
so the sibling-link stays tree-asserted); Rozalina/Agenor/Thereza/Nestor (Antenor's side);
Cinésio, Maria Adyr, Ivan (Ivan = probable duplicate of Ivanyr) — off-tool or tree-only.
GEDCOM/updates/index regenerated. `make check` green.


### Fixed — Family rosters: three source-named children promoted from prose to structured (2026-09-11)

A parallel-agent audit of the child rosters of all 36 families the recently-enriched
people belong to (the viewer builds Siblings/Children only from structured
`children` + `documented_children`) found three children that a held record names but
that lived only in profile prose — so they were not displaying. Now structured:

- **F-0017** — Antonio da Silva Ferreira Junior (CIV-0035; a third sibling of Lucinda
  P-0031, the son who declared his father's 1914 death).
- **F-0033** — José Joaquim Borer (PUB-0003; resolves the long-noted "11 vs 12
  children" / *doze filhos* gap).
- **F-0042** — Claudina (PAR-0046/0045; sister of Francisca Roza P-0047, an adult
  godmother by 1843).

The other 33 families were already complete or their extras were correctly excluded:
`[LEAD]`/`[INFERRED]`/collaborative-tree children and count-only children ("left eleven
children") were left in prose (no source names them), and possibly-living children of
recent generations (Cidalia's children, a ~1932-born Engrácio son) were not added on
privacy grounds. GEDCOM regenerated. `make check` green.


### Fixed — Review-driven corrections: PAR-0067 rank, CIV-0018 privacy, Lucinda de-duplication (2026-09-11)

Follow-up to the portrait refresh, from a PAR-0067 image re-read and a fresh-eyes QA
review of the 40 enriched profiles:

- **PAR-0067** — the rank of Heinrich Schenkel (P-0113), hedged "[Bürger?]", was
  re-read at max zoom and confirmed **"Kirchenvorsteher"** (Lutheran church warden);
  transcription (DE+PT) and reliability note corrected, P-0113/P-0107 profiles synced
  `[PROVEN — PAR-0067]`.
- **CIV-0018 privacy** — the transcription exposed a declarant's RG-issuer identity
  number ("IFP…") and home address (a possibly-living descendant, Antonio Engracio
  Neto). Both redacted (`[omitido — privacidade]`); the deceased subject's own details
  kept per policy. A repo-wide sweep confirmed no other un-redacted ID number remains.
- **Lucinda de-duplication (F-0014, P-0030, P-0031)** — "Lucinda Maria" (baptism 1908,
  PAR-0052) and "Lucinda Bohrer Moreira" (death 1996, CIV-0032) were listed as two
  daughters; identical given name, identical 26 July birthday and the same parents show
  **one woman** `[STRONG-EVIDENCE]` (the death's "1909" is informant-reported vs the
  1908 baptism). Merged the documented_children entry and both profiles (EN+PT).
- Minor precision (EN+PT): P-0047 "de Pimentel" marked `[uncertain reading]` (PAR-0046);
  P-0008 "his only office" → "the latest office documented"; P-0042 Agostinho "younger
  brother" → "documented brother" (birth order not record-stated).

GEDCOM regenerated. `make check` green (75 tests, validate clean).


### Fixed — Viewer mobile: floating "?" on phones, full-screen person page (2026-09-11)

- The floating **"?" help button now shows on mobile** (it was hidden there); the
  redundant nav-row "?" in the focus view is removed, so there is one consistent
  floating help affordance on every device (still auto-hides when a panel opens).
- The **person detail opens as a full-screen page on mobile**, not a partial
  floating bottom-sheet — matching the "next page" expectation (the portrait was
  already full-screen). Dropped the sheet's grab-handle/rounded-top treatment.


### Changed — Portraits: bilingual biographies refreshed against held evidence across all lines (2026-09-11)

Ran a repository-wide portrait sync: 93 flagged profiles reviewed by parallel agents
(one per family line, disjoint files), each enriching the YAML `profile`/`profile_pt`
from the deep research syntheses **only where a held source confirms it** — never
laundering a `[LEAD]`. 40 people updated; the rest already current. Highlights:

- **P-0067 Maria Francisca Cordeira** — origin corrected **Ouro → Itu (Ytù)** per the
  2026-09-10 re-read of PAR-0025; Leme-Prado ascent kept `[LEAD]`.
- **P-0035 Rosa Eugenia** — own death now held (PAR-0058, d. 2 Nov 1919); widowhood
  from 1888 (PAR-0055). **P-0030/P-0031** — 1884 marriage now held (PAR-0056).
- **P-0028 Valentim Martinho Bohrer** — marriage & death now `[PROVEN]` (PAR-0064/0065);
  maiden name Klein confirmed. **Toledo cluster** — superseded marriage year 1786 → 1783.
- Agents **corrected, not imported,** several research errors (a "left a will" that the
  source negates; a "born in Rio" the source places in Eugenópolis; date misreads), and
  fixed a pre-existing overclaim in P-0019 (illegible sibling name downgraded to `[LEAD]`).

Evidence discipline held throughout (EN/PT parity, tags honest, no ID/privacy leaks);
GEDCOM regenerated for the `notes` that changed. Follow-up (not in this pass): promote
newly-cited sources (e.g. PAR-0056/0058) into the relevant entities' structured
`source_ids`/`event_ids` and family `documented_children`, and reconcile a few
research-vs-source conflicts flagged by the agents.


### Added / Changed — Viewer: help in Novidades & Family Story, portrait Maps note, tidier language field (2026-09-11)

- **"?" help in the What's new (Novidades) and Family Story panels** — each opens a
  short bilingual explainer ("About what's new" / "About the family story"): what the
  panel is, how to open items, the living-people rule, and that highlighted names are
  links. One guide panel now serves five topics (`nav`/`card`/`portrait`/`updates`/
  `story`); it layers above the panel it explains (z-index raised) and no longer closes
  it. On mobile the "?" and "×" float together as one cluster so they don't overlap.
- **Portrait help now explains the Maps links** — a "Maps & 'Where to go today'" row in
  "About this portrait", covering the `[Maps]` links that open Google Maps at a place.
- **Language selector** simplified to **English / Português** (dropped "(Brasil)") and
  its field narrowed to match the shorter labels.


### Added — Viewer: navigation help & "How to explore" guide, desktop + mobile (2026-09-11)

A navigation-first help layer so family members can find their way around, on both
layouts, styled entirely with the existing design tokens (reuses the Family Story
overlay shell — centred card on desktop, full-screen sheet on mobile):

- **Persistent floating "?" button** (bottom-right on desktop — the conventional FAB
  position; auto-hidden while any modal overlay is open, via a MutationObserver on
  the panel backdrops, so it never overlaps the right-edge panels) opens the
  bilingual **"How to explore"** navigation guide. The mobile focus-view nav row
  keeps its own compact "?".
- **A "?" on the person panel and on the portrait** (each beside its × close) opens
  a page-specific explainer: **"About this card"** (Biography, Relationship,
  Overview, Events, Family, Sources, and the ⚠ uncertain-reading banner) and **"About
  this portrait"** (the evidence tags `[PROVEN]`/`[LEAD]`/…, the source codes
  `CIV-`/`PAR-`/…, what the dossier contains, and card-vs-portrait). Both layer over
  the panel they explain rather than replacing it, and one guide panel serves all
  three topics (`nav` / `card` / `portrait`) with a dynamic head, raised above the
  other panels.
  - The **Sources** row of the card help expands into the panel's three sub-groups
    (reusing the exact sub-header labels): *own records* (baptism, birth, marriage,
    death), *records that mention them* (a relative's act), *context* (electoral roll,
    probate, newspaper).
  - The portrait help decodes its notation the same way: an **evidence-tag** key
    (`[PROVEN]`/`[STRONG-EVIDENCE]`/`[INFERRED]`/`[LEAD]`/`[OPEN]`) and a **source-code**
    key (`CIV`/`PAR`/`PRB`/`GOV`/`NWS`/`PUB`/`REC`), each a one-line gloss. Kept
    balanced — a short intro plus concise rows, not a manual.
- **First-run auto-open:** the navigation guide shows once on a first visit (flagged
  in `localStorage`, key `armond-viewer-guide-seen-v1`), skipped when arriving on a
  deep link (a shared person/record). The "?" buttons always reopen it afterwards.
- **Guide content is navigation-first** and layout-aware: how to move through the
  family (tap a relative / click a card, drag+scroll on desktop), never get lost
  (Back / Home / Reset, naming the subject), jump to anyone (search), and see the
  proof (Full details → records). Plus a short **legend** for the birthplace flag,
  the evidence-tier edge colours (confirmed/strong/hypothesis), and the record badges.
- **Directional cues** on the mobile focus view: "Parents ↑" and "Children ↓".
- Fully bilingual (EN/PT parity across all nav + card guide keys); re-renders on
  language switch; Escape / backdrop / "Got it" all close it. Viewer-only — no data
  change.

### Changed — Viewer: sources panel grouped into own / mentions / context (2026-09-10)

The person detail panel's **Sources** section now heads its list with sub-group
titles — *This person's own records* → *Records that mention this person* →
*Context records* (bilingual EN/PT) — so a reader can tell a person's own
certificates from records that merely name them. The grouping reuses the existing
owner-defined FONTES ordering (no re-sort): `data-loader.js` attaches an explicit
`group` label (`own` / `mention` / `context`) to each per-person source, and
`app.js` renders a heading at each group boundary. Headings appear only when a
person's sources span more than one group, so single-group panels stay a clean,
unlabelled list. Viewer-only change (`data-loader.js`, `app.js`, `styles.css`,
`i18n.js`); no data, GEDCOM or index change.

### Added — Retrieval drop: 1840 Rutschmann×Storck marriage + the Silva-Ferreira Rio→NF arc (2026-09-10)

Value-gated and ingested a 7-image drop (all opened and read against the images):

- **PAR-0076 — 1840 Rutschmann × Storck marriage** (P-0109 × P-0110, 23 Jun 1840, NF Matriz;
  event E-0121). Names both spouses' parents → 4 new ancestors: Frédéric Rutschmann (P-0119) ×
  Jeanne Germaine Caroline (P-0120) [F-0060] and Jacob Storck (P-0121) × Anna Clara [Reheis, lead]
  (P-0122) [F-0061]. Primary-confirms the groom's Bulle/Switzerland origin and the bride's German
  birth ("na Allemanha", E-0122) — upgrading Elisabeth Storck to `nationality: German` and her
  origin from a blog lead to a record-stated fact. F-0054's marriage is now held (upgraded).
- **CIV-0035 — Antonio da Silva Ferreira's 1914 death** (P-0036): d. 19 Sep 1914 at Nova Friburgo,
  aged 88 (→ b. ~1826), "Portuguez, viuvo"; event E-0123. Falsifies the "died in Rio" hypothesis.
  Origin parish/parents still not named.
- **PAR-0077 — Lucinda's 1863 baptism** (P-0031): born **10 Aug 1862 in RIO** (Matriz de S. João
  Baptista da Lagoa, Corte), baptised 16 Mar 1863; event E-0124. **Corrects her birthplace** (E-0105)
  from Nova Friburgo to Rio, superseding the informant reading of CIV-0019 (conflict preserved).
- **CIV-0036 / CIV-0037 — 1895 & 1899 marriages of two siblings** (Octávio and Maria da Gloria da
  Silva Ferreira), added as `documented_children` on F-0017; they bracket **Maria Joanna
  Rutschmann's death** (P-0037, event E-0125: alive Dec 1895, "aqui fallecida" by Oct 1899, at NF).
- **GOV-0008 — 1898 electoral act** (São Francisco da Glória, Carangola): lists Antonio Engracio de
  Souza (P-0032) among the voters — `context_only`, corroborating his 1898 residence/civic status.

Profiles/notes for P-0109, P-0110, P-0031, P-0036 and P-0037 reconciled (EN+PT) to the new records.

### Fixed — Card birthplace line + birth events for 14 ancestors with a documented origin (2026-09-10)

Two related fixes so the card's place line honestly reflects a person's **birthplace**:

- **Viewer fix (`family-tree-viewer/app.js`, `primaryPlace`):** the card's place line no
  longer falls back to `person.events[0]`, which was showing a **marriage venue** (or a
  child's baptism where the person is only a parent) as if it were their birthplace. It now
  uses only the person's own vital place — **birth, then baptism**, then death/burial — so a
  baptism-only ancestor (e.g. João Rodrigues Valle → Ruivães; Rosa Eugenia → Itaboraí) shows
  their real birthplace, and people with only a marriage record honestly show "place unknown".
- **14 birth events (E-0103–E-0116)** for ancestors whose birthplace is **stated in a held
  record** but was never modelled as an event, each cited to that record with reciprocal
  links: Carolina Klein/P-0029, Joaquim José P-0030 & Lucinda P-0031 (Nova Friburgo, CIV-0019/
  PAR-0064); Antonio da Silva Ferreira P-0036 (Portugal, PAR-0070); the São Miguel Muniz trio
  P-0047/P-0048/P-0049 (N.S. Mãe de Deus, Povoação, PAR-0024/PAR-0037); Amaro da Silva Xavier
  P-0059 (Meia Ponte/Pirenópolis, GO, PAR-0025, conflict preserved); Anna Maria Werhly P-0069
  (Grindel, PUB-0003); Isabel Ribeiro P-0079 (Borda do Campo/Barbacena, PAR-0034); José
  Eggendorn P-0101 & Maria Freese P-0102 (Swiss parish, PAR-0073); and **Jacob Bohrer P-0050
  (Erschwil) & Catharina Moser P-0051 (Hägendorf)** from their 1825 marriage PAR-0059.
- **P-0050/P-0051 Swiss origin upgraded to primary:** PAR-0059 states their Erschwil/Hägendorf
  (Canton Solothurn) origin, so `nationality: Swiss` is now set and the stale "compilation-only,
  nationality deliberately unset" notes/profiles were reconciled (EN + PT).
- People whose birthplace is **genuinely unstated** (Conrad Schenkel, Maria Luiza Stoffel,
  Maria Luiza Schenkel, Francisco Leocádio, Ignez Francisca) correctly show "place unknown" —
  no locality inferred from a surname or a marriage venue.

### Fixed — Nationality (and viewer flag) for 6 Brazil-born ancestors (2026-09-10)

The viewer draws its country flag from a person's `nationality`, not their birthplace,
so people with a known Brazilian birthplace but no `nationality` field (e.g. Rosa
Eugenia de Lemos, born Itaboraí) displayed a place but no flag. Audited every deceased
person with a placed birth/baptism event: 6 lacked a nationality and all 6 were born in
Brazil, so set `nationality: Brazilian` (jus soli) on P-0035, P-0041, P-0045, P-0046,
P-0071 and P-0103. Every person whose birthplace is known now carries a nationality/flag;
foreign-born ancestors whose nationality is deliberately unset (a contested or
not-yet-primary origin, noted on the entity) are left as-is by design.

### Added — Birth events for 5 ancestors whose birthplace was recorded but not shown (2026-09-10)

A death (or origin) record often *states* the deceased's birthplace, but the viewer
derives birthplace from a person's own birth-or-baptism event, so people with only a
death record showed an empty birthplace. Audited all 29 death-event subjects: 24
already displayed (the viewer falls back to a baptism event, `data-loader.js`), and 5
had no origin event at all. Created a birth event for each, sourced from the record
that states the origin, with reciprocal `event_ids` / `linked_events` links:

- **E-0098 P-0109** João José Rocheman — Bulle, Cantão de Fribourg, Switzerland; b. ~30 Aug
  1800 (calculated from age 59y10m22d at death), from his 1860 death PAR-0071.
- **E-0099 P-0023** Vicente José de Carvalho Guimarães — country-level **Portugal only**
  (CIV-0007 states the nationality "portuguez", not a locality; the freguesia/concelho stays
  the open question); date unknown.
- **E-0100 P-0009** Liliosa Paz Armond — Eugenópolis, MG (PL-0002; "nascida aqui", CIV-0002);
  date unknown.
- **E-0101 P-0027** Mathilde Maria de Jesus — Barbacena, MG (from her 1810 marriage PAR-0023,
  with the noted spouse-vs-parents grammatical caveat); date left unknown (the ~1795 baptism is
  a secondary Themudo lead, not held).
- **E-0102 P-0063** António Ladislão de Toledo — Minas Gerais, state-level (CIV-0024 "natural
  d'este Estado"); b. c.1834–1839 (age ~70 "presumíveis").

All five are `status: strong-evidence` (informant-reported origin, indirect for the birth
fact); none invents a locality the record does not state.

### Added — GEDCOM in-step test + pre-commit gate: every structural rule now runs automatically (2026-09-10)

- **GEDCOM in-step test** (`tests/test_gedcom_export.py`): `make check` now fails if
  `export/armond-family-history.ged` drifts from `data/` (compared ignoring only the
  export-date header lines). Every committed derived artefact — entity-index, updates
  feed, GEDCOM — is now in-step-tested, closing the "forgot to regenerate" failure mode.
- **Committed pre-commit hook** (`.githooks/pre-commit` + `make install-hooks`): runs
  `make check` automatically on any commit touching `data/`, `scripts/`, `schemas/`,
  `tests/`, the Makefile, the viewer or `export/`, so the enforced structural rules
  cannot be committed broken. Installed alongside the Git LFS hooks without clobbering
  them; bypass a single commit with `git commit --no-verify`.
- With CI (`.github/workflows/check.yml`, already running `make check` on push + PR) and
  the local hook, the structural rules run **before every commit and on every push** —
  not only when someone remembers. Test count 74 → 75.

### Added — Mechanical enforcement of link reciprocity and the updates feed (2026-09-10)

Turned two Definition-of-Done rules from "remember to do it" into build gates, so
`make check` fails instead of silently drifting.

- **Link-reciprocity validator** (`scripts/validate_data.py:validate_link_reciprocity`):
  `make check` now errors on any one-sided `person↔family`, `person↔event` or
  `event↔source` link — the connectivity the completion protocol required but nothing
  enforced. Enabling it immediately surfaced two pre-existing latent defects, now fixed:
  `PAR-0051.linked_events` was missing E-0048 (Manoel Muniz's birth), and E-0026
  (Francisco José × Rosa marriage) did not cite PUB-0003 back. Locked in by three unit
  tests in `tests/test_validate_data.py`.
- **Updates-feed completeness test** (`tests/test_updates_feed.py`): fails when a public
  source is catalogued but absent from `family-tree-viewer/updates.json` — the exact
  staleness that had let the wave 4b baptisms miss the feed. Test count 70 → 74.
- `AGENTS.md` connectivity section updated to say reciprocity symmetry is now enforced.

### Changed — Completion protocol rewritten as a checkable Definition of Done (2026-09-10)

- `AGENTS.md` "Completion protocol" is now an ordered, grouped Definition of Done
  (Data → Connectivity → Narrative/bilingual sync → Derived artefacts → Validation →
  Provenance) so no downstream artefact is missed before finishing. Adds the items
  that had been drifting silently: profile/`profile_pt` sync for every person whose
  evidence changed, relationship/degree labels traced from `family_ids` (not copied
  from abstracts), `family-story.yaml` (EN+PT) updates, the `make updates` feed, and
  a "zero warnings, not just passing tests" gate.

### Fixed — Four-audit correctness remediation of the Bohrer haul (2026-09-10)

Ran four read-only audits (profile correctness ×2, missed retrieval work, link
reciprocity) over the waves 2–4 djoaovi output and remediated every real finding
centrally. Reciprocity was clean (0 gaps); no catalogued record was missed.

- **Generation degrees corrected repo-wide (relative to Iris Bohrer Muniz).** Eight
  source abstracts (PAR-0059/0066/0067/0068/0069/0071/0072/0073) and eight profiles
  (P-0103–P-0108, P-0113/P-0114) carried inflated "Nth-great-grandparent" labels
  computed inconsistently. Corrected against the traced descent: Jacob Klein (P-0103)
  / Maria Luiza Schenkel (P-0104) are Iris's **great-grandparents**; the Klein/Schenkel/
  Stoffel and Rutschmann/Silva and Eggendorn couples are her **great-great-grandparents**;
  Heinrich Schenkel / Joseph Stoffel her **3×-great-grandparents**.
- **P-0029 Carolina** resynced: her maiden name **Klein** is now primary-confirmed by her
  1890 marriage (PAR-0064), superseding the old "unverified blog lead" framing; added the
  `Carolina Klein` name-variant, her parents (Jacob Klein × Maria Luiza Schenkel), ~1873 NF
  birth and Lutheran→Catholic conversion.
- **P-0028 Valentim** resynced: birth corrected to **~14 September 1868** (PAR-0063,
  superseding the impossible PUB-0003 "14 Nov"); baptism/marriage/death (PAR-0063/0064/0065)
  now reflected in name-variants, notes, open-questions and sources-held.
- **P-0014 João Gonçalves**: folded the Raibert-index baptism LEAD (São José do Ribeirão,
  Livro 4 f.66v, 1894) with its next-action, correcting the "likely NF Catedral" guess.
- **P-0050 Jacob Borer**: death hypothesis corrected — the NF óbito bounded-negative
  (gap-free 1832–1853, absent; son b.1840) positively excludes "d.1843 at NF"; he died
  **outside Nova Friburgo** (Macaé/Bom Jardim drift).
- **Lead-laundering / over-tag fixes:** hedged Elisabeth Storck's German/Hessen origin
  (P-0110/P-0109, a blog LEAD) out of [PROVEN] lines; relabelled P-0109's calculated
  30 Aug 1800 birth [INFERRED]; corrected P-0112's surname reasoning to match PAR-0070;
  fixed P-0103's note month (Nov), P-0106's "reads differently" claim, P-0107's E-0092
  mis-attribution, P-0096/P-0097 "paternal"→"maternal" line, and a quote-fidelity slip.
- **P-0115** disambiguated from his same-named son P-0101 (`preferred_name` → "José
  Eggendorn Sr"; removed an unsourced name-variant), clearing a duplicate-identity warning.
- **Family Story (family-story.yaml, EN + PT)** brought into step: Valentim's birth
  (Sep 1868), "Carolina Klein" (not "Schuenck Klein"), João Gonçalves's ~1894 São José do
  Ribeirão baptism.
- **updates.json** feed refreshed (previously missing the wave 4b baptisms).

### Added — Bilingual profiles for 23 Bohrer/Swiss deep ancestors (2026-09-10)

- Added `profile` (English) and `profile_pt` (Portuguese) narrative fields to the 23 deep
  Swiss/German ancestors created in the djoaovi haul waves 2–4 (P-0096–P-0118), which the
  `profiles-audit` flagged as having no viewer narrative. Authored via four parallel subagents on
  disjoint file sets, then validated and committed centrally.
- Each profile asserts only facts a held source states (`[PROVEN]`), with informant-reported
  parentage as `[STRONG-EVIDENCE]`, reasoned context as `[INFERRED/CONTEXTUAL]`, unconfirmed
  blog/collaborative-tree material as `[LEAD]`, and unknowns as `[OPEN]`. Divergent research-profile
  readings were rejected against the catalogued sources (e.g. the mother's surname "Dürr" vs. the
  record's "[Neis — uncertain]"; a blog "Justino Ferreira" vs. the record's "Justino da Silva"),
  and candidate research profiles that proved to be different individuals were not used.
- No structured genealogical data changed (relationships, events and sources are untouched); the
  GEDCOM export is unaffected (the exporter does not include the narrative `profile` field).

### Added — Bohrer djoaovi haul, wave 4b: collateral 1902 baptisms + Heureux-Voyage blog lead (2026-09-10)

- **PAR-0074** Valentim Luciano Bohrer's 1902 baptism (b. 14 May 1902, son of Valentim Martinho
  Bohrer × Carolina Klein) → documented child on **F-0013** (a sibling of the direct ancestor João
  Gonçalves Bohrer, P-0014); and **PAR-0075** Etelvina Bohrer's 1902 baptism (b. 16 May 1900,
  daughter of Joaquim José Bohrer × Lucinda Ferreira da Silva) → documented child on **F-0014** (a
  sibling of Celina Bohrer, P-0015).
- The mislabeled "adelaide-carolina-twins-1899" image identified as a 1900 São Pedro page (no
  twins); its Vicente Bohrer Junior × Hortencia Heckdorn children (João Pedro, Maria Yzaura) are a
  collateral leaf left unmodelled (noted in the triage ledger and PAR-0074).
- The "Heureux Voyage" image is a Raibert genealogy **blog** screenshot — a collaborative lead,
  never evidence; its detail corroborating the primary PAR-0073 was folded, clearly hedged as
  [LEAD], into the P-0115/P-0116/P-0118 notes (Heggendorn Sr/Lutz birth-death dates, the 1819
  Heureux-Voyage arrival, and P-0118's possible surname "Hartmann Storck").
- make check green (70 tests; 136 sources / 198 evidence scans); GEDCOM re-exported. The djoaovi
  Bohrer haul is now fully triaged.

### Added — Bohrer djoaovi haul, wave 4a: Eggendorn line extension (2026-09-10)

- **PAR-0072** Maria Thecla Regina Eggendorn's own 1844/45 Nova Friburgo baptism (E-0096) — **born
  23 September 1844** (baptised 2 June 1845), which **confirms her full given names "Maria Thecla
  Regina" and corrects the blog/collaborative-tree "23 November 1844" to September** — and
  **PAR-0073** her parents' 1829 marriage (José Eggendorn × Anna Maria Frees, E-0097). Both upgrade
  F-0050 to confirmed.
- **Four new deeper ancestors** (P-0115–P-0118) with parentage families F-0058/F-0059: José
  Eggendorn's parents †José Eggendorn Sr × Maria Lutz (of São Lucas, Cantão de Soleure/Solothurn)
  and Anna Maria Frees's parents Jacob Frees × Anna Maria (maiden surname unrecorded).
- P-0071's profile + notes (EN+PT) rewritten from "name/date are blog-only, unconfirmed" to the
  proven baptism; P-0101/P-0102 notes completed (parents now modelled). make check green (70 tests;
  118 people / 59 families / 94 events / 134 sources); GEDCOM re-exported.

### Added — Bohrer djoaovi haul, wave 3: Iris's maternal Rutschmann/Silva line + Klein/Schenkel/Stoffel Swiss ancestors (2026-09-09)

- Six primary Nova Friburgo records catalogued (all read and verified against the image, not from
  the retrieval leads): **PAR-0066** Jacob Klein Lutheran baptism 1844/45 (E-0090; born 16 Nov 1844,
  bapt 4 Mar 1845 — the "9br" corrects the lead's October), **PAR-0067** Conrad Schenkel × Louisa
  Stoffel marriage 1847 (E-0091), **PAR-0068** Jakob Klein × Maria Luisa Schenkel marriage 1872
  (E-0092; names both parent couples, **upgrades F-0051 to confirmed**), **PAR-0069** Maria Joanna
  Rutschmann baptism 1841/42 (E-0093; born 2 May 1841), **PAR-0070** Antonio da Silva Ferreira ×
  Maria Joanna Rocheman marriage 1859 (E-0094; **upgrades F-0017 to confirmed**), **PAR-0071** João
  José Rocheman death 1860 (E-0095; aged 59y10m22d → born ~30 Aug 1800, natural de Bulle, Fribourg).
- **Twelve new ancestors** (P-0103 already existed; P-0105–P-0114) with parentage families
  F-0052–F-0057: Jacob Klein's parents (Johannes Klein × Anna Margaretha née [Neis—uncertain]),
  Maria Luisa Schenkel's parents (Conrad Schenkel × Maria Luiza Stoffel), Maria Joanna Rutschmann's
  parents (João José Rocheman *of Bulle, Switzerland* × Elisabeth Storck), Antonio da Silva
  Ferreira's parents (Justino da Silva × Maria Angelica, *Portugal*), and the two named fathers
  Heinrich Schenkel and the Swiss colonist Joseph Stoffel (father-only nodes).
- **Antonio da Silva Ferreira (P-0036) confirmed Portuguese** and **Maria Joanna (P-0037) confirmed
  Brazilian-born of a Swiss father** — nationalities read from the marriage/baptism records, not the
  surname; both profiles (EN+PT) rewritten from stale "single-record/leads-not-adopted" to the
  proven marriage, origin and parentage.
- Ancestor-gap audit clean (P-0109's parentage deliberately open, noted); make check green (70
  tests); feed at 76 entries; GEDCOM re-exported (5142 lines). Wave 4 queued (Maria Thecla baptism,
  Eggendorn–Frees marriage, collateral baptisms, whole-page arrival ledgers).

### Added — Bohrer djoaovi haul, wave 2: Iris's paternal Borer chain + 9 deep Swiss ancestors (2026-09-09)

- Seven primary Nova Friburgo parish records for Iris's paternal Borer line (previously
  PUB-0003 strong-evidence): **PAR-0059** Jacob Bohrer × Catharina Moser marriage 1825 (names
  their Erschwil/Hägendorf parents), **PAR-0060** Laurent Borer × Anna Maria Wehrli 1820 (both
  of Grindel; upgrades E-0061), **PAR-0061** Vicente Borer baptism 1828 (E-0062), **PAR-0062**
  Vicente × Maria Eggendorn 1864 (E-0063; names her Eggendorn parents), **PAR-0063** Valentim
  Martinho baptism 1868 — **corrects his birth event E-0064 from an impossible 14 Nov to ~14 Sep
  1868** — **PAR-0064** Valentim × Carolina Klein 1890 (E-0088; names her Klein parents),
  **PAR-0065** Valentim's 1948 death (E-0089, excludes an 1893 namesake).
- **Nine new deeper-generation Swiss ancestors** modelled (P-0096–P-0104) with parentage
  families F-0047–F-0051: Jacob Bohrer's parents (João Bohrer × Barbara Probst, Erschwil), Moser's
  parents (José Moser × Maria Weiss, Hägendorf), Laurent's father (Jacob Borer *of Grindel* —
  kept distinct from the Erschwil Jacob), Maria Thecla's parents (José Eggendorn × Maria Freese),
  and Carolina's parents (Jacob Klein × Maria Luiza Schenkel). F-0033/F-0034/F-0024 parentages
  upgraded to primary; full event + family_ids reciprocity.
- The ancestor-gap audit dropped 9 → 7 (Laurent Borer and Maria Thecla now have parentage). Feed
  at 70 entries; make check green (70 tests); GEDCOM re-exported (4917 lines). Waves 3–4 queued.

### Added — Bohrer djoaovi haul, wave 1: Iris's direct maternal branch upgraded to primary (2026-09-09)

- Five primary Nova Friburgo parish records catalogued for Iris Bohrer Muniz's direct maternal
  line (previously modelled only at strong-evidence from the PUB-0003 published genealogy):
  **PAR-0054** Francisco José Bohrer's 1832 baptism (b. 9 Jul 1832, E-0083), **PAR-0055** his 1888
  death (E-0084), **PAR-0056** the 1884 Joaquim José Bohrer × Lucinda Rutschmann/Silva Ferreira
  marriage (E-0085, names both parent couples), **PAR-0057** **Celina Bohrer's 1899 baptism** — she
  is Iris's mother, born **13 May 1899** (corrects her birth event E-0022 from ~1900 to confirmed) —
  and **PAR-0058** Roza Eugenia de Lemos's 1919 death (E-0086).
- F-0014 (Celina's parentage) and F-0016 (Joaquim's) upgraded secondary→primary; Laura Maria Bohrer
  recorded as a documented_child (F-0016); Rosa Eugenia's 1919 parent-name "Pereira" divergence from
  her 1835 baptism preserved on F-0025. Celina's profile corrected (EN + PT).
- Verified via 4 parallel transcription subagents against the images — which caught **3 mislabeled
  images** the retrieval manifest had wrong (a Borel page, a Bohrer-less page, and a twinless 1900
  page); those are NOT promoted. What's new feed regenerated (63 entries); make check green (70
  tests); GEDCOM re-exported. Waves 2–4 (the Borer chain, deep Swiss ancestors, collateral) queued.

### Added — Two Nova Friburgo Bohrer baptisms (1908, 1910); Raibert provenance confirmed (2026-09-09)

- **PAR-0052** — 1908 Nova Friburgo baptisms of **Maria Clara Bohrer** (daughter of Valentim
  Martinho Bohrer P-0028 × Carolina Klein P-0029) and **Lucinda Maria Bohrer** (daughter of
  Joaquim José Bohrer P-0030 × Lucinda Ferreira P-0031) — recorded as documented_children on
  F-0013 and F-0014 (siblings of João Gonçalves Bohrer P-0014 and of Celina Bohrer P-0015).
  **PAR-0053** — 1910 baptism of **Durval Baptista Bohrer** (son of P-0028 × P-0029),
  documented_child on F-0013. Both are primary parish register images (Fundação D. João VI /
  djoaovi), **flagged on arrival by `make triage-audit`** and catalogued per the
  attach-every-record rule.
- Logged correspondence **C-009** (César Raibert): confirms the GOV-0007 provenance chain
  (Arquivo Nacional Rio original → Fundação D. João VI → djoaovi, best online resolution),
  **resolving GOV-0007's "archival original not verified" caveat**; the arrival-ledger hunt is
  closed.
- The What's new feed regenerated automatically to 58 entries (the two baptisms auto-included).
  make check green (70 tests); GEDCOM re-exported.

### Added — GOV-0007: Nova Friburgo settler register catalogued (reversing the 2026-09-08 "not catalogued" call) (2026-09-09)

- **GOV-0007** — a Nova Friburgo Swiss-colony settler register (Heureux Voyage arrivals,
  c.1819–1820; Fundação D. João VI digitisation delivered via the Raibert blog), catalogued
  as two register openings. It names **Laurent Borer (P-0068**, "Laurent Bocher, [18]") and,
  on the Casa/Lote 70/56 opening, **Jacob Bohrer (P-0050**, "Jacques Bocher, [17]") — the two
  distinct Nova Friburgo Borer lines. Linked to both and cited in each profile.
- This **supersedes** the previous cycle's decision to keep these two images corroborative-
  only: per the owner's standing preference to *attach every record image naming a modelled
  person*, they are a primary register image (not a tree-claim), so they are catalogued with
  an honest provenance caveat (blog-delivered, archival original not independently verified).
- The roster ages are recorded as **preserved discrepancies, not adopted**: Laurent b. 27 Feb
  1797 (PUB-0003) vs age 18 (~1802) = ~5 years; Jacob b. c.1801 vs age 17 (~1803) = ~2 years.
  The held birth years stand; the register does not, by itself, prove any filiation, and the
  two Borer lines are kept distinct.
- GOV-0007's transcription was completed to a **full row-by-row roster** of both register
  openings (previously partial), with faithful `[uncertain]`/`[illegible]` markers — the
  low-resolution scan limits the non-key rows, noted in the reliability.
- **New advisory tool `make triage-audit`** (`scripts/triage_audit.py`): flags drop images
  synced since the last commit that are neither catalogued (by sha256) nor resolved in the
  triage ledger — closing the gap that let these two single-image registers be soft-skipped as
  "corroborative". Scoped to new arrivals to stay low-noise; local-only, advisory, exits 0
  unless `--strict`. make check green (70 tests); index rebuilt; GEDCOM re-exported.

### Changed — Value-gate of the 2026-09-08 drop: corroborative settler registers + BPARPD reply logged (2026-09-08)

- Logged correspondence **C-008** (BPARPD Ponta Delgada, 2026-08-11 reply): confirms the
  held 1842 Manoel×Francisca marriage and the 1819 grandparent marriage of the Muniz São
  Miguel line, and records the **void** of the earlier "Bulhões = Manoel's parents" misread
  (a witness, not a parent — no node existed to retract). Paid copies declined.
- Value-gated the two 1820 Nova Friburgo settler registers (Heureux Voyage; Fundação D.
  João VI via the Raibert blog) naming Laurent Borer (P-0068) and Jacob Borer as
  **corroborative only** — the immigration is already PROVEN (PUB-0003 + the 1888 will), and
  the arrival ages restate the known ~2-year birth-year discrepancy. Not catalogued (matches
  the Grindel-register precedent). No structured-data change; make check green (70 tests).

### Added — All four grandparents' deaths + collateral corroboration from the 2026-09-07 drop (2026-09-07)

- **Three grandparent death certificates promoted** (owner-supplied civil certidões, Volta
  Redonda). **CIV-0027** — Cidalia Engracio Armond (P-0005), d. 17 Apr 2023, aged 92,
  "costureira aposentada": upgrades her death event **E-0079 from hypothesis → confirmed**
  (the certificate the owner said he would supply). **CIV-0028** — Antenor Muniz (P-0006),
  d. 17 Oct 2014, aged 90: new death event **E-0081**. **CIV-0029** — Iris Bohrer Muniz
  (P-0007), d. 13 Jul 2021, aged 92: new death event **E-0082**. All three name and
  re-attest their parents.
- **Profile correction (P-0006 Antenor):** his death certificate records his profession as
  **bombeiro hidráulico** (plumber) resident in **Volta Redonda**, superseding the earlier
  [INFERRED] "the son who kept farming / did not urbanize" narrative — he urbanized into the
  CSN steel city. Profile rewritten (EN + PT); added the occupation and the "bens a
  inventariar" inventário lead.
- **Four collateral death certificates promoted as corroborating primaries + documented
  children:** **CIV-0031** Ercy/Hercy Bohrer (d.1972) → F-0005 (Iris's brother); **CIV-0032**
  Lucinda Bohrer Moreira (d.1996) → F-0014 (Celina's sister / Iris's maternal aunt);
  **CIV-0033** João José de Carvalho Guimarães (d.1992) → upgrades his F-0008 entry
  (Cidalia's maternal uncle); **CIV-0034** Maria José Bittencourt (d.1943 RJ, *natural de
  Portugal*) → F-0020 (probable further daughter of Manoel Muniz Bytancourt × Francisca
  Roza; identity vs the 1851 "Maria Muniz Bitancourt" left open).
- **Duplicate caught, not re-added:** the drop's Deocleciano×Luiza 1916 marriage images are
  byte-identical (sha256) to the already-held **CIV-0006** (inteiro teor) and **CIV-0001**
  (short-form) — the marriage was already fully catalogued; CIV-0030 reserved-then-retired.
- **Viewer ordering fix (app.js):** removed a `sourceBucket` re-sort that overrode the
  data-loader's owner-defined FONTES source order, which had let a certificate that merely
  *mentions* a person (e.g. a child's record) outrank that person's own vital records. The
  detail-panel source list now renders in the intended own-records → mentions → context order.
- Privacy: government identity numbers (CPF/RG) and the living declarant's identifiers are
  withheld from all transcriptions (kept only in the private evidence scans); living children
  are counted, not named. Two of Cidalia's first-cousin death certs (João Carvalho Filho,
  José Carlos Valente, both 1998) were transcribed but held unpromoted, per the direct-line
  scope. make check green (70 tests); GEDCOM re-exported.

### Changed — Value-gate of the 2026-09-04 drop: titled-trunk leads + a COARPE reply correction (2026-09-05)

- **2026-09-04 retrieval drop value-gated — nothing promoted (all titled Barão-de-Pitanguy collateral, no direct-line filiation).** (1) 1896 Soledade (Mar de Espanha) **escritura de compra e venda** — Adalberto Ferreira Armonde + wife Marinha Barboza Armonde sell inherited Barboza-land shares to her father Tenente Alexandrino Gonçalves Barboza; a 5-pp extract from COARPE 39805062 (165-pp Thereza Carolina Barboza inventário, read whole). (2) c.1888 BN Hemeroteca newspaper page naming Adalberto. (3) the older `ft_…3QHK-PQ7M-XW1N` **1860 Rio Pomba procuração** of the deceased Antônio José Ferreira Armonde (Conde de Prados testamenteiro) — names no filiation but corroborates Antônio José as the prime natural-father candidate for Simplício (P-0016). All three recorded as leads in the triage ledger; no source catalogued, no node minted.
- **COARPE correction:** the proc. **39808871** "não existem registros" reply (C-006) is a **wrong-office negative, not a bounded-negative** — 39808871 was indexed at COARPE **Muriaé** but the negative came from the **Mar de Espanha** office. The Manoel Ignácio Ferreira Armond × Constança lead **stays open** (verify/re-submit at Muriaé). Corrected in `logs/correspondence-log.md` (C-006) and `data/record-coverage.yaml` (P-0016). make check green (70 tests); `make drop-pages-audit` reports no missing pages.

### Added — Follow-up intake + accuracy pass from the 2026-09-02 drop (2026-09-03)

- **CIV-0026** — 1961 Rio de Janeiro civil death of **Hermogenes Engracio de Souza**, a further (collateral) child of Antonio Engracio de Souza (P-0032) × Luzia Pinheiro da Conceição (P-0033) and a second independent primary confirming that couple's names. Added as a documented_child on F-0015 (his three adult daughters are unnamed/possibly-living, not modelled).
- **PAR-0051 + E-0080** — the 1822 parish **baptism of Manoel Muniz Bytancourt (P-0042)** at N. Sra. Mãe de Deus (Povoação, São Miguel): a primary record that fixes his birth (**12 June 1822**, baptised 17 June; previously inferred "about 1820") and confirms his parentage (F-0023 P-0042 edges upgraded strong-evidence → confirmed).
- Accuracy corrections from image re-reads: **PAR-0018** Joaquim José × Rita marriage year re-read **c.1786 → 1783** (max-zoom, medium-high; propagated across the 10 files that carried the c.1786 hedge); **PAR-0022 / E-0051** João Jr's baptism month **"illegible" → 24 March 1845**, and his co-baptised brother **Manoel** recognised as source-attested (named in the record), twinning [INFERRED] from the shared birth date; **CIV-0017** informant misread **"Werner" corrected** to a hedged un-named form (initial is a cursive H; a possibly-living son). CIV-0015 (Celina) re-read confirmed the held reads (19 Feb / blastoma gástrico / doméstica) are faithful.
- Deferred: **Ladisláo's PRB-0009 enslaved-people roster** — the held folios stop just before the avaliação (the appraisal folio is not held), so the names stay deferred pending retrieval (unlike the José Cesário PRB-0008, which had its held avaliação). make check green.


### Added — José Cesário 1867 inventário: full avaliação + register of 10 enslaved people (2026-09-02)

- Catalogued the complete high-resolution scan of PRB-0008 (José Cesário de Toledo Lima's 1867 Concórdia inventário — a direct-line ancestor, Eliza P-0017's father): added the full-document PDF (all ~200 folios, via LFS) plus the 11 substantive high-res folios (fl.4v–fl.10r) the record previously lacked, and transcribed the entire avaliação sequence. Resolves the standing "monte-mór, valuations and other procedural folios are not catalogued" gap.
- The avaliação records the estate's assets — coffee groves, land, household goods, livestock, benfeitorias, and a 3:885$000 hypothecary debt — and, most significantly, the **register of the ten enslaved people held in the estate** (Lucas, Pedro, Miguel, Thobias, Benedicto, Faustina, Virgiliana, Luiza, Joana, Eugenio; with ages and appraised values), transcribed faithfully as a historical record. Also the collation/desistência: the enslaved boy Eugenio (crioulo, 14) given as dowry to Manoel Marques Jorge on his marriage to José Cesário's daughter Maria Bulandina de Toledo. P-0054's profile already carried the enslaved-people register (synced from the retrieval FINDINGS); these folios are its primary evidence.
- No monte-mór/partilha summation folio appears in the held scan (Eliza's own quota is in the 1879 Matilde estate, PRB-0006). document-inventory updated with the 12 new files. make check green; GEDCOM/index regenerated.


### Added — Multi-page document reconciliation + `make drop-pages-audit` (2026-08-13)

- Completed every catalogued multi-part document so the viewer shows **all** its pages and the transcription reads as **one continuous account**: **FAN-0010** (1903 Muriaé hypothec deed, 1→3 pages — previously only the closing folio), **FAN-0012** (1917 rateio) and **FAN-0013** (1922 audiência) each 1→2 pages, **PAR-0036** (1716 Ruivães marriage, + the closing folio), **PRB-0006** (Matilde 1879 inventário, 1→8 folios), **PRB-0010** (Rita 1833 inventário, 3→6 folios), and **PUB-0003** (the Bon compilation, which had *no* evidence files linked at all — all 6 cited images promoted). One near-blank verso (PRB-0006 p0) was reviewed and excluded with a note.
- **Prevention:** `scripts/drop_page_audit.py` (`make drop-pages-audit`) cross-references by **sha256** to flag any catalogued source/FAN whose sibling pages are still sitting in the retrieval drop — the "the deed has three pages but only one shows" gap the file-layer validator cannot see (it skips a document that already links a better-quality copy of a page). AGENTS.md's "do your work" cycle now requires cataloguing every page together, transcribing them as one story, and confirming this audit is clean before commit. Post-fix it reports zero missing pages.
- The uncatalogued multi-part sets (the 19-page 1845 Honório inventário, the 1721 Terceira marriage, the ASBRAP article, the 1852/1864 Rio Pomba inventários) were value-gated and **deliberately held as leads** — the Barbacena/Azorean Armond trunk is unconnected to the direct line (Simplício P-0016's parents are unknown), and the blog/ASBRAP images are secondary — with dispositions recorded in the triage ledger.

### Added — `make ancestors-audit`: catch vital records whose named parents aren't modelled (2026-08-13)

- AGENTS.md already requires modelling the parents (and any grandparents) a held vital record names about a modelled person — as person nodes with a parentage family, not prose. This adds the automated **catch**: `scripts/ancestor_gap_audit.py` (`make ancestors-audit`) flags every deceased person who is the subject of their own birth/baptism/marriage/death record yet has no parentage family — precisely the gap — and separates candidates whose note already records the parents as unlocated/lead-only/absent (acknowledged) from those needing review. Advisory; exits 0 unless `--strict`.
- Audited the whole tree behind it: the 41 people without a parentage family (four parallel agents) yielded **zero un-modelled gaps** — every subject whose held record names parents already has them noded, and the rest are genuinely top-of-line (named only in a descendant's record, or their parents exist solely as un-promoted published-genealogy / collaborative-tree leads that must not be minted into nodes). The José do Rego Brandão line specifically is complete: the 1912 death PAR-0008 is the *son's* (P-0040) record and already yields the elder José (P-0043) × Maria de Mendonça (P-0044) as family F-0021.

### Changed — Symmetric ahnentafel pedigree layout (2026-08-13)

- The desktop tree was a nested-list pedigree whose branches spread unevenly (a deep line took more horizontal room than a shallow one), so it looked lopsided. It is now a **fixed ahnentafel grid**: every ancestor sits in a deterministic slot — one generation per row, father-line left to mother-line right — so same-generation cards align and the chart is symmetric regardless of how far each branch is known.
- Connectors are an SVG overlay coloured by evidence tier; the missing half of a partly-known couple shows a faint dashed **"Unknown"** slot so the symmetry reads as intentional. No graph library — deterministic CSS placement keeps the viewer dependency-free.
- **Scales to deep ancestry** without a full pedigree's exponential blow-up: columns are packed to the ancestry's real width (a sparse deep line becomes a narrow chain rather than a scatter across empty 2^gen columns), and the all-branches view is capped at 6 generations. **Every card with known ancestry carries a ＋ / − toggle** — collapse any branch to focus the view, or open a single deep line past the base limit — and each branch opens or closes independently without disturbing the rest, so you shape the tree to what you want to see. Zoom is clamped to 25–100% and cannot drop below the fit-to-width level (zooming out past the point where the tree already fits would only add empty margin). Touched `family-tree-viewer/{app,styles,i18n,index.html}`.

### Added — Multi-page documents: full pages, a reader gallery, and a validator guard (2026-08-13)

- Records spanning several images (a probate over multiple folios, a two-page baptism, a three-page hypothec deed) previously surfaced only their first page in the viewer and were often transcribed only in part. Sources and FAN records now carry an optional `additional_pages: [{path, sha256}]` list beside `digital_file`; the reader shows every page in a scrollable gallery (desktop and mobile) and the transcriptions now cover all pages.
- **Prevention:** `scripts/validation/rules.py` now errors on any `evidence/…/<source-id>-*` file not referenced by `digital_file` or `additional_pages`, so a dropped continuation page can no longer sit invisible — this caught 27 unreferenced pages across 13 documents. Filled the held continuation pages and completed transcriptions for CIV-0006, CIV-0024, PAR-0004, PAR-0010, PAR-0049 and PRB-0003/0005/0006/0008/0009/0010. Wiring: `schemas/{source,fan}.schema.json`, `family-tree-viewer/{data-loader,app,styles,i18n}`.

### Added — Extended the Toledo and Ribeiro lines with two ancestor couples (2026-08-13)

- Modelled the parents named in two held marriage acts as person entities rather than leaving them as prose leads: **Gaspar Ferreira × Gertrudes Maria de Toledo** (F-0045; parents of Joaquim José Ferreira de Toledo P-0057, per PAR-0018) and **Manoel Nado Pestana × Anna Francisca** (F-0046; parents of Isabel Ribeiro P-0079, per PAR-0034). Parentage is informant-reported → strong-evidence; the Pestana couple's Azorean origin remains a tentative LEAD on an ink-damaged PAR-0049 read, flagged in-entity.
- Refreshed the now-stale "not modelled / lead" notes on F-0028, F-0038, P-0057 and P-0079, and tightened the P-0042/P-0047 nationality notes to cite the couple's own 1842 marriage (PAR-0024).

### Changed — Split NWS-0002 into three A Sentinella sources; removed a duplicate scan (2026-08-13)

- NWS-0002 aggregated three distinct *A Sentinella* (Nova Friburgo) clippings under one id. Split into **NWS-0002** (Manoel Pereira de Lemos óbito, 30 Jan 1898), **NWS-0005** (Joaquim José Bohrer birthday notice, 18 Dec 1898) and **NWS-0006** (Antonio José Bohrer óbito, 4 Apr 1899) — each with its own event date and links — and re-pointed every citation in F-0014, P-0030 and P-0015 to the source that actually supports it.
- Removed the redundant `PAR-0019-…-alt.jpg` (a tonally-processed duplicate of the base scan) and corrected its overstated "image-processed recovery" narrative.

### Changed — "Uncertain reading" badge is now material-only (2026-08-13)

- The Sources list's **"Leitura incerta / Uncertain reading"** badge previously fired on **any** `[uncertain]`/`[illegible]`/`[torn]`/`[stain]` marker in a transcription, so a fully-readable record was branded doubtful over a peripheral word (a witness's bairro, an attesting doctor's initial, an ID digit, or an a/o spelling variant) — it cried wolf.
- The badge is now **curated per source** via a new optional schema field `reading_reliability: complete | partial`. It shows **only** when a **core genealogical fact** could not be read (`partial`): the subject's own name, a parent/spouse/child kin name that establishes a modelled link, the principal event's date or place, or the subject's only birth-year anchor. Peripheral gaps are `complete` → no badge. The inline `[uncertain: …]` marks stay in the transcript, so nothing is hidden — only the loud document-level flag is now reserved for material cases.
- Classified all **28** sources carrying gap markers (4 parallel agents, spot-checked centrally): **3 `partial`** (CIV-0002 groom's father's name + years torn away; PAR-0033 illegible mother + date; PAR-0038 illegible baptized child's own name), **24 `complete`**, and **1** (PRB-0007) left unset because its markers are in the abstract, not the transcription.
- Wiring: `schemas/source.schema.json` (new enum), `family-tree-viewer/data-loader.js` (`uncertain: reading_reliability === "partial"`), and the JS data-loader test rewritten for the new semantics. `make check` green.

### Changed — Redacted a living declarant's ID/address in CIV-0003; resolved CIV-0005 "Ignorada" (2026-08-13)

- **CIV-0003** (Geraldo's 1991 death) transcribed the **living** declarant Luís Carlos Ignacio Armond (P-0002) full ID number and home address. Per the privacy rule — and consistent with the deceased subject's address already being redacted — the living declarant's C.I. number and street are now omitted (name/age/profession kept). This also cleared two peripheral uncertainty markers that sat inside the redacted PII.
- **CIV-0005:** resolved `[uncertain: Ignorada]` → "Ignorada" (a standard term, parallel to the father's already-clear "natural de Ignorado"). GEDCOM regenerated.

### Changed — Fully transcribed the 13 FAN context records; resolved clear uncertainty markers (2026-08-13)

- **FAN full transcriptions:** each FAN reference held only the FamilySearch Full-Text **OCR snippet** (~250 chars around the family member's name), though a full-page high-resolution scan existed on disk for every one. Fully transcribed all **13 FANs** from their scan images (4 parallel agents), preserving original spelling and marking only genuinely-illegible words; two ledgers (FAN-0002, FAN-0012) were checksum-verified against their printed totals. Corrected FAN-0010's OCR'd co-witness in the abstract ("Henrique Martins" → a German surname read from the image, "Haitenreiter", spelling uncertain).
- **Uncertainty markers:** re-read the scans of 38 documents and **resolved ~30 `[uncertain]`/`[illegible]` markers that were clearly legible** (125 → 95 remaining), leaving genuinely worn/ambiguous readings and the "SEM VALOR LEGAL" certification stamps untouched (5 parallel agents). Follow-ups applied: harmonised CIV-0014's `informant` (Ossilon, now confirmed), reconciled PAR-0004's godmother ("Anna" → "Lina") in the abstract/notes, and synced PRB-0009's `transcription_pt` with the readings resolved in `transcription` (Antonio Zeferino, José Pedro da Silva, Maria Joaquina, Cesário José / Maria José).
- **Flagged for a later evidence pass, deliberately NOT changed:** PAR-0025 birth-day ("doze"/12 may read "dezaseis"/16 — affects a collateral's date); PRB-0009 conflict #15 (item 4 "vi[vo/úvo]" → likely "viúvo"; "Marciana Espronde" → likely "Marianna Eufragia"); CIV-0018's declarant government-ID numbers (a possibly-living third party — privacy); FAN-0004's internal date (26 July 1900 vs the volume-year 1904 in `event_date`).
- `make check` green; GEDCOM regenerated.

### Changed — Sources list is compact and ordered person-first (2026-08-13)

- The Sources ("Fontes") list no longer prints the full **transcript inline** — the transcript stays in the document reader ("Ler documento"), shown beside the scan image. The list keeps the concise abstract and the limitation note, so each source is far more compact. (Same for the FAN references list.)
- **Per-person ordering:** a person's **own vital records** (birth/baptism, then marriage, then death) now sort **first**, in that vital order; records that only **mention** them (a child's or relative's baptism/marriage/death) follow, ordered by the source's own vital type. Previously the list was ordered by a global source rank that did not distinguish the person's own records from records that merely named them.

### Fixed — the Sources ("Fontes") section is now fully bilingual (2026-08-13)

- Each document's **title** and **meta line** in the person panel's Sources (and FAN) lists rendered in English even in PT mode — only the abstract/transcription were localized. Now:
  - **Added `title_pt` to all 94 sources and 13 FAN records** (a Brazilian-Portuguese translation of each free-text title, with names, dates, places, folio/record numbers and entity IDs preserved verbatim), produced via 5 parallel agents over disjoint sets. The viewer renders `localeText(title, titlePt)`, so titles switch with the language toggle and fall back to English if a PT title is ever missing.
  - **The meta line (record category · source form · information quality) is now localized via new viewer vocab tables** — no data change; unmapped values fall back to English.
  - **Schema:** added the optional `title_pt` to the source and FAN schemas; the data-loader projects `titlePt` and the raw enum values (for vocab). The renamed viewer already reads these.
- `make check` green (69 + JS tests, incl. i18n key parity and schema validation); the viewer index and GEDCOM are unaffected (neither carries source titles).

### Changed — Renamed the site to "Four Rivers"; narrative moved to YAML; reflow fix (2026-08-13)

- **Renamed** the site from "Armond Family History" to **"Four Rivers"** (PT: **"Quatro Rios"**), with a new subtitle — *"Four family lines, from four continents — every ancestor traced to an original record."* (PT: *"Quatro linhas familiares, de quatro continentes — cada ancestral rastreado até um registro original."*). The Armond-only title undersold the maternal (Muniz/Bohrer) and in-married lines and contradicted the narrative's own convergence thesis; "Four Rivers" names the four grandparent lines that flow into one person. (`index.html`, `i18n.js`; the repository name is unchanged.)
- **Narrative moved to repo-standard YAML.** The convergence story now lives in `family-tree-viewer/family-story.yaml` as `en`/`pt` **literal (`|-`) block scalars** instead of raw `.md` files, so it matches how every `profile` is stored. Fixed the rendering bug this surfaced: `renderPortrait` turned each hard wrap into a forced `<br>` (~290 of them) because the raw markdown was fetched verbatim; it now **joins wrapped lines with a space** (safe — profiles are folded YAML and never carry multi-line paragraphs), so the text reflows to the reading column. PT fidelity fix: "*fazendeiro*" (estate-owner) → "*lavrador*" for Antenor, matching the landless-baseline thesis.

### Fixed — Audit remediation: tier consistency, partilha links/coverage, source→person gaps (2026-08-13)

- Four-agent read-only audit of the 2026-08-13 work; every finding verified before fixing.
- **1716 marriage tier consistency:** the marriage was `[PROVEN]`/`confirmed` (P-0080/P-0081 profiles, F-0039, E-0072) while the parentage from the *same record and identity* was `strong-evidence`. Downgraded the marriage to **strong-evidence** with the identity caveat, so the whole Ruivais attachment is consistent. Removed a stale "higher-resolution ADB" claim missed on **P-0089** (the ADB copy is lower-resolution) and in the session log.
- **1919 partilha (PRB-0011):** recorded the ~1919+ death-bound in Simplício's **death** coverage block (was only in the birth note); added PRB-0011 to **P-0017**'s Sources-held (EN+PT); refreshed the now-stale **F-0006** note ("does not assert a marriage" → the union is documented by PRB-0001/PRB-0011); softened the abstract's "Toledo estate" to an inference; and transcribed the land unit as the visible "**ares**" instead of the implausible "[alqueires]" guess.
- **Two source→person link gaps closed** (verified real, not namesakes): **PUB-0003 → P-0028** (the published genealogy is P-0028's own parentage source yet omitted him) and **REC-0001 → P-0004, P-0005, P-0008, P-0017** (the owner's ancestor roster linked the maternal branch but omitted the whole paternal branch it names). The audit dismissed ~40 substring false positives (namesakes/contextual).
- 324 entities; `make check` green (69 + JS tests, incl. i18n key parity); index + GEDCOM regenerated.

### Changed — Family Story mobile polish; 1716 scan kept as the sharpest (2026-08-13)

- Fully adapted the Family Story page to mobile: full-screen sheet, a **floating, always-reachable close button** (fixed top-right, larger touch target) so a long read can be dismissed without scrolling back up, plus word-wrap, reading padding and momentum scrolling.
- Duplicate-scan review on the 1716 Ruivais marriage: the **held FS-tree scan (3825×2677) is sharper and more complete** (both spouses + all four parents on one page) than the drop's ADB copy (2144×1500/page), so it is **kept** as the best version. Corrected the notes that had called the ADB copy "better/higher-resolution", and set **"já defunto"** (parallel to the bride's father, not the synthesis's "de Frades") as the preferred reading of Gonçalo's clause on P-0088/PAR-0036/F-0043.

### Added — "Family Story" reading page: the bilingual convergence narrative (2026-08-13)

- A new **Family Story** button (toolbar, and a "Read the family story →" link on the living-person panels — i.e. on Juan's own node) opens a centered reading overlay (full-screen on mobile) rendering **"How I Came To Be"** — the long-form narrative of Juan's four grandparent lines (Armond/Toledo, Guimarães/Engrácio, Muniz/Azevedo, Bohrer) converging in the Zona da Mata and the Volta Redonda steel city. It is grounded entirely in records already held in this archive; a header note frames it as a narrative synthesis (not evidence), and living people appear by first name only.
- **Bilingual:** it follows the existing EN/PT language toggle, fetching `family-tree-viewer/family-story.en.md` / `family-story.pt.md`; the Portuguese translation was produced via four parallel agents over disjoint sections and reassembled. Rendered with the portrait light-markdown renderer (`renderPortrait`), now extended to render `*italic*` as well as `**bold**` and the evidence-tier chips. Viewer-only; no genealogical data change.

### Added — Ruivais G10 ancestors; Simplício's 1919 Toledo partilha; Cordeira/Leme lead (2026-08-13)

- Value-gated the 2026-08-13 retrieval sync (6 images), verifying each against the scan.
- **Portugal G10 extension.** The four parents named in the 1716 Ruivais marriage (PAR-0036),
  previously held as deliberate *leads*, were promoted to modelled entities: **P-0088 Gonçalo
  Rodrigues × P-0089 Elebia Francisca** (family **F-0043**, parents of João Rodrigues P-0080)
  and **P-0090 Domingos Gonçalves × P-0091 Maria Fernandes** (family **F-0044**, parents of
  Joanna Gonçalves P-0081) — Juan's four 8×-great-grandparents at São Martinho de Ruivais,
  Braga. Status **strong-evidence** (parentage stated directly in PAR-0036, but resting on the
  identification of the 1716 couple with P-0080/P-0081). The "lead, not modelled" notes on
  PAR-0036/F-0039/P-0080/P-0081 were superseded, and the "já defunto" vs "de Frades" reading of
  Gonçalo's clause is preserved on P-0088. The drop's "1716 marriage" image is a **duplicate**
  of PAR-0036 (a better ADB 2-page scan; no re-catalogue).
- **New source PRB-0011** — a Leopoldina Toledo estate-division "pagamento ao herdeiro" folio,
  allotting a fazenda share to the heir Simplício José Ferreira Armond (P-0016), "casado com
  Dona Eliza Balbina de Toledo" (P-0017). Attached to both; corroborates his heir-by-marriage
  standing (previously only PRB-0001/PRB-0002) and, if the retrieval agent's 1919 dating holds,
  extends his documented presence from "after 1902" (NWS-0003) toward c.1919. It does **not**
  name his Armond parents; the parentage keystone stays open. The retained folio bears no date,
  place or decedent — those are the agent's identification, recorded as such.
- **Cordeira/Leme (3 São Paulo images) recorded as a lead on P-0067, not promoted** — no primary
  bridges the 1737 Itu "Maria dau. of Francisco Leme do Prado × Francisca Cordeira" to our Ignez,
  and the "Itu" premise conflicts with PAR-0025, which reads her origin "Villa de Ouru [Ouro?]".
- 324 entities (+4 people, +2 families, +1 source, +1 inventory); `make check` green (69 + JS
  tests); reciprocity verified; index + GEDCOM (7.0, 4115 lines) regenerated.

### Changed — removed redundant `transcription_pt` from 33 Portuguese-language records (2026-08-12)

- Follow-up to the field-validation audit. For a Portuguese-language record the verbatim `transcription` is already Portuguese, so a `transcription_pt` that merely re-localizes the **bracketed editorial notes** (e.g. "Marginal note:" → "Nota à margem:", "[FamilySearch Full-Text extract:]" → "[Extrato … do FamilySearch:]") duplicates the whole record body for no benefit — the viewer already falls back to `transcription` in PT mode (`localeText`). Removed the field from **33 records** verified byte-identical except editorial framing, via 4 parallel agents over disjoint sets, each confirming no unique record data was lost before deleting: **20 sources** (CIV-0005/0008/0013/0017/0018/0020/0022/0024, GOV-0001, PAR-0001/0005/0006/0010/0017/0018/0019/0023/0025/0026, PRB-0006) and **13 FANs** (FAN-0001…FAN-0013).
- **Kept (not redundant):** the Italian (CIV-0010/0011/0012) and Latin (PAR-0027/0028/0029) originals, where the PT rendering translates the foreign record; and **5 records whose `transcription_pt` translates substantive editorial/summary prose, not just brackets** (PRB-0008, PRB-0009, PUB-0001, PUB-0002, PUB-0003 — for PUB-0003 the `transcription` is itself an English summary), so its removal would strip real bilingual content.
- Pure deletion (410 lines, 0 insertions); every `transcription` left intact. `make check` green; viewer index and GEDCOM unchanged (neither reads `transcription_pt`).

### Fixed — audit remediation: relationship labels, F-0016 double-count, source→person links (2026-08-12)

- **Relationship-label corrections** (prose only, no structural change), from the 4-agent field-validation audit: **P-0004** called Simplício (P-0016) Geraldo's *great-grandfather/bisavô* — he is his **grandfather/avô** (Geraldo ← Aristão ← Simplício). **P-0059 (Amaro)** & **P-0060 (Ignez)** were labelled Eliza's *maternal* great-grandparents — they are on **her father's maternal line** (Eliza ← father José Cezário ← his mother Mathilde ← Amaro/Ignez). **P-0040 (José do Rego Brandão)** was "Antenor's *maternal* great-grandfather" — he is Antenor's **paternal** great-grandfather (via Antenor's father Deocleciano → his mother Susanna); the "*maternal* grandfather of Deocleciano" half was correct and left. **P-0032** prose "P-0010 b. c.1895" → **1894** (his proven birth, E-0024/CIV-0002). All lineages re-verified against the family graph.
- **F-0016 double-count fixed:** "Joaquim José Bohrer" was listed both as the modelled child **P-0030** and as a `documented_children` entry, so the viewer showed him **twice** in both parents' Children and listed **P-0030 as his own sibling** (the roster builder appends documented_children with no de-dup). Removed the redundant entry; its evidence (PRB-0005 names "Joaquim") is already carried on P-0030's parent-relationship and the family notes. The other 3 documented children (Laura, Guilherme, Fernando — never modelled) remain.
- **8 source→person link gaps closed** (records that named a modelled person but omitted them from `linked_people`, so the viewer could not surface the source on that person's page): **PRB-0009**+P-0063, **PRB-0002**+P-0027 (the decedent), **PRB-0004**+P-0056, **CIV-0014**+P-0015 (surviving spouse), **PAR-0005**+P-0045, **PAR-0018**+P-0078/P-0079 (bride's parents, now modelled — stale note corrected), **CIV-0006**+P-0019/P-0020/P-0039, **NWS-0001**+P-0009 (mother in the banns), **PAR-0045**+P-0048/P-0049/P-0086/P-0087, **PAR-0044**+P-0086/P-0087.
- **CIV-0006 name conflict preserved (not erased):** its 2019 full-content reproduction reads Luiza's father as "Sebastião [uncertain: Manoel] de Azevedo" vs "José Secundino de Azevedo" (P-0038) in CIV-0001 — same 1916 record; P-0038 deliberately left unlinked to this derivative with a note, pending resolution.
- 317 entities; `make check` green (69 + JS tests); reciprocity verified; index (unchanged) + GEDCOM (7.0, 4053 lines) regenerated. Audit confirmed the rest of the graph clean (full family/event reciprocity, chronology, citations, bilingual profiles/notes).

### Fixed — panel header lifespan falls back to baptism/burial; mobile marriage date; living-event redaction (2026-08-12)

- Follow-up to the birthplace fix, from a 4-agent field-validation audit. The detail-panel **header lifespan** (`lifespan()`) read *only* `birth`/`death` events, so the same baptism-only ancestors showed "Dates not established" or "?–YYYY" in the header while the biography prose right below printed the baptism year. It now falls back to **baptism** for the start year and **burial** for the end year — matching the biography and the fact rows. Restores headers for Ladisláo (P-0056 → 1787–), Rosa Eugenia de Lemos (P-0035 → 1835–), João Rodrigues Valle (P-0078 → 1728–), Johann Jacob Wehrli (P-0072 → 1751–1827), Elisabetha Borer (P-0073 → 1760–1832).
- **Mobile spouse row** passed the whole marriage object to `bioWhen()` (which expects a date), so the marriage year never showed on mobile; now uses `spouse.marriage.date` like the desktop panel.
- **Living-person events are now redacted at the data layer** (`data-loader.js`): a living person's own birth/death events (sensitive PII) no longer project to the viewer, closing a latent leak if an event were ever attached (the 3 living people have none today). Locked in with a data-loader test. Nationality is *deliberately* kept for the living (low-sensitivity, already tested) and was left unchanged. Viewer-only; no data change.

### Fixed — birthplace/death-place fall back to baptism/burial in the person panel (2026-08-12)

- The detail panel's **"Local de nascimento"** read *only* `birth`-type events, so ancestors held via a baptism record (no separate birth event) showed "Não estabelecido" even though the baptism names the parish — 5 people currently (Ladisláo P-0056, Rosa Eugenia de Lemos P-0035, Johann Jacob Wehrli P-0072, Elisabetha Borer P-0073, João Rodrigues Valle P-0078). Birthplace now falls back to the person's **own baptism place**, and death-place to a **burial place**, when the primary event is absent. Safe because `person.events` is already role-filtered to the subject (principal/spouse/partner), so a parent named in a child's baptism never leaks in. Viewer-only (app.js); no data change.

### Fixed — generation labels on the deep Toledo line, relative to Eliza (2026-08-12)

- Prose-only correction (no structural change): several profiles/notes labelled Eliza's (P-0017) Toledo ancestors one generation too deep — counting from her son Aristão rather than from Eliza. Corrected against the F-0026/F-0027 chain: **Ladisláo (P-0056) & Mathilde (P-0027) are Eliza's grandparents** (P-0027 had been written "great-great-grandmother"/*trisavó*, off by two, and her husband "great-grandfather"/*bisavô*); **Joaquim José (P-0057), Rita (P-0058), Amaro da Silva Xavier (P-0059) & Ignez (P-0060) are Eliza's great-grandparents** (had been "great-great-grandparent"/*trisavô/ó*). PAR-0018's "Ladisláo — Eliza's great-grandfather" → grandfather. 14 phrase fixes across 6 files (EN + PT), count-asserted. Labels relative to Aristão (P-0056) and the true great-great-grandparents (P-0064/65/78/79) were already correct and left unchanged. `make check` green (317 entities).

### Added — Rita Angélica's 1764 baptism (Rodrigues-Valle link → primary); Honório 1845 negative (2026-08-12)

- **New source `PAR-0049`** — Ritta Angélica Rodrigues's (P-0058) own **1764 Barbacena baptism** (FamilySearch coll 2177275; a two-page termo), with **new birth event `E-0076`** (born 3 March 1764, baptized 9 March 1764, Capela de São José do Ribeirão). Upgrades the **F-0038** parent edge (P-0058 ↔ João Rodrigues Valle P-0078 × Isabel Ribeira P-0079) from **strong-evidence to primary**, **resolves the "José vs João" doubt** on her father's forename → **João**, and primary-confirms the Ruivães/Braga origin. P-0058's birth goes [LEAD]→[PROVEN]. New lead (kept as lead): her maternal grandparents as a **Pestana couple of N.S. do Rosário, Ilha de São Jorge (Açores)** — a possible Azorean origin on Isabel's paternal side.
- **Honório José Ferreira Armonde's 1845 inventário** (LAMPEH Mariana, 19 pages): a **bounded negative** — his heirs are exclusively legitimate siblings/a nephew line, **no natural son**, so he is ruled out as Simplício's (P-0016) father. Recorded on P-0016's coverage; no entities created (collateral, connection unproven — anti-merge). Live childless-brother candidates remain Antônio José (d.1852) and Lino José (d.1870), off-tool at Barbacena.
- 317 entities; `make check` green (69 + 24 tests); reciprocity verified; index + GEDCOM (7.0, 4063 lines) regenerated; STATUS snapshot refreshed.

### Added — Muniz collateral children: 11 Mãe de Deus records as documented_children (2026-08-12)

- Value-gated the 11 new 2026-08-12 Nossa Senhora Mãe de Deus (Povoação, São Miguel) register images via three parallel subagents over disjoint sets (each read + transcribed + verified parentage), integrated centrally. Per the collateral rule these are `documented_children`, not person entities (no new persons, no events).
- **11 new PRIMARY parish sources `PAR-0038`–`PAR-0048`** (DOC-0079–0089). **F-0023** gains 7 siblings of Manoel Muniz Bytancourt (P-0042): a son of illegible name (1831), Michaelina (1833), Rosa (1834), Damaso (1836), Francisco (1839), **José (1841)**, Agostinho (1843). **F-0020** gains 3 daughters of Manoel × Francisca (sisters of the emigrant João P-0019): Maria (1842), Francisca (1849), Maria (1851). **F-0040** gains Maria Jacintha de Medeiros ⚭ Manoel Cabral (1818), a sister of P-0048.
- **The "José brother" question is settled** (PAR-0043) — the couple had a son José (b.1841), a *hypothesis-level* candidate for the José who emigrated to Sapucaia (not proven). The **1818 namesake trap is resolved** (PAR-0048 bride ≠ spine ancestor P-0049; parents differ). PAR-0044 independently names both grandparent couples → added as a **second source** on F-0040/F-0041. P-0047 gains a "de Pimentel" name-variant (PAR-0046).
- 315 entities; `make check` green (69 + 24 tests); all 11 inventoried + cited; index + GEDCOM (7.0, 4040 lines) regenerated.

### Added — Toledo: the 1833 Barbacena inventory of Rita Angélica Rodrigues (2026-08-11)

- Value-gated the six-page 1833 Barbacena inventário (read directly from the images).
- **New source `PRB-0010`** — the estate inventory of the deceased **Rita Angélica Rodrigues (P-0058)**, whose widower and inventariante is Capitão **Joaquim José Ferreira de Toledo (P-0057)** (confirming him alive and a captain in 1833). It records Rita's death (**9 February 1832, intestate**; new event **E-0075**) and names **all thirteen children of the couple, headed by Ladisláo Egídio Ferreira (P-0056)** — upgrading the F-0028 parent edge from strong-evidence to **direct**.
- The twelve non-Ladisláo children (incl. **José Anastácio** and **Antonio Zeferino**, the collaterals the FINDINGS flagged) are recorded as `documented_children` on **F-0028**; "Anna" (⚭ Antonio Dias Ladeira) reconciled to the existing Anna Belizaria.
- **Not promoted:** Joaquim José's own parents (Gaspar Ferreira × Gertrudes Maria, Vila Rica) are *not* named in this inventory and remain an unmodelled lead — the retrieval FINDINGS' "PRIMARY-ATTESTED" claim rests on the ink-bled PAR-0018 and awaits a legible read.
- 304 entities; `make check` green; reciprocity verified; index + GEDCOM (7.0, 3768 lines) regenerated.

### Added / Fixed — Muniz Azorean line +1 generation, and a marriage-record correction (2026-08-11)

- Value-gated the 2026-08-11 retrieval drop (BPARPD Ponta Delgada reply SE/2026/1583e, reconciled against the Culturacores CDN register images), verifying every promoted fact against the images.
- **Correction:** `PAR-0024` was mis-catalogued to folio 73r — a *different* late-1845 "Manoel × Roza de Jesus" couple (namesake). The true marriage of Manoel Muniz Bitancourt (P-0042) × Francisca Roza (P-0047) is **folio 32r, 17 February 1842** (with a 4th-degree consanguinity dispensation). PAR-0024 re-pointed (scan + date + full legible transcription); event **E-0053** corrected 1845-02-01 → 1842-02-17; the two folio-73r scans removed. Superseded reading preserved in notes.
- **New source `PAR-0037`** — the 7 October 1819 grandparents' marriage (folio 161v), giving family F-0023 a direct marriage record (new event **E-0074**) and both spouses' parents.
- **+1 generation, all PRIMARY:** Manoel Muniz Bitancourt "the elder" (**P-0082**) × Tereza do Amaral (**P-0083**) = **F-0040** (parents of P-0048); João de Medeiros Brandão (**P-0084**) × Maria Eugenia (**P-0085**) = **F-0041** (parents of P-0049); Manoel de Motta [var. Mello] (**P-0086**) × Anna de Souza (**P-0087**) = **F-0042** (parents of P-0047 — upgrades her earlier "parents [LEAD]" to [PROVEN]). P-0048 gains the fuller forename "João Francisco Muniz Bitancourt".
- 302 entities; `make check` green (69 + 24 tests); reciprocity verified; index + GEDCOM (7.0, 3634 lines) regenerated.

### Added — per-person "Portrait / Retrato" via a "More details" layer (pilot: Simplício, 2026-08-11)

- New optional bilingual person fields `profile` (EN) + `profile_pt` (PT) in the person schema — an evidence-tiered narrative portrait (`[PROVEN]`/`[INFERRED]`/`[LEAD]`/`[OPEN]`/`[CONTEXTUAL]`), synthesised from held sources and cited to this repo's IDs.
- Viewer: a **"More details / Mais detalhes"** link *inside* the biography section opens the full portrait as its **own panel docked at the right edge**, pushing the details panel left so both stay visible side by side (no modal overlay / no dimming). Closes on ✕, Escape, language toggle, or selecting another person. A light markdown renderer (headings, bullets, bold, `---`, styled evidence-tier chips); locale-aware via the PT/EN toggle, gated for living people, with English fallback.
- **Rolled out to all 78 deceased modelled people** (P-0004–P-0081; the 3 living are gated out). Written by five parallel agents over disjoint P-ID ranges, each **reconciled to our own sources/IDs and evidence tiers** (our data wins over the retrieval-agent drafts; unsupported draft claims dropped or tagged `[LEAD]`), bilingual EN + PT. Depth scales to the evidence (full portraits for well-documented ancestors, short stubs for thinly-attested ones).
- data-loader projects `profile`/`profilePt`; JS test covers projection + living-person gating. 291 entities; 69 tests + 24 JS tests pass.
- Portrait panel's close button now matches the person-detail panel's close button exactly (round `.detail-head button` styling — same size, border, colours, gold/green hover, and the "×" glyph) instead of the square lightbox-reader style; the image lightbox keeps its own button.
- Portrait section headings (`## `) now match the detail panel's section headings — gold `var(--gold)`, `.68rem`, weight 700, `.14em` uppercase — with a dividing rule between sections (mirrors `.detail-section` borders); `### ` sub-headings render as a subordinate muted variant.
- Mobile: the Portrait had no responsive treatment (it kept its desktop `min(30rem,50vw)` side-dock, rendering as a cramped half-width strip over the bottom-sheet). At `≤700px` it now opens **full-screen** (`inset: 0`) over the detail sheet, with the same `sheet-up` animation as the sheet; the header is pinned and the body scrolls (`flex`/`min-height:0`, momentum scroll) so long profiles no longer clip. No JS change.

### Fixed — resolve two evidence conflicts by re-reading the record images (2026-08-11)

- **P-0020 Susanna Rita Brandão — birth/baptism year.** Direct re-read of her baptism image (PAR-0005) settles the decade as *sessenta*: **born 20 August 1865, baptized 22 March 1866** (not the 1875/1876 a 7 Aug 2026 edit had produced by reading *setenta*). The 1875 reading was chronologically impossible — corroborated by PAR-0001 (marriage provisão, Dec 1882) and PAR-0006 (daughter Anna born 19 Nov 1884), which would have made her 7 and 9. Normalised across PAR-0005 (event_date, transcription, abstract EN/PT), events E-0035/E-0041, P-0020/P-0040/P-0041 (notes + profiles, the birth-year `[OPEN]` now resolved) and record-coverage; the day was also corrected from the older *onze* (11) to *vinte* (20). Reading history preserved.
- **P-0057 — forename Joaquim vs João.** Re-reading all five of his documents inverts the repository's prior choice: the clean, legible 1810 marriage (PAR-0023) reads **"Capitão Joaquim José Ferreira de Toledo"**, matching his own 1786 marriage (PAR-0018) and son's 1787 baptism (PAR-0019); "João José" appears only in the two *faded* daughters' marriages (PAR-0020 1812, PAR-0021 1816). Preferred name changed **João José → Joaquim José Ferreira de Toledo** (which also makes P-0057 consistent with the connected entities that already used Joaquim); "João José" kept as a source variant. Source records keep their as-recorded forms. Superseded choice preserved in the note.
- GEDCOM + viewer index regenerated (291 entities); 69 tests + 24 JS tests pass.

### Fixed — reconcile stale relationship notes to the settled lineage (2026-08-11)

- Writing the portraits surfaced pre-existing notes that still carried superseded readings and now contradicted the structured data. Corrected, with the superseded reading preserved (not erased):
  - **P-0054 / P-0055** notes (and their `record-coverage` entries) said Simplício José Ferreira Armond (P-0016) was JC × Claudina's son. Settled position (F-0026, P-0016, P-0017): **Eliza Balbina de Toledo (P-0017)** is their direct-line child; Simplício Armond is the son-in-law (parents unidentified); JC's own son "Simplício José Ferreira de Toledo" (14 in 1867) is a distinct person, a `documented_child` on F-0026. Removed the stale, internally-inconsistent Ahnentafel path `P-0001 → P-0004 → P-0016 → P-0054`; the line runs JC → Eliza (P-0017) → Aristão (P-0008) → Geraldo (P-0004).
  - **P-0064 / P-0065** notes called themselves "paternal grandfather/grandmother of P-0059"; PAR-0025 + F-0031 + P-0059's own note make them the **parents** of Alferes Amaro da Silva Xavier (P-0059) and grandparents of the 1777-baptised Maria.
  - **P-0027** `record-coverage` note: Mathilde is Eliza's paternal grandmother through JC (dropped the stale "grandmother of Simplício P-0016" clause).

### Changed — occupation audit: capture documented professions across the tree (2026-08-10)

- Audited every source's transcription against its linked people (three read-only agents over disjoint person-sets) and filled in occupations that a document states but that were not yet captured:
  - P-0011 Maria Aurora Guimarães → do lar (CIV-0018); P-0012 Deocleciano Muniz Bittencourt → lavrador (CIV-0006); P-0013 Luiza Fernandes de Azevedo → doméstica (CIV-0006); P-0015 Celina Bohrer → doméstica (CIV-0015); P-0029 Carolina Bohrer → doméstica (CIV-0014); P-0030 Joaquim José Bohrer → negociante (CIV-0019/0020); P-0042 Manoel Muniz Bytancourt → proprietário (PAR-0015); P-0048 João Muniz Bytancourt → proprietário (PAR-0015); P-0049 Maria Jacintha de Medeiros → doméstica (PAR-0015); P-0059 Amaro da Silva Xavier → Alferes (PAR-0023) + Capitão (PAR-0026).
  - P-0057 Capitão gained a second attestation (PAR-0023). P-0016's delegado occupation note removed (detail lives in his bilingual note).
- Rejected attribution traps (elder-Simplício "Juiz de Paz/Alferes" in GOV-0002/PUB-0002; land-possession vs. profession; illegible "[agricultora?]" for Iris left uncaptured per no-guess).
- GEDCOM regenerated (7.0, 3540 lines); viewer index regenerated (291 entities).

### Added — Simplício 1902 "delegado" press mention, attached to P-0016 (2026-08-10)

- **NWS-0003** (newspaper; O Pharol, Juiz de Fora, 13 Sept 1902): names Simplício José Ferreira Armond (P-0016) as 3rd substitute police delegate of São Paulo do Muriaé (act of 10 Sept 1902). Verbatim Portuguese transcription + bilingual (EN/PT) abstract.
- **P-0016** gains a structured `occupation` ("3.º supplente do delegado de polícia de São Paulo do Muriaé", source NWS-0003) and a bilingual note — a public role not previously recorded. **DOC-0076**.
- Applies the owner's rule: newspaper/image documents naming a person in the tree are transcribed and attached to that person, not skipped as "corroboration". The 1881 heir-list FS scan is a duplicate of PRB-0001 (already attached).
- GEDCOM regenerated (7.0, 3501 lines); viewer index regenerated (291 entities).

### Added — A Sentinella (Nova Friburgo) Bohrer/Lemos notices (2026-08-10)

- **NWS-0002** (newspaper; three A Sentinella clippings, 1898–1899): the death of Manoel Pereira de Lemos (20 Jan 1898, aged 72) — a new brother of Rosa Eugenia de Lemos (P-0035); the death of Antonio José Bohrer (2 Apr 1899, aged 13) — a son of Joaquim José Bohrer (P-0030); and Joaquim José's 16 December birthday.
- **F-0025** documented_child added: Manoel Pereira de Lemos. **F-0014** documented_child added: Antonio José Bohrer. Bilingual corroboration notes on **P-0030** (birthday 16 Dec; alive 1898–99) and **P-0035** (alive Jan 1898). **DOC-0075**.
- Value-gated the rest of a large Azorean-focused drop: the Terceira/São Sebastião Armond-Ermonde-Souto Maior trunk (`cal-*` register + Gaspar/Margarida crops + ASBRAP/Lacerda) recorded as unverified **leads**, explicitly NOT merged to our direct-line Simplício (P-0016); Brazilian Armond press classified FAN.
- GEDCOM regenerated (7.0, 3481 lines); viewer index regenerated (290 entities).

### Added — 1856 Fazenda da Concórdia land registry (2026-08-10)

- **GOV-0003** (government_record / original / primary / direct): 1856 Lei de Terras land registry, Curato do Rio Pardo, Município de Villa Leopoldina — entries Nº 144 (Francisco Leocádio de Toledo, P-0061) and Nº 145 (José Cesário de Toledo Lima, P-0054) for the Fazenda da Concórdia. Nº 145 confirms José Cesário alive in April 1856 and his mother (Mathilde, P-0027) then living.
- **E-0073** (residence, Fazenda da Concórdia, Apr 1856; principals P-0054 + P-0061); **DOC-0073**. P-0054 and P-0061 gained a GOV-0003 name-variant, E-0073, and a sourced note.
- Read but not promoted: 1885 tutela cover (low value); 1881 Ladisláo estate audiência (deferred pending two-Ladisláo file resolution).
- GEDCOM regenerated (7.0, 3416 lines); viewer index regenerated (288 entities).

### Added — Maternal Toledo/Valle line extended to 1700s Portugal (2026-08-10)

- **PAR-0034** (Arquivo da Arquidiocese de Mariana certidão): 22 Feb 1751 Borda do Campo marriage of João Rodrigues Valle × Isabel Ribeiro; derivative/primary/direct. Names both spouses' parents; corrects groom's origin to Ruivais, Braga, Portugal.
- **PAR-0035** (São Martinho de Ruivais, Braga, Portugal — original): baptism of João Rodrigues Valle, b. 15 Apr 1728. PRIMARY.
- **PAR-0036** (Ruivais — original): 13 May 1716 marriage of João Rodrigues × Joanna Gonçalves. PRIMARY.
- **P-0078** João Rodrigues Valle (b.15 Apr 1728 Ruivais, Portuguese), **P-0079** Isabel Ribeiro (Borda do Campo, Brazilian), **P-0080** João Rodrigues (Ruivais), **P-0081** Joanna Gonçalves (Ruivais); **F-0038** (P-0078 × P-0079, child P-0058), **F-0039** (P-0080 × P-0081, child P-0078); **E-0070/0071/0072**.
- **P-0058** (Ritta Angélica Rodrigues) updated: parents now modelled (F-0038); the PAR-0018 parent-lead is resolved. Child links strong-evidence; marriages/baptism confirmed.
- **DOC-0070–0072** added to document inventory. The 1716-named grandparents and Isabel Ribeiro's parents are recorded as leads, not modelled.
- GEDCOM regenerated (7.0, 3381 lines); viewer index regenerated (286 entities).

### Added — Lemos siblings: four baptism records promoted (2026-08-10)

- **PAR-0030** (Itaboraí 1832): PRIMARY baptism of Maria de Lemos (14 Jul 1832), daughter of Manoel de Lemos Ferreira × Maria Nunes de Jesus; sister of Rosa Eugenia de Lemos (P-0035).
- **PAR-0031** (Itaboraí 1834): PRIMARY baptism of Anna de Lemos (12 Feb 1834), same parents; godparents José Antonio + Anna Roza de Guimarães.
- **PAR-0032** (Itaboraí c.Jun 1836): PRIMARY baptism of Thomaz de Lemos (c. June 1836), mother recorded as "Maria Thereza de Jesus" (matching PAR-0016); godparents illegible.
- **PAR-0033** (Itaboraí c.Nov 1838): PRIMARY baptism of Polídoro de Lemos (c. November 1838); father Manoel de Lemos Ferreira confirmed; mother illegible (severe page damage). Date corrected from retrieval-agent initial read of "15 March 1838".
- **F-0025** documented_children updated: individual source IDs, corrected dates and godparents; mother-name discrepancy note added (scribal variant "Maria Nunes de Jesus" vs. preferred "Maria Thereza de Jesus").
- **P-0053** name_variants updated: "Maria Nunes de Jesus" added as source variant (PAR-0030/0031).
- **DOC-0063–0069** added to document inventory (backfills PAR-0027–0029 and adds PAR-0030–0033).
- GEDCOM regenerated (7.0, 3249 lines); viewer index regenerated (274 entities).

### Added — Bohrer Swiss parish primaries: three new generations confirmed (2026-08-09)

- **PAR-0027** (Grindel 1751–1753 Catholic baptism register): PRIMARY evidence for Johann Jacob Wehrli's (P-0072) birth on 17 January 1751 in Grindel. Parents confirmed as Johannes Wehrli (P-0074) and Barbara Alleman (P-0075). Also documents sibling Johann Joseph Wehrli (b. 23 June 1752, documented_child on F-0036).
- **PAR-0028** (Erschwil 1760 Catholic baptism register, church book #68): PRIMARY evidence for Elisabetha Borer's (P-0073) birth on 17 June 1760 in Erschwil. Parents confirmed as Joseph Borer (P-0076) and Anna Maria Borer (P-0077).
- **PAR-0029** (Grindel 1782 Catholic marriage register, page 71): PRIMARY image archived for the 27 January 1782 marriage of Johann Jacob Wehrli × Elisabetha Borer (ARK 3:1:3Q9M-CSVK-NSXR-C, FHC-restricted). Upgrades E-0065 and F-0035 from strong-evidence to confirmed.
- **P-0074** Johannes Wehrli (JJ Wehrli's father) and **P-0075** Barbara Alleman (JJ Wehrli's mother): new person entities, confirmed by PAR-0027. **F-0036** (Johannes × Barbara family entity).
- **P-0076** Joseph Borer (Elisabetha's father) and **P-0077** Anna Maria Borer (Elisabetha's mother): new person entities, confirmed by PAR-0028. **F-0037** (Joseph × Anna Maria family entity).
- **E-0068** (JJ Wehrli baptism event, 17 Jan 1751) and **E-0069** (Elisabetha Borer baptism event, 17 Jun 1760).
- F-0033 notes updated with internal PUB-0003 date conflicts (Vicente's ordinal 6th vs. 7th; Thereza's birth 1838 vs. 1836).
- GEDCOM regenerated (7.0, 3181 lines); viewer index regenerated (270 entities).

### Added — Bohrer/Borer line extended to 1819 Swiss immigrants (2026-08-08)

- **PUB-0003** (new source): Imigrantes de Nova Friburgo (Henrique Bon, compiler),
  pp.300-303 and Casa Suíça DB entries; category published_genealogy, strong-evidence
  for BORER I and BORER II genealogies.
- **P-0068 Laurent Borer** (b.27/02/1797, Grindel, Soleure, CH; Heureux Voyage 1819),
  **P-0069 Anna Maria Werhly** (b.~1793, Grindel), **F-0033** (Laurent × Anna Maria
  marriage 03/07/1820 NF); BORER II line grandparent generation of Valentim.
- **P-0070 Vicente Borer** (b.06/09/1828, NF, Brazil), **P-0071 Maria Heggendorn**
  (daughter of Joseph Heggendorn × Maria Freese), **F-0034** (Vicente × Maria
  marriage 11/04/1864); Valentim's parent family now modelled.
- **P-0072 Johann Jacob Wehrli** (b.17/01/1751, Grindel; d.NF 28/05/1827),
  **P-0073 Elisabetha Borer** (d.NF 10/10/1832), **F-0035** (married 27/01/1782,
  Grindel, confirmed by Swiss Catholic marriage register primary image); Anna Maria's
  parent family.
- **E-0060–E-0067**: birth and marriage events for Laurent, Anna Maria, Vicente,
  Maria Heggendorn (marriage), Valentim (birth), Johann Jacob × Elisabetha (marriage),
  Johann Jacob death, Elisabetha death.
- **P-0028 (Valentim)**: birth date confirmed (14/11/1868, E-0064), parent family
  F-0034 added; **P-0034 (Francisco José)**: exact death date (06/07/1888) and
  causa mortis (insuficiência mitral e dilatação aórtica) added from PUB-0003;
  **P-0050 (Jacob Bohrer)**: Casa/Lote 70/56 (distinct from Laurent's 73/86) added.
- GEDCOM regenerated (7.0, 3054 lines); viewer index regenerated (259 entities).

### Added — Mathilde death event, Armond leads, FL conflict flag (2026-08-08 fourth pass)

- **E-0059** (new): Mathilde Maria de Jesus death, 12 March 1879, confirmed from
  PRB-0006 folio 6 juramento; record-coverage for P-0027 death updated to `catalogued`.
- **P-0027**: added death date note (12 March 1879) and Capitão Manoel Rodrigues de
  Lima uncle relationship (from certidão pp. 154–155 of the inventário transcript);
  corroborates Ignez Francisca de Lima (P-0060) as Mathilde's mother.
- **Material conflict #15** flagged (STATUS.md, P-0061, F-0027): 1882 embargos judgment
  (p. 383) places Maria Joaquina as Ladisláo's daughter and Francisco Leocádio as
  son-in-law — contradicts PRB-0009-gen1 item 4. Image verification pending.
- **P-0016 record-coverage**: two critical Armond leads added from 2026-08-08 transcripts:
  "Ladislao Egidio [?Armonde]" signature (p. 150, 1873) and "[Philos?] José Ferreira
  Armond" as FL's daughter's husband (p. 258, 1880).
- **Test fix**: `test_relative_markdown_links_resolve` now skips `research/from-retrieval/`
  (gitignored retrieval-agent working area whose OCR transcripts contain link-like artifacts).
- GEDCOM regenerated (7.0, 2704 lines).

### Corrected — two-Simplícios error and CIV-0013 transcription (2026-08-07 third pass)

The second pass of 2026-08-07 introduced a systematic error by misidentifying
"Simplício José Ferreira de TOLEDO, solteiro, quatorze annos" (item 6 in the
1867 JC inventário, PRB-0008 p8) as our Simplício José Ferreira ARMOND (P-0016).
These are DIFFERENT people: JC's own son has the Toledo surname and died before
1879; P-0016 (Eliza's husband) has the Armond surname and is NOT JC's son. The
second pass propagated this error across seven files; the third pass reverses it.

**The correct, evidence-backed conclusion (restored this pass):**
Eliza Balbina de Toledo (P-0017) IS the daughter of José Cezário de Toledo Lima
(P-0054) × Claudina Brandina de Jesus (P-0055), family F-0026. Evidence: PRB-0006
(1879 Matilde inventário, Film 2 triage), which lists "5º Simplicio José Ferreira
Armond, cazado com D. Eliza Balbina de Tolledo" as representante #5 under heir #4
(JC × Claudina). Under 19th-century Brazilian inheritance law, a married woman
appeared through her husband as legal representative; Simplício is named first as
Eliza's legal actor — Eliza is the heir.

**CHANGELOG entries affected by this error** (from the second pass — now reversed):
- "PRB-0006 corrected: ...remove the misread that Eliza is JC's daughter..." (WRONG)
- "PRB-0008: PRIMARY source confirming Simplício (P-0016) as son of JC..." (WRONG)
- "PRB-0009: independently confirms Simplício as JC's representante..." (WRONG)
- "Data correction (F-0026, P-0016, P-0017): Simplício added as child, Eliza removed" (WRONG)

Files corrected this pass: `F-0026` (P-0017 reinstated as structured child, P-0016
removed), `P-0016` (F-0026 removed from family_ids), `P-0017` (F-0026 reinstated,
notes corrected), `PRB-0006` (abstract/notes corrected to affirm Eliza's parentage),
`PRB-0008` (title/notes corrected — item 6 = JC's son, NOT P-0016), `P-0061`
(Francisco Leocádio corrected — alive as herdeiro #2 in 1879; "falleceu antes da
morte" refers to his wife, not him), `F-0027` (Francisco Leocádio note corrected).

**CIV-0013 transcription corrected** from higher-quality image re-read: declarant
is "Silvio/Goistos Barrozo" (not "[Gustavo?] Barroso"); death time is 3:30 AM (not
1:30 PM); doctor is "Carlos Antonio Rodrigues" (not "Deslandes"); address is
"Rua Pres. de Azevedo 100" (not "[Paes de Azevedo]"); city Itaperuna confirmed.

**PRB-0009 (Ladisláo inventário) clarifications:** the p4 curator "Simplicio Jaci
Ferreira de Toledo" has the Toledo surname, not Armond — the prior identification of
this person as P-0016 is marked unconfirmed. Two-Simplícios note added to distinguish
JC's son (item 6, b.~1853, de Toledo surname) from P-0016 (Armond surname).

**P5b data noted** in PRB-0006 and F-0027: heir #5's representantes (Carolina
Leopoldina Marques's six named children) and heir #6 (Aureliano de Salles Tolledo ×
Marianna Euphragia de Tolledo) recorded. Conflict with F-0027 Aureliano note
("Marciana Espro[n?]de") flagged for re-check of PRB-0009.

### Added

- Catalogue **PAR-0025** (1777 original parish baptism, Minas do Piracatu, Manga
  parish, Bispado de Pernambuco) — the baptism of "Maria", daughter of Amaro da Silva
  Xavier (P-0059) × Ignez Francisca de Lima (P-0060). Primary source naming all four
  grandparents and extending the Toledo line to Portugal. New entities: `P-0064`
  (Amaro da Silva Barreto, Guimarães, Portugal), `P-0065` (Perpétua da Silva, São
  Paulo), `P-0066` (João Rodrigues de Mello, Viana, Portugal), `P-0067` (Maria
  Francisca Cordeira, Villa de Ouro), `F-0031` (Amaro Barreto × Perpétua), `F-0032`
  (João Rodrigues × Maria Francisca). DOC-0061 added.
- Catalogue **PAR-0026** (2019 ecclesiastical certidão of 1838 São José del-Rei
  baptism of Carolina, daughter of Cezário José da Silva Lima): corroborates Amaro ×
  Ignez parentage; adds Cezário as documented_child on F-0029. DOC-0062 added.

- Catalogue **CIV-0024** (certified death extract of António Ladislão de Toledo, died
  11 February 1909 at Fazenda da Concórdia, Thebes district, Leopoldina MG; Termo Nº 6,
  folhas 144–145). Death date **11 February 1909** (not 12th — declarant said "hontem").
  Names father Ladislao Igidio Ferreira de Toledo (`P-0056`) and mother "Mathilde Luiza
  de Toledo" (new name variant for `P-0027`; non-family informant's simplification of
  "Mathilde Maria de Jesus"). New entities: `P-0063` (António Ladislão de Toledo,
  Ladisláo × Mathilde child #7, "surdo e mudo"), `E-0058` (death event). DOC-0060
  added; `F-0027` updated (P-0063 moved from documented_children to structured children).
- **Confirm four Lemos siblings** from Itaborahy baptism images (7 August 2026 reads):
  Maria (b.1832), Anna (b.1834), Thomaz de Lemos Pereira (b.1836), Polidoro (b.1838),
  all with parents Manoel de Lemos Pereira × Maria Thereza de Jesus (`F-0025`). Added
  as documented_children on `F-0025`; individual source cataloguing pending.
- **Toledo direct ancestors** added to `data/record-coverage.yaml`: `P-0054` (José
  Cesário de Toledo Lima), `P-0055` (Claudina Brandina de Jesus), `P-0027` (Mathilde
  Maria de Jesus), `P-0056` (Ladisláo Egídio Ferreira de Toledo), `P-0057` (Capitão
  João José Ferreira de Toledo), `P-0058` (Ritta Angélica Rodrigues), `P-0059`
  (Alferes Amaro da Silva Xavier), `P-0060` (Ignez Francisca de Lima).

### Changed

- **PRB-0006 corrected:** Title, abstract, reliability and notes updated to remove the
  misread that Eliza Balbina de Toledo (P-0017) is a daughter of JC × Claudina. The
  transcription correctly reads item 5 as "Simplicio José Ferreira Armond, cazado com
  D. Eliza Balbina de Tolledo" — naming Eliza as Simplício's wife, not as a listed
  representante. Two independent 1867 inventários (PRB-0008, PRB-0009) list JC's
  children without Eliza, rejecting the daughter hypothesis.
- **PRB-0008 corrected:** Page count corrected from "nine" to "eight" (cover gen1,
  p2–p5, p8, p9). Page p6 was NOT catalogued — the previous `catalogue_reference`
  incorrectly included it. P6 is critical: it holds the year of JC's death (p5 breaks
  off after "dois de Setembro"). Limitations expanded to note pp 2–4 as catalogued
  but untranscribed. Simplício's middle name discrepancy (Jaci in PRB-0009 vs. José
  in PRB-0008) flagged in both records' limitations.
- **`P-0059` and `P-0060` updated:** F-0031 and F-0032 added to family_ids; notes
  updated with confirmed parents and Meia Ponte / Barbacena birthplace conflict.
- **`F-0029` updated:** PAR-0025 and PAR-0026 added to partner_relationship source_ids;
  "Maria" (PAR-0025) and "Cezário José da Silva Lima" (PAR-0026) added as
  documented_children.
- **PAR-0026 limitations expanded:** Added that the certidão issuance date and
  certifying archivist's name are not legible in the delivered image.

- **`E-0054` (JC death date):** Updated from `kind: before, text: 1867-03-04` to
  `kind: exact, value: 1866-09-02`. PRB-0008 p5 (Claudina's inventariante oath,
  7 March 1867) records her sworn declaration: "seu marido fallecera no dia dois de
  Setembro." Year 1866 contextually inferred (p6 not catalogued). PRB-0008
  transcription updated with p5 content.
- **P-0055 note corrected:** Claudina Brandina de Jesus was alive on 7 March 1867
  (physically present and taking the oath in PRB-0008 p5). Prior note stated she
  "died before 4 March 1867" — wrong. Death bounded to after 7 March 1867 and before
  1879 (PRB-0006).
- **PRB-0009 corrected:** The p2 text "é viúva, cuja [morte] falleceu depois do
  Inventariado" was misread as Claudina being deceased. Correct reading: JC (Claudina's
  husband) died after Ladisláo. PRB-0009 abstract, notes and limitations updated with
  pp 3–5 findings.
- **P-0027 (Mathilde) name variant added:** "Mathilde Luiza de Toledo" from CIV-0024
  (non-family informant's simplification). Signed the March 1867 proceedings in person
  noted in P-0027.
- **F-0027 (Ladisláo × Mathilde) children restructured:** Francisco Leocádio (P-0061)
  and António Ladislão (P-0063) both moved from documented_children to the structured
  children list, correcting a consistency gap where modelled entities remained as
  documented entries.
- **E-0055, E-0056, E-0057 retired** in `id-ledger.yaml`: pre-allocated IDs that were
  never used (JC's 1813 baptism illegible at delivered resolution; Barbacena 1812/1816
  marriage images were byte-identical duplicates of PAR-0020/PAR-0021).
- **PAR-0005 date corrected** (second re-read, 7 August 2026): Suzana Rita Brandão born
  20 August 1875, baptized 22 March 1876. Previous session had "11 August 1865, 22 March
  1866" — misread of "vinte" as "onze" and "setenta" as "sessenta." PAR-0005, E-0035,
  P-0020 corrected.
- **PRB-0009 (Ladisláo inventário) new entity added to children:** `P-0061` (Francisco
  Leocádio de Toledo) added to structured children list of `F-0027`; removed from
  documented_children.

- Catalogue **PRB-0008** (José Cesário de Toledo Lima × Claudina Brandina de Jesus
  inventário, 1867, Concórdia/Rio Pardo, MG; 8 pages; archive [38403 268]). **PRIMARY
  source confirming Simplício (P-0016) as son of JC × Claudina** — from p8, item 6:
  "Simplicio José Ferrara [Ferreira] de Tolledo, Solteiro de quatorze annos." Cover
  PRIMARY-CONFIRMS Claudina's full name "Claudina Brandina de Jesus". Event E-0054
  (JC death, before 4 March 1867) created.

- Catalogue **PRB-0009** (Ladisláo Egídio Ferreira de Toledo inventário, 1867,
  Concórdia/Rio Pardo, MG; 5 pages). Lists Ladisláo's 8 children; p2 independently
  confirms Simplício as JC's representante #6 (second primary source). New entities:
  P-0061 (Francisco Leocádio de Toledo — Ladisláo's child #4, predeceased), P-0062
  (Maria Joaquina de Jesus — uncertain name, Francisco's wife), F-0030 (couple family).
  Confirms JC (P-0054) as Ladisláo's child — upgrades F-0027 relationship to confirmed.

### Changed

- **Data correction (F-0026, P-0016, P-0017):** Eliza Balbina de Toledo (P-0017) was
  incorrectly placed as a daughter of José Cezário de Toledo Lima in F-0026, based on a
  misread of PRB-0006. PRB-0008 and PRB-0009 confirm Simplício (P-0016) is JC's son;
  Eliza is his wife. F-0026 corrected: Simplício added as child, Eliza removed.
  P-0017 family_ids updated; parentage now unresolved. New material conflict #14 added
  to STATUS.md. P-0054, P-0055, P-0056 notes updated.

- **PAR-0005 re-read confirmed** (no data change): the retrieval agent's re-download
  was byte-identical to existing evidence. Re-reading confirms the existing transcription
  (Suzana born 11 Aug 1865, baptized 22 March 1866, transcript presented 24 Nov 1882).

- Catalogue **PAR-0023** (Ladisláo Egídio Ferreira de Toledo × Mathilde Maria de
  Jesus marriage, 8 May 1810, São João del Rei; ARK 3:1:939N-GW99-VX). **PRIMARY
  source confirming Matilde's parents: Alferes Amaro da Silva Xavier (P-0059) ×
  Ignez Francisca de Lima (P-0060)** — the last open item on the Toledo apical
  couple. New entities: P-0059, P-0060, F-0029 (Amaro × Ignez family), E-0052
  (marriage event). Explains prior bounded-negative Barbacena sweep: couple married
  at SJdRei, not Barbacena.
- Catalogue **PAR-0024** (Manoel Muniz Byttancourt × Francisca Roza do Espírito
  Santo marriage, 1 Feb 1845, N.S. Mãe de Deus, Povoação, São Miguel;
  SMG-PV-MAEDEDEUS-C-1841-1854, folio 73r). Marriage confirmed; event **E-0053**
  created. Parents present but illegible at scan resolution. F-0020 updated.
- Catalogue **PRB-0007** (1862 traslado of Fazenda da Concórdia purchase deed, ARK
  3:1:3QHJ-RQWY-RZLV). Tightens Ladisláo's (P-0056) death bound from before 1877
  → **before 2 August 1862**.
- Catalogue **PAR-0022** (João Muniz Bittencourt's own 1845 baptism, N.S. Mãe de
  Deus, Povoação, São Miguel; DGS 5228858 img 63) and event **E-0051**. Birth year
  confirmed as 1845 (corrects c.1847 estimate). **Francisca Roza do Espirito Santo
  (P-0047) upgraded to confirmed mother** of João (P-0019) — first direct
  attestation; previously strong-evidence only. F-0020 parent relationships updated.

- Add a **dedicated mobile layout** to the family-tree viewer. Below 700px the
  horizontal pedigree is replaced by a phone-native **focus view**: one person
  centred at a time with tappable rows for parents, partners, children and siblings,
  a back stack and a jump-to-subject control, the nationality flag and
  relationship-to-subject inline, and a "Full details" button. Tapping a name
  re-centres the view, so the whole tree is walkable one screen at a time. Same data
  and i18n as the desktop tree (chosen at runtime by viewport, desktop pedigree
  untouched); the detail panel becomes a bottom sheet, inputs are 16px to stop iOS
  focus-zoom, and touch targets are enlarged. New keys `mobile.*` (en + pt-BR).
- Extend the **Muniz Bittencourt line two generations into the Açores** from Manoel
  Muniz Bytancourt's own 1866 Povoação (São Miguel) death (`PAR-0015`): it corrects
  João's father's name (Manoel **Muniz** Bytancourt `P-0042`, not the 1915 óbito's
  "Luiz"), names João's mother **Francisca Roza do Espirito Santo** (`P-0047`) and
  primary-confirms the Azorean grandparents **João Muniz Bytancourt** (`P-0048`) ⚭
  **Maria Jacintha de Medeiros** (`P-0049`, family `F-0023`) — **resolving material
  conflict 6**'s open mother. Adds Manoel's death and approximate-birth events
  (`E-0047`, `E-0048`) and reworks `F-0020` (Francisca added as spouse; João's
  maternal link strong-evidence).
- Name the **Bohrer immigrant boundary** from Francisco José Bohrer's own 1888 Nova
  Friburgo will (`PRB-0005`): parents **Jacob Bahrer** (`P-0050`) ⚭ **Catharina
  Mayer** (`P-0051`, family `F-0024`), and his declaration "natural deste termo" —
  so Francisco José (`P-0034`) is Brazilian-born and the immigrant generation is his
  parents (nationality set to Brazilian). The will confirms his four children
  (upgrading Joaquim `P-0030` to confirmed; Laura and Fernando added as documented
  children on `F-0016`) and names Rosa's brother Candido Pereira de Lemos (a Lemos
  lead). The primary "Bahrer/Mayer" spellings are kept; the secondary Swiss-Soleure
  "Borer/Moser" reading is recorded only as a variant/lead.
- Extend the **Bohrer maternal (Lemos) line one generation** from Rosa Eugenia de
  Lemos's own 1835 Itaboraí baptism (`PAR-0016`): parents **Manoel de Lemos Pereira**
  (`P-0052`) ⚭ **Maria Thereza de Jesus** (`P-0053`, family `F-0025`), both natural
  of Itaboraí (so Rosa is Brazilian-born). The register gives only the forename
  "Roza", so the identity is strong-evidence (unique couple/parish/date match,
  corroborated by the 1879 marriage venue and the will's Candido Pereira de Lemos,
  added as a documented sibling). Resolves the earlier "weakened" Lemos doubt — the
  apparent childbearing gap was an indexing artifact. Adds baptism event `E-0049`;
  Rosa (`P-0035`) updated with parents, event and the "Roza" variant.
- Extend the **maternal Toledo line three generations** and resolve `P-0027`
  (Mathilde)'s orphan status, from Mathilde Maria de Jesus's 1879 Leopoldina estate
  inventory (`PRB-0006`, folios 6/8/9). Eliza Balbina de Toledo (`P-0017`) is heir #4
  José Cezário de Toledo Lima's (`P-0054`) fifth representante, so her parents are
  **José Cezário de Toledo Lima × Claudina [Brandina de Jesus]** (`P-0055`, family
  `F-0026`) and her grandparents **Mathilde Maria de Jesus × Ladisláo Egydio Ferreira
  de Toledo** (`P-0056`, family `F-0027`). **Corrects** the `PRB-0004` hypothesis —
  Antonio Zeferino de Toledo × Maria Perpétua are heir #3 (Eliza's uncle/aunt), added
  as a documented sibling — and **resolves the two same-named Ladisláo** (elder =
  Mathilde's husband; the 23-year-old namesake = Eliza's brother). Eliza's seven
  siblings are recorded as documented children on `F-0026`; `P-0017`, `P-0027` and
  `PRB-0004` updated. Watch the near-identical inventariante Cezário José de Toledo
  (heir #7) vs heir #4 José Cezário de Toledo Lima — kept distinct.
- Extend the maternal Toledo line to **Barbacena** from a re-synced retrieval batch.
  The 1821 baptism of Carolina (`PAR-0017`) places **Ladisláo Egídio Ferreira de
  Toledo** (`P-0056`) × **Matilde** (`P-0027`) at Barbacena and corroborates the
  `F-0027` union; his parents are modelled as **Joaquim José Ferreira de Toledo**
  (`P-0057`) × **Ritta Angélica Rodrigues** (`P-0058`, family `F-0028`) from their
  legible c.1786 marriage (`PAR-0018`). The Ladisláo→Joaquim José edge is
  **strong-evidence, not confirmed** — the connecting 9 Sep 1787 baptism is ink-bled
  and only partly legible (flagged for a clean re-scan; since confirmed and the father
  re-read as João José — see below). Joaquim José's and Ritta's
  own parents (Gaspar Ferreira × Gertrudes Maria de Toledo of Vila Rica; João
  Rodrigues do Valle × Izabel Ribeira) are named in `PAR-0018` but kept as leads, not
  modelled. The direct line now reaches generation 8.
- **Confirm** the Ladisláo → Joaquim José × Ritta parentage edge (previously
  strong-evidence) from Ladisláo's own 9 September 1787 Barbacena baptism (`PAR-0019`,
  event `E-0050`). The base scan was illegible from ink bleed-through; the retrieval
  agent recovered the filiation by image processing (the `-alt` derivative), and the
  parents ("[Joaquim] José Ferreira de Toledo e de Dona Ritta Angelica Rodriguez") and
  the date read clearly on the recovery. Both the original and recovered scans are held
  (DOC-0052); `F-0028` and `P-0056` upgraded to confirmed.
- Corroborate the Toledo apical couple with two of Ladisláo's sisters' marriages —
  Anna Belizaria de Toledo (1812, `PAR-0020`) and Carolina Francelina de Toledo (1816,
  `PAR-0021`, "Capitão João José Ferreira de Toledo") — added as documented children on
  `F-0028`. Both clearer records give the father as **João José**, so `P-0057` is
  renamed from the ink-bled "Joaquim José" to **João José Ferreira de Toledo** (Capitão),
  the old form preserved as a source variant. Record the **bounded negative** for the
  Ladisláo × Matilde marriage (absent from the Barbacena Piedade books 1793-1822, read
  cover-to-cover): Matilde Maria de Jesus's (`P-0027`) own parents are now the single
  open item on that couple — she married in her home parish, still to be pinned.
- Catalogue the Santa Luzia de Carangola parish (religious) marriage cluster from the
  retrieval sync (3 sources). Deocleciano's 1916 parish marriage (`PAR-0012`) is the
  religious counterpart of the civil record (sourcing the same event `E-0001`); it
  primary-confirms Luiza's parents and **resolves material conflict 12** — her father is
  Secundino (Maria) de Azevedo, so the `CIV-0006` "Sebastião" reading was a misread. Two
  more sisters of Deocleciano are added as documented children on `F-0007`: Joventina
  (`PAR-0013`, m.1916) and Mercedes (`PAR-0014`, m.1917), both born in Carangola —
  dating the family's Sapucaia→Carangola move. Evidence `DOC-0043`–`DOC-0045`; Isaltino
  (1918) recorded as a collateral lead.
- Adopt the principle that a pre-civil-registration **parish baptism is the birth
  record** (same evidentiary level as a civil birth certificate): it establishes the
  birth date and birthplace, so create a birth event from it where the birth is not
  otherwise recorded (`research/README.md`, "Baptism as a birth record"). Apply it:
  add Susanna Rita Brandão's birth (`E-0041`, 11 Aug 1865, Sapucaia, from her baptism
  PAR-0005), and upgrade Deocleciano's birth (`E-0032`) from an age-inferred estimate
  to confirmed (June 1892, Sapucaia) now that his own baptism (PAR-0004) is in hand.
  Also add the approximate birth events the completeness checklist requires for the
  five óbito-documented ancestors (inferred from age at death): João (`E-0042`, ~1847,
  **Ilha de São Miguel** — structurally surfacing his Azorean birthplace), José do
  Rego Brandão (`E-0043`, ~1833), Rita (`E-0044`, ~1847), Antonio Caetano Machado
  (`E-0045`, ~1798) and Ignacia Maria de Jesus (`E-0046`, ~1813).
- Catalogue the Sapucaia/Carangola death registers from the retrieval sync (5 óbito
  sources). João Muniz Bittencourt's 1915 death (`PAR-0007`) records him "natural da
  Ilha de São Miguel" (Açores) — **resolving material conflict 6**: he was the Azorean
  immigrant (nationality Portuguese) and it names his father Manoel Luiz Bittencourt
  (`P-0042`, family `F-0020`). The maternal Brandão/Machado deaths extend those lines
  two generations: José do Rego Brandão's 1912 death (`PAR-0008`) names his parents
  (`P-0043`/`P-0044`, `F-0021`); Rita's 1898 death (`PAR-0009`); Antonio Caetano
  Machado's 1868 death (`PAR-0010`, resolving the "Castro/Caetano" reading to Caetano)
  and Ignacia Maria de Jesus's 1878 death (`PAR-0011`, Rita's probable mother; couple
  `F-0022`). Adds 5 ancestors, 3 families, 5 death events (`E-0036`–`E-0040`) and
  evidence `DOC-0038`–`DOC-0042`. Damazio Muniz Bitencourt (a probable São-Miguel-born
  brother of João), a "José Armond" in Carangola, and an Azevedo-infant record are
  recorded as leads.
- Occupations completeness pass from evidence already in hand: add attested
  professions to the direct-line principals — Geraldo Paz Armond *padeiro*
  (CIV-0002, alongside the existing *aposentado*), Antonio Engracio Filho
  *negociante* (CIV-0017), and João Gonçalves Bohrer *lavrador* (CIV-0016, 1924) →
  *comerciante* (CIV-0014, 1970). Each is attributed to the record's own subject
  (the "industriário" in CIV-0014 is the declarant, deliberately excluded), and
  the 1831 Curral Novo census (GOV-0002, `context_only`) is deliberately NOT used
  for P-0016 — it names the elder Barbacena namesake, not this Simplício.
- Catalogue a new Santo Antônio de Sapucaia (RJ) parish cluster from the retrieval
  sync: Deocleciano Muniz Bittencourt's own 1892 baptism (`PAR-0004`), Susanna Rita
  Brandão's 1866 baptism (`PAR-0005`), and Anna Muniz Bittencourt's 1885 baptism
  (`PAR-0006`). Adds Susanna's parents José do Rego Brandão (`P-0040`) and Rita
  Ignacia de Jesus (`P-0041`) as new ancestors with family `F-0019`; baptism events
  `E-0034`/`E-0035`; Anna as a documented sibling of Deocleciano on `F-0007`; and
  upgrades Deocleciano's parentage to confirmed (settling the father's name as
  "João"). Evidence `DOC-0035`–`DOC-0037`. Collateral Muniz Bittencourt couples and
  a non-Muniz "Antônio Firmino Bittencourt" namesake family recorded as leads.
- Add a GEDCOM exporter (`scripts/export_gedcom.py`, `make export` /
  `make export-bundle` / `make export-legacy`) rendering the canonical YAML to a
  portable genealogy file in **GEDCOM 7.0 by default** (the current standard) or
  **5.5.1** (`--gedcom-version`, widest commercial-site import). It is a **full
  backup**, no redaction: people, families, events, citations, living people in
  full, transcriptions, `OBJE` records referencing the `evidence/` scans, and
  `rejected` edges flagged (`QUAY 0`, never as fact). Hypotheses are included and
  flagged (`QUAY 1`); attested `documented_children` become standard synthetic
  `INDI` + `CHIL` nodes (export-only `@DOC…@` xrefs, no person entity minted).
  `make export-bundle` writes a **GEDZIP** (`.gdz`) packaging the GEDCOM plus the
  scan files. The `.ged` is committed as an in-repo backup; `.gdz` bundles and the
  5.5.1 file are gitignored. Adds `tests/test_export_gedcom.py`.
- Add an optional `sex` field (`male` / `female` / `unknown`) to the person schema
  and template, populated on all 39 people, so the export can set `INDI.SEX` and
  assign a family's `HUSB` / `WIFE`. Derived from each person's cited vital records
  and documented spousal or parental role, never from a name.
- Catalogue two records from the retrieval sync: Cidália's own 1930 birth
  registration (`CIV-0022`, Alvorada) and a third Armond daughter — Aristides
  Ferreira Armand's 1894 marriage to João Rodrigues Braga (`CIV-0023`, Boa Família,
  Muriaé). Cidália's birth confirms her date, parents and all four grandparents;
  Aristides is added as a documented child of Simplício × Eliza (F-0006), a sister
  of Aristão and Marfiza, giving a fourth attestation of Simplício's signed name and
  Eliza's "Elisa Balbina de Jesus" variant. Adds DOC-0033/DOC-0034 and strong
  Simplício-line locality leads (Boa Família/Muriaé 1894; Rio Pardo/Argirita ~1875).
- Add the missing ancestor birth events from records already in hand, so the
  grandparents' and great-grandparents' viewer cards show their dates: Geraldo
  (E-0029, 30 Jan 1915, Rosário da Limeira MG) and Cidalia (E-0030, 15 Sep 1930,
  Alvorada MG) from their 1952 marriage (CIV-0002); and approximate births inferred
  from ages for Aristão (E-0031, c.1879), Deocleciano (E-0032, c.1892, Sapucaia RJ)
  and Luiza (E-0033, c.1898, Muriaé MG). Applies the person-completeness rule
  consistently (as already done for P-0010/P-0014/P-0015).
- Catalogue Liliosa Paz Armond's death (event `E-0028`, 16 April 1946, Eugenópolis)
  from a clearer view of the Geraldo × Cidalia 1952 marriage (CIV-0002), resolving
  the long-open Liliosa death-date gap (material conflict 2) and recording her
  Eugenópolis birthplace; her parents remain the next target (Eugenópolis óbito).
- Ingest Aristides Muniz Bittencourt's 1922 Carangola baptism (`PAR-0003`) from the
  retrieval drop: adds Aristides as a documented child (Antenor's brother) on
  F-0001, establishes Luiza's parents as new ancestors — José Secundino de Azevedo
  (P-0038) and Thereza Fernandes de Azevedo (P-0039), family F-0018 — corroborated
  by CIV-0001, adds Luiza's "Secundina" name variant, and fixes the family's
  Carangola (MG) origin. Plus DOC-0032.
- Record two owner-confirmed documented collaterals: Marfiza Ferreira Armond
  (1873–1962), Aristão's sister, on F-0006 from her 1962 civil death (CIV-0013);
  and Eunir Bohrer (b.1924), Iris's brother, on F-0005 from his 1924 birth
  (CIV-0016). Both now appear in the viewer's Siblings/Children.
- Record Maria Aurora Guimarães's five siblings — José (1901), Maria da Conceição
  (1906), Sebastião (1909), João José (1912) and Maria de Lourdes (1915) — as
  `documented_children` on F-0008 from the same 1915 collective registration
  (CIV-0007) that documents her. A completeness gap found while validating the
  Siblings/Children feature; they now populate her Siblings and her parents'
  Children. Also clarified the Francisco José × Rosa marriage event (E-0026):
  "1879" is only the justificação (upper bound) date — the wedding was decades
  earlier, since their son was already a father by 1890.
- Add a **Children** section to the viewer, mirroring Siblings: a person's
  children — modelled `P-` children plus the family's `documented_children`, with
  possibly-living ones omitted — computed from the families where the person is a
  partner, shown as bullets below Marriages & partners. Reuses the existing
  `documented_children` field (no new data or schema change). Covered by a
  data-loader unit test and en/pt-BR strings.
- Add a **Siblings** section to the family-tree viewer, shown below Parents in a
  person's detail. Siblings are drawn from a new optional `documented_children`
  list on the family schema — attested collateral children (each with
  `source_ids`) that are deliberately not modelled as their own person entities —
  together with any deceased modelled children of the same parents.
  Possibly-living siblings are omitted entirely. Populated for the Bohrer line:
  Celina's sibling Alberto (CIV-0019) and Joaquim José's brother Guilherme Samuel
  (CIV-0019). Covered by a new data-loader unit test and en/pt-BR strings.
- Extend the Bohrer maternal line to Celina's grandparents from three retrieval-drop
  records: Alberto Bohrer's 1890 birth (`CIV-0019`), an 1891 sibling birth
  (`CIV-0020`), and Francisco José Bohrer × Rosa Eugenia de Lemos's 1879 marriage
  (`PAR-0002`, a parish record). Adds four ancestors (P-0034–P-0037), families
  F-0016/F-0017, marriage event E-0026, and DOC-0029–DOC-0031. The grandparent
  links are strong-evidence; Celina's own parentage confidence is unchanged. See
  `logs/2026-07-30-bohrer-maternal-line-extension.md`.
- Catalogue two Engracio-line civil deaths from the retrieval drop: Antonio
  Engracio Filho's 1964 death (`CIV-0017`) and Maria Aurora Guimarães's 1991
  death (`CIV-0018`). Adds death/birth events for P-0010, a death event for
  P-0011, new ancestors P-0032/P-0033 (Cidalia's paternal grandparents) with
  family F-0015, a marriage attestation on F-0012, and DOC-0027/DOC-0028. See
  `logs/2026-07-30-engracio-deaths-ingest.md`.

### Changed

- Codify the "do your work" retrieval-drop cycle in AGENTS.md: orient from
  `FINDINGS.md` + the triage ledger + the CSV before opening images, diff the drop,
  value-gate each new image (leads-not-evidence, privacy, parish-vs-civil, and the
  AI-generated FS-tree-portrait caution), ingest with reciprocal back-references,
  finish with the completion protocol, and end by reviewing the agent's plans and
  FINDINGS to give feedback.
- Resolve material conflict 1: Cidália's own birth registration (CIV-0022) fixes her
  birth at 15 September 1930, superseding the "15 November" variant. Upgraded her
  birth event (E-0030) and her parentage in F-0012 to **confirmed** (direct primary
  from her own birth record).
- Correct and complete CIV-0002 from a clearer alternate view: Cidalia's father is
  named "Antônio Engrácio de Souza" (correcting the earlier obscured "Antonio
  Engracio Filho" reading) with an exact birth 15 June 1894 — refining P-0010's
  birth event E-0024 — and Maria Aurora's birth is confirmed as 1 January 1904.
  P-0010 keeps both name forms ("Filho" distinguishes him from his father P-0032).
- Complete CIV-0006's transcription from the newly synced inteiro-teor images (the
  1916 marriage act was previously "pending, low contrast") and link CIV-0001 to
  Luiza's now-modelled parents (P-0038/P-0039, F-0018).
- Set P-0016's preferred name to "Simplício José Ferreira Armond" (owner-confirmed
  full name) — it matches his autograph signature (PRB-0002) and the two 1880s
  Leopoldina probate records; the shorter source forms "Simplicio Armand" (CIV-0005)
  and "Simplício Ferreira Armond" (CIV-0013) stay as variants. Coverage note and
  the inventory identity label updated to match.
- Transcription deep-dive: verified every source transcription against the images
  where available and confirmed each aligns with the structured entities. Fixed two
  alignment gaps it surfaced — recorded the probate name forms "Simplicio José
  Ferreira Armond" (P-0016, from PRB-0001/PRB-0002, one bearing his autograph
  signature) and "Eliza Balbina de Toledo" (P-0017, from PRB-0001), and added a
  birth event (E-0027) for P-0018 José Olavo Armond (25 Sep 1926, Eugenópolis; per
  GOV-0001 and NWS-0001). Confirmed João Gonçalves Bohrer's death date (CIV-0014,
  3 Aug 1970) and Celina's Nova Friburgo origin (CIV-0016) directly from the images.
- Remove the mistaken "Infant son (1891–1892)" documented child from F-0014: a
  re-read of CIV-0020 shows the child's given name is on an unretained next folio,
  so it was a placeholder, not a record fact (kept as a noted, pending record).
- Mark P-0018 (José Olavo Armond, a granduncle) deceased, per the owner's
  confirmation that everyone from his grandparents' generation back is deceased.
- Record the owner-confirmed fuller name variants "Simplício Ferreira Armond"
  (P-0016) and "Eliza Ferreira Toledo" (P-0017) from CIV-0013, resolving the
  earlier lead caveat; preferred names unchanged pending a decision on the fuller
  forms.
- Document the `documented_children` mechanism in the governance docs: a new bullet
  in AGENTS.md's "Entity connectivity and completeness" protocol and an extension
  to the `data/README.md` person-completeness checklist. Both state that an
  attested collateral child needing no research of its own is recorded as a family
  `documented_children` entry (name + required `source_ids`, deceased only) rather
  than a full person entity, and that the viewer's Siblings and Children sections
  are built from a family's modelled children plus these entries.
- Audit every person for the Selina/Celina class of error (a preferred name less
  supported by primary records than an available variant). Found and fixed one
  analog: P-0011's preferred name changes from "Maria Amora" to "Maria Aurora" —
  three sources including her own 1991 death (CIV-0018) use "Aurora" against a
  single retrospective, certified-copy birth registration (CIV-0007) with the
  unusual "Amora". Also backed P-0027's preferred spelling "Mathilde" with its own
  source variants (PRB-0004/PRB-0002) and documented P-0018's reconstructed
  spelling ("CLAVO" is a misprint for "OLAVO"). No other under-sourced preferred
  name remains.
- Change P-0015's preferred name from "Selina" to "Celina". Three primary civil
  records spell it "Celina" — her own 1977 death (CIV-0015), her husband's 1970
  death (CIV-0014) and Eunir's 1924 birth (CIV-0016) — versus "Selina" only in the
  1949 marriage certificate (CIV-0004) and the owner's family roster (REC-0001).
  "Selina" is preserved as a documented variant; the change is recorded in the
  person's notes.
- Resolve material conflict 10: Maria Amora Guimarães (1904 birth, CIV-0007) and
  Maria Aurora Guimarães (1991 death, CIV-0018) are the same woman — both records
  name identical parents. Both name forms preserved; preferred name kept as Maria
  Amora.

### Removed

- Remove superseded research working files — the old `research/resources/` and
  `research/sources/` caches and `research/PLAN-close-simplicio-gap.md` (replaced by
  the `research/from-retrieval/` workflow) — and a redundant alternate scan of
  CIV-0005 (`evidence/references/…-recapture-spread.pdf`). CIV-0005's note is
  updated: that two-page spread was reviewed and confirmed entry 9890 but is not
  retained (the evidence model keeps one authoritative image per record).

### Fixed

- Repair and de-drift the GitHub Pages deploy (`.github/workflows/static.yml`). The
  inline build had gone stale against the viewer and would deploy a site that fails
  to load: it did not copy `i18n.js` (an `app.js` import), did not build the `fan`
  dataset (the loader hard-errors on the missing index key), wrote sources flat while
  the loader fetches them by category subfolder, and dropped the person `nationality`
  / `sex` / `occupations` fields (breaking flags and biographies). Replaced it with a
  dynamic, testable `scripts/build_pages_site.py` that copies the whole viewer
  directory, publishes deceased people verbatim (living reduced to a private stub),
  builds every entity kind, and writes sources into their category subfolders — so it
  stays in step with the viewer automatically. Sources and FAN references remain
  privacy-reduced (no transcriptions, repositories or scans published). `_site` is
  gitignored.
- Publish **deceased people's evidence on the public site** (owner directive): a
  source or FAN record about only deceased people is now deployed verbatim with its
  scan, so its card links the document image and shows the transcription. Records
  involving any living person (the owner's own birth/marriage documents) stay
  reduced — no scan, transcription or link — and their scans are never copied into
  the site (verified: CIV-0008–0012 withheld). `evidenceHref` resolves against a new
  `EVIDENCE_ROOT` that the build rewrites to the site root.
- Restore the P-0021/P-0022 → E-0007 back-links: both parents (Francisco José de
  Carvalho Guimarães and Emmerenciana Maria de Jesus) participate in their child
  P-0011's 1904 birth (E-0007) but had omitted it from their `event_ids`. This
  was the only person↔event reciprocity gap; a full connectivity and completeness
  audit (person↔family, person↔event, person↔FAN, orphan, nationality and
  vital-event coverage) found no other structural defect. See
  `logs/2026-07-30-connectivity-completeness-audit.md`.
- Document that P-0019 (João Monis Bittencourt) carries no `nationality` by
  design — his origin (an unproved Azorean lead versus Brazilian jus soli) is
  unresolved — tying the omission to material conflict 6 rather than leaving the
  field silently blank.

### Changed

- Codify an "Entity connectivity and completeness" protocol in `AGENTS.md` (both
  ends of every family/event/FAN link kept in step; catalogued records reach the
  viewer via events, not prose; deliberate omissions noted) and add a completion
  step to verify reciprocity and completeness beyond `make check`, so the class
  of gap fixed in E-0007 is caught before completion.
- Reflow the viewer toolbar to a flex layout so it accommodates the language
  selector cleanly: all six controls bottom-align on one row, the search field
  absorbs the slack, and Reset stays content-sized (adding the selector had
  pushed Reset onto a full-width second row under the 5-column grid).
- Widen the viewer's header, toolbar and summary to the full width of the tree
  box: raise `--shell-max` to the tree's 150rem cap and align the header/main/
  footer side padding to the tree's 1.5rem margins, so the controls and
  repository tiles line up with the tree instead of sitting in a narrower centred
  column.
- Name FAN reference images by ID only (`FAN-NNNN.<ext>`), dropping the
  descriptive suffix; the date, place, record type and role stay in the FAN
  record. Applies to `evidence/references/` (the FAN folder); the source-folder
  naming convention is unchanged.
- Rename the external record-retrieval workflow throughout the repository to
  "retrieval agent" terminology: the drop folder is now `research/from-retrieval/`,
  alongside the value-gate resume ledger, the 30 July read-pass research log, and
  the prose in `AGENTS.md`, `STATUS.md`, `.gitignore`, `research/README.md` and
  the affected `data/` records. Terminology and paths only; no genealogical data,
  conclusion or evidence changed. The external agent's own config must point at
  the new folder for the rename to persist across syncs.
- Ignore the entire retrieval drop directory `research/from-retrieval/` in one
  rule (previously only `output/`, `README.md` and `resources/` were listed),
  now also covering the `correspondence/` and `plans/` folders, `people.txt` and
  `FINDINGS.md`. The whole area is regenerable working data, not history; valuable
  finds are promoted into `data/`, `evidence/` or `logs/` via the value gate.

### Removed

- Remove the unused `evidence/incoming/` staging folder and its README. Nothing
  was ever staged there: owner-supplied scans are reserved an ID and written
  directly into `evidence/<category>/`, and retrieval-agent images promote from
  `research/from-retrieval/` through the value gate. Residual references in
  `README.md` and the full-text-references README were updated.

### Added

- Create the missing birth and death events for the Bohrer couple so their
  lifespans and events display: E-0019 (João Gonçalves Bohrer death, Volta
  Redonda 1970) and E-0020 (birth c.1894, Rio de Janeiro), E-0021 (Celina Bohrer
  death, Volta Redonda 1977) and E-0022 (birth c.1900, Nova Friburgo) — dates
  taken from the death ages, places from the records. They had catalogued deaths
  but no event, so the viewer showed "Dates not established".
- Add a person-completeness checklist to `data/README.md` (populate name,
  privacy, nationality, name variants, birth+death events with places, family
  links, occupations and notes on every person create/update) so vital events
  and other fields are not missed again.
- Add a `nationality` field to the person schema and surface it in the viewer:
  each card now shows, below the name, the lifespan, the birthplace and the
  nationality, and the details overview gains a Nationality row. Nationality is
  populated evidence-based — Brazilian by Brazilian birth, Portuguese for Vicente
  José de Carvalho Guimarães (CIV-0007) — and left unset for João Muniz
  Bittencourt (P-0019), whose nationality is genuinely contested. Covered by
  `tests/js/data_loader.test.mjs`.
- Extend the maternal Bohrer line two generations from three primary Rio de
  Janeiro civil records (retrieval sync): catalogue João Gonçalves Bohrer's 1970
  Volta Redonda death (CIV-0014), Celina/Selina Bohrer's 1977 death (CIV-0015)
  and Eunir Bohrer's 1924 Nova Friburgo birth (CIV-0016); add Iris's grandparent
  generation — Valentim Martinho Bohrer + Carolina Bohrer (P-0028/P-0029, F-0013)
  and Joaquim José Bohrer + Lucinda Ferreira da Silva (P-0030/P-0031, F-0014) —
  and link P-0014/P-0015 as their children (strong-evidence). Fix Celina's origin
  to Nova Friburgo (resolving the São Leopoldo RS namesake) and record the
  civil-registered "Celina" variant. Inventory DOC-0024–0026. Two modern sibling
  death records were reviewed but withheld (collateral + living-person data).
- Add an English / Brazilian-Portuguese (pt-BR) dual-language UI to the
  family-tree viewer. A new dependency-free `family-tree-viewer/i18n.js`
  translates the chrome and controlled-vocabulary labels (event types, statuses,
  privacy); a language selector defaults to the browser language (falling back to
  English), persists the choice in `localStorage`, and encodes it in the URL hash.
  Record content (names, transcriptions, places, record types) is never
  translated. Covered by `tests/js/i18n.test.mjs`.
- Surface FAN references and source transcriptions in the family-tree viewer.
  `data-loader.js` now loads the `fan` entities and projects them per person via
  `participants`; the details panel lists each person's FAN / context references
  (role, record category, place, transcription and image link) and shows each
  source's transcription and abstract. Covered by new `tests/js/data_loader.test.mjs`
  assertions.
- Catalogue the Muriaé/Leopoldina Full-Text FAN set as FAN entities FAN-0002–
  FAN-0013 — third-party probate/notarial records where Simplício José Ferreira
  Armond (P-0016) or Aristão Ferreira Armond (P-0008) appear only in a functional
  role (creditor, witness, appraiser/louvado, attorney, party, co-owner) — each
  with a transcription and a person link. Flatten the images into
  `evidence/references/` under `FAN-NNNN-…` names, fix FAN-0001's path, remove the
  `armond-muriae-fulltext-probates/` subfolder, and preserve the Full-Text
  candidate list as `logs/2026-07-29-fulltext-muriae-leopoldina-candidates.csv`.
  Codify the references-folder rule (one catalogued FAN entity per flat,
  `FAN-NNNN`-named image) in `evidence/README.md` and `evidence/references/README.md`.
- Catalogue two Barbacena-context sources from the retrieval resources cache
  via the value gate: PUB-0002 (Antônio Henrique Duarte Lacerda's 2010 UFF
  doctoral thesis on the Ferreira Armonde family; published_genealogy,
  lead_only) and GOV-0002 (the 1831 Curral Novo population list; census,
  context_only — a Projeto Compartilhar transcription of the APM manuscript).
  Both linked to P-0016 with evidence PDFs and inventory entries DOC-0022 and
  DOC-0023. They put the anti-merge (the Barbacena Gen-2 Simplício died
  celibate) on catalogued sources without asserting the unproven bridge to this
  line.
- Complete a full per-image read pass of the `research/from-retrieval/`
  drop and catalogue PRB-0004 (a Toledo Concórdia / Ribeirão de São Bento deed
  naming Eliza's maternal grandparents Mathilde × Ladisláo Egydio Ferreira de
  Toledo and the parent couple Antonio Zeferino de Toledo × Maria Perpétua), with
  evidence image and document-inventory entry DOC-0021. Record the resulting
  hypothesis (Antonio Zeferino × Maria Perpétua as Eliza's parents) and the
  two-Ladisláo conflict without creating unverified edges; flag a Moura-family
  "Mathilde Maria de Jesus" namesake to avoid conflation.
- Gitignore the retrieval-agent working area (`research/from-retrieval/output/`,
  `research/from-retrieval/README.md`, `research/from-retrieval/resources/` and the
  local `from-retrieval-triage-ledger.md`) as regenerable, non-history working data.
- Define the initial YAML entity model and JSON Schemas for people, families,
  events, places and sources.
- Add entity and research templates, evidence-handling guidance and the initial
  document-cataloguing plan.
- Add an ID allocation ledger and automated validation for schemas, references,
  evidence quality, privacy, duplicate identities and parent-child chronology.
- Document the local workflow, implementation roadmap and policies for derived
  timelines and exports.
- Establish permanent research principles and a cumulative research log, and
  record that the source documents are absent from the worktree and Git history.
- Consolidate repository governance, remove obsolete foundation and placeholder
  documentation, and allow empty entity directories to remain untracked.
- Add a versioned document-inventory schema and validation for file integrity,
  privacy review, duplicate handling and source-allocation state.
- Version every structured entity and replace the overloaded evidence class
  with separate record category, source form, information quality and evidence
  type fields.
- Model each parent-child assertion as a separately typed and cited edge, and
  constrain event participant roles with explicit exceptional-role details.
- Split the validator into focused model, inventory, reference and genealogical
  rule modules while preserving its command-line and imported interfaces.
- Replace stored next-ID counters with derived allocation and add atomic,
  recoverable entity reservation and draft generation with dry-run support.
- Add staged validation and recoverable batch promotion for mutually dependent
  entity drafts, including rollback and interrupted-transaction recovery.
- Add a least-privilege, concurrency-cancelled GitHub Actions matrix that runs
  the frozen local repository check with pinned action and tool versions.
- Consolidate the older duplicate remote validation workflow into the canonical
  pinned, multi-version repository-health workflow.
- Consolidate project scope and operating principles into `README.md`, current
  state and planning into `STATUS.md`, and research policy and history under
  `research/`; add checks for root-document ownership and broken local Markdown
  links.
- Remove the duplicate document-cataloguing plan after retaining its unique
  source-processing order in `STATUS.md`; keep research policy, inventory and
  reproducible history as separate canonical artifacts.
- Audit the original ChatGPT genealogy conversation against the repository,
  preserve previously omitted leads and superseded interpretations without
  promoting them, and identify its 24 unavailable image attachments as the
  primary transfer gap; downgrade Aristão's proposed parentage to `hypothesis`
  because collaborative-tree support alone cannot establish `strong-evidence`.
- Recover and catalogue the first authorised record from FamilySearch
  Memories: the certified 1916 marriage of Deocleciano Muniz Bittencourt and
  Luiza Fernandes de Azevedo; add its private reconstructed image, inventory
  provenance, checksum and six directly required linked entities.
- Fix prospective entity promotion so the default command-line workflow uses
  the repository schemas, and cover the previously untested path.
- Recover and catalogue three alternate photographs of the damaged 1952
  marriage certificate of Geraldo Paz Armond and Cidalia Engracio Guimarães as
  one source; add its private evidence files, inventory provenance, retained
  birth-date conflict and six directly required linked entities.
- Consolidate `CIV-0002` to the clearest photograph under one canonical
  filename; keep the two omitted alternate views recoverable in Git history and
  preserve their FamilySearch provenance in the research record.
- Migrate the initial person block to Ahnentafel order, add privacy-minimised
  roster records for direct-ancestor positions 1–15, remap all existing
  references, and document that the identifiers remain immutable after this
  low-cost migration.
- Recover and catalogue Geraldo Paz Armond's original 1991 civil death
  registration; preserve the FamilySearch archival citation, private
  reconstructed register image, record-number conflict and source-qualified
  parentage of Aristão Ferreira Armond and Liliosa Paz Armond.
- Review the data model against three real records: distinguish reported
  co-parents from sourced partners, enforce inventory-to-source file checksum
  consistency, and add a validated missing-record coverage ledger for deceased
  direct ancestors.
- Recover and catalogue the 1949 marriage certificate of Antenor Muniz and
  Iris Bohrer; add its private reconstructed image, source-qualified marriage,
  married-name form and reported parent-child relationships.
- Audit Liliosa Paz Armond's FamilySearch Sources and Memories; document that
  the attached source is only her mention in Geraldo's 1991 death record, reject
  a 1975 newspaper PDF as her death evidence, and restore the conflicting 1946
  death dates to unresolved lead status.
- Recover and catalogue Aristão Ferreira Armond's original 1957 civil death
  registration; confirm his death, preserve the malformed FamilySearch index,
  and add source-qualified strong-evidence parentage for Simplicio Armand and
  Eliza Ferreira Armand without promoting unproved fuller name forms.
- Record the unsuccessful indexed and full-text search for Aristão's birth and
  marriage, identify São Sebastião de Leopoldina baptism image group
  `004640627` Item 3 as the bounded 1879 manual-review target, and exclude the
  marriage series ending in July 1897 as probably too early for the target
  marriage.
- Redesign `AGENTS.md` as a stable context-loading, decision and completion
  protocol that routes agents to canonical live state and task-specific
  contracts without duplicating volatile research context.
- Consolidate `STATUS.md` into a present-only operational snapshot, move
  historical ownership back to the existing canonical logs and structured
  records, clarify the policy boundary with `AGENTS.md`, and add a regression
  test against renewed status-file accumulation.
- Add a required, short and ordered `Next steps` section to `STATUS.md`,
  separating the visible tactical handoff from the detailed coverage ledger
  and longer-term strategic priorities.
- Add a concise root README entry point linking directly to the current
  objective, next-step queue, agent instructions and research-history index.
- Map Aristão Ferreira Armond's restricted baptism and marriage register
  targets, document the exhausted searchable layers, mark both coverage rows
  inaccessible, and advance the current objective to the direct-line
  FamilySearch Memories audit.
- Require highest-authorised-resolution evidence retention, record acquisition
  and resolution status with encoded pixel dimensions, and validate PNG/JPEG
  dimensions while rejecting catalogued lower-resolution working copies.
- Audit all known direct-line FamilySearch Memories in Ahnentafel order,
  identify shared and non-record artifacts, document a living-person visibility
  risk, and catalogue the three-page 2019 full-content Deocleciano–Luiza
  marriage certificate as `CIV-0006`.
- Replace five viewer-tile reconstructions with authorised original-file or
  original-image JPEG downloads, increasing retained resolution by up to
  sixteen times in pixel area while keeping superseded files recoverable in Git
  history.
- Record the unsuccessful exact, variant and bounded-register search for
  Liliosa Paz Armond's own 1946 death or burial, preserve both date leads, and
  document the January–October gap in the accessible Volta Redonda series.
- Catalogue the full-resolution March 1973 Guanabara driver-dossier index as
  `GOV-0001`, preserve its printed "Aristac" name variant, and add José Olavo
  Armond as a source-qualified strong-evidence child of Aristão and Liliosa.
- Recover and catalogue the original 1882 marriage provision for João Monis
  Bittencourt and Susanna Rita Brondão as `PAR-0001`; distinguish the issued
  authorisation from a completed ceremony, preserve the FamilySearch `1633`
  index defect, and identify the Espírito Santo parish as the next register
  target.
- Complete the corresponding ceremony-book access review: document the absence
  of a separately exposed Espírito Santo parish film series, verify from the
  Archdiocese's historical record that its chapel was the parish seat in 1882,
  and specify the exact Cúria Metropolitana request without treating the
  provision date as a completed marriage.
- Recover and catalogue the 1915 Carvalho Guimarães collective birth
  registration as `CIV-0007`; retain its authorised original-upload file,
  structure six direct ancestors, three parent groups and the reported events
  and places, preserve the Maria Amora/Aurora conflict, and keep Vicente's
  Portuguese origin at nationality level until a parish is documented.
- Preserve and catalogue six unique original PDFs from the living repository
  subject's private FamilySearch Memories as `CIV-0008` through `PUB-0001`;
  deduplicate two byte-identical birth uploads without losing provenance,
  separate four distinct manifestations of one marriage, and retain the
  Chagas dissertation as a secondary Armond research lead rather than proof of
  lineage or Azorean origin.
- Redesign the static family-tree viewer with a heritage-archival theme
  (parchment, forest green and gold, serif display, framed register cards and
  rounded-elbow lineage connectors), replace the placeholder monogram with a
  family-tree seal emblem and matching favicon, and vendor `js-yaml` locally so
  the viewer makes no external network requests and works fully offline.
- Extend the viewer to present couples with per-family marriage markers, link
  each non-private evidence file and external record from the detail panel
  while surfacing source form, quality and reliability limitations, add
  auto-fit zoom with manual controls and drag-to-pan, widen the tree canvas,
  and encode a bookmarkable view in the URL hash; keep living-person data
  minimised throughout.
- Cover the viewer's read-only data projection with Node unit tests run through
  `make check`, guard `entity-index.json` against drift from the canonical data
  directories, restore focus to the invoking card when the detail panel closes,
  and copy the vendored parser and favicon into the privacy-filtered GitHub
  Pages build.
- Audit the direct-line vital records against their document images and correct
  the source transcriptions: fix Geraldo Paz Armond's death entry number from a
  misread 39005 to 39006 (39005 is the unrelated infant on the facing page) and
  add its cause of death, registration date and son-declarant; add the cause of
  death, time and declarant to Aristão Ferreira Armond's death entry; and record
  the civil-register citation printed on Juan Carlos Muniz Armond's birth
  certificate (withheld 2026-10-11; held privately).
- Recover Antenor Muniz's (2 November 1923, Alvorada) and Iris Bohrer's
  (27 February 1929, Presidente Soares) birth facts stated as secondary
  information in their 1949 marriage certificate, which the source had wrongly
  called illegible; structure them as events E-0017 and E-0018 with the new
  place PL-0009 and note them against both coverage rows.
- Record a resolvable FamilySearch profile URL for every collaborative-tree
  lead in the record-coverage ledger, extending the coverage schema with an
  optional lead-only `url` field.
- Allow a certified copy of an official record (derivative source form with
  direct primary information) to support a `confirmed` conclusion, alongside
  original records; family recollection and collaborative trees still cannot
  confirm. Update the confidence-status policy and validator accordingly, and
  promote Juan Carlos Muniz Armond's parentage to `confirmed` on his certified
  birth certificate corroborated by his Ontario marriage record.
- Correct the 1882 marriage provision (PAR-0001): re-reading the register shows
  the couple's provision was directed to the Santo Antônio de Sapucaia parish,
  not the Espírito Santo parish (that wording belongs to the adjacent José
  Pereira Mendes entry). Repoint place PL-0005, event E-0006 and the coverage
  search target to Sapucaia, preserving the superseded interpretation, and
  refresh the STATUS snapshot counts.
- Promote to `confirmed` the events directly attested by a certified or
  original official record now that certified copies may confirm: the 1916,
  1952 and 1949 marriages (E-0001, E-0002, E-0004), the 1882 provision issuance
  (E-0006) and Maria Amora Guimarães's 1904 birth (E-0007). Parentage reported
  in another record, and births reported in a marriage record, remain
  strong-evidence.
- Add `research/familysearch-image-targets.md`, an autonomous-agent task-spec
  for retrieving restricted record images, and an `evidence/incoming/` staging
  area for un-catalogued downloads. Record the online gap-and-resource research
  session, fold the discovered resources into the coverage ledger, and update
  place PL-0009's present-day equivalence to Alto Jequitibá, MG (from IBGE
  administrative history) without changing the source-recorded birthplace.
- Unify the agent-governance documentation on `AGENTS.md` as the single source
  of truth for both Claude Code and Codex, and document the assistant/Codex
  research split. Refresh `README.md` (family-tree viewer, `CLAUDE.md` loader
  and updated layout) and give `STATUS.md` a currency pass: reprioritise the
  current objective to the now-unblocked Aristão baptism and Aristão×Liliosa
  marriage retrieval, trim the per-source list in favour of the canonical
  `data/sources/`, and record the viewer and certified-copy confirmation rule
  in the engineering state.
- Run four parallel read-only research passes (Liliosa vital records, the
  Ferreira Armond bridge, Vicente's Portuguese origin and the Sapucaia marriage)
  and fold the leads into the coverage ledger, the Codex image-retrieval
  worksheet and a dated session log without changing any conclusion: reframe
  Liliosa's 1946 death to the Barra Mansa index, place the Aristão×Liliosa
  marriage in Piacatuba/Leopoldina, identify the Simplício×Elisa marriage as the
  decisive (still unproven) Ferreira Armond bridge with the b.1784 Simplício
  doubly documented as unmarried, fix Vicente's parish as Santa Luzia do
  Carangola (mother parish Tombos), and separate the Sapucaia provision from the
  completed ceremony assento by custody. Record the Portugal/Azores
  custody-and-access workflow (100-year rule, free DigitArq/GEA images) in
  `research/README.md`.
- Add an optional, source-qualified `occupations` field to the person schema
  (each occupation cites the source that records it), enabling profession and
  wealth analysis. The recursive reference and living-person privacy checks
  cover its `source_ids` automatically; no validator change was needed.
- Preserve key research-reference documents in `research/resources/` with a
  provenance manifest: the ASBRAP "Armond, Por Quê?" article, the 1831 Curral
  Novo census transcription, the Lacerda 2010 (UFF) thesis, the Chagas 2018
  (UFMG) dissertation and a snapshot of the Senra blog — all leads about the
  historical Barbacena Ferreira Armonde family, not this line's proven ancestry.
  Record the deep-dig session (five parallel agents plus the 1831 census).
- Preserve two further Projeto Compartilhar documents in `research/resources/`
  (the 1831 João Gomes census — a married Manoel Antonio de Armond household —
  and the 1751 will/inventory of the patriarch), and add
  `logs/correspondence-log.md` recording outreach to Mauro Senra, Nilza
  Cantoni and the Piacatuba parish about the Simplício × Elisa marriage.
- Survey the owner-supplied source sites (a full Projeto Compartilhar crawl, the
  My Portuguese Gen Azores directory, and the Scribd Forjaz & Mendes "Genealogias
  da Ilha Terceira") and consolidate the leads: record the survey session log;
  add a per-locality FamilySearch catalog-ID map and an Iris Bohrer 1929-birth
  target to the retrieval worksheet; note the married Manoel Antonio de Armond
  (João Gomes 1831) as a candidate later-namesake and reaffirm, from the 1831
  census (a primary source), that the documented Armonde tree does not reach
  Piacatuba. No conclusion changed.
- Populate the new `occupations` field from held-source transcriptions for six
  deceased direct-line people: Aristão Ferreira Armond (padeiro, CIV-0005),
  Antenor Muniz (da lavoura, CIV-0004), Cidalia Engracio Guimarães (doméstica,
  CIV-0002), Geraldo Paz Armond (aposentado, stated at death, CIV-0003), and
  Francisco José de Carvalho Guimarães and Emmerenciana Maria de Jesus
  (lavradores, CIV-0007). Each occupation cites the record that states it.
- Show each person's occupations in the family-tree viewer's detail panel (a new
  source-cited "Occupation" section, minimised for living people), aggregate an
  occupation's cited sources into the person's source list, and cover the
  projection with a data-loader unit test.
- Record the owner-supplied Armond documents (Aristão's 1957 death = CIV-0005;
  Marfiza Ferreira Armond's 1962 death; José Olavo's 1975 marriage bann in O
  Processo): Marfiza is confirmed as Aristão's sister by a second primary record
  of the parents Simplício Ferreira Armond + Elisa Toledo (giving Elisa's maiden
  surname Toledo), and José Olavo's "natural de Eugenópolis" fixes the family's
  locus as Eugenópolis, MG — redirecting the Aristão×Liliosa marriage and the
  children's-birth search there, not Leopoldina. No conclusion promoted; the
  Azorean bridge stays unproven; formal source cataloguing pending the files.
- Stage the owner-supplied source files in `evidence/incoming/` (the O Processo
  newspaper, the Aristão 1957 death re-capture, and the Marfiza 1962 death image)
  for cataloguing, and record Nilza Cantoni's email reply in the correspondence
  log: the Simplício × Elisa couple likely lived in Dores do Monte Alegre (now
  Taruaçu), served by the Argirita/Piacatuba parishes; Piacatuba marriage book 1
  (1851-55, 1862-65) is a documented negative; and Elisa's Toledo family is rooted
  in Argirita (father an eleitor 1863-64; land registry 1856) — redirecting the
  Simplício × Elisa marriage and Elisa-origin search to Argirita/Taruaçu.
- Record 16 FamilySearch Full-Text hits for Aristão and Simplício Ferreira
  Armond in the Muriaé/Leopoldina probate records (staged in
  `evidence/references/armond-muriae-fulltext-probates/` with a candidates CSV):
  an 1881 Leopoldina probate documents "Simplício José Ferreira Armond casado com
  D. Eliza Balbina de Toledo" and lists Elisa's Toledo siblings and parent's
  estate; Simplício ("Capitão") and Aristão recur across the comarca's probate/
  property records. Folded into P-0016, P-0017 and P-0008. No conclusion
  promoted; formal per-source cataloguing to follow; the Azorean bridge stays
  unproven.
- Catalogue the two subject probate records from the Full-Text batch as sources:
  `PRB-0001` (1881 Leopoldina heir list naming Eliza Balbina de Toledo as wife of
  Simplício José Ferreira Armond, with her Toledo siblings) and `PRB-0002` (1884
  Leopoldina petition of Simplício as heir of the late D. Mathilde Maria de
  Jezus). Both are court_or_probate originals, linked to P-0016 and P-0017, with
  their images moved to a new `evidence/probate/` category and inventoried as
  DOC-0016/DOC-0017. The 1881 estate opens Elisa's maternal ancestry (decedent
  Mathilde Maria de Jezus); the remaining 13 Full-Text hits stay staged as FAN
  references. Simplício's own parentage is still not found.
- Catalogue the 1975 marriage bann of José Olavo Armond in the newspaper
  *O Processo* (Conselheiro Lafaiete, MG; Ano II, n.º 42, 1–15 February 1975) as
  `NWS-0001` (record_category `newspaper`), inventoried as DOC-0018 with the
  issue PDF filed under a new `evidence/newspapers/` category. It independently
  confirms José Olavo's parents (Aristão Ferreira Armond and Liliosa Paz Armond)
  and records his birthplace as Eugenópolis; P-0018 gains a name variant and the
  occupation "representante comercial".
- Catalogue the 1962 civil death registration of Marfiza Ferreira Armond as
  `CIV-0013` (owner-supplied register image, entry n.º 18892, watermarked "SEM
  VALOR LEGAL"; DOC-0019). It names her parents as Simplício Ferreira Armond and
  Eliza Ferreira Toledo — a second primary record giving Eliza the Toledo
  surname and documenting Marfiza (b. ~1873, aged 89) as a sister of Aristão.
- Add a FAN (Friends / Associates / Neighbours) reference entity type
  (`data/fan/`, `FAN-NNNN`, `schemas/fan.schema.json`) for third-party records
  where a family member appears only in a functional role, plus the first entity
  `FAN-0001` (an 1875 Muriaé procuração signed by Simplício José Ferreira
  Armond). People gain an optional `fan_references` back-link list.
- Catalogue the 1877 Leopoldina Toledo deed of sale (`PRB-0003`, two pages,
  promoted from the `research/from-retrieval/` sync via the value gate) and add
  `P-0027` Mathilde Maria de Jesus. Its clause "sua finada avó Dona Mathildes
  Maria de Jesus" (Fazenda da Concórdia) fixes Mathilde as the *grandmother* of
  Eliza Balbina de Toledo's (P-0017) Toledo grandchild set, resolving the
  mother-vs-grandmother question flagged on PRB-0001; the intervening parent
  (Eliza's) remains undocumented.

### Changed

- Restructure sources into category-prefixed entity kinds. Sources move to
  `data/sources/<category>/` with immutable category-prefixed IDs (`CIV`, `GOV`,
  `PAR`, `PRB`, `NWS`, `PUB`, `REC`) replacing the flat `SRC-NNNN` space, and
  their evidence files carry the same prefix. The validator resolves `source_ids`
  against the union of the seven source kinds, the viewer maps each prefix back
  to its folder, and `common.schema.json`, the ID ledger, per-category templates
  and the AGENTS/data/schemas/evidence docs are updated to match. IDs are
  immutable once assigned; adding a category follows a documented pattern
  (`data/README.md`). This supersedes the former "never renumber" rule only for
  this one-time re-scheme.
- Standardise evidence filenames and folders: rename the two probate images to
  the `SRC-<id>-<record-type>-<subject>-<year>-original` convention; relocate the
  13 FAN probate images from `evidence/incoming/` (staging) to a permanent
  `evidence/references/armond-muriae-fulltext-probates/`; and document in
  `evidence/README.md` that evidence categories reflect the record's origin (not
  the event) and that `references/` holds retained FAN/context images.
- Clear `evidence/incoming/`: an owner-supplied alternate scan of Aristão's 1957
  death entry (watermarked "SEM VALOR LEGAL") is a redundant recapture of the
  already-catalogued CIV-0005, so it is kept as a working reference under
  `evidence/references/` (not re-inventoried, since one authoritative image is
  kept per record) and noted in CIV-0005.
- Tighten `AGENTS.md` so the source-record (`data/sources/`) versus binary-scan
  (`evidence/`) two-layer split, the category-prefix scheme, and the
  FAN-versus-source decision are stated explicitly as non-negotiable format
  rules (imported into Claude via `CLAUDE.md`).
- Move all research history to a top-level `logs/` directory (a sibling of
  `research/`): the dated session logs, the `LOG.md` index and the
  `correspondence-log.md` now live there together, and every reference and
  internal markdown link is repointed.
- Move the validated control ledgers `document-inventory.yaml` and
  `record-coverage.yaml` from `research/` to `data/` (joining `id-ledger.yaml`),
  since they are settled, schema-validated structured data rather than research
  notes. Repoint the validator paths, test fixtures and docs. `research/` now
  holds policy, worksheets, entity drafts and reference resources.

### Fixed

- Show a person's own life events only in the viewer. The timeline projection
  attached each event to every participant, so a death that merely named a
  person as a parent (e.g. Geraldo Paz Armond's 1991 death naming Aristão
  Ferreira Armond) surfaced as that person's own death. Events now land on a
  person's timeline only when their role is the subject — principal, or
  spouse/partner in a marriage; a referenced role (parent, witness) still
  contributes the event's sources but no longer a spurious event. Regression
  test added.
