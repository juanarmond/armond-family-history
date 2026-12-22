# Cumulative research log

This is the append-only index of completed research and repository-audit
sessions. Detailed reproducible notes live under `logs/` using
`YYYY-MM-DD-short-question.md`. Later corrections must identify the earlier
entry they amend; they must not erase it.


## 2026-12-22 — Review of drop fe29857b: rulings on the identifications, three conflicts, clean-up

Question: the owner asked for recommendations on the decisions the drop left open, and ran /code-review and /simplify on
the drop's commits. Method: one reviewer enumerated by script every status the drop set or extended at strong-evidence
(137, in 30 identification questions) and weighed each against research/README.md "Confidence statuses", reading the
decisive words on PAR-0070, 0181, 0185, 0214, 0216, 0241–0244, 0248, 0274 and 0276; the rulings were then applied with
dated superseding notes. PAR-0197 and PAR-0198 (the two Joaquims) were read on the image here.

- Raised to confirmed (42 statuses): the Fernandes line (E-0237, E-0240, E-0241; F-0072, F-0074, F-0075, F-0109–F-0112),
  F-0094/F-0095, Roza Maria Angélica's baptism and parents (E-0210, E-0211, F-0092), the F-0088/F-0089 unions, and the
  deaths E-0208 and E-0245–E-0249, plus F-0086. Lowered: E-0219. Everything else stays strong-evidence; the gating
  links are named in each group: PAR-0181 is forename-only and no book survives for 1753–62; the Gueifães family rests
  on one 1859 record naming two common parents and a phonetic parish (next test: a Porto passport 1847–59, or his
  Nova Friburgo burial or inventário; a negative search of Guifões baptisms c.1824–32); the Azores on E-0156; the 1659
  marriage on elimination.
- Conflicts: "Ana gonçalves" (PAR-0275) resolved as a slip; the two Joaquims are both sons of the couple (next: the
  1836–1849 Gueifães baptisms); Maria de Medeiros's burial age is an informant's estimate (next: the BPARPD 1791
  inventário, requested 2026-12-22).
- The three archive requests: the drop's send packet records that the owner approved them on 2026-12-22 and an email
  assistant sent them from the owner's mailbox; nothing was sent from this repository.
- Portuguese degree terms one generation off in eleven older profiles and F-0086 were corrected; a test now checks
  the labels against the family graph.
- Clean-up (/simplify): duplicated transcriptions, transfer notes and provenance prose removed from the 104 new records;
  template placeholders filled; nationality per data README item 4 for four people; the Pages build drops JPEG zero
  padding; the feed no longer leaves uncommitted sources undated. Skipped, for the owner or a later engineering pass:
  computing kinship labels in the viewer instead of typing them, a structured "reading basis" field for transcriptions,
  coverage entries for the 52 new direct ancestors, the "Not found." omission entries, and the nationality rule for
  people known only by residence (older entities set Portuguese; the newer leave it unset).

## 2026-12-22 — Drop fe29857b: Joaquim José's baptism, Antonio da Silva Ferreira's Gueifães family, the Azorean and Minho lines two generations deeper, Ruivães 1637 and Viana

Question: process the retrieval drop of 2026-12-22 (`fe29857b…`, 452 files; streams fs2, lineD/lineD2/deepD, lineC/lineC2/
deepAz/deepADB, lineA/lineA2/deepADB). Owner: "please do your work" — taken, as for the two previous drops, as the
drop cycle with evidence transfer (Channel B) authorised for this task.

- Intake: pinned `fe29857b…` (contract v0; intake text unchanged). Triage audit: 115 new producer scans, all now with a
  disposition — 105 promoted, 6 reviewed-lead, 3 FAN, 1 duplicate; the 1659 Ruivães marriage, a lead since drop
  `dfb7e146…`, promoted. Every copy SHA-256-checked against the producer file.
- Read on the images here: PAR-0181 (Joaquim, 1753), PAR-0182–0184 and FAN-0026 (enlarged crops), PAR-0185 and PAR-0186
  (Gueifães 1828 and 1824), PAR-0199 (Justino, 1806), PAR-0213 (1770), PAR-0220 (Manoel, 1776), PAR-0247 (1659). The other
  transcriptions follow the retrieval side's whole readings, each source saying whether its reader re-read the entry.
- Results: São João del-Rei — Joaquim José Ferreira de Toledo's baptism (strong-evidence) and three siblings. Gueifães —
  Antonio da Silva Ferreira born 31 Aug 1828, his parents' marriage (1824) and baptisms, their parents and grandparents
  to the 1740s (24 new ancestors). Azores — the elder Manoel Muniz (1776) and Tereza do Amaral (1764) baptisms, their
  parents' marriages, baptisms and burials, the 1790 remarriage of the two widowed parents, the 1726/1734 grandparent
  marriages (15 new ancestors). Minho — the 1804 Fernandes marriage and both parent couples' (8 new). Ruivães — the 1659
  marriage decided by the 1655 bride's death; the 1637 Golespa × Branco exchange marriage (5 new); three deaths. Viana —
  Amaro Nunes (1724) and Anna Fernandes (1731) burials; their son the priest Antonio Nunes; four grandchildren.
- Conflicts kept open: the Joaquim of Justino × Maria Angélica d. 1842 vs Joaquim da Silva d. 1860 (PAR-0197/0198); Amaro
  Nunes's wife "Ana gonçalves" in one of his two death entries (PAR-0275); Maria de Medeiros's burial age (PAR-0234).
- Leads not promoted: the two Josés of the Costela (Justino's father; the 1781 one favoured), the 1637 candidate baptism
  of the 1659 bride, the 1698 candidate baptism (Viana). Corrections proposed on the retrieval side and adopted here:
  Justino's mother Quitéria (not "Victoria"); Maria Angélica's grandparents; Joaquim José's birth window (C14).
- Next: owner rulings on the strong-evidence identifications; answers to the three requests the retrieval side reports
  sent on 2026-12-22 (BPARPD, ADB, IPHAN São João del-Rei); Gaspar × Gertrudes's marriage (FamilySearch Center).

## 2026-12-21 — Drop 70e95afa: the Lisbon cases of the Ruivães heirs (PRB-0023, PRB-0024) and whole-entry re-readings

Question: process the retrieval drop of 2026-12-21 (`70e95afa…`; findings/armond-toledo.md §"★★ 2026-12-21"): three ANTT
court cases filed by the producer (320 images) and its whole-entry readings of records already held here. Owner: "please do
your work"; transfer authorised as "owner 2026-12-21: 'please do your work' (drop 70e95afa)". Six parallel reader passes
transcribed the 308 pages of the two promoted cases page by page from the images; one agent re-read the 22 held records;
two assembled and integrated the sources; the decisive pages (PRB-0023 m0052, PRB-0024 m0080) were checked here.

- **PRB-0023** (new, 102 pages) — ANTT JIM-JJU mç. 148 n.º 7, Lisbon 1783 – 8 Jun 1786: Domingos Gonçalves Figueira and
  Anna Rodrigues, "naturais de Ruivães", claim the legacies of their uncle Alferes Inácio Rodrigues Guimarães. Ruivães
  inquiry (Aug–Dec 1785), the Braga keeper's certificate that Inácio's baptism is not in the register (his entry of 22 Dec
  1785 is a justification-based insertion), certified copies of P-0080's 1691 baptism (fl. "129", "Sebastião Pires";
  the original PAR-0153 reads "[2]29", "Sebastião Roiz" — unresolved), of the 1699 baptism of Izabel (godparents
  "Salvador Rodrigues, e Izabel Rodrigues solteiros filhos de Gonçalo Jorge ja defunto, e de sua molher Maria Gonçalves"),
  of Anna's 1724 baptism ("filha legitima de João Rodrigues, e de sua mulher Joanna Gonçalves") and of the burials of
  Izabel's household (1744, 1778, 1781). No will copy and no sentence.
- **PRB-0024** (new, 206 pages) — ANTT JIM-JJU mç. 187 n.º 10, 1805–1808: the habilitação of the heirs of Manoel Rodrigues
  Valle (b. Ruivães 5 Apr 1719; will São João del-Rei 6 Jun 1793, opened Barbacena 2 Jul 1793): his will ("Falta o nome do
  Pay"; executors "meus sobrinhos" Francisco, a Coadjutor, and Antonio Rodrigues Valle, parents not stated), the 1801 São
  João del-Rei Provedoria inventory, Braga copies of the 1714 marriage (PAR-0160) and of the baptism of 25 Nov 1714 with
  "Joanna filha d[e] Maria Fernandez viuva do lugar da Quintam" (E-0176 narrowed to before that day), procurações of 21
  Mar 1806, sentence 20 Jun 1807, acórdão of the Mesa da Consciência e Ordens 26 Feb 1808. The producer's page manifest was
  wrong in places; the corrected structure is in PRB-0024's notes.
- **Reviewed, not promoted:** the 1808 justificação of the heirs' procurator (Terras Diversas mç. 5 n.º 3, 12 images): only
  the heirs' ages, occupations and homes.
- **Integration:** documented children Anna (F-0039), José and Manoel (F-0043), Salvador and Izabel Rodrigues (F-0079;
  identification of the 1699 couple with F-0079 an inference, noted); "João Rodrigues da Euzebia" (P-0080); profiles
  (EN/PT) of P-0078, P-0080, P-0081, P-0088–P-0091, P-0156, P-0157.
- **Whole-entry re-readings** (22 held records, each compared on our image): PAR-0155 records a deed (escritura) to
  Eusébia's son and daughter-in-law, not a will; PAR-0166 born 22 (not 24) Nov 1754, celebrant Coelho; PAR-0174 licence
  of the pároco Dr. Mathias Antonio, "pello meyo dia"; GOV-0014 (Thomas Gomes; Fazenda da Caveira) and GOV-0015 (four
  witnesses, the fourth José Ribeiro Teixeira, 70) in full; PAR-0180 "Domingos Pires Lima". Our readings kept against the
  producer's: PAR-0160 21 (not 22) June 1714; PAR-0168 "Rosa" Coutinho; PAR-0175's bride "natural da freguezia dos Prados".
  The 1821 "Carolina, 21 Oct" correction was already right here (PAR-0017); the hedged inference that she is Carolina
  Leopoldina Marques added (P-0056, P-0027, F-0027).
- **Open / unresolved:** the PAR-0153 folio and signer against the 1785 copy; the 1785 tutela witness Manoel Rodrigues
  Valle aged 57 (b. c.1728) against the 1719 Manoel — two men possible; the executors' parents; "Joaquim de tal morador
  no Contramestre" (weak lead). The elder Simplício's suicide rests on the Senra / Além Paraíba blog alone, not Lacerda.
- **Advisories:** triage-audit 0 untriaged; ancestors-audit only declared omissions; drop-pages-audit lists the 1808 case
  (reviewed, not promoted) beside the older entries; profiles-audit hits for P-0080 and P-0157 are name collisions.

## 2026-12-21 — Drop dfb7e146: the colonial ancestors above Ladisláo × Mathilde, Júlia's 1903 inventário, STATUS conflict 15 resolved

Question: process the retrieval drop of 2026-12-20 (`dfb7e146…`; findings/armond-toledo.md §"★★ 2026-12-20" and its
(b)–(d)): the Argirita civil-register checks, Júlia Ferreira Armond's 1903 inventário, the 1884 accounts of Mathilde's
estate, and the producer's deep research on the colonial ancestors above Ladisláo × Mathilde (39 records filed,
corrections C1–C12 proposed to the owner). Owner: "please do your work"; transfer authorised as "owner 2026-12-21: 'please
do your work' (drop dfb7e146)". Five parallel value-gate agents; every decisive reading checked on the image here.

Read and promoted (110 producer scans: 105 promoted, 4 reviewed-lead, 1 FAN; each copy SHA-256-checked):
- **PRB-0020** (new, 61 pages) — the 1884 prestação de contas of Cezario José de Toledo, inventariante of "seus finados
  pais Ladislao Egydio Ferr.a de Toledo e D. Mathilde Maria de Jesus" (COARPE 38406941; DGS 108695880 imgs 00262–00322).
  Mathilde's IOU of 8 Mar 1877, signed for her "por não saber ler e nem escrever" by "meu filho Francisco Leocadio de
  Toledo" (00287); Simplício's account with her household, Oct 1877 – Apr 1879, and his autograph receipt, Serra da
  Concordia, 25 Jan 1881, "Simplicio Jozé Ferr.a Armond" (00290–00292); Francisco Leocádio d. 6 Sep 1883 and D. Mariana
  Claudina de Toledo d. 6 Dec 1882, both intestate (00269); Cezario José calls Lindolpho "seu genro" (00283).
- **PRB-0021** (new; 20 of 108 pages extracted losslessly) — the inventário of Francisco José Fernandes, Muriaé
  1903–1908 (COARPE 43903072): his widow D. Julia Ferreira Armond had given coffee "a seu Pai Sempillcio Ferreira
  Armo[n]d" (p.27, 18 Dec 1903); the judge: "embora esse terceiro seja pai da inventariante" (p.33, 24 Mar 1904); 1907:
  "A rogo de Julia Ferr.a Armond / Por não poder escrever / Simplicio José Ferr.a Armond" (p.82; father or son [OPEN]).
  Júlia added to F-0006 as a documented child (father named, mother not). The COARPE index's "Júlio Simplício Armond" is
  a reading of "D.a Julia Simplicio Armond" (p.3); this repository never carried it.
- **Rodrigues Valle, Ruivães and Borda do Campo** — PAR-0151–PAR-0163 and GOV-0014 (the 1773 sesmaria: "comprara a seu
  Sogro Manoel Machado Pestana"): the 1650 and 1690 marriages, baptisms and burials 1660–1762 of P-0080/P-0081,
  P-0088/P-0089, P-0091, Inácio Rodrigues Guimarães's 1760 will and João Rodrigues Valle's 1781 will (twelve children).
  New P-0156–P-0163, F-0079–F-0082, E-0164–E-0181; F-0039, F-0043, F-0044 and E-0072 raised to confirmed.
- **Machado Pestana / Izabel Ribeira** — PAR-0164 (the 1751 marriage original, "M.do Pestana"), PAR-0165–PAR-0167
  (baptisms 1749–1754 naming all four grandparents), PAR-0168 (1745), PAR-0169 (Rosais 1739), GOV-0015 (1785: Izabel a
  widow, made tutor of her children). New P-0164–P-0167, F-0083–F-0084, E-0182–E-0187; F-0046 raised to confirmed.
- **Toledo apex; Mello × Cordeira** — PAR-0170 (1792: "Gaspar Francisco Ferreira natural do Reino … Gertrudes Maria de
  Toledo natural da Cid.e de S. Paulo"), PAR-0171–PAR-0175 (São João del-Rei and Carrancas, 1739–1767), PRB-0022 (one
  page of Joaquim José's inventário: d. 11 May "deste corrente anno", catalogued 1837, intestate), PAR-0176–PAR-0177
  (Viana 1715, 1711), PAR-0178–PAR-0180 (Manga 1765–1780; blog photographs of the register, capped at
  strong-evidence). New P-0168–P-0173, F-0085–F-0087, E-0188–E-0198; F-0045 raised to confirmed.

Corrected (old readings kept as superseded, 2026-12-21): Joaquim José "n.al e batiz.do na freg.a da Villa de S. João del
Rey", not Vila Rica (PAR-0018 re-read; C5; amends LOG 2026-10-08); P-0092 → Gaspar Francisco Ferreira, Portuguese, and
P-0093 Brazilian (C6); P-0094 Manoel Machado Pestana of Rosais (C3); P-0095 born at São José del-Rei, not the Azores
(PAR-0049 re-read); P-0079 preferred name Izabel Ribeira (C4); P-0089 Eusébia Francisca, not "Elebia" (C1); P-0088 of
Ruivães, not "de Frades" (C2); the 1751 "natural … desta freguezia" a slip corrected in the act itself (C8); P-0066's
1715 baptism is in PVCT43 (C7; the 2026-09-10 negative superseded); P-0064 "Tenente", not "Sargento" (C9); Manoel
Rodrigues Valle a maternal first cousin (C10); "Lourença" = Santa Leocádia (C11).

Conflict 15 resolved: son. Read on the images (producer's Ladisláo-inventário PDF; PRB-0006, PRB-0009 held): the 1882
judgment's "sobreviveu ao seu pai Ladislau" can refer to her husband's father; the embargos it received call Maria
Joaquina only Francisco Leocádio's wife and the embargantes' mother; the 1867 and 1879 títulos and the 1885 partilha
("Quinto filho. Francisco Leocadio de Toledo, Viuvo de Dona Maria Joaquina") enter him as the child; Mathilde writes "meu
filho" (1877). F-0027's links of P-0061 raised to confirmed; P-0062 a daughter-in-law of unknown parents.

Not promoted: the 1655 and 1659 Ruivães marriages of a "G.lo Jorge" to a "M.a Glz" (which bride was Gonçalo's mother is
open; reviewed-lead); the 1752 Rosais burial of an "Anna Per.a" and the 1823 Borda do Campo burial of an "Izabel
Ribeira" (candidates; reviewed-lead); the 1731 Rosais witness entry of João Machado Pestana (FAN; no ID allocated); 88
unheld PRB-0021 pages; the 1895 Argirita death of a Francisca Leocadia de Toledo (index only; image Center-only).

Negatives (retrieval side, 2026-12-20; index searches, not register negatives): the Argirita civil registers 1889–1936
(DGS 8161440–8161442) are FamilySearch-Center only; no Armond and no Simplício × Eliza record in the indexed Minas civil
and Catholic collections or the Leopoldina baptisms 1878–1892; no civil registers filmed for Leopoldina or Tebas; the
five FamilySearch-tree records of his kin (1877, 1885, 1886, 1907, 1924) do not name Simplício under any surname
(bounded); conflicts to carry: the 1885 tutela gives Geraldo 24, and Josepha Olympia is 64 in 1924. Colonial (bounds in
findings §(d)(6)): no marriage of Domingos Gonçalves × Maria Fernandes naming their parents in the Ruivães books 1637–1761
(one 1665 candidate names none); no Machado Pestana baptism or marriage on Culturaçores (no Rosais baptisms online before 1749); nothing in the
ANTT/AHU catalogues for Gaspar or Gertrudes.

Open: why "Armond" (unchanged); Júlia's civil marriage (c.1898–99) and mother; Gaspar's parents (his marriage before
1739 and Joaquim José's baptism, São João del-Rei); which Maria Gonçalves; the AEAM request to re-aim (owner; nothing
sent); the AHU document numbers (slips "8996" and "9831" vs cited D. 8899 and D. 9783).

## 2026-12-19 — STATUS conflict 16 resolved: Simplício is José Cezário × Claudina's son; Eliza is Francisco Leocádio's daughter

Question: is Simplício José Ferreira Armond (P-0016) the heir no. 6 "Simplicio José Ferreira de Tolledo" of José Cezário
de Toledo Lima × Claudina Brandina de Jesus (F-0026), and if so, how did he come to bear the surname Armond? Request sent
to the retrieval agent on 2026-12-19; its answer arrived in drop `0abec5f7…` (findings/CONSUMER-REQUESTS-2026-12-19.md,
three passes, 823 + pages read). Owner: "please do your work" (process the drop, promote).

Read and promoted (images checked here for every decisive reading; 221 producer scans value-gated, 0 untriaged):
- **PRB-0017** (new) — divisão judicial da Fazenda do Retiro, Leopoldina, 1876–1877 (COARPE 38403115; DGS 108614033
  imgs 00123–00339; 20 pages held). Petição of 3 Apr 1876 (fl.2): "D. Claudina Blandina de Jezus e seus filhos quaes: …
  Simplicio José Ferreira de Tolledo e sua m.er"; the oficial's certidão of 11 May 1876 (fl.6): "Simplicio Joze Ferreira
  [Almondes / Armondes] sua mulher Elizia Balbina de Toledo"; the intimação of 22 Oct 1877 (fl.114): "Por mim e minha
  Mulher Elizia Balbina de Tolledo Simplicio Joze Ferr.a Armond[e]". One man [STRONG]. Its img 00277 is byte-identical
  to PRB-0007, which is therefore dated 2 Aug 1872, not 1862 ("se- / tenta e dois"); PRB-0007, F-0027, F-0030, PRB-0009,
  GOV-0003, P-0059, P-0060, the inventory and coverage corrected; Ladisláo's "d. before 2 Aug 1862" bound withdrawn.
- **PRB-0018** (new) — COARPE 38406677, Leal & Santos v. the Toledo widows and heirs, 1867–1870 (12 pages held): the
  1867 heirs incl. "Simplicio José Ferreira de Tolledo"; Claudina "de quarenta annos de idade, viuva, natural do Rio Pardo
  deste Termo" (1868); the tutor Aureliano Christino da Silva Lima "Primo e genro" of José Cezário; the 1852 mortgage.
- **PRB-0019** (new) — COARPE 38408625, the Banco do Brasil's execution, 1870–1877 (10 pages held): mandado de penhora
  of 5 Dec 1870 naming "Simplicio José Ferreira de Tolledo" first among José Cezário's minor children, cited at the
  Fazenda da Concordia on 6 Dec 1870; Maria Blandina "filha do finado José Cezario … e D. Claudina Blandina de Jesus".
- **PRB-0006** extended (19 pages): the 1885 partilha — Simplício "e sua mulher" fifth of José Cezário × Claudina's eight
  children (fl.363v–364, fl.372); "Quarto. Dona Elisa Baldoina de Toledo e seu marido Simplicio José Ferreira Armond"
  among Francisco Leocádio × Maria Joaquina's six (fl.375–375v); 1:539$738 = 659$888 + 879$850 [INFERENCE]; Francisco
  Leocádio "falleceo sem testam.to em 6 de Setembro de 1883" (sworn declaration, fl.343).
- **PRB-0009** extended (9 pages): the 1873 circular addressed to "Simplicio José Ferreira de Tolledo" and acknowledged
  "Simplicio José Ferr.a Armond"; the hearing of 14 Aug 1880 (Maria Joaquina d. 1866 leaving "… Elisa hoje casada com
  Simplicio José Ferreira Armond …") with the 1866 funeral-mass certidão. Corrected: the 1881 certidão's date (23 Jul) and
  clerk; José Cezário's run lists exactly eight; "Margi de Jesus" was "Maria José de Jesus"; Mathilde did not sign herself.
- Not promoted: the 1895 marriage of Maria Blandina × José Jorge (candidate; neutral); a Rio Pomba tutela of a different,
  older Simplício de Tolledo, dead by 1869 (namesake); the 197 other divisão pages (reviewed, no family content).

Negatives (retrieval side, bounds in its file): no inventário of Claudina; no orphans'-court file of Simplício; his
baptism not in the Barbacena Matriz Sep 1851 – Jun 1853 (page by page); the José Cezário × Claudina marriage not in
Barbacena 1838–1842 or Conceição da Barra 1838–1842; no burial of a young Simplício de Toledo; no Armonde in any of the
three Toledo inventários or the two commercial cases.

Conclusion: model B. Applied: P-0016 added to F-0026 (strong-evidence); P-0017's F-0026 links rejected (kept) and P-0017
added to F-0030 (strong-evidence) with her five siblings as documented children; the documented child "Simplício José
Ferreira de Toledo" folded into P-0016; "Cesário José de Toledo" and "Antonio Ladislau de Toledo" removed from F-0026
(another line). Strong-evidence, not confirmed: no baptism or marriage act naming the parents is held.

Open: why "Armond(e)". He signs "de Tolledo" (1868, 1870), "Ferr.a e [Armonde]" (1869), "Armond(e)" from 1872; the
courts write "de Tolledo" to April 1876. "Ferreira" is his grandfather Ladisláo Egídio Ferreira de Toledo's [INFERENCE].
Best lead: D. Ana Quitéria Umbelina de Barbosa, sister of the Barbacena Armonde brothers, left "100$000 para o afilhado
Simplício" in 1854 (Lacerda pp.200–201) [LEAD; which Simplício not shown]. Owner decisions drafted by the retrieval side
(nothing sent): the Argirita parish (marriage, baptism 1851–1853, siblings' baptisms), the ACMRJ (dispensation process,
fee), the AHMPAJS (Ana Quitéria's 1865 inventário).

## 2026-12-18 (f) — PRB-0006 checked on the images: Eliza's parentage (STATUS conflict 16)

Question: in Mathilde Maria de Jesus's inventário (PRB-0006), who is heir #4 and in what capacity does Eliza Balbina de
Toledo (P-0017) appear under him? Owner approvals of 2026-12-18: (A) lower F-0026's P-0017 links from confirmed to
hypothesis; (B) check PRB-0006 on the images. Sources searched: the held PRB-0006 scans (evidence/probate/, folios 6–10);
by path in the producer repository (read only, no transfer, no git): rec-toledo-matilde-inventario-1879-FOCUSED.pdf
(919 pp., sha256 4e54ac83…) pp.547, 566, 573–575, 579–582, 587, 593, 740–742, and
rec-toledo-ladislao-inventario-1867-FOCUSED.pdf p.258; the producer's page transcripts (output/transcripts/matilde-1879-*,
ladislao-1867-part04) used only to find pages. Names and forms: Eliza/Elisa/Elizia Balbina/Baldoina/Balduina de
Toledo/Tolledo; Simplicio José Ferreira Armond/Armonde; José Cezario/Cesario de Toledo Lima; Francisco Leocadio de Toledo;
Maria Joaquina de Jezus/Jesus.

Read on the images, each quoted in PRB-0006 / PRB-0009:
- **Heir #4** (fl. 8, held): "José Cezario de Tolledo Lima, fallecido, cazado que foi com D. Claudina tambem fallecida,
  dos quaes são seos reprezentantes" — Mathilde's son. **Representante #5** (fl. 9, held): "Simplicio José Ferreira
  Armond, cazado com D. Eliza Balbina de Tolledo. 5º", a pencilled "N" (neto) over Simplício as over each grandchild
  ("Netos" fl. 8v–9, "Bisnetos" over the great-grandchildren). Married granddaughters stand under their own names ("Maria
  Bulandina de Tolledo, cazada com Manoel Marques Jorge"). Eliza is named only as Simplício's wife; she is not a child,
  a "por cabeça" grandchild or a spouse-represented heir in the título. The 7 Aug 2026 "legal representative" reading
  is withdrawn.
- **Partilha of 1 Aug 1885** (f.358; not held): JC × Claudina "deixando oito filhos", with "Simplicio José Ferreira Armond
  e sua mulher Dona Elisa Balbina de Toledo" (f.372); "Quinto filho. Francisco Leocadio de Toledo e sua mulher Dona Maria
  Joaquina de Jezus … deixando seis filhos", the fourth "Dona Elisa Baldoina de Toledo e seu marido Simplicio José
  Ferreira Armond" (f.374–375v; again f.367v). Recapitulação: the couple 1:539$738 (f.378) = 659$888 (each JC child)
  + 879$850 (each FL child, f.381) [INFERRED arithmetic]. Folha (f.454v–455v): "Pagamento feito a Simplicio José Ferreira
  Armond e sua mulher Dona Elisa Baldoina de Toledo …"; its figures (72$910, 9$113, 3$645, 14$582) are PRB-0011's, so
  PRB-0011 is a later extract of this 1885 folha, not a c.1919 estate.
- **Ladisláo's inventário** fl.129 (PRB-0009 process; not held): Maria Joaquina's legitimate children by Francisco
  Leocádio — "Mathilde - Francisca - Lindolpho José de Toledo - Antonia Augusta de Toledo - Elisa hoje casada com
  Simplicio José Ferreira Armond - Adolpho". The old "[Philos?] José Ferreira Armond" lead was "Simplicio".

Negative: none of the pages read names Eliza as José Cezário's child. Not read: the remaining FL-line folhas, the
declarant and date of fl.129 (preceding page).

Conclusion (the lead researcher's assessment, an inference): with PRB-0008, CIV-0060 and PAR-0143 the evidence is a
coherent body favouring model B — Simplício = José Cezário × Claudina's son (the 1867 heir 6) and Eliza = Francisco
Leocádio × Maria Joaquina's daughter (F-0030) — and no surviving record supports model A.

Done: (A) F-0026's P-0017 links lowered confirmed → hypothesis (owner approval), notes rewritten with the superseded
reading kept; nothing restructured. PRB-0006 corrected (heir-4 folios re-transcribed with the pencil marks, 1885 passages
added as read by path, abstract and assessment rewritten, superseded abstract kept in notes, links to P-0061/P-0062/F-0030);
PRB-0011 identified as an extract of the 1885 folha; PRB-0009 fl.129 recorded; notes in F-0027, F-0030, PRB-0004,
PRB-0008, CIV-0060, PAR-0143 and the document inventory; P-0017 notes, name variant "Elisa Baldoina de Toledo" and
profile (EN/PT); P-0016, P-0054, P-0055, P-0061, P-0056, P-0027 and the PRB-0011 passages of P-0004 (parallel checks);
the family story (EN/PT); a What's-new correction; record coverage; STATUS conflicts 14 and 16, §0–§1.

Next: owner's adjudication of conflict 16 (restructure proposal in STATUS); authorise the transfer of the PRB-0006 1885
pages and Ladisláo's fl.129 (no evidence was copied); then the Simplício × Eliza marriage (Argirita book 1, Dec 1871 –
1872) and Simplício's c.1852 baptism as a son of José Cezário × Claudina.

## 2026-12-18 (e) — PRB-0008 corrected: José Cezário's inventário re-read in full, with its partilha

Question: does the producer's full re-read of José Cezário de Toledo Lima's inventário (drop `98dd4132…`, §6 of
`findings/CONSUMER-REQUESTS-2026-12-18.md` and `findings/transcriptions/rec-toledo-jose-cesario-inventario-1867.md`)
hold on the images, and what in this repository rests on the earlier readings? Owner approval of the PRB-0008
corrections given in the session of 2026-12-18. Images read by path in the producer repository (DGS 108695991).

Checked here on the images, each quoted:
- **Partilha:** "Auto de partilha / Aos vinte dias do mes de Setembro … mil oito centos e sessenta e nove … em a Casa da
  residencia do Doutor Martiniano de Souza Lintz … com os Partidores do Juizo Angelo Lopes dos Reis, e Antonio Felicio
  de Miranda Ribeiro" (img 00117); monte-mór 27:824$120; meação 13:912$060; eight heirs at 1:651$507 (00118); sentença
  "Leopoldina 28 de Maio de 1870 / Fran.co J.e de Freitas L.a" (00144), the order to proceed by Almeida e Gama 17 Jul
  1869 (00116).
- **Heir 6:** "Pagamento feito ao herdeiro / Simplicio José de Tolledo / de sua legitima paterna" (00133–00135). Título
  (held p8 = fl. 3): nine children, none Eliza; no folha names her. In the heirs' "Ficamos Scientes" of 8 May 1869 a
  signature reads "Simplicio [a] José Ferr.a e [Armonde?]" (00101). Eliza appears once, in the separate 1882 tutela auto:
  "Por mim i Minha Mulher / Elizza Balbina de Tolledo / Simplicio Jozé Ferr.a Armonde" (00163; not catalogued).
- **Debt:** fl. 8 "a divida que por hypotheca deve a Casa Francisco Leocadio de Tolledo … 3:885$000"; FL's crédito "Devo
  que pagarei a meu Irmão o S.r José Cesario de Tolledo Lima a quantia de trez Contos e oito centos e oitenta e cinco
  mil r.s … Concordia 4 de 7br.o de 1859" (00078); the meeira's folha "na divida de Francisco Liocadio … 1:942$500. Nos
  premios da mesma … 1:811$049" (00122). Owed TO the estate.
- **Claudina:** signs "Cladina Bulandina de je zus" 8 May 1869 (00101); meeira in the partilha; the sentença intimated
  "a Meeira" 1870 (00145). In the 1882 auto: "Leopold.a … de junho de 1872 / Claudina Blandina de Jezus" (00167) and
  "Claudina Bulandina de Jesus, já fallecida … 24 de Julho de 1876" (00176) — not catalogued.
- **ord00098/99:** byte-identical to PRB-0009's "1889" fl61-p1/p2; "Aos vinte nove dias do mes de Maio do anno de mil
  oito centos e sessenta e nove", before "Coronel Joaquim Antonio de Almeida e Gama Primeiro Substituto" — JC's case.
- **Death:** fl. 2v "de Setembro do anno proximo passado sem testamento, deixando nove filhos" — the "testament of
  October 1866" was a misreading; year written.

Done: PRB-0008 rewritten (one continuous transcription of 55 images, verified page by page by five parallel checks
plus the decisive pages read directly; abstract, notes with every superseded reading); 33 pages transferred under
"owner approval 2026-12-18: PRB-0008 corrections"; the two "1889" files renamed into PRB-0008; E-0161 (Claudina's death,
1870–1879). Profiles corrected: P-0054, P-0055, P-0061 (debtor, not creditor), P-0016, P-0017, and the 1889 claims in
P-0027, P-0056, P-0057, P-0063; F-0026, E-0054, PRB-0006, PRB-0009, coverage, family story, What's new.

Where this differs from the producer: Geraldo's age in the título is read [uncertain: seis / dous] (the producer: "dous";
our check: formed like the next line's "seis"; PRB-0009 and the 1879 título support 2). Nothing else material.

Not done / next: owner adjudication of conflict 16 (the full inventário weighs against the two-Simplícios model and
Eliza-as-daughter; F-0026's "confirmed" child link rests on PRB-0006 alone); catalogue the 1882 tutela auto (images
00146–00208) as its own source with the owner's transfer authorisation; images 00022–00077, 00079–00097, 00102–00115 of
PRB-0008 remain uncatalogued (tutela, receipts, alvará).

## 2026-12-18 (d) — Second 2026-12-18 drop: the retrieval agent's answers; the elder Muniz couple's burials; FAN-0003 corrected

Intake: the producer's intake instructions changed (a new "promotion-ready sync" note: each record presented for promotion
now carries a dossier in `findings/transcriptions/` with a §5 readiness table). Reviewed — procedure only, nothing that
overrides this repository's policies — and accepted; drop pinned `98dd4132…`. It carries
`findings/CONSUMER-REQUESTS-2026-12-18.md`, the producer's answer to this repository's request of the same day, and nine
transcription dossiers. Triage audit: 1,891 producer scans, 13 new (all Muniz), all now dispositioned.

Promoted on the owner's "please do your work" (standing instruction that strong-evidence promotions need no separate
approval), each read here on the image:
- **PAR-0148** — burial of Tereza do Amaral, "mulher de Manoel Muniz", 6 Oct 1818, aged 50 (FS DGS 5229278 img 73, fl.
  66v): event **E-0159**, strong-evidence. She died twelve weeks *before* her daughter's marriage of 30 Dec 1818, so the
  profile's inference (death between Dec 1818 and Oct 1819, from the missing "já defunta" in 1818) is superseded.
- **PAR-0149** — burial of "Manoel Muniz Bitancurt viuvo de Tereza do Amaral", 23 Dec 1819, aged 50 (img 83, fl. 77;
  unsigned): event **E-0160**, confirmed. It writes the "Bitancurt" the 1796 marriage lacks.
- **PAR-0150** — baptism of Roza, b. 14 / bapt. 21 Dec 1802, daughter of "Manoel Moniz" × "Thereza do Amaral" (DGS
  5228847 img 285, fl. 288): a third, previously unknown child — a documented child of F-0040 (very probably the Roza
  Jacinta de Medeiros ⚭ 1819, not held).
- Producer's bounds (not re-walked here): every Mãe de Deus baptism 3 Jan 1796 – 27 Dec 1818 (1,769 acts) — no second João
  or Maria of the couple, no grandparent clause; marriages to 1801 (imgs 224–273 act by act, 140–223 by margins) — no other
  Manoel Muniz × Tereza do Amaral; burials 26 Aug 1799 – 29 Dec 1819. F-0077/F-0078 stay strong-evidence (no record names
  the 1796 groom's parents as João Francisco's grandparents). Maria (1799) = Maria Jacintha (1818): strong by elimination,
  still two entries.
- Triaged, not promoted: seven godparent/witness baptisms 1796–1814 (FAN — the couple as godparents; Manoel signing
  "Manoel Muniz de Bitancurt" 1801, "Manoel Moniz de Bitencurt" 1804, "Manoel Monis de Bitancourt" 1814; Tereza named
  with her brother Manoel Carreiro as a child of Manoel do Amaral × Maria de Medeiros, 28 Jul 1796); the 1815 burial of
  Maria de Medeiros, widow of Manoel Carreiro, whose son "M.el Muniz" paid her Masses (reviewed-lead: possibly the
  groom's remarried mother — not adopted); a FamilySearch native copy of PAR-0048 (duplicate).

Corrected: **FAN-0003** (4 Feb 1889 Muriaé escritura) — Simplício was an **instrumentary witness**, not a party. The
witness clause on fl. 11 (producer p5) was checked here on the image; the held page is the traslado's p6 (signature list).
P-0016's profile (EN/PT), the abstract, title and date are updated; pages p1–p5 are not yet catalogued.

Profiles P-0082, P-0083 (EN/PT), F-0040, record coverage, family story (EN/PT) and What's new (a milestone and a
correction) updated.

Not done (the producer's answers are in the pinned drop; next sessions):
- The three Nova Friburgo inventories — dossiers now complete (Moser 64/64; Jacob Borer and Francisco José "as available",
  gated pages _00641 and _01320). Each is one whole-record cataloguing session.
- **PRB-0008 corrections** reported by the producer (§6 Q8) and not yet applied: partilha auto dated 20 (not 22) Sep 1869,
  judge "Souza Lintz", partidores Angelo Lopes dos Reis and Antonio Felicio de Miranda Ribeiro, sentença 28 May 1870;
  heir 6 is "Simplicio José de Tolledo" (JC's son), so no Eliza share passes to Simplício Armond; the 3:885$000 debt is
  owed **to** the estate by Francisco Leocadio de Tolledo ("meu Irmão"); tutor Aureliano Christino da Silva Lima from 14
  Sep 1867; Claudina alive June 1872, dead by 24 Jul 1876. PRB-0008's abstract still says Claudina died before 4 Mar 1867
  — a conflict to resolve against P-0055.
- PRB-0009: no page of the José Cesário image set is Ladisláo's; its pages come from the Ladisláo files (as catalogued);
  ord00098/99 are José Cesário's. The "1889" folio is not in the producer's holdings.
- GOV-0008 (p1, p3, p4 transcribed: Antonio Engracio de Souza voted as a 1ª-secção elector at the 2ª secção's table) and
  FAN-0012 (the case is the estate of Antonio Marques da Silva; our pages are i359/i367/i368; a fourth Aristão page,
  fl. 32) — missing pages to add.

## 2026-12-18 (c) — The Muniz records promoted: the elder couple's 1796 marriage, four new ancestors

On the owner's instruction ("please yes to this": promote the four Muniz records as strong-evidence), each re-read on the
image with enlarged crops:
- **PAR-0144** — Mãe de Deus marriage, 21 Sep 1796 (FS DGS 5229225 img 220): "Manoel Munis filho de João Munis ja
  defuncto e de Maria de Medeiros" × "Thereza do Amaral filha de Manoel do Amaral e de Maria de Medeiros ja defuncta";
  event **E-0156** (strong-evidence — no "Bitancourt" in the act; Tereza do Amaral a common name). New people **P-0152**
  João Munis, **P-0153** Maria de Medeiros (wife of João Munis), **P-0154** Manoel do Amaral, **P-0155** Maria de Medeiros
  (wife of Manoel do Amaral) — two namesake Marias, qualified in their preferred names — and families **F-0077**, **F-0078**
  (strong-evidence). "Achada [?] Grande" reads "Achada Grande".
- **PAR-0145** — baptism of João, 8 Oct 1797 (DGS 5228847 img 124, fl. 128): **born the 2nd ("doij"), not the 12th** as
  the producer read it, so there was no baptism-before-birth slip. Attached to P-0048 at strong-evidence (event **E-0157**;
  birth E-0108 now dated 1797-10-02).
- **PAR-0146** — baptism of Maria, b. 8 / bapt. 15 Sep 1799 (img 176, fl. 179v): a documented child of F-0040, kept
  separate from Maria Jacintha (m. 1818) until a record ties them. [LEAD] a witness signed by mark "Manoel do Amaral".
- **PAR-0147** — P-0048's death, 9 Aug 1876, Lomba do Botão (DGS 5229380 img 21, Nº 73), camponês, "de setenta annos"
  (understated): event **E-0158**, **confirmed** (the record names his wife and both parents). The passage the producer cut
  is the closing formula only.
Profiles of P-0048, P-0082, P-0083 synced (EN/PT); F-0040 cites PAR-0144/PAR-0147 and lists Maria; coverage entries
opened for P-0048, P-0082, P-0083; family story and a What's-new milestone added. Still open: the identification proof and
Tereza's burial (retrieval request of 2026-12-18, items 1b–1d).

## 2026-12-18 (b) — PAR-0143 promoted: Simplício and Eliza were first cousins

On the owner's instruction ("please do your work"), the top-ranked candidate of the value gate below, re-read on the image
with an enlarged crop: the Rio Câmara Eclesiástica's provisão of 27 Nov 1871 dispensing "Simplicio José Fer.a Al[m]andes"
and "Eli[z]a Bal-duina de Toledo", "moradores no Curato do S.r Bom Jesus do Rio Pardo", from consanguinity "no 2º grão de
linha transversal igual" (FS DGS 004626363 img 89, fl. 82). Catalogued as **PAR-0143** with event **E-0155** (other —
marriage dispensation; strong-evidence: primary record, identity strong). P-0016, P-0017 and F-0006 linked, with name
variants, notes and EN/PT profile paragraphs; family story (EN/PT) and a What's-new milestone added; record-coverage P-0016
marriage narrowed to Argirita book 1, Dec 1871 – 1872. [INFERRED] one of Simplício's parents was a sibling of P-0054 or
P-0055; no parentage modelled, conflict 16 unchanged. Not promoted (remaining candidates, ranked): the Muniz trio
(PAR-0144 reserved for the 1796 marriage), then the three Nova Friburgo inventories.

## 2026-12-18 — The 2026-12-18 handoff ingested; 592 new producer scans value-gated

Handoff `3b518023…` (generated 2026-12-18) pinned after `intake.py` was taught the producer's new `privacy_screen`
manifest block. Every new scan now has a disposition (triage audit: 1878 scans, 0 untriaged); narrative in the private
ledger. Read on the images here: the 1871 Rio provisão, the three Mãe de Deus Muniz acts, one page of each Nova Friburgo
inventory, and the 1875 Leopoldina passivo; the producer's readings agree with them.
- **Candidates for promotion (571):** the 27 Nov 1871 Rio Câmara Eclesiástica provisão dispensing Simplício (P-0016) and
  Eliza (P-0017) from consanguinity "no 2º grão de linha transversal igual" (first cousins); the 21 Sep 1796 Mãe de Deus
  marriage of Manoel Munis × Thereza do Amaral, naming both sets of parents (fits F-0040; identity strong, not proven),
  João's 12 Oct 1797 baptism (P-0048's candidate birth) and Maria's 8 Sep 1799 baptism; and three whole Nova Friburgo
  inventories — Joseph Moser 1838 (64 pp.), Jacob Borer (P-0050) 1851–64 (74 pp.) and Francisco José Bohrer (P-0034)
  1888–90 (429 pp.).
- **FAN (17) / reviewed (4):** Simplício's Muriaé and Leopoldina court appearances 1875–1915 and the 1894 Boa Família
  cessions — functional roles or co-ownership; none states his age, naturalidade or filiação (bounded negative).
- Conflicts to carry into the inventories' catalogues: Francisco José's death 5 Jul (widow) vs 6 Jul 1888 (óbito);
  Catharina Moser's mother "Maria B[i]rart / Bosart" (1838) vs "Maria Veisse" (1825); Jacob's heir "Augusta" (1852) vs
  "Augusto" (1864).

## 2026-12-17 (c) — Four flagged corrections checked on the images; GOV-0007 re-read

On the owner's go-ahead ("yes please" to the recommendations, including bringing in the higher-resolution GOV-0007
scans). Each correction was checked on the image here before it was applied.
- **GOV-0007**, the Nova Friburgo settler register: re-transcribed from the Fundação D. João VI digitisations
  (producer scans, copied in as its images). The blog crops had misread most rows. House 73 / lot 86 is headed by "Jean
  Jacques Verhly · 70" with "Elis Borer sa fem. · 59" — Johann Jacob Wehrli and Elisabetha Borer (P-0072, P-0073; ages
  fit their baptisms) — and their children, among them "Anne Marie fille · 26" (P-0069); "Laurent Borher · 18" (P-0068)
  is listed inside that household. House 70 / lot 56 is headed by "Victor Propst · 35", with "Jacques Borrher · 17"
  (P-0050); that Victor is maternal kin of Jacob (whose mother was a Probst) is a lead only. All received the first
  subsidy on 1 January 1820. This is the first primary record placing P-0072, P-0073 and P-0069 in the colony; it does not
  confirm their later deaths (E-0066, E-0067 stay hypotheses).
- **P-0067**: the proposed 1737 Itu baptism reads "Aos vinte dias de Março"; the "30 March" came from the entry above.
- **FAN-0011**: the petition is dated 29 May 1917, the judge's "Março" is a slip (the identical despacho of the same day
  on fl. 57 reads "Maio"), and the autos are an arrecadação (estate with no heirs present), not an inventário.
- **FAN-0012**: the creditor written "Eucario" is Euchario Alves Godinho, as he signs on fls. 21 and 57.
- `triage-audit` now prints disposition totals and can list the candidates for promotion.

## 2026-12-17 (c) — Owner-approved promotions: Itaboraí set, the 1892 Aurora birth; E-0137 confirmed

On the owner's instruction ("please do all your recommendation"), every image re-read here before promotion.
- **Itaboraí Lemos/Campello set** (proposed 2026-12-03): PAR-0138–PAR-0142 and FAN-0019–FAN-0024. Readings
  confirmed on the images; two refinements: the 1855 Paulina's mother is "Genoveva Maria de Jesus" (the 1840 godmother of
  Procopio shares the name, uncertain there), and the 1824 Carolina is a "filha legitima" (Estevão married to a freed
  woman). Four documented children on F-0025, one on F-0067. Conflicts recorded, not resolved: the 1831 Manoel vs
  NWS-0002's Manoel Pereira de Lemos (b. c.1826); José Vicente Ribeiro's wife Emerenciana (1840) vs Joaquina Maria de
  Lemos (1859, FAN-0016); the tight 1821–1823 spacing. F-0067 stays strong-evidence (no record states the marriage).
- **Aurora's 1892 civil birth** (CIV-0060): Simplício "commerciante, de quarenta annos, natural de Thebas" (E-0153,
  hypothesis; conflicts with FAN-0017's "natural de Barbacena"), Eliza "de trinta e [cinco?] annos … natural de Thebas"
  (E-0154, hypothesis). Grandparent clause reversed relative to F-0026 — recorded under conflict 16, nothing restructured.
- **E-0137** raised to confirmed (the 1694 act closes the identification chain).
- Not done: the paid BPAR 300-dpi order (no channel from here; it needs the owner or the retrieval side to place it);
  the other 43 triage candidates (await the owner's selection).

## 2026-12-17 (b) — Triage backlog cleared: 282 producer scans value-gated in seven parallel passes

No promotion. Seven subagents on disjoint file sets read every scan on the image and proposed dispositions; the lead
researcher validated the outputs (282 entries, batch order, controlled vocabulary, existing target IDs), spot-checked the
most consequential reading, and merged them into `data/triage-index.yaml`; `make triage-audit` now reports 0 untriaged.
Counts: 45 candidate-for-promotion, 76 reviewed-lead, 95 reviewed, 38 duplicate, 12 namesake, 10 bounded-negative, 5 fan,
1 noise. Readings and the ranked candidate lists are in the private ledger.
- **Central gap (P-0016):** Aurora's civil birth, Boa Família, 1892 (a reprographic inteiro-teor copy of the book page),
  re-read here: Simplício "commerciante, de quarenta annos, natural de Thebas"; Eliza "natural de Thebas"; the registrant,
  Venancio José Ferreira Armond, is their son ("sua mãe"); grandparents "por parte Paterna de José Cezario de Toledo e
  Blandina Maria de Jesus e por parte materna de Francisco Leocadio de Toledo e Maria Joaquina de Jesus" — the reverse of
  F-0026 on the paternal side, bearing on conflict 16. Recorded in record-coverage P-0016; not promoted.
- **Other leading candidates:** the 1867 Povoação inventory of Manoel Moniz Bettencourt (P-0042); the 1800 marriage of
  P-0084 × P-0085 (four new ancestors named); the 1883 death of P-0047 and the 1876 death of P-0048 (parents named); an 1847
  Mãe de Deus baptism that may be P-0019's own (conflict with PAR-0022, unresolved); Jacob Bohrer's (P-0050) 1801 Beinwil
  baptism; the 1827 and 1832 Nova Friburgo deaths of P-0072 and P-0073 (would restore E-0066/E-0067 from hypothesis);
  Gloria Lacerda de Azevedo's 1960 death (a third daughter of P-0038 × P-0039).
- **Corrections flagged, not applied:** GOV-0007's lot-73 transcription; P-0067's 1737 baptism day (20, not 30 March);
  the Mathilde death citation (PRB-0006 folio 6v, not held); FAN-0011's date; FAN-0012's "Euchario Alves Godinho".
- **Bounded negatives:** Cantoni's Bom Jesus do Rio Pardo indexes (1851 voters, 1863–64 lists) have no Simplício or
  Armond form — weak for P-0016, who was probably too young to vote; the 25 Juiz de Fora 1831 pages (= GOV-0012) have no
  Armond.

## 2026-12-17 — Terceira: Margarida's 1693 death and Gaspar's 1694 marriage catalogued; the 1694 witnesses tested

Research question: do the witnesses of Gaspar de Souto Maior's 1694 remarriage settle whether the Manuel baptised in
1661 (PAR-0105) is the "Alferes Manoel Machado Ermonde" of a collaborative-tree profile? Answer: no.
- `make intake`: no-op. The drop is still generation `8f74dcc0…` (2026-10-13); the producer's later work (to
  2026-11-24) has not been synced.
- Two producer scans, both already value-gated on the producer side (plan items A4, A6), read on the images with
  enlarged crops and promoted on the owner's instruction of 2026-12-17: PAR-0136, the São Sebastião death entry of "D.
  Margarida … m.er de G.par de Souto M[…]or", April 1693 (O-1642-1696 p.0080; byte-identical to the open CDN master,
  checked by direct download), and PAR-0137, "Gaspar de Souto Ma-/jor viuvo de D. Margarida" × "Maria Mendes Borba", 8
  February 1694 (C-1673-1766 p.0044). New: E-0151, E-0152, P-0151 (Maria Mendes Borba), F-0076.
- Death-day: the register's word reads "treze" [uncertain]; "nove"/"dezanove" do not fit its visible ending, so
  Lacerda's 9 April 1693 (PUB-0002 n. 74) and the producer's "9 or 19" are not supported. E-0151 is dated to the month.
- Maria's father: the act's "B[…] [Vier.a] Borba" favours Vol. IX's "Bartolomeu Vieira de Borba" over the producer's
  "Brás Gil de Borba", but the forename is unread. Her parents are not modelled (off every modelled line), with the
  reason in P-0151.
- The witnesses: the Alferes [B.do] Jozé [P.es] Borges, "M.el Machado Armonde", the Alferes Ant.º Cardozo M.do, Manoel
  [Rod.es] [Tag.te], the Alferes Ant.º Fr[…], [Lb.ro] Bras [Vier.a] Borba. Manoel Machado Armonde carries both surnames
  of Margarida's parents but has no title, age, parents or kinship in the act (the "o Alf.e" at the end of his line
  belongs to the next witness). Negative for the question; identity stays OPEN. Next test: the marriage of Manoel
  Machado de Armende × Maria Pacheca (children at Fonte do Bastardo, 1687–91), which should name his parents.
- Blocked: a 300-dpi BPAR scan of C-1673-1766 p.0036 (and pp. 0044, O-1642-1696 p.0080) is a paid order; the owner
  declined BPAR's €6 high-resolution offer in 2026-09, so it needs a fresh go-ahead.
- Profiles synced (P-0131, P-0136, EN/PT), Family Story corrected (both marriages now from the original acts), one
  What's-new entry. `make check` green (0 errors, 0 warnings).

## 2026-12-03 — Intake of the 2026-10-13 handoff; value gate of two new producer scans and the Itaboraí set

No promotion; nothing needed the owner's authorisation.
- `make intake` pinned a new generation, `8f74dcc0…` (generated 2026-10-13T05:14Z; 354 files, as before). It is not
  drift: the intake text matches the accepted pin. The content change is four research profiles that fold in this
  repository's 2026-10-12 re-reads: "insustentável" in PRB-0015, the Azevedo/Azeredo will witness, the original will's
  "Antonio Cardoso Monteiro e Silva" and "Santo Antonio de Itaverava", and a probable second Manoel Fernandes × Jozefa
  couple at Quintão (P-0143). All four were already recorded here.
- `make triage-audit`: 293 scans without a disposition, two of them new (2026-10-28). They are a page of the Mar de
  Espanha electoral roll (APM; FamilySearch DGS 105381704) with entry 1337, "Adalberto Armond … Honorio A. F. Armond
  … Soledade … 96", and the roll's closing certificate of 1 January 1902. Both were read on the images. Adalberto is a
  titled Pitangui-branch collateral with no bridge to P-0016, so both are reviewed-lead and nothing is promoted. The
  retrieval side's whole-roll bounded negative for Simplício is recorded in record-coverage P-0016, attributed to that
  side and not re-read here.
- The lead on the Rio birth registration of Maria Aparecida's daughter was already in record-coverage (P-0009). Its
  FamilySearch identifiers were added.
- STATUS refreshed. The current objective, which still led with the Aristão retrievals, now leads with the parents of
  Simplício and Liliosa. The triage-ledger path is corrected. A new blocker: the producer holds work dated up to
  2026-11-24 that no drop carries yet.
- The Itaboraí Lemos/Campello set: 11 scans, Procopio's 1840 baptism among them. STATUS §0 and the ledger had these as
  awaiting retrieval, but they have been in the producer repository since 2026-10-09. All were read on the images and
  recorded as candidate-for-promotion: five parish sources (Joaquim 1822, Joaquina 1823, Manoel 1831, Procopio 1840,
  Joaquina 1840) and six FAN godparent and enslaved-person entries. A daughter, Emerenciana Maria de Jesus, of Manoel
  de Lemos Pereira × Maria Thereza de Jesus appears in the 1840 entry. Three conflicts are noted for the promotion.
  Promotion awaits the owner's authorisation.
- 280 producer scans remain untriaged (the standing backlog).

## 2026-10-12 — Thereza Fernandes de Azevedo's Portuguese family and the sibling records

Retrieval cycle 2026-10-12, promoted on the owner's instruction of the same day
(`logs/2026-10-12-fernandes-line-and-sibling-records.md`). 95 scans became 39 records: PAR-0106–PAR-0135,
PRB-0013–PRB-0016, FAN-0018 and CIV-0056–CIV-0059.
- Thereza (P-0039) was baptised at Pousa, Barcelos, in 1864, the daughter of Manoel João Fernandes da Cruz and Anna
  Maria, a foundling. Twelve new ancestors (P-0139–P-0150) reach back to the 1770s. The link from the 1890 will's
  "Thereza, casada com Secundino de Azevedo" to P-0039 is strong, not proven.
- Superseded: the "Zona da Mata birth", "parents unknown" and "landless" statements, and the "Azevedo Maia" lead.
  The Leonidia lead is withdrawn.
- Liliosa: the 1897 Muriaé "Paz" inventário is ruled out. It belongs to D. Olympia de Souza Paz, and Liliosa is not
  among her heirs.
- Same day, after re-verification on the images at the owner's request: Thereza's link to her father is upgraded
  to **confirmed**, as a coherent body of primary evidence (PAR-0108, PRB-0013, PRB-0014, PAR-0012). The 1839 namesake
  conflict and the "Joanna Maria" name stay open.

## 2026-10-12 — The owner's parents' birth and marriage certificates

Owner-supplied and owner-authorised (`logs/2026-10-12-parents-civil-records.md`). Four civil records of the
living parents (CIV-0052–CIV-0055) are held privately: scans and full records in the private repository,
citation stubs in public.
- P-0002's and P-0003's parent links (F-0002, F-0004) move from strong evidence to **confirmed**.
- Their marriage (F-0011) is confirmed.
- The grandparent generation is corroborated, keeping its status: informant-reported statements cannot
  confirm on their own.
- New name forms are recorded, and the twelve deceased relatives' profiles each gain a cited entry.
- No living person's date, place or detail is published.

## 2026-10-11 — Intake-reference refresh; the 1661 baptism's identity stays open

Two authorities, one per kind of change:
- **The owner's standing approval for the intake-reference refresh.** `make intake` found no change: the
  producer's intake text matches the accepted pin (also at the producer), and the handoff is a replay. Nothing
  was updated under this approval.
- **The owner's explicit instruction to preserve the unresolved identity.**
  - The 1661 BPAR baptism scan was confirmed: same bytes (`ecc3b341…`, held as PAR-0105), and the same producer
    filename it had when promoted on 2026-10-10. No rename happened.
  - The baptism is not attributed to "Alferes Manoel Machado Ermonde". The identity is recorded as OPEN in
    PAR-0105, DOC-0130 and F-0068, and (after review the same day) on P-0136, P-0137 and P-0138, so a profile
    sync cannot carry the research profiles' attribution in.
  - The correspondence log's 2026-10-08 entries are superseded by a dated note.
  - STATUS names Gaspar's 1694 marriage witnesses as the record most likely to settle it.
  - Filenames and research context are not identity evidence.
- No promotion.

## 2026-10-11 — Retrieval integration: verified intake, hash-keyed triage, atomic change sets

Consumer half of the refactor (`logs/2026-10-11-retrieval-integration-refactor.md`):
- Batch P released after the private repository was verified.
- Instruction authority moved to a pointer plus accepted SHA-256.
- `make intake` verifies and pins the handoff.
- The 453-row ledger is migrated to a public hash-keyed index of 857 entries; 51 rows without file identity
  are reported privately, none discarded.
- The audits now work by content.
- `new_entity.py apply` makes promotions atomic.

Backlog surfaced, nothing promoted: 292 untriaged producer scans, three partly catalogued records, and seven
FAN scans without provenance.

## 2026-10-11 — Batch P: living people's documents leave the public repository

Repository audit and containment on the owner's decision (`logs/2026-10-11-batch-p-privacy-containment.md`). The owner's
birth and marriage documents (CIV-0008–0012) and his roster (REC-0001) are held privately: full originals and scans in the
gitignored `private/` store, citation stubs tracked. The six records restricted to private storage (CIV-0001–0005,
CIV-0013) moved their scans there and are withheld from the site. The full-backup GEDCOM is no longer tracked. Two site
leaks found and fixed: dates of records naming a living person, and a living person's name in family notes. 11 scans
moved, every SHA-256 verified; nothing deleted. Git history still holds the earlier copies (cleanup pending approval).
Re-audited the same day against the owner's authoritative rule (only P-0001–P-0003 living): the roster REC-0001
is restored (only the owner's birth details withheld), CIV-0003's living declarant's details are withheld, and an
explicit `held_privately` marker replaces the rule that had over-redacted it.

## 2026-10-10 — Margarida das Candeias Machado and her parents (Terceira trunk)

Owner-authorised (third batch): Margarida's baptism, the 1690 marriage and Manuel's 1661 baptism, read by path in the
retrieval repo once a macOS access block on that folder was lifted. PAR-0103 (29 May 1667, "Margarida f.a de Fr.co Fer.a
Ermonde e de sua m.er D. Anna M.da"), PAR-0104 (2 Oct 1690, "Gaspar de So-/uto f.º do Alferes Belchior de Ponte … e de sua
m.er Mariana … ja defuntos" with "D. Margarida … f.a de Fr.co Fer.a de Ermonde ja defunto e de sua m.er D. Anna", at "N. S.ra da
Graça su-/fraganea [uncertain] a esta Matriz" — not obviously Vol. IX's Convento da Graça in Angra), PAR-0105 (27 Dec 1661,
"manuel filho de Fr.co Fer.ra e de sua mulher Dona Anna M.da"). New: P-0136 Margarida, P-0137 Francisco Ferreira de Ermonde,
P-0138 Ana Machado; F-0068 (union confirmed on two acts; Manuel a documented child, identification strong), F-0069 (Gaspar ×
Margarida, confirmed), E-0138, E-0139 — all on the Terceira trunk, each with a `connection` note (family tradition, not a
proven ancestry). The 1690 act is reading_reliability partial (the bride's surname). Lacerda's footnote 74 gives exactly
29 May 1667 for the will's Margarida das Candeyas, so the woman Vol. IX calls D. Margarida Machado and the will's mother of
the Barbacena patriarch are very probably one person; the patriarch's own baptism is still unfound (the link to Brazil stays
a lead).

## 2026-10-10 — Owner-authorised promotions; the two Gaspars separated; Rosa's grandparents modelled

**Amends the entry below**, which treated the drop's images as "not delivered": the intake was corrected — scans are read
by path in the retrieval repo (AGENTS.md intake block, now pasted from the synced Part A; the synced copy wins). The owner
authorised the cycle's PROMOTION CHECKLIST, the 1905 Muriaé act and Gaspar's 1727 death record; dispositions and hashes are
in the triage ledger.

- **Terceira (owner decision):** Gaspar Ferreira (P-0092, Vila Rica, Toledo line) and Gaspar de Souto Maior (new P-0131,
  Terceira) are two men. His own baptism, read on the BPAR 300-dpi original (PAR-0099), is 23 Dec 1657, parents Alferes
  Belchior da Ponte Cardozo × Mariana Fag[un]des (E-0135 moved, re-dated, confirmed; F-0062 link confirmed); his godfather
  was the cousin Gaspar de Souto Maior "f.º de Ba[…]z leonardes". His death (PAR-0100, reduced-resolution CDN copy):
  São Sebastião, 2 Dec 1727, "casado com Maria Mendes", "de idade de setenta annos" (E-0137, strong-evidence). P-0092's
  F-0062 links are rejected, kept with the reason; the eight Terceira people and P-0131 carry a `connection` note (family
  tradition — the trunk the Barbacena Ferreira Armonde claim, reaching the owner only through Simplício's unknown parents).
  The viewer no longer follows rejected links (lineage, biography) and shows that note instead of a relationship.
- **Itaboraí:** PAR-0101 (Antonio, 21 Oct 1821) and PAR-0102 (João and Maria, 4 Mar 1841) name Rosa Eugenia de Lemos's four
  grandparents — José Henriques de Mattos × Anna Joaquina (Maria) da Conceição, José Campello de Moraes "natural do Porto"
  × Emerenciana Maria de Jesus — modelled as P-0132–P-0135 in F-0066/F-0067 at strong-evidence (the owner's STRONG, not
  PROVEN). Conflict kept: 1841 calls all four "naturaes desta Freguezia de Itaborahy". Rosa as godmother 1858–59
  (FAN-0014–0016; the last dated 18, not 17, Sep 1859).
- **Bohrer:** the 23-page 1890 contas testamentárias case — pp. 3–4 were byte-identical to PRB-0005, so PRB-0005 now holds the
  whole will certificate (pp. 3–10) and PRB-0012 the proceedings. The will is dated 27 Jun 1879 (not 1888), opened 6 Jul 1888
  and registered 24 Jul 1888; Rosa "não saber escrever"; the estate was auctioned and absorbed by creditors and Rosa was
  exonerated on 16 Sep 1890; the father's surname reads like "Bohrer" [uncertain]. Narratives corrected across 15 files.
- **Not promoted:** Manuel's 1661 baptism (parents not modelled; needs Margarida's 1667 baptism). **Gaps:** images 682/688
  of the 1905 act.
- Engineering: TIFF dimensions in the validator; TIFF → JPEG rendering in the site build; `connection` person field.

## 2026-10-10 — Retrieval drop (cycle 2026-10-09): text-only value gate

The drop carried findings, leads, plans and correspondence but no images (the handoff excludes them by
design since 2026-10-06), so nothing was promoted as a source. Every item was either checked against a
scan already held, recorded as a lead, or listed for delivery (triage ledger, 2026-10-10).

- **Checked on held scans and applied:** the five Lemos baptisms (all disputed readings confirmed; F-0025
  upgraded to confirmed); PAR-0002's parish (Itaboraí, supported by Itambi references on the same page);
  GOV-0010's "Escolástico Armonde" (= Joze Ferreira Armonde; the record then transcribed in full).
- **No action:** the Leonor Ferreira Armond / Cândido procuração correction — read correctly here in
  August and never ingested.
- **Leads recorded:** the 1905 "natural de Barbacena" (P-0016); the Fonseca candidate's exclusion and the
  six Barbacena Simplício baptisms (none Armond); Rosa's grandparents (P-0052, P-0053 notes); the
  Terceira primaries A1–A6 (P-0092, E-0135, STATUS 18).
- **Feedback for the retrieval side (recorded here; its files are not edited):** (1) the mature repo needs
  the images of items flagged for promotion, since the text-only handoff cannot be catalogued — first the
  Itaboraí 1821/1840/1841 baptisms and the Terceira A1–A6 primaries; (2) its model already treats the
  Terceira trunk as reaching the owner only through Simplício, which conflicts with this repo's F-0062
  link through P-0092 — the A5 death image would settle it; (3) agreed: a stated age in the Muriaé
  1906–1915 "Almond" court records is the cheapest decider for Simplício's baptism.

## 2026-10-09 — Code review of the transcription pass; Lacerda f. 56

**Amends the entry below**, which called the Ferreira Armonde trunk a new lead: it has been recorded since
2026-08-10 (logs/2026-08-10-newdrop-azorean-trunk-and-asentinella.md), and on 2026-09-01 the uncatalogued
1690 São Sebastião marriage image was read with all four parents' given names (Alferes Belchior de Ponte,
Mariana; Francisco Ferreira de Ermonde, D. Ana Machado). PUB-0002 f. 56, now transcribed in full,
restates it after Paulo Ribeiro Luz's private 2008 typescript: the patriarch was "neto paterno do
Alferes Belchior da Ponte Cardoso e de sua segunda esposa Mariana Fagundes" and "neto materno do Capitão
Francisco Ferreira Ermonde ou Armonde (1601-1672) com Ana Machado, também conhecida por Maria Machado ou
Maria das Candeyas (1631-1704)"; his mother "Margarida das Candeyas Machado". Still a lead; the 1690 act
is the record to catalogue. A review then found remnants of the day's corrections; four parallel passes
on disjoint files fixed them (see CHANGELOG). Engineering: baptism and burial now bound births and
deaths in the chronology checks; `replaces` takes a list. Restoring/next records: the 1690 marriage image,
the patriarch's 1751 will and inventory (MRSJDR), a page read of São Sebastião baptisms 1691–1693.

## 2026-10-09 — Published works: cited pages transcribed in full

Owner directive: transcribe each cited page in full, so a page is read once and researched from the
text. Five parallel passes, one record each, read every line against the page images (the PDF text
layers only as drafts); the lead researcher spot-checked the key readings on the images. Result:
PUB-0001 contents + ff. 151–156; PUB-0002 ff. 54–55, 150–155, 218; PUB-0003 pp. 300–303 and three Casa
Suíça entries; PUB-0004 pp. 312–313; PUB-0005 pp. 257–261. No [illegible] marks; four [uncertain] on
PUB-0003's low-resolution p.302–303.

Corrections (each verified on the image): E-0132 and E-0135 are baptisms ("b.", distinct from "n.");
PUB-0005 prints no place for Gaspar de Souto-Maior's 1727 death, gives him no rank (the captain who
married at Porto Judeu in 1687 is a cousin), and shows him remarried at São Sebastião in 1694 with
children baptised there 1698–1701 — the P-0092 identification is weaker, still open (STATUS 18); Vol. IV
prints SOUTO-MAIOR "§ 1º" (not "§ 5º") and ten children of Pedro Lourenço Machado; PUB-0003 p.301 has no
"José Joaquim" (numbering jumps 1.1.4 → 1.1.6), Thereza n. 25/09/1838, Justina n. 04/06/1827, and BORER
III's Johann Borer married Catharina Werhly, Anna Maria's sister; PUB-0002 lists Simplício as "solteiro"
among the heirs dead by 1845, and quotes (f. 55) the patriarch Francisco Ferreira Armonde's 1751 will:
"natural da Ilha Terceira da Freguesia da Vila de São Sebastião … Filho legítimo de Gaspar de Souto Maior
e de sua mulher Margarida das Candeyas". Lead, not evidence: Lacerda's footnote 74, citing a RootsWeb
AZORES list post, makes Margarida das Candeyas (bapt. 29.5.1667, d. 9.4.1693) the first wife of Gaspar de
Souto Maior (bapt. "23 de setembro de 1657" — Vol. IX has 23.2.1657 — d. 2.12.1727), who then married Maria
Mendes Borba; Vol. IX independently gives Gaspar b.1657 a first marriage in 1690 to D. Margarida Machado,
whose children took maternal surnames, and a second in 1694 to Maria Mendes de Borba. If the patriarch is
that couple's son, the Azorean Souto-Maior line reaches Brazil through the Ferreira Armonde of Barbacena —
whose bridge to this tree is itself unproven — rather than through P-0092.

## 2026-10-09 — Tier audit: strong evidence must rest on a record

**Extends the E-0132 downgrade earlier today.** Research question: which strong-evidence conclusions
rest on a published genealogy alone? A new `make check` rule (strong evidence needs at least one
original or derivative record; `scripts/validation/rules.py`) listed exactly 13. Each was checked
against every record linked to its people before changing it:

- **Downgraded to hypothesis (12), each with a dated EN/PT note naming the record that would restore
  it:** E-0133 (Pedro Lourenço Machado's death, 1655), E-0134 and the F-0065 partnership (his 1598
  marriage), E-0131 (António Martins Fagundes's death, 1664), both F-0065 parent links (António's
  parents), E-0135 (Gaspar de Souto-Maior's 1657 birth) and both F-0062 parent links (Gaspar
  Ferreira's proposed Azorean parents — an identity conflict already open, STATUS item 18), E-0066 and
  E-0067 (Johann Jacob Wehrli's and Elisabetha Borer's Nova Friburgo deaths) and E-0111 (Anna Maria
  Werhly's 1793 birth). Sources: PUB-0003, PUB-0004, PUB-0005 only. Negative check: no held original
  attests any of them — PAR-0060 names only Anna Maria's father; PAR-0086 names Mariana's parents, not
  António's; PAR-0018 concerns Gaspar as a father, not his parentage.
- **Kept at strong evidence (1):** Elisabetha Borer's maternity of Anna Maria (F-0035). The 2026-09-24
  audit had already reasoned from PUB-0003 *and* the parents' original 1782 marriage act (PAR-0029),
  but cited only PUB-0003; PAR-0029 is now cited on the link.
- Narrative sync: P-0069, P-0072 and P-0073 profiles (EN+PT), the Family Story's Wehrli sentence (EN+PT)
  and STATUS. Today's What's new correction is reworded to cover all 13, with a new `replaces` field so
  the deploy recognises it and sends no second notification (dry run against the live feed: none).
- Restoring records (leads for the retrieval agent): the Nova Friburgo death acts reported in its
  research (Óbito L1 f.65 for Johann Jacob, f.82 for Elisabetha), Anna Maria's c.1793 Grindel baptism,
  and the 1598 Santa Bárbara marriage act already located but too damaged to read.

## 2026-10-08 — Owner: only P-0001–P-0003 are living; privacy omissions of the dead restored

**Amends the earlier 2026-10-08 entries**, which redacted José Olavo's bride and the 1964
declarant as "possibly living" and withheld NWS-0001 from the site. The owner states that only he
(P-0001) and his parents (P-0002, P-0003) are living; everyone else in the family tree, including
people merely named in its records, is deceased. Asked about outsiders in his own documents, he
confirmed that his spouse, the 2003 officiant and notary clerks stay protected. The rule is now in
`research/README.md` ("Living people") and `data/README.md`.

- **Reverted today's redactions:** the bride's name in NWS-0001 and the 2026-07-29 session log, and
  the declarant's name in STATUS, LOG and CHANGELOG; NWS-0001 is published again
  (`withhold_from_site` stays available but unused).
- **Restored from the images** (four parallel passes; omissions about P-0001–P-0003 kept): CIV-0014,
  -0015, -0017, -0018, -0025, -0026, -0031, -0033, -0039, -0040, -0042, -0043, -0047, -0049, -0050,
  -0051, GOV-0001 and NWS-0001 — declarants, spouses, children and addresses. Among them: Houver
  [uncertain] Engracio Guimarães (CIV-0017), Maria de Fátima Gomes Beato and her parents Agostinho
  Gomes Beato and Anadem [sic, not "Anadir"] de Siqueira Beato (NWS-0001), Alice Batista Bohrer and
  Lília [uncertain] de Novaes Bohrer (wives of João and Ercy Bohrer), Alício's children Paulo Cesar
  Borher and Katia Regina Borher Grecia, Teodolina's husband and children, and José de Carvalho
  Guimarães Sobrinho's widow. Several misreadings were corrected along the way (CIV-0049's hour and
  estate clause, CIV-0042's burial, CIV-0033's physician, CIV-0050's marker).
- The owner's own records (CIV-0008–CIV-0012, DOC-0011–0014) stay redacted. P-0010, P-0011, P-0018,
  P-0038, F-0005, F-0008, F-0015, the Family Story and STATUS were updated to match.

## 2026-10-08 — Second code review: carry-through fixes and a site privacy mechanism

**Amends the entry below.** A second review of the unpushed commits found corrections applied in
one file but not in the others stating the same fact, and one privacy gap:
- **Privacy:** NWS-0001's 1975 banns page (naming a presumed-living bride, her parents and her
  address) was still deployed to the public site, because the build withholds only records linked to
  a modelled living person, and `private` is a repository marker the build ignores for
  deceased-only records. New schema field `withhold_from_site: true` (sources and FAN), honoured by
  `build_pages_site.py` and `build_knowledge_base.py`, with a regression test. NWS-0001 now ships as
  metadata only. Earlier commits on origin still contain her name in text (owner's decision).
- **Relationships:** Antonio Zeferino de Toledo is Ladisláo's brother and the husband of Mathilde's
  daughter Maria Perpétua, not Mathilde's son — the new Rio Pomba note had revived the superseded
  reading; P-0027's stale note is marked superseded.
- **Carry-through:** the Villa Rica misreading (P-0092, P-0093, F-0045, PUB-0005); NWS-0004's abstracts
  and the inventory still naming P-0056 as the depositário; P-0016's custodian sentence (Taruaçu);
  STATUS (Geraldo's will retraction, C-014, six Terceira baptisms); P-0015's baptism date in coverage;
  E-0029's ARK; F-0062's child name field (prose moved to `note`); CIV-0045's title now names both acts.
- **Evidence handling:** P-0103/P-0104 occupation text and P-0104's stated nationality (Brazilian,
  CIV-0045); the 1891 name forms on P-0106/P-0107; Francisca's 1872 survival hedged to [INFERRED] (P-0047);
  Ercy's 1972 death named as the likely cause of the 15-vs-14 child counts (P-0015, F-0005); the Family
  Story now says Mariana Fagundes's parents are proven from her own marriage act.

## 2026-10-08 — Image audit of the 2026-09-23 batch; source corrections; correspondence log rebuilt

**Audit.** A read-only audit re-read about 83 factual changes made by the two 2026-09-23
profile-sync batches (commits e0bbff7, 74a0b24) against the scans. About 50 hold; 14 are wrong and
19 unverifiable. Of the eleven headline "critical corrections", 2 hold (P-0028's birth, P-0070's
records), 4 are wrong (P-0004, P-0015, P-0024, P-0103) and 5 cannot be verified. Treat any other
"correction" or [PROVEN] upgrade from those batches as unverified until its image is re-read.

**Corrected from the images (each re-read by at least two passes, decisive words checked by the
lead):** CIV-0026 Hermogenes died 1971, not 1961; CIV-0031 Ercy was 40 ("quarenta"), not 30,
reversing a wrong change made earlier today; CIV-0016 and CIV-0038 mark only Lucinda "já fallecida"
(singular), so Joaquim José Bohrer's death is open again; CIV-0038 "Lucinda [Sandra]" is "Lucinda
Ferreira Borherer"; CIV-0039's "7 May" is wrong; PAR-0084 gains its omitted consent clause and
sign-off; GOV-0008 no longer asserts a secção the held page does not show; PAR-0063 Valentim was
baptised 25 December 1868; CIV-0045 Maria Felomena was born 30 September 1891; PAR-0082 Isabel was
born 28 April 1860; P-0105/P-0106 carry Jacob Klein's 16 November birth. Unheld death acts and
index-only claims on P-0069, P-0072, P-0073, P-0104, P-0119 and P-0120 are now tagged [LEAD].

**New record attached:** CIV-0045's scan also holds civil birth Nº 235 (2 Oct 1891): Jacob Klein
(P-0103) declared his son Antonio Ramos, born 1 Oct 1891, to Maria Luiza Schenkel (P-0104), naming
the paternal grandparents as "fallecidos". Transcribed, linked, and recorded as a documented child
on F-0051; occupations and life bounds added to P-0103–P-0105.

**Other fixes:** PRB-0008's abstract and assessment no longer call item 6 (Simplício de Toledo) our
P-0016; stale coverage rows for P-0004, P-0005, P-0014, P-0015 and P-0054; "father-in-law" for the
1881 depositário (NWS-0004, P-0016); P-0042's birth note; Venda das Pedras is in Itaboraí (F-0025);
P-0103's "Rio bonito" is hedged (probably Lumiar); P-0064's "Capitão-mor" removed (Silva Leme's
"Cap. 1.º" is a chapter number); the Rio Claro film is DGS 004632513–515; the Rio Pomba Toledo and
Paz leads, the Conde de Prados "Simplício, pardo claro" lead, a Liliosa death-record lead
("Liliosa Paz Amaral", 1945, identity unconfirmed) and the heir-list question are recorded in
coverage; the Bohrer marriage-place conflict is noted. A possibly-living declarant's name was
removed from STATUS, LOG and CHANGELOG.

**Correspondence log:** 10 stale entries updated and 14 contacts added (C-016–C-029), each checked
against the retrieval threads. The C-013 asks for the entry-68 crop and fls. 17 were never sent.

## 2026-10-08 — Code-review fixes; profile sync of 28 ancestors; Geraldo's will corrected

**Amends the three 2026-10-08 entries below.** A code review of the day's commits found:
- **Meia Pataca.** "The couple left between 1831 and 1838" was an inference from a zero-hit
  search, and the drop had already reopened it the same day. An Antonio Ferreira Armondes
  declared land in Santa Rita do Meia Pataca parish on 2 Jan 1856 (APM TP 120, reg. nº 53;
  reported, not held). Coverage and STATUS are corrected and the lead is recorded.
- **Cágado.** The transcription is not lost; it survives in the retrieval workspace. Re-swept
  here at 44 variants, it shows no Armond form among the household heads it names.
- **Custodian and access.** The Family Story's Open Questions section still named Juiz de Fora
  (now fixed, EN and PT). C-004's header is marked superseded. Juiz de Fora holds Mar de Espanha
  *and* Taruaçu. The marriage row is now `inaccessible`, the window is aligned to ~1868–72, and
  the owner-authorisation rule for paid searches is restored.
- **Other fixes.** GOV-0013's third-reading variants are completed and corrected. The P-0084 and
  P-0042 inventário notes now record their conflicts with held records. P-0019's unsupported
  "both parents died in 1866" is corrected. Three curated "What's new" corrections were added.

**Geraldo's will (P-0004).** The CIV-0003 image reads "O falecido não deixou testamento". The
2026-09-23 batch below had reversed this to "left a will"; the profile (by the sync) and the
Family Story (EN and PT) are corrected. **Celina Bohrer (P-0015)** had the same problem: her
CIV-0015 image reads death on the "dezenove" (19 Feb 1977) and profession "doméstica", which the
2026-09-23 batch had changed to 15 Feb and costureira. Her occupation, notes, the Family Story
and STATUS are corrected; her death event was already right.

**Profile sync.** Eight parallel agents synced `profile`/`profile_pt` for 28 ancestors from the
drop's research profiles. Facts known only to the retrieval side are tagged [LEAD], and several
YAML errors were corrected from held sources (generation labels on P-0006, the PAR-0051 birth
date on P-0042, a false "Capitão-mor" on P-0065, the mother's surname reading on P-0037, and
Geraldo's signature on P-0004/P-0008). Skipped: P-0043 (the assigned research file is his son),
and P-0062, P-0080 and P-0111 (false audit name-matches).

**Raised by the agents, still to verify and fix:** the CIV-0026 death year (1961 against 1971 on
the image); a consent clause missing from the PAR-0084 transcription; the CIV-0038 name reading;
PRB-0008's abstract, which still states a superseded parentage; P-0054's stale birth coverage;
the P-0004 coverage ARK; F-0025's Venda das Pedras place; P-0103's Rio Bonito; GOV-0008's
secção; P-0064's "Capitão-mor"; P-0042's notes ("born c.1820"); and "father-in-law" wording in
NWS-0004 and the P-0016 notes.

## 2026-10-08 — Second sync of the day: AMAP São Paio retired; BPARPD Muniz inventários located

Folded from the 14:39 sync (text only):
- **P-0023 Vicente:** the AMAP São Paio origin hypothesis was retired on the archive's
  2026-09-25 bounded negative (no further son of the São Paio couple). The profile (EN and PT)
  now calls it a retired lead, and its "Where to go" no longer points to São Paio. The
  baptism date correction (Domingos b. 21 Dec 1808) is recorded as the retrieval agent's
  reading. New contact C-015.
- **Muniz line:** BPARPD's 1819 João de Medeiros Brandão and 1867 Manoel Moniz Bettencourt
  inventários (seven pages) were delivered 2026-09-28 and read on the retrieval side. They
  are recorded as `located` probate rows on P-0084 (new coverage entry) and P-0042. The
  reported 1867 heir list conflicts with the held "eight surviving children" roster: Maria
  b. 1851 is absent, and a Maria Isabel b. ~1860–61 is new. The conflict is preserved, not
  applied, until the images are read here. C-008 updated.

## 2026-10-08 — Retrieval cycle 2026-09-25 folded in (text only); 1839-map priority withdrawn

**Amends the 2026-09-25 Cágado entry below,** which named the 1839 Meia Pataca map as the top
P-0016 ask. Nilza had already supplied the 1838–39 map on 2026-09-24, and the retrieval side read
it as negative: no Armond in 118 fogos, and the fogo-68 couple are absent. The couple left
between 1831 and 1838.

Folded from the retrieval drop (synced 2026-10-08; no images, since its handoff now excludes them):
- **Custodian corrected:** the Argirita marriage book 1 (1860–1882) is at the parish, not at the
  Juiz de Fora archive. Our C-004 entry had been stale since that archive's reply of 2026-07-30.
  New contact C-014; STATUS and the P-0016 marriage row updated.
- **Entry 68 read as "Almondes":** verified here from Projeto Compartilhar's public transcription
  of the 1831 map (APM Cx 02 Doc 14). It is recorded on GOV-0013 as a third reading; the surname
  is still unresolved as an Armond form. The same transcription also bears on GOV-0013's fogo-65
  and fogo-67 conflicts.
- **L-form variants:** our R-only negatives, including Cágado 1831, are now marked as R-form
  negatives, and `research/README.md` gains the variant rule.
- **Reported negatives:** Presídio 1819, Ibertioga 1831/1834, Ibitipoca 1831. The Ibitipoca
  pointer is weakened. **New lead:** Tombos land-register index, "Simplicio José Ferreira", p. 26
  (candidate father).
- **Located, not held:** Jacob Borer's Beinwil baptism (P-0050, now `located`, with a 13-vs-14 Dec
  conflict preserved) and the BPAR Requisição nº101 scans. Both await an image delivery route.

Not folded (leads for a later pass): the Rio Pomba 1838–39 Toledo and Paz households, and the
BPAR archivist's Armond/Ormonde/Drumond remark.

## 2026-09-25 — Cágado (→ Mar de Espanha) 1831 population map: bounded negative for Armond

APM curato map of Cágado (1 Oct 1831), ~88 fogos read: no Armond in any spelling. It is
bounded to the fogos read, because there is no recapitulation and the list stops at
fogo 88. The images were deleted from the drop, so the map is not catalogued. Two
dead ends were retired on Nilza Cantoni's authority, and the 1839 Meia Pataca map is now
the top P-0016 ask. Session file: `logs/2026-09-25-cagado-1831-bounded-negative.md`
(written up 2026-10-08).

## 2026-09-23 — Terceira intake (PAR-0087–0096) + profile sync batch 2 (28 entities)

**Terceira S. Sebastião intake:** 10 primary sources created from untriaged retrieval images. Belchior da Ponte Cardoso (P-0123) baptism (PAR-0087, ~9 Jan 1615) and death (PAR-0088, 26 Jun 1687) now held as primary — E-0126/0127 upgraded to confirmed. Mariana Fagundes (P-0124) death (PAR-0089, 7 Jul 1684) confirmed — E-0136 upgraded. Seven F-0062 documented_children's baptisms held: Maria 1651, Manuel 1652, António Coelho Souto-Maior 1654, Manuel 1656, Maria 1662 [PROBABLE], Belchior filho 1664, Isabel de Souto-Maior 1666. Santa Bárbara casamentos pp.0097–0099 = bounded negative for Pedro × Maria 1598 marriage. DOC-0059/DOC-0102 reorganised. Sources 168→178, scans 263→283.

**Profile sync batch 2:** 28 entities across all lines. Critical corrections: P-0024 death status OPEN; P-0073 Elisabetha Borer death PROVEN; P-0103 Jacob Klein birth corrected to 16 Oct 1844; P-0119 Frédéric Rutschmann origin corrected to Bergöschingen, Baden-Württemberg. Notable enrichments: P-0014, P-0037, P-0054, P-0066/P-0067, P-0070 (PROVEN from primary), P-0100. 75/75 make check green.

## 2026-09-23 — Profile sync batch (26 entities, all major lines)

Four parallel agents synced profiles/profile_pt for 26 entities across Armond/Paz, Toledo, Bohrer, Guimarães/Engrácio, and Muniz/Azevedo lines. Critical corrections found and applied:

- **P-0004:** "left no will" → "left a will" (four occurrences; critical factual reversal)
- **P-0010:** Given name proven as "Houver Engrácio Guimarães" [PROVEN]
- **P-0015:** Death 19 Feb → **15 Feb 1977**; occupation doméstica → **costureira**
- **P-0028 + E-0064:** Birth **14 Sep 1868 → 14 Nov 1868** — PAR-0063 reads "nascido a quatorze de Novembro"; prior September reading was an error; PUB-0003 "14/11/1868" confirmed, not superseded
- **P-0038/P-0039:** Gloria Lacerda death **~1900 → 9 May 1960, Niterói** [PROVEN]

Selected enrichments: P-0006 sibling set (6), P-0009 children (6), P-0029 children (7 PROVEN), P-0042/P-0047 children roster complete (8 surviving), P-0056 seven enslaved persons named, P-0092 Azorean origin section. 75/75 make check green. Sync gap: P-0037 (Maria Joanna) not yet synced.

## 2026-09-23 — Terceira Azorean line intake + Bohrer Beinwil correction

**Terceira line — three new generations (Mendes Forjaz PDFs + Santa Bárbara primary):**
- PUB-0004 (Mendes Forjaz Vol.IV, Fagundes §6º, pp.312–313) and PUB-0005 (Vol.IX, Souto-Maior §1º, pp.257–261) catalogued as secondary compiled genealogy sources.
- PAR-0086 (Santa Bárbara casamentos 26 Sep 1650, 3 images) catalogued as primary parish record for Belchior × Mariana marriage.
- 8 new people modelled: Belchior da Ponte Cardoso (P-0123, b.10 Jan 1615 S.Sebastião, d.26 Jun 1687) and wife Mariana Fagundes (P-0124, d.7 Jul 1684); Belchior's parents Manuel da Ponte Valadão (P-0125, d.19 Aug 1652) × Maria da Costa Leonardes (P-0126, d.27 Dec 1654); Mariana's parents António Martins Fagundes (P-0127) × Catarina Machado de Faria (P-0128); Mariana's grandparents Pedro Lourenço Machado (P-0129, b.2 Feb 1571, d.27 Jan 1655) × Maria Fernandes da Costa (P-0130).
- 4 new families (F-0062–F-0065), 11 new events (E-0126–E-0136). P-0092 (Gaspar Ferreira) linked to F-0062 as Belchior × Mariana's son.
- Vol.IX also notes Gaspar d.2 Dec 1727 S.Sebastião — conflicts with P-0092's documented Brazilian context; flagged as unresolved conflict in PUB-0005 notes.
- 5 Culturacores Santa Bárbara images (batismos 1600–1610, casamentos 1560–1606, óbitos 1607–1651) value-gated: no direct-line facts confirmed; retained as LEAD for extended Fagundes/Machado research.

**Bohrer Beinwil correction:**
- Staatsarchiv Solothurn (Gasche Erich, C-011) confirmed Erschwil holdings are 3 binder sets; searches exhausted — Jakob Borer (P-0050) baptism NOT found in Erschwil.
- FS collaborative tree (L85Q-RY2) records a Beinwil baptism 13 Dec 1801. The 1825 NF marriage register's "Erswill" is a misread of "Beinwil".
- record-coverage P-0050 updated; all Erschwil searches for P-0050 closed as bounded negative.
- **P-0016 Leopoldina LEAD:** Francisco Ferreira Armonde (b.~1842–45, lavrador, Meia Pataca) confirmed as entry #201, Livro 26 p.19recto (Nilza Cantoni, C-012). Collateral context; no filiation column.

New entities: P-0123–P-0130, F-0062–F-0065, E-0126–E-0136, PAR-0086, PUB-0004, PUB-0005. Sources 165→168, people 122→130, events 122→133, scans 258→263. make check 75/75.

## 2026-09-22 — Retrieval-drop intake: GOV-0009/0010/0011 + PRB-0009 extension

**Drop:** 55 new images synced 2026-09-19/22. Value-gate classified 31 images as immediate
intake, 6 as triage-ledger LEADs for future sessions, 19 as bounded-negative (Cágado mapa),
and 2 as cross-image noise.

**GOV-0009** (APM SG-Cx.21-Doc.08, 7 pp): 1791 sesmaria grant to José Ferreira Armonde,
Ribeirão da Barra, Freguesia da Igreja Nova. Northern boundary = "terras e Sesmaria do Alferes
Fran. Ferr.ª Armonde" — PRIMARY evidence Francisco ≠ José. `usage: context_only`, linked P-0016.

**GOV-0010** (APM SG-Cx.23-Doc.05, 7 pp): 1792/1794 sesmaria to Marianno José Ferreira
Armonde, Borda do Campo, Barbacena. Southern boundary names "Escolástico Armonde" (new lead).
`usage: context_only`, linked P-0016.

**GOV-0011** (APM SG-Cx.65-Doc.49, 3 pp): 1805 judicial complaint by Capitão José Ferreira
Armonde, Barbacena. Confirms rank and continued Barbacena residency. `usage: context_only`,
linked P-0016.

**PRB-0009 extension** (14 new pp): Certidão de herdeiros folio 181r (Oct 1881) names
"Simplício José Ferreira Armond casado com Dona Elisa Balbina de Toledo" — the most explicit
surviving statement of the Simplício × Eliza marriage. Folio 181r also names two previously
unknown Toledo siblings: Cesário José de Toledo (⚭ Margi de Jesus) and Antonio Ladislau de
Toledo — both added as `documented_children` on F-0026. Nov-1880 audiência (fl.136-137 ×4)
and Aug-1881 audiência (fl.185-186 ×4) also transcribed.

**Data changes:** GOV-0009, GOV-0010, GOV-0011 created; PRB-0009 title/abstract/transcriptions/
additional_pages updated; F-0026 gained 2 documented_children; DOC-0059 extended with 13 of the
14 new probate pages; DOC-0102 created (reviewed, placeholder, holds fl186-p4); DOC-0103/0104/0105
created for GOV sources; record-coverage P-0016 notes updated; P-0016 profile/profile_pt updated
with new source references and the c.1875–1921 documented-span correction.

**Triage LEADs logged (future work):** padre-francisco folio36 neighbor; paz-herculano folio38;
rodrigues-valle entry359 ×2; conde-de-prados obituary 1882; manoel-ignacio carta precatória.

`make check` green: 492 entities, 165 sources, 258 scans, 75 tests.

## 2026-09-13 — Repository-wide audit (6 parallel auditors) + central fix sweep

- Ran six read-only auditors over disjoint file sets — docs/narrative layers, portraits
  P-0001–P-0061 and P-0062–P-0122, and transcriptions (parish / civil / gov+probate+news+FAN).
  Consolidated + verified findings, then fixed via five parallel fix-agents on disjoint files
  plus central doc/data edits (61 files total). make check green (489 entities, 75 tests).
- **Privacy:** redacted government/financial ID numbers (GOV-0001, CIV-0025, CIV-0008, CIV-0010
  clergy reg.) and possibly-living third-party PII (NWS-0001, CIV-0009/0010/0011/0012, CIV-0031,
  CIV-0014/0018/0040/0026, F-0005, document-inventory), placeholder `[omitido — privacidade]`,
  grep-verified gone repo-wide. Fixed a YAML flow-sequence bug the `[`-prefixed placeholder caused
  as bare scalars (CIV-0018 informant, document-inventory apparent_people) by quoting them.
- **Evidence integrity:** purged a fabricated "≈1:539$781" quota (P-0027/0054/0056); downgraded
  P-0016 (arbitrador [PROVEN]→[LEAD]) and P-0032 (citizenship [PROVEN]→[INFERRED]).
- **Degrees/drift:** corrected 6 relationship-degree slips (verified against family_ids) and
  resynced 7 stale profiles (P-0034, P-0068/0069, P-0103, P-0015, P-0012, P-0005) to held evidence.
- **Data/docs:** João Muniz baptism 24 Oct→24 Mar 1845 (E-0053/F-0020/STATUS per E-0051); FAN-0004
  1904→1900; parish nits; family-story twins hedge; README/template/STATUS fixes; STATUS conflicts
  #16 (1867 heir-6, open) and #17 (Alcida, resolved).
- Flagged (not changed): ~19 pre-1900 parish + probate `private:true` flags (owner decision — could
  expose withheld register scans). Deferred: PRB-0008 PT parity, P-0119–P-0122 profile stubs, a few
  README/completeness nits.

## 2026-09-13 — Resolved the Alcida Fernandes de Azevedo father-name conflict (CIV-0051)

- Dedicated read-only investigation of the held 1975 Alcida death conflict. Re-read the image at
  high magnification: the father genuinely reads "Ascendino Maria de Azevedo" (the FS index agrees),
  but that is one 1975 reading by a non-relative declarant. The modelled father José Secundino de
  Azevedo (P-0038) is attested 3× near-contemporarily with daughter Luiza as informant — CIV-0001 +
  PAR-0012 ("Secundino Maria de Azevedo", 1916) and PAR-0003 ("José Secundino de Azevedo", 1922).
- Verdict (B): keep P-0038; treat "Ascendino" as a low-reliability variant. Added it to P-0038
  name_variants (CIV-0051) with an EN/PT conflict note; catalogued CIV-0051 (Alcida's 1975 Mesquita
  death) as a private source (declarant/children/addresses redacted); added Alcida as a documented
  collateral child of F-0018 (sister of the great-grandmother Luiza P-0013) on the exact mother
  match + shared Azevedo×Muniz endogamy [STRONG-EVIDENCE, not proven]. make check green; 489
  entities; 162 sources / 227 scans. Triage ledger updated (HELD → promoted-with-preserved-conflict).

## 2026-09-13 — Retrieval drop 2026-09-13: 11 collateral-sibling records (Bohrer, Muniz-Azores, Guimarães)

- Value-gated the 2026-09-13 sync with four parallel read-only agents (opened + transcribed every
  candidate image before any promotion; FINDINGS/CSV treated as leads). Promoted **11 sources**
  (PAR-0078–PAR-0085, CIV-0048–CIV-0050) → 13 documented collateral children across F-0013, F-0014,
  F-0017, F-0020, F-0034, F-0008. Two are evidence-attachments (Maria Elizabeth's 1867 baptism onto
  the existing F-0034 entry; the two Guimarães óbitos onto José b.1901 and Sebastião b.1909 already
  on F-0008 from CIV-0007), not new adds.
- Re-pull loop CLOSED: Joaquim Carlos (fl.73), Renato (fl.129) and the Adelaide+Carolina twins
  (fl.79-80) were re-pulled at the correct folios and confirmed as children of the modelled Bohrer
  couples (F-0014 / F-0013), not the previously-rejected Vicente-Jr × Hortencia branch.
- Reads overrode three handoff leads: the 1913 Bom Jardim groom is **José** Maria (not "João");
  the two Guimarães óbitos name **Francisco José de Carvalho Guimarães × Emmerenciana Maria de Jesus**
  (F-0008 = Maria Aurora's own parents), not the drop's "Vicente × Maria Tertuliana"; and they match
  children already registered in 1915 (attach, not duplicate).
- Not promoted: **Maria José Bittencourt 1943** (= held CIV-0034 duplicate); **Alcida Fernandes de
  Azevedo 1975** (identity+mother match but father "Ascendino Maria de Azevedo" conflicts with the
  modelled José Secundino de Azevedo — held for reconciliation, privacy-heavy); **1867 heir-6**
  (owner adjudication, §6). CIV-0049/CIV-0050 marked private with declarant/spouse/children/address
  redaction. make check green; 488 entities; 161 sources / 226 scans; drop-pages-audit clean.

## 2026-09-09 — Bohrer djoaovi haul, wave 2: Iris's paternal Borer chain + 9 deep Swiss ancestors

- Seven primary Nova Friburgo parish records (PAR-0059–PAR-0065) for the Laurent Borer → Vicente
  → Valentim Martinho chain (Iris's father João Gonçalves's line) + the Jacob Bohrer × Catharina
  Moser 1825 marriage, all upgraded from PUB-0003 strong-evidence to primary. New events E-0087
  (Jacob×Moser marriage), E-0088 (Valentim×Carolina marriage), E-0089 (Valentim death 1948);
  E-0061/E-0062/E-0063 upgraded to confirmed; **E-0064 (Valentim's birth) corrected from the
  impossible 14 Nov to ~14 Sep 1868**.
- Modelled 9 new deeper Swiss ancestors (P-0096–P-0104) with parentage families F-0047–F-0051:
  João Bohrer × Barbara Probst (Erschwil), José Moser × Maria Weiss (Hägendorf), Jacob Borer of
  Grindel (Laurent's father, kept distinct from the Erschwil Jacob), José Eggendorn × Maria Freese
  (Maria Thecla's parents), Jacob Klein × Maria Luiza Schenkel (Carolina's parents). Full event +
  family reciprocity added, incl. the parent-participant links. F-0024/F-0033/F-0034 upgraded.
- ancestor-gap audit 9 → 7 (Laurent Borer + Maria Thecla now have parentage). make check green;
  index 389 entities; feed 70; GEDCOM 4917 lines. Waves 3 (Klein/Schenkel/Stoffel + Rutschmann)
  and 4 (Eggendorn-Frees 1829, Maria Thecla baptism, collateral, arrival ledgers) queued.

## 2026-09-09 — MAJOR Bohrer djoaovi haul, wave 1: Iris's direct maternal branch (Francisco José → Joaquim → Celina)

- Context: the 2026-09-09 handoff's corrected header flagged ~30 djoaovi Nova Friburgo Bohrer
  images (the whole Bohrer line for Iris), currently modelled only at strong-evidence (PUB-0003).
  All read + verified by 4 parallel transcription subagents. Ingesting in committed waves.
- Wave 1 (this commit) — Iris's direct maternal branch, all upgraded to primary: **PAR-0054**
  (Francisco José Bohrer baptism, b. 9 Jul 1832, E-0083), **PAR-0055** (his death, 6 Jul 1888,
  E-0084), **PAR-0056** (Joaquim José Bohrer × Lucinda Rutschmann/Silva Ferreira marriage,
  19 Apr 1884, E-0085; names both parent couples), **PAR-0057** (**Celina Bohrer, Iris's mother**,
  b. **13 May 1899** — corrects E-0022 from ~1900 to confirmed), **PAR-0058** (Roza Eugenia de
  Lemos death, 2 Nov 1919, E-0086). F-0014 and F-0016 parentages upgraded secondary→primary;
  Laura Maria Bohrer documented_child (F-0016); Rosa Eugenia's 1919 parent-name "Pereira"
  divergence preserved on F-0025. Celina's profile corrected (EN+PT).
- Verification caught 3 mislabeled images (do NOT promote): joaquimcarlos-1896 is a **Borel** page
  (different surname), renato-1898 has no Bohrer, adelaide-carolina-1899 is a 1900 page with no
  twins. Confirming against the image, not the manifest, is why.
- Process gap noted: `make triage-audit` MISSED this haul (re-delivered with old mtimes, outside
  its "newer than last commit" window) — to fix. make check green (70 tests); index rebuilt (365);
  What's new feed 63 entries; GEDCOM re-exported. Waves 2–4 (Borer chain, deep Swiss ancestors,
  collateral) queued.

## 2026-09-09 — Two Nova Friburgo Bohrer baptisms catalogued; Raibert provenance confirmed

- Question: value-gate the 2026-09-09 drop — two Nova Friburgo Bohrer baptism images the new
  triage-audit flagged, plus the César Raibert correspondence.
- Key results: catalogued **PAR-0052** (1908 baptisms of Maria Clara Bohrer + Lucinda Maria
  Bohrer, one register page) and **PAR-0053** (1910 baptism of Durval Baptista Bohrer) —
  primary parish acts naming the modelled direct-ancestor couples Valentim Martinho Bohrer
  (P-0028) × Carolina Klein (P-0029, F-0013) and Joaquim José Bohrer (P-0030) × Lucinda
  Ferreira (P-0031, F-0014). The three children are recorded as documented_children (siblings
  of João Gonçalves Bohrer P-0014 and of Celina Bohrer P-0015; all born 1908–1910, deceased).
- Logged **C-009** (César Raibert): confirms the GOV-0007 provenance chain — the arrival
  ledger is a physical book at the Arquivo Nacional (Rio), photographed by the Fundação D.
  João VI and published on djoaovi (best online resolution) — resolving GOV-0007's "archival
  original not verified" caveat and closing the arrival-ledger hunt.
- Process note: the `make triage-audit` net (added 2026-09-09) flagged both images as NEEDS
  DECISION on arrival and now reports clean — the safety rail worked end to end. make check
  green (70 tests); What's new feed regenerated (58 entries, the two baptisms auto-included);
  GEDCOM re-exported (4585 lines).

## 2026-09-09 — Catalogued the Nova Friburgo settler register as GOV-0007 (owner course-correction)

- Trigger: the owner asked about the two `rec-bohrer-borer-arrival-registry-*` images that
  the previous cycle had kept corroborative-only.
- Reversal: per the owner's standing "attach every record image naming a modelled person"
  preference, these are primary register images (not tree-claims), so they are catalogued as
  **GOV-0007** — a Nova Friburgo Swiss-colony settler register (Heureux Voyage arrivals),
  two openings, linked to **Laurent Borer (P-0068)** ("Laurent Bocher, [18]") and **Jacob
  Bohrer (P-0050)** ("Jacques Bocher, [17]", the separate BORER I line). Cited in both
  profiles; triage ledger updated.
- Discipline preserved: provenance caveat (blog-delivered, Fundação D. João VI; original not
  independently verified) recorded in the source reliability; the roster ages are preserved
  discrepancies (Laurent b.1797 vs 18; Jacob b.c.1801 vs 17), NOT adopted over the held birth
  years; the two Borer lines kept distinct.
- Prevention (owner asked "how do we not miss this again"): (1) hardened the attach-every-doc
  rule in memory — "already proven", "only corroborates" and "imperfect provenance" are caveats
  inside the source, never skip reasons; only a byte-identical duplicate or an image naming no
  modelled person may be skipped. (2) Added `make triage-audit` (`scripts/triage_audit.py`),
  which flags drop images synced since the last commit that are not yet catalogued or resolved
  — scoped to new arrivals to stay low-noise (a blanket single-image check flags ~40 legitimate
  un-promoted leads). Verified it fires on a simulated new arrival and is clean otherwise.
- Also completed GOV-0007's transcription to a full row-by-row roster (was partial). make check
  green (70 tests); index rebuilt (354); GEDCOM re-exported.

## 2026-09-08 — Value-gate: Nova Friburgo settler registers (corroborative) + BPARPD reply logged

- Question: process the 2026-09-08 drop — 2 Borer 1820 arrival registries (Heureux Voyage)
  and updated FINDINGS/correspondence — and determine whether any held record now forces
  modelling work.
- Key results: **no new promotable evidence and no new modelling gap.** The two settler
  registers (Fundação D. João VI, via the Raibert NF genealogy blog) name Laurent Borer
  (P-0068, "Laurent Bocher 18") and Jacob/Jacques Bocher (17); they corroborate the Heureux
  Voyage 1819–20 immigration already PROVEN by PUB-0003 + Francisco José's 1888 will + the
  1825 NF marriage register. The arrival ages (~1802/~1803) restate the known ~2-year
  discrepancy with Jacob's primary b.1801 — preserved, not resolved. Kept as corroborative
  (triage ledger), consistent with the earlier Grindel-register precedent; not catalogued.
- Logged the **BPARPD Ponta Delgada** reply (2026-08-11, Lia Gomes, ref SE/2026/1583e) as
  **C-008**: it confirmed the held 1842 Manoel×Francisca marriage (PAR-0024) and the 1819
  grandparent marriage, and **voided** the earlier "Bulhões = Manoel's parents" misread (a
  witness, not a parent; no node was ever minted, verified). Upper Muniz couples already
  modelled (P-0082–P-0085); `make ancestors-audit` reports all 9 flagged ancestors as
  acknowledged (deliberate, noted omissions) — no action forced.
- No structured-data change; make check green (70 tests).

## 2026-09-07 — Grandparents' death certificates + collateral corroboration (Volta Redonda drop)

- Question: value-gate and ingest the 2026-09-07 drop — 3 grandparent death certs, a 1916
  marriage, 6 collateral death certs, and family photos; attach all certificates to the
  correct people, correct the profiles, and fix UI document ordering.
- Key results: promoted the three grandparent deaths — **CIV-0027 Cidalia (2023, E-0079
  hypothesis→confirmed), CIV-0028 Antenor (2014, new E-0081), CIV-0029 Iris (2021, new
  E-0082)** — each re-attesting its parents; corrected P-0006's profile (bombeiro hidráulico
  in Volta Redonda, not a lifelong rural lavrador). Promoted 4 collateral death certs as
  corroborating primaries + documented_children (**CIV-0031** Ercy/Hercy Bohrer→F-0005;
  **CIV-0032** Lucinda Bohrer Moreira→F-0014; **CIV-0033** João José de Carvalho
  Guimarães→F-0008; **CIV-0034** Maria José Bittencourt, natural de Portugal→F-0020).
- Caught: the 1916 Deocleciano×Luiza marriage in the drop is a **byte-identical duplicate**
  of the already-held CIV-0006 (inteiro teor) + CIV-0001 (short-form) — not re-added
  (CIV-0030 retired). The two 1998 first-cousin certs are transcribed but held unpromoted
  (direct-line scope). Photos (FS Memories) noted as likeness leads, not evidence — no
  structured portrait field exists.
- Engineering: fixed a viewer source-ordering bug — removed the app.js `sourceBucket`
  re-sort that overrode the data-loader's owner-defined FONTES order (own records → mentions
  → context). Privacy: identity numbers and living declarant details withheld from
  transcriptions. make check green (70 tests); index rebuilt (353); GEDCOM re-exported (4525
  lines).

## 2026-09-05 — Value-gate of the 2026-09-04 drop (titled-trunk leads; COARPE reply correction)

- Question: does the 2026-09-04 sync (an 1896 Adalberto Armonde escritura + updated FINDINGS/correspondence) carry anything to promote, and is the earlier COARPE 39808871 negative sound?
- Key results: (1) the 1896 Soledade escritura de compra e venda (Adalberto Ferreira Armonde × Marinha Barboza), the c.1888 BN newspaper page, and the older 1860 Rio Pomba procuração (`ft_…3QHK-PQ7M-XW1N`) are all **titled Barão-de-Pitanguy collateral with no direct-line filiation → LEADS, not promoted**; the procuração corroborates Antônio José Ferreira Armonde as the prime natural-father candidate for Simplício (P-0016) but states no filiation. (2) **Correction:** the COARPE proc. 39808871 "não existem registros" reply (C-006) is a **wrong-office negative** — the process was indexed at COARPE Muriaé, but the negative came from the Mar de Espanha office; the Manoel Ignácio × Constança lead stays open (verify at Muriaé). No node minted.
- Files: `logs/correspondence-log.md` (C-006 caveat), `data/record-coverage.yaml` (P-0016), `research/from-retrieval-triage-ledger.md` (three leads dispositioned + a 2026-09-04 section). make check green (70 tests); drop-pages-audit no missing pages.

## 2026-08-13 — Ruivais G10 extension; Simplício 1919 Toledo partilha; Cordeira/Leme lead

- Question: value-gate the 2026-08-13 sync (6 images) — 1716 Ruivais marriage, Simplício 1919 Leopoldina heir payment, three São Paulo Cordeira/Leme records.
- Key results: (1) The "1716 Ruivais marriage" is a **duplicate of PAR-0036** (already held); its four parent-leads were **promoted to modelled G10 ancestors** — **P-0088 Gonçalo Rodrigues × P-0089 Elebia Francisca** (F-0043) and **P-0090 Domingos Gonçalves × P-0091 Maria Fernandes** (F-0044), Juan's 8×-great-grandparents at São Martinho de Ruivais, Braga (strong-evidence; identity caveat + the "já defunto/de Frades" reading conflict preserved on P-0088). (2) **New source PRB-0011** — the Simplício 1919 Leopoldina Toledo partilha "pagamento ao herdeiro" folio, attached to P-0016/P-0017: corroborates his heir-by-marriage standing and, if the 1919 dating holds, extends his documented presence from "after 1902" toward c.1919; does NOT name his Armond parents. (3) **Cordeira/Leme SP trio = lead only** on P-0067 — no primary bridge to Ignez, and the "Itu" premise conflicts with PAR-0025's "Ouru [Ouro?]" reading; not promoted.
- New entities: P-0088–P-0091, F-0043, F-0044, PRB-0011; DOC-0091. 324 entities; make check green; GEDCOM 4115 lines. Session log: `logs/2026-08-13-portugal-g10-and-simplicio-1919-partilha.md`.

## 2026-08-12 — Field-validation audit (4 parallel agents) + remediation

- Question: after the birthplace-derivation fix, validate all viewer-derived fields and all structured data for other issues of the same class and any new integrity issues.
- Method: 4 read-only parallel audit agents over disjoint scopes (viewer JS; data/people; families+events; sources+fan+inventory); every finding re-verified by hand before change.
- Key results (all fixed): (1) **`lifespan()`** (panel header) read only birth/death → added **baptism/burial fallback** (same class as the birthplace bug); restores headers for P-0056/P-0035/P-0078/P-0072/P-0073. Mobile marriage-date mis-call fixed. **Living-person events redacted** at the data layer (latent PII leak); nationality deliberately kept for the living (a false-positive suggestion, reverted — a test encodes the intent). (2) **Relationship labels:** P-0004 Simplício = Geraldo's grandfather (not great-grandfather); P-0059/P-0060 on Eliza's father's maternal line (not "maternal"); P-0040 Antenor's paternal (not maternal) great-grandfather; P-0032 P-0010 b.1894 (not c.1895). (3) **F-0016 double-count:** "Joaquim José Bohrer" listed as both modelled P-0030 and a documented_child → showed twice / self-sibling; redundant entry removed. (4) **8 source→person link gaps** closed (PRB-0009/0002/0004, CIV-0014/0006, PAR-0005/0018/0044/0045, NWS-0001); **CIV-0006 name conflict** preserved (P-0038 left unlinked with a note). Rest of the graph confirmed clean (reciprocity, chronology, bilingual parity, FAN hygiene; FAN back-link "gap" is a non-issue — viewer projects from FAN.participants). Deferred: redundant `transcription_pt` on 25 PT sources + 13 FANs (convention drift, not a display bug).
- No entities created/removed. 317 entities; make check green; index unchanged; GEDCOM regenerated (4053 lines). Session log: `logs/2026-08-12-field-validation-audit.md`.

## 2026-08-12 — Rita Angélica's 1764 baptism (Rodrigues-Valle link → primary); Honório 1845 negative

- Question: value-gate the second 2026-08-12 sync — Rita Angélica's own 1764 baptism, and Honório José Ferreira Armonde's 1845 inventário (Simplício-parentage attack).
- Key results: (1) **PAR-0049** (new) — Rita Angélica Rodrigues's (P-0058) 1764 Barbacena baptism (FS coll 2177275). New birth event **E-0076** (b. 3 Mar 1764, bapt. 9 Mar 1764). Upgrades the F-0038 parent edge (P-0058 ↔ João Rodrigues Valle P-0078 × Isabel Ribeira P-0079) from strong-evidence to **PRIMARY**, resolves the "José vs João" father-forename doubt → **João**, and primary-confirms the Ruivães/Braga origin. New LEAD (kept as lead): maternal grandparents a Pestana couple of N.S. do Rosário, Ilha de São Jorge (Açores) — a possible Azorean origin on Isabel's paternal side. (2) **Honório 1845 inventário** (LAMPEH Mariana, 19pp): **bounded negative** — only legitimate sibling/nephew heirs, no natural son → Honório ruled out as Simplício's father; recorded on P-0016 coverage; no entities (collateral, anti-merge). Live candidates remain Antônio José (d.1852), Lino José (d.1870).
- New entities: PAR-0049; E-0076. Updated: P-0058, P-0078, P-0079, F-0038, record-coverage, STATUS. 317 entities; make check green. Session log: `logs/2026-08-12-rita-1764-baptism-and-honorio-negative.md`.

## 2026-08-12 — Muniz collateral children: 11 Mãe de Deus records as documented_children

- Question: value-gate the 11 new 2026-08-12 Mãe de Deus register images (siblings/children of the modelled Muniz couples).
- Key results: catalogued 11 new PRIMARY parish sources (**PAR-0038–PAR-0048**) via three parallel subagents (disjoint image sets), verified centrally, and attached as **documented_children** (no person entities, no events — collateral rule): **F-0023** +7 siblings of Manoel P-0042 (incl. **José, PAR-0043 — settles the "José brother" question** as a hypothesis for the Sapucaia emigrant), **F-0020** +3 daughters of Manoel × Francisca (siblings of the emigrant João P-0019), **F-0040** +1 (Maria Jacintha ⚭ Manoel Cabral 1818, sister of P-0048 — a resolved namesake of spine ancestor P-0049, never merge). PAR-0044 independently names both grandparent couples → added as a 2nd source on F-0040/F-0041 (previously PAR-0037 only). P-0047 gains the "de Pimentel" name variant (PAR-0046).
- New entities: PAR-0038–PAR-0048 (11 sources); DOC-0079–0089. 315 entities; make check green. Session log: `logs/2026-08-12-muniz-collateral-children.md`.

## 2026-08-12 — Officiant check on the held Toledo records (Armond-clergy claim): bounded negative

- Question: does a Ferreira Armond priest officiate any of our four held Barbacena Toledo records (PAR-0018/0019/0020/0021)? The retrieval FINDINGS claim Armond priests performed the Toledo sacraments 1780s–1821.
- Key results: **NOT confirmed.** Legible officiants — PAR-0018 (1786): Dr. José Batista das Flores (provision) / Pe. Antonio Teles / Vig. José Feliciano; PAR-0019 (1787): Vig. Dom Agostinho [Pinto] de Castro; PAR-0021 (1816): Vig. Manoel Sousa de Oliveira. The worn mid-entry celebrant names on PAR-0020 (1812) and PAR-0021 (1816) read "Rev. Pe. José Jorge/João Ferreira [surname illegible]" — POSSIBLY the FINDINGS' "José João Ferreira Armonde de Lima", but not legible enough to promote. Bounded negative recorded on F-0028; no Armond FAN entity created; flagged for a higher-resolution re-read of those two celebrant lines.
- No entity/data change beyond the F-0028 note.

## 2026-08-11 — Collateral Armond leads: value-gate disposition (no promotion)

- Question: value-gate the collateral/Barbacena Armond material in the drop (COARPE 55816337; the RJ/JF newspaper sweep; the Itaperuna network).
- Key results: **nothing promotable** — all collateral, connection to our direct-line Simplício (P-0016) UNPROVEN; anti-merge discipline preserved. (1) COARPE 55816337 (Barbacena 1831 execução): the creditor Tenente Coronel Simplício = the ELDER Simplício (b.1785), not P-0016; two further Barbacena Armonds named in functional roles — José Ferreira e Armondes (Juiz de Paz) and Honório José Ferreira Armondes (attorney) — recorded as cross-search leads, not FAN/entities (the case does not involve our modelled people). (2) **Bounded negative:** the O Pharol (11/13) + Correio da Manhã "Ferreira Armond" newspaper sweep named none of our Simplício, his parents, Eliza, his children or his death — every hit a collateral; newspaper OCR is spent for his parentage. (3) Off-tool lead: the Museu Mariano Procópio (MAPRO) archive for the titled branch; the Itaperuna 20th-c network is unproven kinship + privacy-sensitive, not promoted.
- No new entities. Folded the leads + bounded negative into P-0016's `record-coverage` birth-record notes. No commit to data beyond the coverage note.

## 2026-08-11 — Toledo: the 1833 Barbacena inventory of Rita Angélica Rodrigues (2026-08-11 drop)

- Question: value-gate the 1833 Barbacena inventário (6-page blog scan); confirm Ladisláo's siblings and Rita Angélica's death.
- Key results: (1) **PRB-0010** (new source) — the 1833 inventory of the deceased Rita Angélica Rodrigues (P-0058), widower/inventariante Capitão Joaquim José Ferreira de Toledo (P-0057). Read directly from the images (3 decisive folios retained). (2) Rita **died 9 February 1832, intestate** (new event **E-0075**). (3) The inventory names **all thirteen children, #1 = Ladisláo Egídio Ferreira (P-0056)** — upgrading the F-0028 parent edge from strong-evidence to **direct**; siblings #9 José Anastácio and #10 Antonio Zeferino (FINDINGS-flagged) plus the rest added as documented_children on F-0028 (Anna Belizaria reconciled to child #5). (4) P-0057 confirmed alive/Capitão 1833. (5) NOT promoted: Joaquim José's own parents (Gaspar Ferreira × Gertrudes Maria) are NOT in this inventory — they stay an unmodelled lead on the ink-bled PAR-0018, contra the FINDINGS' "PRIMARY-ATTESTED" claim.
- New entities: PRB-0010; E-0075. Updated: P-0057, P-0058, F-0028 (+11 documented_children). 304 entities; make check green. Session log: `logs/2026-08-11-toledo-1833-rita-angelica-inventory.md`.

## 2026-08-11 — Muniz Azorean line +1 generation and a marriage-record correction (2026-08-11 drop)

- Question: value-gate the 2026-08-11 drop (BPARPD Ponta Delgada reply SE/2026/1583e, reconciled against Culturacores CDN images); extend the Muniz Bittencourt Azorean line.
- Key results: (1) **Correction** — PAR-0024 was mis-bound to folio 73r (a different late-1845 "Manoel × Roza de Jesus" couple); the true marriage of Manoel Muniz Bitancourt (P-0042) × Francisca Roza (P-0047) is **folio 32r, 17 Feb 1842** (4th-degree consanguinity dispensation). PAR-0024 re-pointed; event E-0053 corrected 1845→1842; the two folio-73r scans removed. (2) **PAR-0037** (new) — the 7 Oct 1819 grandparents' marriage (folio 161v); gives F-0023 a direct marriage record (E-0074) and both spouses' parents. (3) **+1 generation, all PRIMARY:** Manoel Muniz Bitancourt the elder (P-0082) × Tereza do Amaral (P-0083, F-0040) = parents of P-0048; João de Medeiros Brandão (P-0084) × Maria Eugenia (P-0085, F-0041) = parents of P-0049; Manoel de Motta [var. Mello] (P-0086) × Anna de Souza (P-0087, F-0042) = parents of P-0047 (upgrades her "parents [LEAD]" → [PROVEN]). (4) P-0048 gains fuller forename "João Francisco Muniz Bitancourt". (5) Adjudications verified against the images: Jacintha=Eugenia (same woman, scribe wrote the mother's name in 1841/42); Motta primary over Mello.
- New entities: PAR-0037; P-0082–P-0087; F-0040/F-0041/F-0042; E-0074. Corrected: PAR-0024, E-0053, F-0020, F-0023, P-0042, P-0047, P-0048, P-0049. 302 entities; make check green. Session log: `logs/2026-08-11-muniz-azorean-line-extension.md`.

## 2026-08-09 — Bohrer Swiss parish primary promotions (2026-08-08 retrieval drop)

- Question: complete the value-gate cycle on the 2026-08-08 retrieval drop; promote the Swiss primary parish register images.
- Key results: (1) **PAR-0027** (Grindel 1751-1753 baptism register) — PRIMARY record confirms Johann Jacob Wehrli (P-0072) baptised 17 January 1751 in Grindel; parents **Johannes Wehrli (P-0074) × Barbara Alleman (P-0075)** confirmed (primary, upgrades from Raibert blog STRONG). Same page shows son Johann Joseph Wehrli baptised 23 June 1752 (documented sibling, F-0036). (2) **PAR-0028** (Erschwil 1760 baptism register, church book #68) — PRIMARY record confirms Elisabetha Borer (P-0073) baptised 17 June 1760 in Erschwil; parents **Joseph Borer (P-0076) × Anna Maria Borer (P-0077)** confirmed. (3) **PAR-0029** (Grindel 1782 marriage register) — primary image archived; E-0065 and F-0035 upgraded from strong-evidence to confirmed. (4) Seven FS cycle images assessed: one already catalogued (GOV-0001), two FAN context (Ladisláo louvado in Rio Pomba 1843), one deferred (SJdRei 1811), one FAN creditor (Simplício 1882-83), one new Armond lead (António → José Ferreira Armond, Rio Pomba landowners), one titled branch. (5) PUB-0003 date conflicts noted in F-0033 (Vicente's ordinal; Thereza's birth date).
- New entities: PAR-0027/0028/0029; P-0074/0075/0076/0077; F-0036/0037; E-0068/0069. Session log: `logs/2026-08-09-bohrer-swiss-parish-primary-promotions.md`.

## 2026-08-08 — Bohrer/Borer line extension to 1819 immigrants via Imigrantes compilation

- Question: value-gate the 2026-08-07 retrieval drop (17 Bohrer images); extend the Valentim Martinho Bohrer paternal line.
- Key results: (1) Created **PUB-0003** (Imigrantes de Nova Friburgo, Henrique Bon, pp.300-303 + Casa Suíça DB). (2) Extended Valentim's (P-0028) paternal line four generations: Vicente Borer (P-0070, b.06/09/1828) × Maria Heggendorn (P-0071) → Laurent Borer (P-0068, b.27/02/1797, Grindel, Soleure, CH; Heureux Voyage 1819) × Anna Maria Werhly (P-0069, b.~1793) → Johann Jacob Wehrli (P-0072, b.17/01/1751, d.NF 28/05/1827) × Elisabetha Borer (P-0073, d.NF 10/10/1832). (3) Confirmed BORER I (Jacob Bohrer, P-0050, Erschwil, Casa/Lote 70/56) and BORER II (Laurent, Grindel, Casa/Lote 73/86) are distinct immigrant families on the same 1819 ship. (4) Swiss marriage register (Grindel, 27 Jan 1782) provides PRIMARY evidence for Johann Jacob × Elisabetha union (E-0065); image to be archived as PAR source. (5) Added Francisco José Bohrer's (P-0034) exact death date (06/07/1888, insuficiência mitral). (6) Valentim's birth date now strong-evidence (14/11/1868, E-0064). Caveats: Vicente's middle name "Lourenço" and Maria Heggendorn's name "Thecla Regina" are blog-only leads, NOT confirmed by PUB-0003.
- New entities: PUB-0003; P-0068/P-0069/P-0070/P-0071/P-0072/P-0073; F-0033/F-0034/F-0035; E-0060 through E-0067. Session log: `logs/2026-08-08-bohrer-borer-imigrantes-line-extension.md`.

## 2026-08-01 — Toledo apical: sisters' marriages, a name fix, and Matilde's-parents negative

- Question: process the agent's Target-B result — a bounded negative for the Ladisláo ×
  Matilde marriage, plus two of Ladisláo's sisters' marriages that turned up.
- Key results: (1) **Bounded negative recorded** — the Ladisláo × Matilde marriage is
  NOT in the Barbacena Piedade books (agent read them cover-to-cover, 1793-1822), so
  they married in Matilde's home parish; **Matilde Maria de Jesus's parents are now the
  single open item** on that apical couple (recorded on P-0027 with the next step).
  (2) Catalogued the two sisters' marriages — Anna Belizaria (1812, PAR-0020) and
  Carolina Francelina (1816, PAR-0021) — both naming the apical couple; added as
  documented children on F-0028. (3) **Name correction:** both clearer records read
  "João José" (PAR-0021: "Capitão João José Ferreira de Toledo"), so P-0057 renamed
  from the ink-bled "Joaquim José" to **João José Ferreira de Toledo** (Capitão), the
  old form kept as a variant.
- New entities: PAR-0020, PAR-0021 (DOC-0053/0054).

## 2026-08-01 — Ladisláo's 1787 baptism recovered; Toledo edge confirmed

- Question: the retrieval agent recovered the ink-bled 1787 Barbacena baptism (Target
  A) via image processing — verify and upgrade the Ladisláo → Joaquim José × Ritta edge.
- Key result: cropped the recovered `-alt` scan at full resolution and read the
  filiation directly — "baptizou … a Ladisláo, filho legitimo de [Joaquim] José
  Ferreira de Toledo e de Dona Ritta Angelica Rodriguez", 9 Sep 1787, Capela da
  Piedade (Borda do Campo). Catalogued as **PAR-0019** (baptism event **E-0050**), and
  **upgraded the F-0028 parentage edge from strong-evidence to CONFIRMED**. The parents
  and date read clearly on the recovery; the faded forename is corroborated by the
  index and the 1821 Carolina baptism (PAR-0017). Both the original and the recovered
  `-alt` scans are held in evidence (DOC-0052).
- Still open: Target B (the Ladisláo × Matilde marriage → Matilde's parents) is being
  read by the agent; the 1880/81 citations could still be catalogued as PRB-0007.

## 2026-08-01 — Toledo line extended to Barbacena (Ladisláo's origins)

- Question: value-gate the re-synced drop's new Toledo-apical batch (165→187 images)
  and promote what the scans actually support.
- Detailed log:
  [`logs/2026-08-01-toledo-barbacena-apical.md`](2026-08-01-toledo-barbacena-apical.md).
- Key result: the 1821 Carolina baptism (PAR-0017) fixes **Ladisláo Egídio Ferreira
  de Toledo (P-0056) × Matilde (P-0027)** at Barbacena; his parents are taken to be
  **Joaquim José Ferreira de Toledo (P-0057) × Ritta Angélica Rodrigues (P-0058)**,
  family F-0028, from their legible c.1786 marriage (PAR-0018). The connecting edge
  is **strong-evidence, not confirmed** — the 9 Sep 1787 baptism that would prove it
  is ink-bled/illegible; a clean scan is the next step. Grandparents Gaspar Ferreira
  × Gertrudes + João Rodrigues do Valle × Izabel Ribeira named in PAR-0018 (leads).
  The direct line now reaches generation 8.
- New entities: PAR-0017, PAR-0018, P-0057, P-0058, F-0028 (DOC-0050/0051).
- Held as leads: the 1839 Bonfim population map; Ladisláo's 1880/81 inventário
  citations (⚠️ date vs Matilde's 1879 widow status); Armond newspaper items.

## 2026-08-01 — Muniz Azorean parents (Povoação) and Francisco José Bohrer's 1888 will

- Question: value-gate the re-synced retrieval drop and promote its two new primary
  findings, confirming each against the record image.
- Detailed log:
  [`logs/2026-08-01-muniz-azorean-parents-and-bohrer-will.md`](2026-08-01-muniz-azorean-parents-and-bohrer-will.md).
- Key result: **(1) Muniz line +2 generations into the Açores.** Manoel Muniz
  Bytancourt's own 1866 Povoação (São Miguel) death (PAR-0015) corrects João's
  father's name (Muniz, not "Luiz"), names João's mother Francisca Roza do Espirito
  Santo (P-0047) and promotes the grandparents João Muniz Bytancourt + Maria
  Jacintha de Medeiros (P-0048/0049, F-0023) to primary — resolving conflict 6's
  open mother. **(2) Bohrer immigrant boundary named.** Francisco José Bohrer's own
  1888 Nova Friburgo will (PRB-0005) declares his parents Jacob Bahrer + Catharina
  Mayer (P-0050/0051, F-0024) and that he was Brazilian-born ("natural deste termo")
  — nationality now Brazilian, the immigrant generation his parents; it also
  confirms his four children and names Rosa's brother Candido Pereira de Lemos.
  **(3) Bohrer maternal line +1 generation.** Rosa Eugenia de Lemos's own 1835
  Itaboraí baptism (PAR-0016) names her parents Manoel de Lemos Pereira + Maria
  Thereza de Jesus (P-0052/0053, F-0025) — strong-evidence identity (forename-only
  "Roza"), resolving the earlier "weakened" doubt (an indexing artifact).
  **(4) Toledo maternal line +3 generations + orphan resolved.** Mathilde Maria de
  Jesus's 1879 Leopoldina inventário (PRB-0006) proves Eliza Balbina de Toledo
  (P-0017) is the daughter of heir #4 José Cezário de Toledo Lima + Claudina
  (P-0054/0055, F-0026), granddaughter of Mathilde + Ladisláo Egydio Ferreira de
  Toledo (P-0027/0056, F-0027). Corrects the Antonio Zeferino × Maria Perpétua
  hypothesis (they are heir #3, the uncle), resolves the two-Ladisláo ambiguity, and
  ends Mathilde's (P-0027) deliberate orphan status. Eliza's 7 siblings documented.
- New entities: PAR-0015, PRB-0005, PAR-0016, PRB-0006, P-0047–P-0056,
  F-0023–F-0027, E-0047–E-0049.
- Not promoted: the `…jose-baptism-1847-povoacao…` image is a filename/content
  mismatch (shows a foundling "Ignez" and a "Maria d'Amaral", not José Muniz) —
  flagged to re-pull; Manoel's death alone carries the parentage.

## 2026-07-31 — Carangola parish marriages: Deocleciano's religious marriage + two sisters

- Outcome: value-gated the Santa Luzia de Carangola parish marriage cluster (4 images).
  Catalogued Deocleciano's 1916 religious marriage (PAR-0012 → event E-0001), which
  primary-confirms Luiza's parents and **resolves material conflict 12** (Secundino, not
  Sebastião); and added two more sisters of Deocleciano as documented children on F-0007
  — Joventina (PAR-0013, m.1916) and Mercedes (PAR-0014, m.1917), both born in Carangola,
  dating the family's Sapucaia→Carangola move. Isaltino (1918) recorded as a collateral
  lead. Evidence DOC-0043-0045.
- Detailed log:
  [`logs/2026-07-31-carangola-parish-marriages.md`](2026-07-31-carangola-parish-marriages.md).

## 2026-07-31 — Carangola/Sapucaia óbitos: João's São Miguel origin + maternal lines

- Outcome: value-gated the new Sapucaia/Carangola death registers (5 parallel/direct
  reads + 3 classifier subagents). Catalogued five óbitos: João Muniz Bittencourt's
  1915 death (PAR-0007) — **resolving material conflict 6** (born Ilha de São Miguel,
  Açores, c.1847; nationality Portuguese; father Manoel Luiz Bittencourt P-0042) — and
  the maternal Brandão/Machado deaths that extended those lines two generations: José
  do Rego Brandão 1912 (PAR-0008 → parents P-0043/P-0044), Rita 1898 (PAR-0009),
  Antonio Caetano Machado 1868 (PAR-0010, resolving Castro→Caetano) and Ignacia Maria
  de Jesus 1878 (PAR-0011, probable mother of Rita). Added 5 ancestors, 3 families, 5
  death events (DOC-0038–0042). Recorded Damazio (probable brother of João), a José
  Armond-in-Carangola lead and an Azevedo-infant lead.
- Detailed log:
  [`logs/2026-07-31-carangola-sapucaia-obitos.md`](2026-07-31-carangola-sapucaia-obitos.md).

## 2026-07-31 — Sapucaia Muniz Bittencourt baptisms (retrieval drop)

- Outcome: value-gated a new Santo Antônio de Sapucaia (RJ) parish cluster
  (parallel read-only subagents + direct reads of the two direct-ancestor vitals).
  Catalogued three baptisms — Deocleciano's own 1892 (PAR-0004, confirming his
  parentage and settling the father's name as "João"), Susanna Rita Brandão's 1866
  (PAR-0005, → new ancestors José do Rego Brandão P-0040 + Rita Ignacia de Jesus
  P-0041, family F-0019), and Anna's 1885 (PAR-0006, → Anna a documented sibling of
  Deocleciano on F-0007) — with events E-0034/E-0035 and inventory DOC-0035–0037.
  Recorded the collateral Muniz Bittencourt sibling-cluster, a distinct José Muniz
  × Anna Barbara couple, and an Antônio Firmino Bittencourt namesake as leads.
- Detailed log:
  [`logs/2026-07-31-sapucaia-muniz-bittencourt-baptisms.md`](2026-07-31-sapucaia-muniz-bittencourt-baptisms.md).

## 2026-07-31 — Cidália's birth and a third Armond daughter (Aristides)

- Outcome: from a new retrieval sync, catalogued Cidália's own 1930 birth
  registration (CIV-0022, Alvorada) — resolving material conflict 1 (15 September
  1930) and confirming her parents/grandparents (E-0030 and F-0012 upgraded to
  confirmed) — and a third Armond daughter, Aristides Ferreira Armand's 1894
  marriage (CIV-0023, Muriaé), added as a documented child of Simplício × Eliza
  (F-0006) with new Simplício-line locality leads (Boa Família/Muriaé; Rio
  Pardo/Argirita ~1875).
- Detailed log:
  [`logs/2026-07-31-cidalia-birth-and-aristides-armand.md`](2026-07-31-cidalia-birth-and-aristides-armand.md).

## 2026-07-30 — Ancestor birth-event completeness pass

- Outcome: audited all deceased people for a missing birth event and filled the
  five whose birth is evidenced in catalogued records but had none: Geraldo (E-0029,
  30 Jan 1915) and Cidalia (E-0030, 15 Sep 1930) from CIV-0002; Aristão (E-0031,
  c.1879, from CIV-0005 age), Deocleciano (E-0032, c.1892, from CIV-0001 age) and
  Luiza (E-0033, c.1898, from CIV-0001 age). No search performed — reused sources in
  hand; consistent with the person-completeness rule.
- Genealogical conclusions changed: none new; these events make already-evidenced
  birth dates structured (and viewer-visible).

## 2026-07-30 — Liliosa Paz Armond's death resolved (16 April 1946)

- Outcome: from a clearer view of Geraldo's 1952 marriage (CIV-0002), catalogued
  Liliosa's death (E-0028, 16 April 1946, Eugenópolis) — resolving material conflict
  2's date and her birthplace — and corrected CIV-0002 (Cidalia's father "Antônio
  Engrácio de Souza", b. 15 June 1894; refined P-0010's birth E-0024). Her parents
  remain the next target (the Eugenópolis óbito).
- Detailed log appended to
  [`logs/2026-07-30-muniz-azevedo-aristides-ingest.md`](2026-07-30-muniz-azevedo-aristides-ingest.md).

## 2026-07-30 — Muniz/Azevedo: Aristides's baptism and Luiza's parents

- Outcome: from a new retrieval sync, ingested Aristides Muniz Bittencourt's 1922
  Carangola baptism (PAR-0003) — added Aristides as Antenor's documented sibling
  (F-0001), modelled Luiza's parents José Secundino de Azevedo (P-0038) and Thereza
  Fernandes de Azevedo (P-0039) as new ancestors (F-0018), and fixed the family's
  Carangola (MG) origin. Completed CIV-0006's transcription from the inteiro-teor
  images. Deferred: Aristides's marriage/death, the CIV-0002 register image, the
  RG cards, and a family photo.
- Genealogical conclusions changed: Luiza's parents established; Aristides recorded
  as Antenor's sibling; Carangola origin fixed.
- Detailed log:
  [`logs/2026-07-30-muniz-azevedo-aristides-ingest.md`](2026-07-30-muniz-azevedo-aristides-ingest.md).

## 2026-07-30 — Bohrer maternal line extended to Celina's grandparents

- Outcome: from the three pending Bohrer images, catalogued Alberto Bohrer's 1890
  birth (CIV-0019), an 1891 sibling birth (CIV-0020), and Francisco José Bohrer ×
  Rosa Eugenia de Lemos's 1879 marriage (PAR-0002, a parish record). Established
  Celina's grandparents — Francisco José Bohrer × Rosa Eugenia de Lemos (P-0034/
  P-0035, F-0016) and Antonio da Silva Ferreira × Maria Joanna da Silva Ferreira
  (P-0036/P-0037, F-0017) — plus marriage event E-0026. Celina's own parentage
  confidence unchanged (still strong-evidence; these records name her siblings, not
  her). Value gate for the drop is now complete.
- Genealogical conclusions changed: four new great-grandparents of Celina modelled;
  Bohrer paternal-maternal grandparents established at strong-evidence.
- Detailed log:
  [`logs/2026-07-30-bohrer-maternal-line-extension.md`](2026-07-30-bohrer-maternal-line-extension.md).

## 2026-07-30 — Engracio line: two civil deaths ingested from the retrieval drop

- Outcome: catalogued Antonio Engracio Filho's 1964 death (CIV-0017) and Maria
  Aurora Guimarães's 1991 death (CIV-0018) from the `research/from-retrieval/`
  drop. Filled P-0010's empty event set (death + approximate birth), added
  P-0011's death, modelled Cidalia's paternal grandparents (P-0032/P-0033,
  F-0015), attested the P-0010 × P-0011 marriage, and RESOLVED material conflict
  10 (Maria Amora = Maria Aurora, identical parents on both records).
- Genealogical conclusions changed: P-0010 death/birth now evidenced; P-0011
  death evidenced; new ancestors P-0032/P-0033; conflict 10 resolved.
- Detailed log:
  [`logs/2026-07-30-engracio-deaths-ingest.md`](2026-07-30-engracio-deaths-ingest.md).

## 2026-07-30 — Repository connectivity and completeness audit

- Outcome: verified every cross-entity link (person↔family, person↔event,
  person↔FAN, and place/source references) in both directions and per-person
  completeness. Fixed one reciprocity gap — P-0021/P-0022 omitted their child's
  birth event E-0007 — and confirmed the remaining flags are deliberate, not
  defects (named relatives vs record subjects, marriage-only subjects, lead-form
  names on CIV-0013/GOV-0002, weak published sources PUB-0001/0002, and the
  Toledo edges withheld via P-0027's prose).
- Genealogical conclusions changed: none.
- Detailed log:
  [`logs/2026-07-30-connectivity-completeness-audit.md`](2026-07-30-connectivity-completeness-audit.md).

## 2026-07-28 — Repository evidence availability audit

- Outcome: no source document, source entity or historical binary/LFS object was
  found; Priority 0 requires authorised copies before cataloguing can begin.
- Detailed log:
  [`logs/2026-07-28-repository-evidence-availability-audit.md`](2026-07-28-repository-evidence-availability-audit.md).

## 2026-07-28 — Governance and architecture consolidation

- Outcome: established canonical sprint governance, removed obsolete foundation
  instructions and placeholder documentation, and changed validation so empty
  entity directories are created only with their first substantive record.
- Genealogical conclusions changed: none.
- Next action: validate the document inventory contract.

## 2026-07-28 — Document inventory contract

- Outcome: added a strict versioned contract and automated checks for inventory
  IDs, file paths and checksums, privacy review, duplicates and proposed source
  allocation.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: version every entity schema and correct the evidence taxonomy
  before the first source record is created.

## 2026-07-28 — Entity versioning and evidence taxonomy

- Outcome: required schema version 1 on every entity and separated record
  category, source form, information quality and evidence type in source
  records.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: add controlled parent-child relationship types and event
  participant roles before ingesting people.

## 2026-07-28 — Relationship and participant semantics

- Outcome: modelled each parent-child relationship as a separately typed,
  sourced and confidence-rated edge; added controlled participant roles with an
  explicit exceptional-role detail field.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: reduce validator maintenance risk by separating its loading,
  schema and cross-entity concerns without changing the public command.

## 2026-07-28 — Validator modularisation

- Outcome: reduced the stable validator façade from more than 1,100 lines to
  fewer than 500 and isolated inventory, reference, shared-model and
  genealogical policy concerns without duplicating functions.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: add an atomic ID allocation and entity-skeleton command so
  record creation cannot desynchronise filenames and the ledger.

## 2026-07-28 — Identifier reservation and draft automation

- Outcome: removed redundant next-ID counters, added explicit reservations and
  a dry-run-capable command that atomically reserves the next ID before
  creating a recoverable non-live draft.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: add validated batch promotion so mutually dependent completed
  drafts can enter the live data model without a transient invalid state.

## 2026-07-28 — Validated batch promotion

- Outcome: added prospective whole-repository validation, dry-run, rollback and
  interrupted-transaction recovery for promoting mutually dependent drafts.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: enforce the complete repository check on GitHub pushes and pull
  requests so invalid changes cannot silently bypass the local workflow.

## 2026-07-28 — Continuous repository health enforcement

- Outcome: added a read-only GitHub Actions workflow for Python 3.11 and 3.13,
  pinned all executable actions and uv, cancelled superseded runs, and tested
  the workflow contract locally. Merge blocking still requires an external
  GitHub branch-rule setting.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: obtain authorised, privacy-reviewed copies of the previously
  supplied documents and catalogue the first three original records.

## 2026-07-28 — Remote workflow reconciliation

- Outcome: rebased the sprint commits onto the independently added remote
  validation workflow, preserved that commit in history and removed the
  obsolete duplicate from the worktree in favour of the pinned canonical
  workflow.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: unchanged; obtain authorised, privacy-reviewed document copies
  for the first three source records.

## 2026-07-28 — Documentation ownership consolidation

- Outcome: reduced root Markdown to four canonical documents by merging stable
  project guidance into `README.md`, active state and priorities into
  `STATUS.md`, and research policy and cumulative history under `research/`.
  Added automated checks against broken local links and renewed root-document
  fragmentation.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: unchanged; obtain authorised, privacy-reviewed document copies
  for the first three source records.

## 2026-07-28 — Research workspace consolidation

- Outcome: reviewed every file under `research/`, retained the distinct policy,
  intake-inventory, cumulative-history and detailed-session responsibilities,
  and removed the task-specific cataloguing plan after moving its unique record
  order into `STATUS.md`.
- Research evidence added: none.
- Genealogical conclusions changed: none.
- Next action: unchanged; obtain authorised, privacy-reviewed document copies
  for the first three source records.

## 2026-07-28 — Original conversation transfer audit

- Outcome: compared the complete original ChatGPT research conversation with
  the repository, preserved transcript-only leads and the correction chain at
  hypothesis level, and identified 24 unavailable attachments as the principal
  provenance gap.
- Detailed log:
  [`logs/2026-07-28-chatgpt-conversation-transfer-audit.md`](2026-07-28-chatgpt-conversation-transfer-audit.md).
- Research evidence added: none.
- Genealogical conclusions changed: Aristão's proposed parentage remains
  recorded but is downgraded from `strong-evidence` to `hypothesis` because the
  available support is limited to collaborative-tree and transcript leads.
- Next action: recover and privacy-review the original attachments before
  creating source or person entities.

## 2026-07-28 — First FamilySearch document ingestion

- Outcome: recovered the certified 21 October 1916 marriage record of
  Deocleciano Muniz Bittencourt and Luiza Fernandes de Azevedo from
  FamilySearch Memories, reconstructed the complete viewer image, completed
  privacy and provenance review, and promoted the first six linked entities.
- Detailed log:
  [`logs/2026-07-28-familysearch-marriage-record-ingestion.md`](2026-07-28-familysearch-marriage-record-ingestion.md).
- Genealogical conclusions changed: the marriage, spouses' ages and
  birthplaces, and their four named parents now have catalogued direct evidence;
  the marriage remains `strong-evidence` because the retained image is a
  derivative.
- Negative result: neither spouse has the 1916 record attached as a formal
  FamilySearch source; each has only a 1983 record concerning a child.
- Next action: recover and catalogue two additional original records before
  reviewing the schema against the evidence sample.

## 2026-07-28 — Armond–Guimarães marriage-record ingestion

- Outcome: recovered and privacy-reviewed three alternate photographs of the
  damaged 31 May 1952 marriage certificate of Geraldo Paz Armond and Cidalia
  Engracio Guimarães, and treated them as one source rather than three pages.
- Detailed log:
  [`logs/2026-07-28-familysearch-armond-guimaraes-marriage-ingestion.md`](2026-07-28-familysearch-armond-guimaraes-marriage-ingestion.md).
- Genealogical conclusions changed: the marriage and Cidalia's married-name
  form now have catalogued direct evidence. The certificate's report of 15
  September 1930 is retained as secondary birth information and does not
  resolve the existing date conflict.
- Preservation limitation: physical damage and opaque tape obscure material
  text; all uncertainty remains marked rather than supplied from the
  collaborative tree.
- Next action: inspect Geraldo's attached source and death-certificate Memory,
  then recover one distinct record to complete the three-record schema sample.

## 2026-07-28 — CIV-0002 evidence-file consolidation

- Outcome: retained the clearest of the three reviewed photographs of the
  Armond–Guimarães marriage certificate under one canonical filename and
  removed the two less-readable alternates from the current worktree.
- Preservation: the omitted files remain recoverable from Git commit
  `3dc9c5e`; source provenance still records all three FamilySearch Memories.
- Genealogical conclusions changed: none.

## 2026-07-28 — Ahnentafel person-ID migration

- Outcome: aligned the initial direct-ancestor person block with Ahnentafel
  order, created privacy-minimised roster entries for positions 1–15, and
  migrated every existing person cross-reference.
- Detailed log:
  [`logs/2026-07-28-ahnentafel-person-id-migration.md`](2026-07-28-ahnentafel-person-id-migration.md).
- Evidence boundary: `REC-0001` is owner-supplied family information and
  supports the working roster and spellings only; it does not replace vital or
  relationship records.
- Engineering decision: person IDs remain immutable after this one low-cost
  migration, even if later evidence changes a pedigree relationship.

## 2026-07-28 — Geraldo Paz Armond death-record ingestion

- Outcome: located the original 18 February 1991 Volta Redonda civil death
  entry through Geraldo's attached FamilySearch source, reconciled it with the
  identical Memory image, and preserved a privacy-reviewed reconstruction with
  archival citation and checksum.
- Detailed log:
  [`logs/2026-07-28-familysearch-geraldo-death-record-ingestion.md`](2026-07-28-familysearch-geraldo-death-record-ingestion.md).
- Genealogical conclusions changed: Geraldo's death is now supported by
  catalogued direct evidence; the record supplies strong evidence that Aristão
  Ferreira Armond and Liliosa Paz Armond were his parents.
- Conflict retained: the handwritten entry number appears to be `39005`, while
  the FamilySearch index reports certificate `39006`.
- Negative result: the original-image viewer's controlled JPG download did not
  yield a file, so the identical Memory page was reconstructed from its full
  Deep Zoom tile set.
- Next action: review the model against the completed three-document sample
  before wider ingestion.

## 2026-07-28 — Three-record structured-model review

- Outcome: corrected the family model so reported co-parents do not imply an
  unsupported partnership; enforced inventory-to-source file integrity; and
  added a validated missing-record coverage ledger for all deceased direct
  ancestors currently numbered `P-0004` through `P-0015`.
- Detailed log:
  [`logs/2026-07-28-three-record-model-review.md`](2026-07-28-three-record-model-review.md).
- Genealogical conclusions changed: the unsupported partner relationship
  between Aristão Ferreira Armond and Liliosa Paz Armond was removed. Their
  separately sourced parent-child relationships to Geraldo remain
  `strong-evidence`.
- Architecture decision: defer assertion-level citation objects until five to
  ten more varied records show whether the added complexity is justified.
- Next action: resume evidence ingestion with the 1949 Antenor–Iris marriage.

## 2026-07-28 — Antenor–Iris marriage-record ingestion

- Outcome: recovered and catalogued the damaged 7 December 1949 civil marriage
  certificate of Antenor Muniz and Iris Bohrer from Antenor's user-created
  FamilySearch source.
- Detailed log:
  [`logs/2026-07-28-familysearch-antenor-iris-marriage-ingestion.md`](2026-07-28-familysearch-antenor-iris-marriage-ingestion.md).
- Genealogical conclusions changed: the marriage, Iris's married-name form and
  both spouses' reported parents now have catalogued direct evidence; each
  relationship is `strong-evidence` because the retained document is a
  derivative.
- Negative result: Iris's FamilySearch profile had no attached sources.
- Preservation limitation: folds, tape, stains and low contrast obscure
  register details and several vital fields, which remain untranscribed.
- Next action: inspect Liliosa Paz Armond's 1946 death evidence.

## 2026-07-28 — Liliosa Paz Armond evidence audit

- Outcome: exhausted Liliosa's currently attached FamilySearch Source and
  Memory without locating her own 1946 death registration.
- Detailed log:
  [`logs/2026-07-28-familysearch-liliosa-evidence-audit.md`](2026-07-28-familysearch-liliosa-evidence-audit.md).
- Negative result: source `SJBH-LL3` resolves to Liliosa's person-level mention
  as Geraldo's mother in his 1991 death registration, already catalogued as
  `CIV-0003`; it is not evidence of Liliosa's death.
- Negative result: Memory `120876994` is a scanned eight-page 1975 issue of
  *O Processo*, not a civil or parish record. No identifiable Liliosa, Aristão
  or Armond reference was found in extracted text or rendered-page review.
- Conflict restored: 16 April 1946 on the collaborative FamilySearch profile
  and 15 November 1946 in the imported conversation remain unsourced leads.
- Genealogical conclusions changed: Liliosa's exact death date is no longer
  stated as established. Her parentage and original surname remain unresolved.
- Next action: inspect Aristão Ferreira Armond's Sources and Memories for his
  1957 death registration and direct evidence of parentage.

## 2026-07-28 — Aristão Ferreira Armond death-record ingestion

- Outcome: located, reconstructed, privacy-reviewed and catalogued Aristão
  Ferreira Armond's original 1 November 1957 Volta Redonda death registration
  as `CIV-0005`.
- Detailed log:
  [`logs/2026-07-28-familysearch-aristao-death-record-ingestion.md`](2026-07-28-familysearch-aristao-death-record-ingestion.md).
- Genealogical conclusions changed: Aristão's death is confirmed; the record
  provides `strong-evidence` that Simplicio Armand and Eliza Ferreira Armand
  were his parents.
- Index defect retained: FamilySearch transcribes Aristão as `Axstai Ferreira
  Armand Armand` and duplicates part of his mother's surname.
- Negative result: one attached source only repeats Aristão's mention as
  Geraldo's father in `CIV-0003`, and his sole Memory is the same 1975
  newspaper issue already rejected as Liliosa's vital-record evidence.
- Next action: locate Aristão's birth or baptism record, or his marriage to
  Liliosa, to verify fuller parent names and identify Liliosa's original
  surname and parents.

## 2026-07-28 — Aristão Ferreira Armond birth and marriage search

- Outcome: indexed, spouse-linked, parent-linked and full-text searches did not
  locate Aristão's birth, baptism or marriage record.
- Detailed log:
  [`logs/2026-07-28-aristao-birth-marriage-search.md`](2026-07-28-aristao-birth-marriage-search.md).
- Negative-result limitation: zero indexed or OCR results do not establish that
  an entry is absent from the original parish books.
- Register target: São Sebastião de Leopoldina image group `004640627`, Item 3,
  images 234–497, includes baptism coverage for 1878–1888 and should be
  reviewed manually for the reported 1879 birth.
- Marriage limitation: image group `004640631` ends its identified parish
  marriage coverage in July 1897, probably before the target marriage. A later
  volume should be located before manual marriage review.
- Genealogical conclusions changed: none.
- Next action: identify the internal indexes and 1879 sequence in baptism image
  group `004640627`, then inspect the original entries manually.

## 2026-07-28 — Agent context protocol review

- Outcome: clarified that `AGENTS.md` is the stable instruction and context
  router rather than a duplicate project-memory file.
- Repository improvement: added layered, task-specific context loading;
  explicit research, intake, data, engineering and review decision paths; safe
  browser boundaries; and a verifiable completion protocol.
- Genealogical conclusions changed: none.
- Next action: continue the current Aristão baptism-register objective using
  the context sources selected by the revised protocol.

## 2026-07-28 — Current-status consolidation

- Outcome: reduced `STATUS.md` from 496 lines to a present-only operational
  snapshot while preserving research and engineering history in their
  canonical logs, structured records and Git.
- Repository improvement: removed duplicated intake history, person
  narratives, record-level task lists and generic completion policy; retained
  the current objective, blockers, evidence summary, material conflicts,
  strategic priorities and active engineering state.
- Automation added: documentation tests now reject obsolete historical or
  person-database sections and cap `STATUS.md` at 200 lines.
- Genealogical conclusions changed: none.
- Next action: continue the current Aristão baptism-register review.

## 2026-07-28 — Immediate next-step queue

- Outcome: added a short ordered `Next steps` section near the top of
  `STATUS.md` so the operational handoff is visible without reading the
  record-coverage YAML.
- Repository improvement: separated the current objective, immediate tactical
  queue, detailed person-by-record ledger and strategic branch priorities.
- Automation updated: the documentation contract now requires the next-step
  section.
- Genealogical conclusions changed: none.
- Next action: inspect Item 3 of baptism image group `004640627`.

## 2026-07-28 — Root README navigation review

- Outcome: verified the root README against the consolidated documentation
  architecture and added direct entry links to the current objective and
  immediate next-step queue.
- Repository improvement: a human or new agent can now identify the live work
  without reading historical logs or opening the record-level YAML ledger.
- Genealogical conclusions changed: none.
- Next action: inspect Item 3 of baptism image group `004640627`.

## 2026-07-28 — Aristão parish-register access review

- Outcome: mapped the relevant baptism and later marriage volumes for Aristão
  Ferreira Armond, including a previously unidentified Piacatuba baptism
  target and the 1898–1920 Leopoldina marriage item.
- Detailed log:
  [`logs/2026-07-28-aristao-parish-register-access-review.md`](2026-07-28-aristao-parish-register-access-review.md).
- Access restriction: the relevant original images in groups `004640627` and
  `004640632` display `Image Restricted` in the owner's authenticated session.
- Negative-result limitation: structured-index and full-text searches returned
  no qualifying target, but do not establish absence from the restricted
  registers.
- Genealogical conclusions changed: none.
- Next action: obtain authorised register access; meanwhile audit all
  direct-line FamilySearch Memories in Ahnentafel order.

## 2026-07-28 — Full-resolution evidence preservation contract

- Outcome: made highest-authorised-resolution retention an explicit evidence
  requirement and recorded the acquisition method, preservation status and
  encoded pixel dimensions for every retained image.
- Automation added: validation now compares inventory dimensions with the
  encoded PNG or JPEG and rejects lower-resolution working copies as reviewed
  or catalogued primary evidence.
- Existing evidence changed: none; the five current reconstructions were
  measured and recorded as complete highest-level viewer exports.
- Genealogical conclusions changed: none.
- Next action: replace technical reconstructions with authorised original-file
  downloads when FamilySearch supplies them, retaining provenance and Git
  recovery history.

## 2026-07-28 — Direct-line FamilySearch Memories audit

- Outcome: audited every known FamilySearch Memories page from `P-0001`
  through `P-0015`, deduplicated shared artifacts and distinguished records
  from photographs, newspapers, academic material and a genealogical display.
- Detailed log:
  [`logs/2026-07-28-familysearch-direct-line-memories-audit.md`](2026-07-28-familysearch-direct-line-memories-audit.md).
- Source added: catalogued the three-page 2019 full-content certificate of the
  1916 Deocleciano–Luiza marriage as `CIV-0006`.
- Preservation improvement: replaced five technical reconstructions with
  authorised original-file or original-image JPEG downloads; the prior files
  remain recoverable from Git history.
- Privacy blocker: six civil PDFs concerning living people are attached to
  `P-0001` as Public Memories. They were not downloaded; changing visibility
  requires explicit owner authorisation.
- Genealogical conclusions changed: none; `CIV-0006` independently supports
  the already catalogued 1916 marriage at `strong-evidence`.
- Next action: locate Liliosa's own 1946 death or burial record.

## 2026-07-28 — Liliosa Paz Armond death-record search

- Outcome: exact, variant, fuzzy, spouse-linked and bounded place searches
  produced no qualifying civil death or parish burial record for Liliosa.
- Detailed log:
  [`logs/2026-07-28-liliosa-death-record-search.md`](2026-07-28-liliosa-death-record-search.md).
- Bounded negative result: Volta Redonda death group `004366685` begins in
  November 1946. Original images 8–11 cover the immediate 15 November
  registration window and contain no Liliosa entry.
- Coverage gap: the identified Volta Redonda series cannot test the alternative
  16 April 1946 lead because it begins in November.
- Source added: catalogued a full-resolution March 1973 government
  driver-dossier index as `GOV-0001`. It names José Olavo Armond, prints his
  father as "Aristac Ferreira Armond", and names his mother exactly as Liliosa
  Paz Armond.
- Genealogical conclusion changed: José Olavo is added as a strong-evidence
  child of the couple. Liliosa's own death date remains unresolved; neither
  1946 variant was promoted.
- Next action: locate João Muniz Bittencourt and Suzana Ritta Brandão's
  marriage and test the 23 December 1882 collaborative-tree lead.

## 2026-07-28 — João–Susanna marriage-provision review

- Outcome: recovered the original record behind the 23 December 1882
  collaborative-tree lead and corrected its interpretation.
- Detailed log:
  [`logs/2026-07-28-joao-suzana-marriage-provision-review.md`](2026-07-28-joao-suzana-marriage-provision-review.md).
- Source added: `PAR-0001`, an authorised 4749×3774 original download from DGS
  `004626365`, item 1, image 21, page 191.
- Interpretation: the entry issued provisions for João Monis Bittencourt and
  Susanna Rita Brondão to marry in the Espírito Santo parish. It does not
  certify that the ceremony occurred on 23 December 1882.
- Index conflict: FamilySearch's detail table displays `1633`, while the
  original image and citation state 23 December 1882.
- Profile audit: João's `GLMF-KCR` and Suzana's `LB1N-YC9` profiles contain no
  Memories. Their other attached sources remain unverified leads.
- Genealogical conclusion changed: the couple and intended parish are now
  strong evidence; no confirmed marriage event or island origin was added.
- Next action: locate the corresponding Espírito Santo parish ceremony entry
  after 23 December 1882 or document the exact archival access gap.

## 2026-07-28 — Espírito Santo marriage-book access review

- Outcome: exact and broader FamilySearch index searches exposed only the
  already catalogued 1882 provision and no separate ceremony entry.
- Detailed log:
  [`logs/2026-07-28-espirito-santo-marriage-book-access-review.md`](2026-07-28-espirito-santo-marriage-book-access-review.md).
- Catalog finding: the reviewed Rio de Janeiro Catholic collection does not
  expose a separate Espírito Santo parish film series; this is an online-access
  gap, not proof that the book or ceremony does not exist.
- Historical finding: the Archdiocese's own heritage record confirms that the
  Espírito Santo chapel was the parish seat in 1882.
- Access requirement: the precise Cúria Metropolitana request, people, date
  window, spelling variants and supporting provision reference are documented.
  No external request was sent.
- Genealogical conclusions changed: none; 23 December 1882 remains the
  provision date rather than a confirmed ceremony date.
- Next action: while this request awaits explicit authorisation, recover the
  original record describing Vicente José de Carvalho Guimarães as Portuguese.

## 2026-07-28 — Carvalho Guimarães collective registration ingestion

- Outcome: recovered the certified record behind the transcript-only Vicente
  lead and retained FamilySearch's authorised original-upload file at
  768×1040.
- Detailed log:
  [`logs/2026-07-28-carvalho-guimaraes-registration-ingestion.md`](2026-07-28-carvalho-guimaraes-registration-ingestion.md).
- Source added: `CIV-0007`, a 2025 full-content certificate transcribing the
  1915 collective registration of six Carvalho Guimarães siblings.
- Genealogical conclusions changed: added six direct ancestors and three
  source-qualified parent groups; structured the source-reported places and
  events at `strong-evidence`.
- Conflict added: the registration names the 1904 direct ancestor Maria Amora
  Guimarães, while later family information uses Maria Aurora Guimarães.
- Portuguese-origin limit: Vicente is described only as Portuguese; no
  district, municipality, island or parish is stated.
- Memories audit: the six newly identified direct-line profiles were checked.
  Francisco and Emmerenciana share the already catalogued artifact; the four
  grandparents have no Memories or attached sources.
- New lead: an 1866 Vila do Rio Claro power of attorney names a Vicente José de
  Carvalho Guimarães, but no relationship proves that he is `P-0023`.
- Next action: test the 1866 identity and search Vicente's marriage and death
  records for a Portuguese locality.

## 2026-07-28 — Living-profile files and academic-article review

- Outcome: downloaded all seven authorised original PDFs from the living
  repository subject's FamilySearch Memories after explicit owner approval.
- Detailed log:
  [`logs/2026-07-28-familysearch-living-profile-download-and-article-review.md`](2026-07-28-familysearch-living-profile-download-and-article-review.md).
- Deduplication: two separate birth Memories yielded byte-identical PDFs; both
  Memory identifiers remain in provenance, while only one file is retained.
- Sources added: `CIV-0008` for the private birth certificate,
  `CIV-0009`-`CIV-0012` for four distinct civil manifestations of one marriage,
  and `PUB-0001` for the Chagas dissertation.
- Privacy result: all seven Memories displayed `Private` during this session.
  No FamilySearch visibility or profile setting was changed.
- Article result: the 2018 dissertation provides historical Ferreira Armond
  context and cites Lacerda's 2010 thesis, but it does not connect Aristão or
  his source-reported parents to that historical group. Its Azorean-origin
  statement remains a research lead only.
- Genealogical conclusions changed: no disputed deceased-ancestor conclusion
  changed; the private civil records corroborate the living direct line.
- Next action: resume the current Vicente identity and Portuguese-locality
  objective.

## 2026-07-28 — Direct-line document audit and online Ferreira Armond leads

- Outcome: reconciled every direct-line source transcription against its image;
  corrected Geraldo's death entry number (39006, not a misread 39005) and added
  missing causes of death, the son-declarant and register citations; recovered
  Antenor's (1923) and Iris's (1929) reported births from the 1949 marriage
  certificate as events E-0017/E-0018 with place PL-0009; and added resolvable
  FamilySearch URLs to every collaborative-tree lead in the coverage ledger.
- Detailed log:
  [`logs/2026-07-28-direct-line-document-audit-and-online-leads.md`](2026-07-28-direct-line-document-audit-and-online-leads.md).
- Leads recorded (not promoted): Santo Antônio de Sapucaia (a freguesia from
  1871) strengthens the PAR-0001 parish re-reading over Espírito Santo; a
  published genealogy names Simplício Ferreira Armond and Elisa Balbina Tolledo
  in Piacatuba (Leopoldina), corroborating the fuller-name leads for P-0016 and
  P-0017.
- Genealogical conclusions changed: none; source transcriptions were corrected
  and two reported births were structured as strong-evidence events.
- Next action: with authorised FamilySearch access, retrieve the original 1982
  birth register so the subject's parentage can reach `confirmed`, inspect the
  Piacatuba baptism books for Aristão's family, and re-examine PAR-0001 at full
  resolution to settle the Sapucaia-versus-Espírito-Santo parish question.

## 2026-07-29 — Online gap-and-resource research

- Outcome: four parallel web-research passes mapped concrete resources to every
  open direct-line gap and blocker, all recorded as leads (no conclusion changed).
- Detailed log:
  [`logs/2026-07-29-online-gap-and-resource-research.md`](2026-07-29-online-gap-and-resource-research.md).
- Key leads: FamilySearch "Image Restricted" scans are viewable free at an
  affiliate library; Aristão's family baptisms are in the Piacatuba/Leopoldina
  parish (catalog 345430, films 004640627/004640632), confirmed by sibling
  Marfisa (1873); the Azorean Ferreira Armonde origin is documented (Lacerda 2010;
  Chagas UFMG) but NOT yet linked to Aristão; Volta Redonda was a district of
  Barra Mansa in 1946; Sapucaia's pre-1925 books may be at the Cúria do Rio.
- Verified place equivalence: Iris Bohrer's "Presidente Soares" is present-day
  **Alto Jequitibá, MG** (IBGE), not Raul Soares; PL-0009 updated accordingly.
- Artifacts: added `research/familysearch-image-targets.md` (an autonomous-agent
  task-spec for image retrieval) and the `evidence/incoming/` staging area.
- Genealogical conclusions changed: none.
- Next action: retrieve the Aristão baptism and Aristão×Liliosa marriage images
  via an affiliate library; order Liliosa's 1946 death; chase Vicente's Carangola
  marriage/inventário for his Portuguese locality.

## 2026-07-29 — Parallel vital-records and origin research

- Question: advance, read-only and in parallel, the Liliosa vital-records,
  Ferreira Armond bridge, Vicente Portuguese-origin and Sapucaia-marriage gaps
  while authorised FamilySearch retrieval waits on Codex.
- Method: four parallel web agents, public sources only; no authenticated
  session. Everything recorded as leads; no conclusion changed.
- Detailed log:
  [`logs/2026-07-29-parallel-vital-records-and-origin-research.md`](2026-07-29-parallel-vital-records-and-origin-research.md).
- Access test (empirical): DigitArq, the Azores archive, Arquivo Nacional-Rio
  (CAPTCHA), CEPESE/APM (POST) and FamilySearch (login) are unreadable by the
  assistant's fetch tool — retrieval belongs to the Codex browser agent or a
  person.
- Key leads: Liliosa's 1946 death most likely sits in the Barra Mansa death
  index (not Volta Redonda), and the Aristão×Liliosa marriage in
  Piacatuba/Leopoldina; the Simplício×Elisa marriage (~1855-1872) is the decisive
  Ferreira Armond bridge record, with the b.1784 Simplício doubly documented as
  unmarried (anti-merge holds) and the patriarch's own origin itself contested;
  Vicente's parish is Santa Luzia do Carangola (mother parish Tombos), and his
  Carangola civil óbito (<1915) should state his naturalidade; João's Sapucaia
  provision/habilitação (Cúria do Rio) and the completed assento (Paróquia de
  Sapucaia → Cúria de Valença) are in separate custodies, and his São Miguel
  origin lead is supported (not contradicted) by an 1871 naturalisation.
- Portugal/Azores workflow refined (100-year rule → free DigitArq images; GEA
  for Azores; Torre do Tombo = Lisbon district) and recorded in
  `research/README.md`.
- Genealogical conclusions changed: none.
- Next action: Codex to pull the FamilySearch targets (Barra Mansa 1946 death;
  Piacatuba/Leopoldina marriage; Santa Luzia/Tombos marriage and Carangola óbito;
  Simplício×Elisa marriage and Marfiza's full act; Sapucaia catalog) and run the
  name-searchable CEPESE and Arquivo Nacional-Rio databases.

## 2026-07-29 — Ferreira Armond deep dig, locality catalogue, 1831 census

- Question: extract the full Barbacena Armonde tree, exhaustively sweep the
  Leopoldina/Piacatuba transcriptions, harvest a per-locality FamilySearch
  catalogue, and read the 1831 Curral Novo census (a primary source).
- Method: five parallel read-only agents (curl / pdftotext / Wayback; headless
  Chrome for the public FS wiki) plus a direct read of the census. WebSearch was
  exhausted; everything is a lead.
- Detailed log:
  [`logs/2026-07-29-ferreira-armond-deep-dig-and-locality-catalogue.md`](2026-07-29-ferreira-armond-deep-dig-and-locality-catalogue.md).
- Key results: the documented Armonde tree does **not** reach Piacatuba (the
  bridge is currently unsupported, not merely unproven); the 1831 census confirms
  the anti-merge on a primary document (Simplício b.~1785 was 46 and solteiro,
  and the district Juiz de Paz); the decisive test is the untranscribed Piacatuba
  marriage register; the patriarch's origin is documentarily Azorean
  (Terceira/São Sebastião), the French claim uncited. Built a per-locality
  catalog-ID map (345430 Leopoldina parish, 516378 Barra Mansa, 385592 Sapucaia,
  21641 Barbacena, ...); Carangola/Tombos have no local catalog (manual review).
- Genealogical conclusions changed: none.
- Preserved sources in `research/resources/`: the ASBRAP "Armond, Por Quê?"
  article, the 1831 census transcription, the Lacerda 2010 thesis, the Chagas
  2018 dissertation and a Senra-blog snapshot.
- Next action: batch the ledger/worksheet/coverage updates and the occupations
  population with the running projetocompartilhar crawl, then Codex retrieval.

## 2026-07-29 — Projeto Compartilhar crawl and Azores source survey

- Question: survey projetocompartilhar.org (full crawl), myportuguesegen (Azores
  resource directory) and the Scribd Forjaz & Mendes "Genealogias da Ilha
  Terceira" for our families and the Azorean Armonde leads.
- Method: three read-only agents + direct fetches; curl/pdftotext/Wayback only
  (WebSearch exhausted). All leads.
- Detailed log:
  [`logs/2026-07-29-projetocompartilhar-and-azores-source-survey.md`](2026-07-29-projetocompartilhar-and-azores-source-survey.md).
- Key results: projetocompartilhar's scope (São Paulo + sul de Minas) excludes
  Piacatuba/RJ/ES; new lead of a MARRIED Manoel Antonio de Armond (João Gomes
  1831) as a candidate later-namesake; the 1751 will corroborates the Azorean
  origin. Scribd (Forjaz) is bot-walled → browser/human target; the evidence
  route is the GEA parish images. Built a per-locality FamilySearch catalog-ID map.
- Preserved in research/resources/: the João Gomes census and the 1751 inventory.
- Contacts sent (logs/correspondence-log.md): Mauro Senra, Nilza Cantoni,
  Paróquia de Piacatuba.
- Genealogical conclusions changed: none.
- Next action: Codex FamilySearch pulls (345430 Piacatuba marriage + baptisms
  1879+; 516378 Barra Mansa; 385592 Sapucaia; 3479702 Iris 1929 birth); await the
  three replies; populate person occupations from held sources.

## 2026-07-29 — Owner-supplied Armond documents: siblings and the Eugenópolis locus

- Question: assess owner-located documents (FamilySearch + newspaper) on Aristão
  Ferreira Armond's family.
- Detailed log:
  [`logs/2026-07-29-owner-supplied-armond-family-documents.md`](2026-07-29-owner-supplied-armond-family-documents.md).
- Key results: Marfiza Ferreira Armond's 1962 death (aged 89 → b.~1873, viúva)
  names the same parents as Aristão's death → she is his sister; a second primary
  record of Simplicio Ferreira Armond + Eliza/Elisa Toledo, giving Elisa's maiden
  surname Toledo; "filho/filha legítima" in both → Simplício & Elisa were married.
  José Olavo's 1975 marriage bann (O Processo) names him "natural de Eugenópolis",
  son of Aristão + Liliosa → the family's locus is EUGENÓPOLIS, MG.
- Redirect: search the Aristão×Liliosa marriage and the children's births in
  Eugenópolis (not Leopoldina). Does NOT prove the Barbacena/Azorean bridge.
- Conclusions changed: none promoted; formal source cataloguing pending saved files.
- Next action: catalogue Marfiza's death + the José Olavo bann once files are
  staged; redirect the marriage search to Eugenópolis.

## 2026-07-29 — Full-Text hits: Ferreira Armond in the Muriaé/Leopoldina probates

- Question: FamilySearch Full-Text (AI-OCR) search for Aristão and Simplicio
  Ferreira Armond in MG notarial/probate records.
- Detailed log:
  [`logs/2026-07-29-fulltext-muriae-leopoldina-probate-hits.md`](2026-07-29-fulltext-muriae-leopoldina-probate-hits.md).
- Key result: an 1881 Leopoldina probate/partilha (ARK 3:1:3QHJ-YQWY-R9GH) lists
  the Toledo heirs — "Simplício José Ferreira Armond casado com D. Eliza Balbina
  de Toledo" and her siblings (Maria Bulandina de Toledo m. Manoel Marques Jorge;
  Ladisláo Egydio Ferreira de Toledo; Geraldo Augusto de Toledo Lima; Josepha
  Olympia) — documenting the marriage and opening Elisa's parentage. Simplício
  ("Capitão") and Aristão recur across Muriaé/Leopoldina probate/property records
  (Simplício 1875-1913; Aristão 1903-1921) — the family's inventário evidence.
- Provenance: 16 full-text page images + fulltext_candidates.csv staged in
  evidence/references/armond-muriae-fulltext-probates/. Formal cataloguing to follow.
- Conclusions changed: none promoted; Azorean bridge still unproven.
- Next action: read the 1881 inventário fully to name Elisa's parent; catalogue
  the key probate images; chase Elisa's father in Argirita.

## 2026-07-30 — Full per-image read pass of the retrieval drop

- Question: read every image in the `research/from-retrieval/` drop (not classify
  by metadata), catalogue the direct-line finds and record every disposition.
- Detailed log:
  [`logs/2026-07-30-from-retrieval-full-image-read-pass.md`](2026-07-30-from-retrieval-full-image-read-pass.md).
- Key result: catalogued the Toledo Concórdia/São Bento deed PRB-0004 (Eliza's
  maternal grandparents Mathilde × Ladisláo Egydio Ferreira de Toledo and the
  parent couple Antonio Zeferino de Toledo × Maria Perpétua) and raised the
  hypothesis that Antonio Zeferino × Maria Perpétua are Eliza's parents. The
  titled Ferreira Armond (Pitangui/Amaro) branch, namesakes and privacy-excluded
  moderns were read but not ingested.
- Conclusions changed: none beyond PRB-0004; the two-Ladisláo conflict is flagged.
- Next action: retrieve PRB-0004's adjacent folios and the 1881 partilha opening
  to confirm Eliza's parents before creating any Toledo ancestor edges.

## 2026-07-30 — Catalogue the Lacerda 2010 thesis and the 1831 Curral Novo census

- Question: promote two thesis-mining leads (Lacerda 2010; the 1831 Curral Novo
  census) from the retrieval resources cache into catalogued sources.
- Detailed log:
  [`logs/2026-07-30-catalogue-lacerda-and-1831-census.md`](2026-07-30-catalogue-lacerda-and-1831-census.md).
- Key result: PUB-0002 (Lacerda, lead_only) and GOV-0002 (1831 Curral Novo
  census, context_only) catalogued and linked to P-0016; the anti-merge (the
  Gen-2 Simplício celibate in 1831) now rests on catalogued sources. Reading the
  original corrected the household to the fifth quarteirão's fogo 14.
- Conclusions changed: none promoted; the Barbacena bridge stays unproven.
- Next action: promote the 1831 João Gomes list only if the namesake lead is
  pursued; otherwise keep the remaining resources as leads.

## 2026-07-30 — Retrieval drop: Records-index sweep + new Amaro image

- Question: value-gate the 2026-07-30 retrieval re-sync (a FamilySearch
  Records/personas index run over the expanded people.txt roster) and the one new
  image.
- Detailed log:
  [`logs/2026-07-30-from-retrieval-records-index-sweep.md`](2026-07-30-from-retrieval-records-index-sweep.md).
- Key result: one lead — Geraldo Paz Armond's 1915 RJ civil birth in the FS
  Records index (ARK 77DD-TX6Z, parents Aristão + Liliosa), recorded on P-0004
  (index-only; retrieve the image). The other 17 roster names returned only
  namesakes, so the maternal/other lines are not in FS's indexed civil
  collections (pursue unindexed registers). The new image L3VN-5KKJ is more Amaro
  (Neves-Armond) collateral — read, not ingested.
- Conclusions changed: none; no new evidence or entities.
- Next action: retrieve the Geraldo 1915 birth image; take the maternal lines
  off-tool to local registries.

## 2026-07-30 — Bohrer line extended two generations (civil records)

- Question: value-gate five new Bohrer civil-record images from the retrieval sync.
- Detailed log:
  [`logs/2026-07-30-bohrer-line-extension.md`](2026-07-30-bohrer-line-extension.md).
- Key result: catalogued three privacy-clean primary records — João Gonçalves
  Bohrer's 1970 death (CIV-0014), Celina/Selina Bohrer's 1977 death (CIV-0015) and
  Eunir Bohrer's 1924 Nova Friburgo birth (CIV-0016) — and created Iris's
  grandparent generation: Valentim Martinho Bohrer + Carolina Bohrer (P-0028/0029,
  F-0013) and Joaquim José Bohrer + Lucinda Ferreira da Silva (P-0030/0031,
  F-0014), with P-0014/P-0015 linked as their children (strong-evidence). Celina
  is Nova Friburgo-born (resolving the São Leopoldo RS namesake) and civil-
  registered as "Celina".
- Not ingested: two modern sibling death records (João d.2001, Ercy d.1972) —
  collateral and full of living-person data.
- Next action: the four grandparents' own Nova Friburgo records; the couple's
  civil marriage.

## 2026-08-05 — João Muniz Bittencourt's own 1845 baptism catalogued

- Question: value-gate `rec-muniz-joao-baptism-1845-saomiguel.jpg` (DGS 5228858,
  img 63, N.S. Mãe de Deus, Povoação, São Miguel), the single new image added to
  the retrieval drop since the last pass.
- Detailed log:
  [`logs/2026-08-05-joao-muniz-baptism-saomiguel.md`](2026-08-05-joao-muniz-baptism-saomiguel.md).
- Key result: catalogued as PAR-0022 + event E-0051. Birth year confirmed as **1845**
  (corrects c.1847 and FS's 1864). Parents named directly: Manoel Byttancourt +
  Francisca Roza do Espirito Santo. **Francisca's maternity upgraded from
  strong-evidence → confirmed** (first direct attestation). F-0020 updated.
- Next action: João's birth month remains illegible in PAR-0022; Luiza's parents
  (Azevedo line) are the next open Muniz-line gap.

## 2026-08-05 — Toledo apical: Matilde's parents confirmed; Muniz marriage found

Value-gate pass on four new retrieval-drop images. Detail: `logs/2026-08-05-toledo-matilde-parents-and-muniz-marriage.md`.

- **PAR-0023** (SJdRei 1810): Ladisláo × Matilde marriage image — PRIMARY source
  confirming Matilde's parents **Alferes Amaro da Silva Xavier × Ignez Francisca de
  Lima** (F-0029), both naturais de Barbacena. Resolves the "single open item" on
  the Toledo apical couple. New entities: P-0059, P-0060, F-0029, E-0052.
- **PAR-0024** (Mãe de Deus 1845): Manoel Muniz Byttancourt × Francisca Roza do
  Espírito Santo marriage, 1 February 1845 — confirms couple's marriage (previously
  unlocated). Date 9 months before João's birth (PAR-0022). Parents illegible at
  scan resolution; Pacheco hypothesis probable, not proven. Event E-0053.
- **PRB-0007** (1862 deed): Traslado of Fazenda da Concórdia purchase — Matilde as
  widow of Ladisláo. Tightens Ladisláo's death bound from before 1877 → **before
  2 August 1862**. New source only; no new entities.
- **rec-muniz-joao-bilancourt-godfather-1822-maededeus**: "João Moniz de Bilancourt"
  = standing witness João Jacinto Moniz de Bulhões (own signature). Not a family
  member; not ingested.

## 2026-08-07 — Simplício's parentage confirmed; Eliza parentage correction; Toledo 1867 inventários

Value-gate pass on 15 images in the retrieval drop. Two inventários triaged; two
parish images identified as byte-identical duplicates of existing sources.

**New sources:** PRB-0008 (JC × Claudina inventário 1867, 8 pages), PRB-0009
(Ladisláo inventário 1867, 5 pages).

**New entities:** P-0061 (Francisco Leocádio de Toledo), P-0062 (Maria Joaquina de
Jesus — uncertain name), F-0030 (Francisco Leocádio × Maria Joaquina), E-0054 (JC
death, before 4 March 1867).

**Critical correction:** Simplício José Ferreira Armond (P-0016) is confirmed as a
son of José Cezário de Toledo Lima × Claudina Brandina de Jesus (F-0026) by two
independent 1867 primary sources. Eliza Balbina de Toledo (P-0017) was incorrectly
placed as JC's daughter by a misread of PRB-0006; F-0026 corrected. Eliza's parentage
is now unresolved.

**Claudina's full name** ("Claudina Brandina de Jesus") primary-confirmed by PRB-0008
cover (first primary record to state the complete name).

**Duplicate images:** `rec-muniz-manoel-obito` = PAR-0015 (same bytes); `rec-muniz-
suzana-brandao-baptism` = PAR-0005 (same bytes). Re-reading PAR-0005 confirms the
existing transcription: born 11 August 1865, baptized 22 March 1866.

See `logs/2026-08-07-simplicio-parentage-toledo-inventarios-1867.md` for full detail.

## 2026-08-07 — Toledo inventário second pass; António Ladislão death; Lemos siblings confirmed

Value-gate continuation: PRB-0008 p5, PRB-0009 pp 3–5, CIV-0024, and Lemos baptisms.

**JC death date confirmed:** PRB-0008 p5 (Claudina's inventariante oath) records "fallecera
no dia dois de Setembro." Year cut off at page break; 1866 inferred from context.
E-0054 updated to exact date 1866-09-02. **Correction:** Claudina was ALIVE on 7
March 1867 (taking the oath in person); prior note that she died before 4 March 1867 was
wrong — P-0055 and PRB-0009 corrected. The PRB-0009 p2 text means "JC died after
Ladisláo", not that Claudina was deceased.

**PRB-0009 pp 3–5 read:** Simplício (P-0016) appears as curator of orphaned minors in
Ladisláo's estate (p4) — supports Francisco Leocádio having left minor children.
Mathilde Maria de Jesus (P-0027) signed in person at the 10 March 1867 proceedings (p5).
New leads: "Marciano Cesário José de Toledo" (p3, unrecognised adult heir) and "Umbilina
de Toledo" (p5, proxy signature). Eliza Balbina NOT mentioned in pp 3–5.

**JC's 1813 baptism (São João del Rei) image read but illegible** at delivered resolution.
PAR-0025 and E-0055 not created; IDs retired. Higher-resolution scan needed.

**New entities:** P-0063 (António Ladislão de Toledo, Ladisláo × Mathilde child #7, "surdo
e mudo"), CIV-0024 (1909 death certidão, Thebes/Leopoldina), E-0058 (death event).
Death: 11 February 1909 (FINDINGS.md had 12th — corrected). Mother's name variant
"Mathilde Luiza de Toledo" (CIV-0024) added to P-0027. F-0027 updated: P-0061 and P-0063
added to structured children; documented_children updated.

**Lemos siblings (F-0025):** Four Itaborahy baptisms (Maria b.1832, Anna b.1834, Thomaz
b.1836, Polidoro b.1838) read by retrieval agent, all confirming parents Manoel de Lemos
Pereira × Maria Thereza de Jesus. Added as documented_children on F-0025; individual
source cataloguing pending.

**Coverage.yaml:** Toledo direct ancestors P-0027, P-0054–P-0060 added.

See `logs/2026-08-07-toledo-inventory-second-pass-antonio-ladislao.md` for full detail.

## 2026-08-07 — Piracatu 1777 baptism catalogued; Toledo line extended to Portugal

Value-gate of two remaining retrieval images. Primary find: **PAR-0025** (1777
original parish baptism, Minas do Piracatu / Manga parish) confirms the parents and
places of origin of Alferes Amaro da Silva Xavier (P-0059) and Ignez Francisca de
Lima (P-0060). Four new ancestor entities created:

- **P-0064** Amaro da Silva Barreto — "natural da Villa de Guimaraes, Arcebispado de
  Braga" (Guimarães, Portugal): immigrant paternal grandfather of Amaro da Silva Xavier
- **P-0065** Perpétua da Silva — "natural da Cidade de S. Paulo": his wife
- **P-0066** João Rodrigues de Mello — "natural da Villa de Vianna, Arcebispado de
  Braga" (Viana, Portugal): immigrant maternal grandfather of Ignez Francisca de Lima
- **P-0067** Maria Francisca Cordeira — "natural da Villa de Ouru [Ouro?], Bispado de
  S. Paulo": his wife

Two new families: **F-0031** (Amaro Barreto × Perpétua) and **F-0032** (João Rodrigues
× Maria Francisca). F-0029 updated with PAR-0025/0026 as additional partner sources;
"Maria" and "Cezário" added as documented_children. **PAR-0026** (1838 São José del-Rei
certidão, derivative) independently corroborates the Amaro × Ignez union.

**Material conflict:** PAR-0025 places Amaro's birthplace at Meia Ponte (Goiás);
PAR-0023 (1810) states "naturais e batizados da Freguesia de Barbacena." Both preserved.

**PRB-0006 corrected:** Title/abstract/reliability updated to remove the misread that
Eliza Balbina de Toledo is JC's daughter. The primary evidence (PRB-0008, PRB-0009,
PRB-0006 transcription) confirms Eliza is Simplício's wife only; her parentage is
unresolved. **PRB-0008** page-count corrected (eight pages, not nine; p6 not catalogued
— its continuation of Claudina's oath with JC's death year is the key unread passage).
Simplício's middle name discrepancy (Jaci vs. José in PRB-0008/PRB-0009) flagged.

See `logs/2026-08-07-piracatu-baptism-portugal-origins.md` for full detail.

## 2026-08-07 — Retrieval drop third pass: CIV-0013 corrections, p5b data, error flags

Value-gate completion pass. Three new images triaged; several accumulated errors
corrected.

**CIV-0013 transcription corrected** from higher-quality re-scan
(`marfisa-death-1962-itaperuna-p1.jpg`): declarant name "Silvio/Goistos Barrozo"
(not "[Gustavo?] Barroso"); death time 3:30 AM (not 1:30 PM — "três" misread as
"treze"); doctor "Carlos Antonio Rodrigues" (not "Deslandes"); address "Rua Pres.
de Azevedo 100" (not "[Paes de Azevedo]"); city Itaperuna confirmed. Event_place
and archive fields updated.

**p5b (rec-toledo-matilde-inventario-1879-titulo-herdeiros-p5b.jpg)**: new folio
of Matilde's 1879 inventário. Heir #5 = Carolina Leopoldina Marques (deceased at
1879). Six named representantes recorded in PRB-0006 notes. Heir #6 = Aureliano
de Salles Tolledo, widower of "Marianna Euphragia de Tolledo"; resident S.
Sebastião dos Aflitos, termo de Santa Rita do Turvo. Conflicts with F-0027
documented_child note ("Marciana Espro[n?]de de Toledo" from PRB-0009) — flagged
for re-check.

**p0 (rec-toledo-matilde-inventario-1879-titulo-herdeiros-p0.jpg)**: blank cover
page, no genealogical data. Recorded in triage ledger.

**Three PDF consolidations** (JC inventário, Ladisláo inventário, Matilde
inventário): owner-combined versions of already-triaged individual pages. Not
re-read; recorded in triage ledger.

**PRB-0009 surname-discrepancy flag**: the p4 curator "Simplicio Jaci Ferrura
[Ferreira] de Toledo" (Toledo surname) was previously associated with P-0016
(Simplício José Ferreira ARMOND, Armond surname). These are different surnames.
Association is now explicitly marked uncertain, pending image re-verification.
Two-Simplícios clarification added to PRB-0009 title, abstract, and notes.

**NOTE on the preceding LOG entry** (2026-08-07 Piracatu entry above): that
entry incorrectly states "PRB-0006 corrected: confirms Eliza is Simplício's wife
only; her parentage is unresolved." This was itself an error introduced in the
second pass (the two-Simplícios misidentification). The same-day correction
(this pass) restores the correct conclusion: **Eliza Balbina de Toledo (P-0017)
IS the daughter of José Cezário de Toledo Lima (P-0054) × Claudina Brandina de
Jesus (P-0055)**, confirmed by PRB-0006 (1879) Film 2 triage. That correction
is documented in the session log entries for the second and third passes.

See `logs/2026-08-07-retrieval-drop-triage-third-pass.md` for detail.

---

## 2026-08-10 — Occupation audit: capture documented professions

Repository-audit session. Three read-only agents (disjoint person-sets P-0001–27 / P-0028–55 /
P-0056–81) checked every source's transcription/abstract against its linked people for a stated
profession/rank/office not yet in that person's `occupations`. Applied 10 gaps, each with an exact
source quote: P-0011 (do lar, CIV-0018), P-0012 (lavrador, CIV-0006), P-0013 (doméstica, CIV-0006),
P-0015 (doméstica, CIV-0015), P-0029 (doméstica, CIV-0014), P-0030 (negociante, CIV-0019/0020),
P-0042 & P-0048 (proprietário, PAR-0015), P-0049 (doméstica, PAR-0015), P-0059 (Alferes PAR-0023 +
Capitão PAR-0026). P-0057 Capitão gained PAR-0023 as a 2nd attestation. Occupations added as
value+source_ids only (no prose note, to avoid single-language viewer text); P-0016's earlier
delegado occupation note removed accordingly. Traps rejected (elder Simplício's Juiz de Paz/Alferes
= not P-0016; land-possession ≠ profession; Iris's illegible "[agricultora?]" left uncaptured).
291 entities; 69 tests pass; GEDCOM 3540 lines.

---

## 2026-08-10 — Simplício 1902 delegado press mention promoted (NWS-0003)

Owner feedback: every newspaper/image naming a person in the tree must be transcribed and attached
to that person, even when it "only corroborates" a known figure (my earlier value-gate wrongly
dispositioned the Simplício clippings as "nothing new"). Acted on it:

**NWS-0003** — O Pharol (Juiz de Fora), 13 Sept 1902, "Actos officiaes": Simplício José Ferreira
Armond (P-0016) named **3rd substitute police delegate (supplente do delegado de polícia) of São
Paulo do Muriaé** by act of 10 Sept 1902. This was NOT previously recorded on his profile. Attached
to P-0016 as a structured **occupation** (source NWS-0003) plus a bilingual note; verbatim Portuguese
transcription of the passage + bilingual (EN/PT) abstract. DOC-0076.

The companion `rec-armond-simplicio-heirlist-1881-fs` is an alt scan of PRB-0001 (already attached to
P-0016) — recorded as a duplicate. 291 entities; 69 tests pass; GEDCOM 3501 lines.

---

## 2026-08-10 — New-drop value-gate: Azorean Armond trunk (leads) + A Sentinella (NWS-0002)

A fresh/expanded retrieval drop (Azorean-dominated) value-gated with three parallel read-only
agents. The headline thread — the **Terceira / São Sebastião Armond-Ermonde-Souto Maior trunk**
(`cal-*` register + Gaspar/Margarida/Ermonde crops + ASBRAP/Lacerda) — was NOT promoted: it feeds
the elder Simplício / Barão de Pitangui branch, not our direct-line Simplício (P-0016, parents
unknown), and is itself unverified (Gaspar×Margarida 1690 marriage found but "das Candeias"
illegible; Francisco's baptism absent; António-1688-before-1690 chronology flag; ~380–760px scans).
Recorded as leads/context only. The external agent re-synced mid-analysis and deleted the 57 `cal-*`
register pages. Brazilian Armond press (CdM/O Pharol/O Globo) = FAN; the two `rec-armond-simplicio-*`
clippings name our Simplício but add nothing new.

**Promoted (the only new direct-line material): NWS-0002** — three "A Sentinella" (Nova Friburgo)
clippings: Manoel Pereira de Lemos death (20 Jan 1898, aged 72 → new brother of Rosa Eugenia de Lemos
P-0035, documented_child on F-0025); Antonio José Bohrer death (2 Apr 1899, aged 13 → son of Joaquim
José Bohrer P-0030, documented_child on F-0014); Joaquim José Bohrer birthday 16 December + Rosa/Joaquim
alive 1898–99 (bilingual notes on P-0030/P-0035). DOC-0075. 290 entities; 69 tests pass; GEDCOM 3481 lines.

See `logs/2026-08-10-newdrop-azorean-trunk-and-asentinella.md`.

---

## 2026-08-10 — 1856 Concórdia land registry (GOV-0003) + Toledo triage continuation

Promoted **GOV-0003**: the 1856 Lei de Terras land registry (Rio Pardo, Villa Leopoldina), entries
Nº 144 (Francisco Leocádio de Toledo, P-0061) and Nº 145 (José Cesário de Toledo Lima, P-0054)
for the Fazenda da Concórdia. Nº 145's "por minha Mãe, irmãos e cunhados" confirms José Cesário
alive in April 1856 and his mother (Mathilde, P-0027) then living. Event E-0073 (residence),
DOC-0073; P-0054/P-0061 updated. Resolves the "mother registered land in 1856" lead. 288
entities; 69 tests pass; GEDCOM 3416 lines.

**Read, not promoted:** 1885 tutela cover (Josepha guardianship — low value, corroborates existing
F-0026 documented_child + known tutor). 1881 Ladisláo estate audiência (folio 185) — **deferred**,
entangled with PRB-0001/0002 and the unresolved two-Ladisláo conflict; needs the estate file's ARK
to determine whose 1881 estate it is before cataloguing.

See `logs/2026-08-10-toledo-1856-concordia-land-registry.md`.

---

## 2026-08-10 — Maternal Toledo/Valle line extended to 1700s Portugal (PAR-0034–0036)

Value-gated the Toledo deep-ancestry images from the retrieval drop (agent-2 classification pass,
verified per-image against the catalogue) and extended the maternal Toledo line above Ritta
Angélica Rodrigues (P-0058), whose parents were a flagged lead in PAR-0018.

**PAR-0034** (Arquivo da Arquidiocese de Mariana certidão): 22 Feb 1751 Borda do Campo (Barbacena)
marriage of **João Rodrigues Valle × Isabel Ribeiro**; names both spouses' parents; marginal
correction fixes the groom's origin as Ruivais, Braga, Portugal.

**PAR-0035** (São Martinho de Ruivais, Braga, Portugal — original): baptism of **João Rodrigues
Valle**, b. 15 Apr 1728, bapt. 16 Apr 1728; parents João Rodrigues [Valle] × Joana Gonçalves.

**PAR-0036** (Ruivais — original): 13 May 1716 marriage of **João Rodrigues × Joanna Gonçalves**;
names both (deceased) fathers and living mothers. Parents of João Rodrigues Valle.

New people P-0078 (João Rodrigues Valle), P-0079 (Isabel Ribeiro), P-0080 (João Rodrigues),
P-0081 (Joanna Gonçalves); families F-0038, F-0039; events E-0070/0071/0072; DOC-0070–0072.
P-0058 updated (parents modelled, F-0038; lead resolved). Child links are strong-evidence
(name/parish/timeline agreement); marriages and baptism are confirmed. The 1716-named
grandparents and Isabel's parents are recorded as leads, not modelled.

**Verified false positives (already catalogued):** Ladisláo × Matilde 1810 = PAR-0023; Ladisláo
1787 = PAR-0019; Carolina 1821 = PAR-0017. **José Cesário 1813 baptism NOT promoted** — image
already assessed illegible (7 Aug 2026); agent over-read the FINDINGS synthesis.

All 69 tests pass; viewer index rebuilt (286 entities); GEDCOM regenerated (3381 lines).

See `logs/2026-08-10-toledo-valle-portugal-line-extension.md` for full detail.

---

## 2026-08-10 — Lemos siblings baptism promotions (PAR-0030–0033)

Value-gated four rec-lemos-*-baptism-*-itaborai.jpg images from DGS film 004620557
(Itaboraí baptism register 1832–1838). All four promoted as individual primary sources.

**PAR-0030** (Maria de Lemos, 14 Jul 1832): Father Manoel de Lemos [Ferreira]; mother
"Maria Nunes de Jesus" (scribal variant of the preferred "Maria Thereza de Jesus").

**PAR-0031** (Anna de Lemos, 12 Feb 1834): Father Manoel de Lemos Ferreira; mother
Maria Nunes de Jesus; godparents José Antonio + Anna Roza de Guimarães. Date corrected
from retrieval-agent read of "11 Feb" to confirmed "12 Feb".

**PAR-0032** (Thomaz de Lemos, c. Jun 1836): Father Manoel de Lemos; mother "Maria Thereza"
(matching PAR-0016). Day and godparents illegible (page damage).

**PAR-0033** (Polídoro de Lemos, c. Nov 1838): Father Manoel de Lemos Ferreira confirmed;
mother illegible (severe page damage). Date corrected from retrieval-agent "15 Mar 1838" to
confirmed c. November 1838 from surrounding entries.

**Mother-name discrepancy flagged:** Vigário Francisco Ramos Pena recorded the same woman as
"Maria Nunes de Jesus" (1832, 1834) and "Maria Thereza de Jesus" (1835, 1836). P-0053
retains "Maria Thereza de Jesus" as preferred; "Maria Nunes de Jesus" added as a source variant.

**Schema fix:** PAR-0030/0031 `event_date` corrected to `value: "YYYY-MM-DD"` format
(had incorrectly used separate year/month/day fields).

**Inventory:** DOC-0063–0069 added, backfilling PAR-0027–0029 (Swiss parish promotions
from 2026-08-08) and adding PAR-0030–0033.

All 69 tests pass; viewer index and GEDCOM regenerated (3249 lines).

See `logs/2026-08-10-lemos-siblings-baptisms-1832-1838.md` for full detail.

---

## 2026-08-08 — Armond leads and Mathilde death date (fourth pass)

Acted on findings extracted from the 2026-08-08 retrieval agent transcripts
(ladislao-1867-part01, ladislao-1867-part05-pp309-387, matilde-1879-part01):

1. Mathilde death date CONFIRMED as 12 March 1879 from PRB-0006 folio 6 juramento.
   Event E-0059 created. Record-coverage for P-0027 death updated to `catalogued`.
2. Capitão Manoel Rodrigues de Lima (São José d'El Rei) identified as Mathilde's
   uncle via certidão at pp. 154–155 (donated enslaved Martinha to "minha sobrinha
   Mathilde"). Corroborates Ignez Francisca de Lima (P-0060) as Mathilde's mother;
   image verification required for the "[irmã?]" word.
3. "Ladislao Egidio [?Ferre] [?Armonde]" (p. 150) signs at the 1873 partition
   alongside Simplício and Eliza — critical lead for Simplício Armond's parentage;
   image verification required.
4. "[Philos?] José Ferreira Armond" (p. 258) named as husband of FL's daughter —
   second Armond × Toledo marriage in the same generation; image verification required.
5. Material conflict #15 flagged: 1882 embargos judgment (p. 383) places MJ as
   Ladisláo's daughter and FL as son-in-law, contradicting PRB-0009-gen1 child #4.
   Added conflict notes to P-0061, F-0027, STATUS.md. No structural change pending.
6. Fixed `test_relative_markdown_links_resolve` to skip gitignored
   `research/from-retrieval/` (OCR transcripts contain artifacts mimicking broken links).
7. All 69 tests pass; GEDCOM regenerated (2704 lines).

See `logs/2026-08-08-armond-leads-and-mathilde-death.md` for full detail.

## 2026-08-13 — Multi-page docs, symmetric pedigree, two ancestor couples, NWS-0002 split

Integration + build session (engineering detail in `CHANGELOG.md`):

1. **Multi-page documents**: added `additional_pages` to the source/FAN schema plus a
   validator guard that errors on any unreferenced `evidence/<id>-*` page (caught 27
   across 13 documents); filled and fully transcribed the held continuation pages for
   CIV-0006, CIV-0024, PAR-0004, PAR-0010, PAR-0049 and PRB-0003/0005/0006/0008/0009/0010.
   The viewer now shows every page in a paged reader gallery (desktop + mobile).
2. **Two ancestor couples modelled** from held marriage acts (source-qualified, not tree
   leads): Gaspar Ferreira × Gertrudes Maria de Toledo (F-0045 → P-0057, PAR-0018) and
   Manoel Nado Pestana × Anna Francisca (F-0046 → P-0079, PAR-0034; Azorean origin kept a
   LEAD on an ink-damaged PAR-0049 read). Stale "not modelled" notes on F-0028/F-0038/
   P-0057/P-0079 refreshed; P-0042/P-0047 nationality re-cited to their own 1842 marriage
   (PAR-0024).
3. **NWS-0002 split** into three distinct *A Sentinella* sources (NWS-0002 Manoel Pereira de
   Lemos óbito 1898; NWS-0005 Joaquim José Bohrer birthday 1898; NWS-0006 Antonio José Bohrer
   óbito 1899); every F-0014/P-0030/P-0015 citation re-pointed to the correct source. Removed
   the redundant PAR-0019 `-alt` duplicate scan and its overstated "recovery" narrative.
4. **Viewer**: desktop pedigree rebuilt as a symmetric fixed ahnentafel grid (one generation
   per row, father-line left to mother-line right, SVG connectors coloured by evidence tier,
   faint "Unknown" frontier slots), no graph library.
5. All 69 tests pass; viewer index rebuilt (339 entities); GEDCOM regenerated (4290 lines).

## 2026-08-13 — Multi-page reconciliation + ancestor-gap / drop-page audits

Audit-and-prevention session (engineering detail in `CHANGELOG.md`):

1. **Ancestor-gap audit** — added `make ancestors-audit` (`scripts/ancestor_gap_audit.py`): flags a
   person who is the subject of their own vital record yet has no parentage family. Audited all 41
   parentless people (4 parallel agents): **zero** un-modelled gaps. The José do Rego Brandão line
   is already complete — PAR-0008 is the *son's* (P-0040) 1912 death, from which the elder P-0043 ×
   P-0044 (F-0021) were already modelled.
2. **Multi-page completion** — added `make drop-pages-audit` (`scripts/drop_page_audit.py`,
   sha256-based) which found five catalogued documents missing pages. Completed FAN-0010/0012/0013,
   PAR-0036, PUB-0003 (had *no* evidence linked), PRB-0006 (Matilde 1879, folios 6–10) and PRB-0010
   (Rita 1833) — every page linked and transcribed as one continuous account. Post-fix audit clean.
3. **Value gate** — the uncatalogued multi-part sets (19-page 1845 Honório inventário; 1721 Terceira
   marriage; ASBRAP article; 1852/1864 Rio Pomba inventários) held as leads: the Barbacena/Azorean
   Armond trunk is unconnected to the direct line. The **1845 Honório José Ferreira Armonde inventário
   is the best documentary lead toward Simplício's (P-0016) unknown parentage**.
4. Viewer refinements: symmetric ahnentafel pedigree capped at 6 generations with a per-card +/-
   expand/collapse, and zoom floored at the fit-to-width level (25–100%). See `CHANGELOG.md`.
5. All 69 tests pass; GEDCOM regenerated (4296 lines).

## 2026-08-14 — Manuscript accuracy re-reads (PRB-0009, PRB-0006) + Honório 1845 trunk lead

Image re-read session (no external retrieval; all reads of held/drop scans):

1. **PRB-0009 (Ladisláo 1867 inventário) accuracy pass** — high-magnification re-read corrected
   confirmed misreads: heir #2 "Mettelina" → **Umbelina** (= the 1881 embargos plaintiff;
   cascaded to P-0056, F-0027), "Auxiliano" → **Aureliano**, "Lefernio" → **Zeferino**, the
   phantom "Marciano Cesário José" split into **D. Marianna** (Aureliano's wife) + **Cesário
   José** (heir #6), Louvação date **6 March** (not 10), and p4 "Simplicio **Jaci** Ferrura de
   Toledo" → "Simplicio **José** Ferreira de Tolledo" — a **cited spouse, NOT the curator**
   (curator = Aureliano de Sales Toledo). Two-Simplícios conclusion preserved and reinforced:
   P-0016 (Armond) is distinct from both Toledo Simplícios. PRB-0008 cross-reference reconciled.
2. **PRB-0006 (Matilde 1879) title correction** — folio 9 item 5° reads unambiguously "Simplicio
   **José** Ferreira **Armond**, cazado com D. Eliza Balbina de Tolledo"; the title/title_pt
   "Jaci Ferreira de Toledo" was a misread contradicting the body. Corrected — it CORROBORATES
   P-0016's Armond identity; PRB-0006 added to his name-variant sources.
3. **Honório J. F. Armonde 1845 inventário (19pp) → P-0016 parentage lead** — the held pages are
   only the Barbacena→Mariana carta precatória (no partilha/filiation). Enumerated the trunk:
   widow Dona Maria [Josefa?] de Santa Anna (guardian of Honório's minor children) + six adult
   "Ferreira Armonde" signatories (Marcelino, Simão José, Pedro José Joaquim, Padre Francisco
   Antonio, Flavio José, Manoel Ignacio) + executor Antonio José. This SUPERSEDES the earlier
   "bounded negative": the precatória lacks filiation, so it neither confirms nor rules out the
   trunk — Honório is a candidate grandfather and the six adult men candidate fathers of
   Simplício (b.~1853). Recorded as a LEAD on record-coverage P-0016; decisive next records =
   the Barbacena PRINCIPAL autos (partilha/título with filiation) + Simplício's ~1853 baptism /
   his marriage to Eliza. No nodes minted.

All committed; make check green; GEDCOM regenerated.

## 2026-09-01 — BPAR Angra (Terceira) reply: high-res declined; Azorean-trunk leads recorded

Correspondence outcome + firsthand readability verdict (no external retrieval; reads of held
culturacores drop images). No entity changed — the Terceira/Azorean Ferreira Armond–de Ermonde
trunk stays a LEAD, unconnected to the modelled line (Simplício P-0016's descent unproven); no
nodes minted.

1. **Reply (C-005, logs/correspondence-log.md).** The BPAR Angra archive replied to the owner's
   2026-08-10 request. (a) It offered six higher-quality São Sebastião leaves for **6,00 €**.
   (b) It cited the printed **"Genealogias da ilha Terceira" (Ornelas Mendes & Forjaz)** as
   referencing only the son **Francisco Ferreira de Souto Drummonde / "Armod"** — born São
   Sebastião, **no baptism located** (no birth date), ⚭1 Ângela Maria da Conceição (S. Sebastião,
   25.01.1721), ⚭2 Ana Antónia de São José (N. Sra. da Piedade da Borda do Campo, MG, 12.02.1751);
   the second son Antônio is not mentioned by Forjaz. A secondary bibliographic lead only.
   (c) NEGATIVE: the ~1650 Santa Bárbara marriage of Belchior da Ponte Cardoso × Mariana Fagundes
   is not locatable at BPAR (only the son's 1690 São Sebastião marriage, already held).

2. **Readability verdict (firsthand, held images).** The leaves we hold are two-page spreads at
   ~1299px total = ~650px/page. Item 2 (Gaspar × Margarida marriage, 1690) reads all four parent
   *given*-names (Alferes Belchior de Ponte, Mariana; Francisco Ferreira de Ermonde, D. Ana
   Machado); the father's surname **"Cardozo"** reads clearly on the sibling attestation, Isabel de
   Souto Maior's 1693 marriage (item 3). Only two details sit at the floor: the **"Fagundes"**
   spelling in item 2, and **D. Margarida's exact death-day** (9 vs 19 Apr 1693, item 4 — a death
   entry naming no parents). Item 1 (Gaspar's 1657 baptism) is genuinely low-res (383×527px) and
   its filiation is illegible, but redundant: Gaspar's parents are already established across the
   1690 + 1693 marriages. Gaspar's own dates cross-check (b.~1657 from the 1727 death "setenta
   annos").

3. **Decision: DECLINE the 6 € order for now.** The material filiation is already readable across
   the combined held records; the two floor-level details are immaterial; and no Terceira leaf can
   answer the one decisive question (whether P-0016 descends from this trunk) — that needs
   Simplício's ~1853 Brazil baptism / his marriage to Eliza. Optional à-la-carte fallback if a
   publication-grade clean read of the surnames is ever wanted: order the single cheapest leaf
   (item 2 or 3), not all six. Recorded on record-coverage P-0016 and in the correspondence log.

make check green (no data-entity change; correspondence + coverage + log only).

## 2026-09-01 — COARPE/TJMG reply: Pitanguy inventário located (BH); Manoel Ignácio negative

Correspondence outcome (C-006) on the titled Barbacena/Pitanguy Ferreira Armond trunk — a LEAD,
unconnected to the modelled line (Simplício P-0016's descent unproven); no nodes minted.

1. **Pitanguy inventário located.** The Barão & Baroneza de Pitanguy inventário (proc. 39803183 and
   39803190, Caixa COARPE 2420, Maço 53) is held at the TJMG BH central archive
   (coarpe.adm@tjmg.jus.br). Directly advances the standing titled-trunk cross-search lead on
   record-coverage P-0016 ("visconde de Pitanguy" branch). Retrieval procedure: the COARPE Google
   Form → per-comarca Drive spreadsheets (proc nº + Caixa + localização).
2. **NEGATIVE — proc. 39808871.** The Barbacena × Mar de Espanha carta precatória sought for
   Manoel Ignácio Ferreira Armond × Constança Constantina do Sacramento: COARPE reports "não existem
   registros com relação aos nomes informados". Manoel Ignácio is one of the six adult "Ferreira
   Armonde" heirs of Honório's 1845 inventário (2026-08-14 read), so this closes that one Mar de
   Espanha document route to his household; his own Barbacena inventário/marriage is untried.
3. Recorded on record-coverage P-0016 and correspondence C-006. Trunk stays a lead; the Pitanguy
   inventário would document the titled branch but does not by itself bridge to P-0016.

make check green (notes/logs only; no entity change).

## 2026-09-02 — Caratinga Chancellery reply: Iris Bohrer's baptism → request from the parish

Correspondence outcome (C-007) on a DIRECT-ANCESTOR target — Iris Bohrer Muniz (P-0007), the
owner's grandmother (deceased), b. 27 Feb 1929 Presidente Soares (then Alto Jequitibá /
Manhuaçu), daughter of João Gonçalves Bohrer (P-0014) × Celina/Selina Bohrer (P-0015), F-0004.
The Diocese de Caratinga Chancellery replied that baptism registers are held by the parishes,
not the Chancellery, and redirected the request to the responsible parish (parish contacts at
diocesecaratinga.org.br). NEXT ACTION: request the baptism inteiro teor (names parents +
godparents) directly from Paróquia de São Lourenço de Manhuaçu (the 1929 matriz), then N. Sra. da
Conceição Alto Jequitibá (erected 1961; may hold the pre-1961 books) — the earlier "Sant'Ana"
guess was corrected by a 2026-09-02 diocese-site check (Sant'Ana is in Santana do Manhuaçu). Recorded on record-coverage P-0007 and STATUS Next steps §4. No node
minted — Iris and her parents are already modelled. make check green.

## 2026-09-02 — José Cesário 1867 inventário: full avaliação catalogued (10 enslaved people)

Retrieval-drop processing (2026-09-02 sync): the full high-res scan of José Cesário de Toledo Lima's
1867 Concórdia inventário (PRB-0008; direct-line — Eliza P-0017's father). Owner directive: catalogue
the full document.

1. Catalogued the complete-document PDF (all ~200 folios, LFS) + the 11 substantive high-res folios
   (fl.4v–fl.10r) previously uncatalogued; transcribed the full avaliação sequence (3 parallel agents,
   integrated centrally). Resolves the "valuations not catalogued" gap.
2. New content: the estate's avaliação — coffee/land/goods/livestock/benfeitorias, the 3:885$000
   hypothec to Leocádio de Toledo, and the register of the TEN ENSLAVED PEOPLE (Lucas, Pedro, Miguel,
   Thobias, Benedicto, Faustina, Virgiliana, Luiza, Joana, Eugenio), transcribed faithfully. The
   collation/desistência records the enslaved boy Eugenio (crioulo, 14, 1:400$000) given as dowry to
   Manoel Marques Jorge (⚭ José Cesário's daughter Maria Bulandina de Toledo).
3. Reconciled reads: the dowry boy is Eugenio (the avaliação value 1:400$000 fixes the fl.7v "Virginio"
   and fl.10r "1:100$" misreads). No monte-mór/partilha summation in the held scan (Eliza's quota is in
   the 1879 Matilde estate, PRB-0006). P-0054 profile + F-0026 documented_children already reflect the
   content (FINDINGS-synced); the folios are the primary evidence.
4. Used the 10MB complete PDF + 11 substantive folios rather than committing 146MB of raw ord* scans
   (the PDF holds the full sequence). document-inventory in step; make check green (341 entities, 70
   tests); GEDCOM 4310 lines.

## 2026-09-03 — Follow-up: two new sources + accuracy re-reads (from the 2026-09-02 drop)

Follow-up to the profile sweep. New intake + verification (3 read agents + 2 images read centrally):
1. Catalogued CIV-0026 (Hermogenes Engracio de Souza 1961 RJ death → documented_child on F-0015;
   confirms parents P-0032/P-0033) and PAR-0051 + E-0080 (Manoel Muniz Bytancourt P-0042 baptism,
   b. 12 June 1822 Mãe de Deus/São Miguel → birth upgraded to primary; F-0023 parentage → confirmed).
2. PAR-0018 marriage year re-read c.1786 → 1783 (medium-high; propagated across the 10 c.1786 files);
   PAR-0022/E-0051 João Jr baptism month → 24 March 1845, co-baptised brother Manoel now source-attested
   (twin [INFERRED]); CIV-0017 informant "Werner" corrected to a hedged un-named form (H-initial;
   possibly-living son).
3. Confirmed no change needed: CIV-0015 (Celina) held reads are faithful (19 Feb / blastoma gástrico /
   doméstica). Deferred: PRB-0009 (Ladisláo) enslaved roster — held folios stop before the avaliação;
   names not confirmable from held evidence, unlike PRB-0008.
make check green (344 entities, 70 tests); GEDCOM 4359; index 344.

## 2026-09-09 — Bohrer djoaovi haul, Wave 3: maternal Rutschmann/Silva line + Klein/Schenkel/Stoffel

Deep-research intake (6 record images, each opened and transcribed centrally against the image —
the retrieval FINDINGS/CSV were treated as leads only). German Kurrentschrift crops were enlarged
with PIL to resolve dates and filiations.

1. **Klein/Schenkel/Stoffel (Lutheran, Nova Friburgo).** PAR-0066 Jacob Klein baptism: born 16 Nov
   1844 ("9br", correcting the lead's October), bapt 4 Mar 1845, son of colonist Johannes Klein
   (P-0105) × Anna Margaretha née [Neis — uncertain] (P-0106) → F-0052, event E-0090. PAR-0067
   Conrad Schenkel × Louisa (Maria Luiza) Stoffel marriage 3 Feb 1847 → F-0053, E-0091; names
   Conrad's father Heinrich Schenkel (→ P-0113/F-0056) and the Swiss colonist Joseph Stoffel
   (→ P-0114/F-0057, record-stated Swiss origin). PAR-0068 Jakob Klein (26, of Rio Bonito) × Maria
   Luisa Schenkel (21) marriage 29 Apr 1872 → E-0092; names both parent couples; a struck-through
   "Maria Luisa Stoffel" in the groom cell is a scribal slip. F-0051 upgraded strong→confirmed.
2. **Rutschmann/Storck/Silva (Catholic matriz, Nova Friburgo).** PAR-0069 Maria Joanna Rutschmann
   baptism: born 2 May 1841, bapt 20 Feb 1842, daughter of João José Rocheman (Rutschmann, P-0109)
   × Elisabeth Storck (P-0110) → F-0054, E-0093. PAR-0070 Antonio da Silva Ferreira × Maria Joanna
   marriage 3 Mar 1859 → E-0094; Antonio natural de [Guenfães — uncertain] Portugal, son of Justino
   da Silva (P-0111) × Maria Angelica (P-0112) → F-0055; the groom's age was left blank. F-0017
   upgraded to confirmed. PAR-0071 João José Rocheman death 22 Jul 1860 → E-0095, aged 59y10m22d
   (→ born ~30 Aug 1800), natural de Bulle, Cantão de Fribourg, Suíça, brasileiro naturalizado.
3. **Attributes read from the records (not inferred):** P-0036 nationality Portuguese; P-0037
   nationality Brazilian (born Nova Friburgo of a Swiss father) + maiden name Maria Joanna Rocheman;
   P-0114 nationality Swiss ("Schweizer Colonist"). Both P-0036 and P-0037 profiles (EN+PT) rewritten
   from stale "single record / leads not adopted" to the now-proven marriage, origin and parentage.
4. **Completeness.** Full event + family reciprocity verified both directions. Ancestor-gap audit:
   P-0107/P-0108 resolved (father nodes modelled); P-0109 left deliberately parentless (his death
   record names no parents) with an acknowledged note. Drop-pages audit: no missing pages (all six
   are single-page). make check green (70 tests, 114 people / 57 families / 92 events / 132 sources);
   feed 76 entries; GEDCOM 5142 lines. Wave 4 queued (Maria Thecla baptism, Eggendorn–Frees marriage,
   collateral baptisms, whole-page arrival ledgers).

## 2026-09-10 — Bohrer djoaovi haul, Wave 4a: Eggendorn line extension

Two primary Nova Friburgo records opened and transcribed against the image.

1. **Maria Thecla baptism (PAR-0072, E-0096).** Matriz fl.199, batch of 2 June 1845, entry 11:
   "Maria Thecla Regina, nascida a vinte e tres de Setembro, filha legitima de José Eggendora e de
   Maria Freese; padrinhos Pedro Freese com Regina Freese." Born 23 Sep 1844 (the batch is June
   1845, so the birth is the preceding September). This is P-0071's own baptism: it CONFIRMS her
   full given names "Maria Thecla Regina" (previously blog-only) and CORRECTS the collaborative-tree
   "23 November 1844" to 23 September. F-0050 (José Eggendorn × Maria/Anna Maria Freese) upgraded
   strong→confirmed.
2. **Eggendorn × Frees marriage (PAR-0073, E-0097).** Matriz fl.72, 20 July 1829: José Geggendorn,
   filho legitimo do defunto José Geggendorn e de sua mulher Maria Lutz, natural de São Lucas,
   Cantão de Soleure (Solothurn); × Anna Maria Frees, filha legitima de Jacob Frees e de sua mulher
   Anna Maria (já falecida). Modelled the two deeper couples: †José Eggendorn Sr (P-0115) × Maria
   Lutz (P-0116) → F-0058, and Jacob Frees (P-0117) × Anna Maria [surname unrecorded] (P-0118) →
   F-0059. Witnesses Joze Maria Dubra & Anna Maria Geggendorn; Vigário Jacob Joye.
3. **Completeness.** P-0071 profile/notes (EN+PT) refreshed to the proven baptism; P-0101/P-0102
   notes completed and their name-variants re-cited to PAR-0072/PAR-0073. Full event + family
   reciprocity verified both ways; drop-pages audit clean; make check green (70 tests, 118 people /
   59 families / 94 events / 134 sources). Wave 4b remaining: collateral 1902 baptisms (Valentim
   Luciano, Etelvina), the Heggendorn Heureux-Voyage arrival record, and the mislabeled
   adelaide-carolina image (Vicente Bohrer Junior × Hortencia collateral).

## 2026-09-10 — Bohrer djoaovi haul, Wave 4b: collateral 1902 baptisms + Heureux-Voyage blog lead

Closing pass on the djoaovi drop's remaining Bohrer images.

1. **Direct-line collateral baptisms (documented_children).** PAR-0074: Valentim Luciano Bohrer,
   b.14 May 1902 / bapt 14 Sep 1902, son of Valentim Martinho Bohrer (P-0028) × Carolina Klein
   (P-0029) → documented_child on F-0013 (brother of P-0014). PAR-0075: Etelvina Bohrer, b.16 May
   1900 / bapt (late) 16 Oct 1902, daughter of Joaquim José Bohrer (P-0030) × Lucinda Ferreira da
   Silva (P-0031) → documented_child on F-0014 (sister of P-0015).
2. **Mislabeled image resolved.** "adelaide-carolina-twins-1899" is a 1900 São Pedro page (fl.78),
   no twins. Its relevant entry (João Pedro, b.25 Dec 1899, son of Vicente Bohrer Junior × Hortencia
   Heckdorn) belongs to a collateral leaf (Vicente Jr. is only a documented_child of F-0034); it
   names no modelled person entity, so it is dispositioned in the triage ledger and left unmodelled,
   as is Maria Yzaura from PAR-0074's page. Recording that whole sub-branch would mint a collateral
   family the direct-line evidence does not require.
3. **Heureux-Voyage = blog lead.** The "raibert-heureux-voyage" image is a Blogspot screenshot
   (collaborative secondary), not a record. It corroborates the primary PAR-0073 Eggendorn/Frees
   parents and adds lead-level dates; these were folded, clearly hedged as [LEAD], into the
   P-0115/P-0116/P-0118 notes (never promoted): Joseph Heggendorn Sr b.1765 Grindel/d.1829, Anna
   Maria Lutz b.1767/d.1836, arrival on the Heureux Voyage 1819 (house 71/lote 92), and P-0118's
   possible maiden surname "Hartmann Storck".
4. make check green (70 tests; 136 sources / 198 evidence scans). The djoaovi Bohrer haul is now
   fully triaged across waves 1–4.

## 2026-09-10 — Drop closure + bilingual profiles for 23 Bohrer/Swiss deep ancestors

Post-haul closure and enrichment session (no new research retrieval).

1. **Drop fully triaged.** Value-gated the last two untriaged multi-page sets — the imigracaoblog
   reproductions of the 1864 José Anastácio × Anna Joaquina and 1852 José Rodrigues Valle
   inventários. Opened p1 of each: both are primary reproductions but document deep Toledo/Valle
   **collateral** (Eliza's granduncle and gg-granduncle and their own descendants). José Anastácio
   is already documented_child #9 of F-0028 via the primary 1833 inventário PRB-0010; the 1852 set
   does not name the F-0038 apex, so José Rodrigues Valle's parentage there stays a blog LEAD.
   Neither carries a new fact about a modelled direct ancestor → held as **LEAD**, dispositioned in
   the triage ledger. drop-pages-audit clean (no missing pages); ancestors-audit clean.
2. **STATUS snapshot refreshed** from the stale pre-haul figures (95/46/75/101) to the current
   118 people / 59 families / 94 events / 136 sources / 203 evidence scans.
3. **Bilingual profiles added for P-0096–P-0118** (the 23 deep Swiss/German ancestors created in
   waves 2–4, which had no viewer narrative). Authored by four parallel subagents on disjoint
   file sets, validated and committed centrally. Discipline held: `[PROVEN]` only for
   record-stated facts, `[STRONG-EVIDENCE]` for informant-reported parentage, `[LEAD]` for
   blog/collaborative material (never laundered), `[OPEN]` for unknowns; divergent research-profile
   readings and mis-matched candidate profiles were rejected against the catalogued sources. No
   structured relationship/event/source data changed; the GEDCOM is unaffected.
4. make check green (70 tests). Pure additions across 23 files, no other entity touched.

## 2026-09-10 — Four-audit correctness remediation of the Bohrer haul

Deployed four read-only audit subagents over the waves 2–4 output (profile correctness ×2,
missed-retrieval-work, link-reciprocity), then remediated every real finding centrally with
four more disjoint-file subagents plus hand-fixes.

1. **Reciprocity clean (0 gaps); no missed record.** Every family/event/source link resolves
   both ends; drop-pages and ancestors audits clean. The missed-work audit confirmed every
   direct-line record is catalogued — it surfaced only note/next-action gaps (P-0014, P-0050)
   and content staleness (P-0028, P-0029), not missing sources.
2. **Systemic generation-degree error fixed.** The waves' "Iris's Nth-great-grandparent"
   labels (only place in the repo that carries such labels) were inflated and inconsistent.
   Traced the actual descent and corrected 8 source abstracts + 8 profiles (EN+PT):
   P-0103/P-0104 = great-grandparents; the Klein/Schenkel/Stoffel + Rutschmann/Silva +
   Eggendorn couples = great-great-grandparents; Heinrich Schenkel/Joseph Stoffel = 3×-great.
3. **Direct-line resyncs.** P-0029 (maiden name Klein now primary via PAR-0064, + parents,
   ~1873 birth, conversion); P-0028 (birth ~14 Sep 1868 per PAR-0063, baptism/marriage/death
   now held); P-0014 (São José do Ribeirão baptism-index LEAD folded); P-0050 (died outside
   NF, bounded-negative — "d.1843" excluded).
4. **Lead-laundering / over-tag corrections.** Elisabeth Storck German/Hessen origin hedged
   out of [PROVEN] (P-0110/P-0109); P-0109 30-Aug birth → [INFERRED]; P-0112 surname reasoning
   fixed to PAR-0070; P-0103 note month, P-0106 "reads differently", P-0107 E-0092, P-0096/97
   maternal-line and a quote-fidelity slip. P-0115 disambiguated from son P-0101 ("Sr").
5. **Downstream artefacts brought into step:** family-story.yaml (EN+PT), updates.json feed,
   GEDCOM re-exported. make check green (70 tests; 0 errors, 0 warnings).

## 2026-09-10 — Birth events for 5 ancestors with a recorded-but-unshown birthplace

Owner observed that a death record often states the deceased's birthplace, yet the viewer
showed it empty. Root cause: the viewer derives birthplace from a person's own birth-or-baptism
event (`data-loader.js`), not from prose. Audited all 29 death-event subjects (two read-only
subagents extracted the record-stated origin + age→date). 24 already display (the viewer falls
back to a baptism event — e.g. P-0035/P-0072/P-0073 via their primary Swiss/Itaboraí baptisms).
Only 5 had no origin event at all. Created a birth event for each (E-0098–E-0102), sourced from
the record stating the origin, with reciprocal event_ids/linked_events (enforced):
P-0109 Bulle CH (~1800, PAR-0071); P-0023 Portugal country-only (CIV-0007 nationality, no
locality); P-0009 Eugenópolis MG (CIV-0002); P-0027 Barbacena MG (PAR-0023 marriage, date
lead-only→unknown); P-0063 Minas Gerais state-level (CIV-0024, c.1834–1839). All strong-evidence;
no invented localities. GEDCOM + entity-index regenerated; make check 75 green.

## 2026-09-10 — Retrieval drop: 1840 Rutschmann×Storck marriage + Silva-Ferreira Rio→NF arc

Value-gated a 7-image drop (all opened and read against the images; FINDINGS used as leads only),
processed with parallel subagents for the profile reconciliations and central ID allocation.

1. **PAR-0076 — Rutschmann × Storck 1840 marriage** (P-0109 × P-0110, event E-0121, NF Matriz).
   Names both couples' parents → 4 new ancestors + 2 families (F-0060, F-0061). Primary-confirms
   groom "baptizado na freguesia de Bulle na Suissa" and bride "nascida e baptizada na Allemanha"
   → P-0110 birth E-0122 (Germany), nationality German; F-0054 marriage now held. This closed the
   long "Rutschmann×Storck marriage not found (~1828-41)" bounded-negative — it was 1840, later
   than the swept window; same witnesses (João Balmat, Maria Fabre) as the 1841 daughter's baptism.
2. **Silva-Ferreira life-arc (Rio→NF) corrected.** CIV-0035: Antonio (P-0036) d. 19 Sep 1914 NF,
   age 88, widower (falsifies "died in Rio"; event E-0123). PAR-0077: Lucinda (P-0031) b. 10 Aug
   1862 in RIO (Matriz S. João Baptista da Lagoa), bapt 16 Mar 1863 — corrects her birth E-0105
   (NF→Rio), superseding CIV-0019 (conflict preserved). CIV-0036 + CIV-0037: siblings Octávio and
   Maria da Gloria (documented_children on F-0017) bracket Maria Joanna's (P-0037) death to
   ~1896-99 at NF (event E-0125).
3. **GOV-0008 (context_only)** — 1898 São Francisco da Glória electoral act corroborating Antonio
   Engracio de Souza's (P-0032) 1898 residence/voter status.
4. Reconciled the affected profiles (P-0109/P-0110 and P-0031/P-0036/P-0037) EN+PT to the new
   records. make check green (75 tests; 122 people / 61 families / 122 events / 142 sources / 205
   scans); GEDCOM, index and feed regenerated.

## 2026-09-11 — Repository-wide portrait refresh (bilingual biographies) + viewer help expansion

Ran a repository-wide sync of the person "portraits" (the `profile`/`profile_pt` narratives),
delegated to 9 parallel subagents (one per family line — bohrer split A/B — on disjoint files),
each enriching from the deep research syntheses in `research/from-retrieval/FINDINGS/profiles/`
**only where a held source confirms it**, confirming pivotal facts against the source records
and evidence images, and never laundering a `[LEAD]`.

- **93 flagged profiles reviewed; 40 people enriched**, the rest already current. EN/PT parity
  preserved on every edit; evidence tags kept honest; no ID/privacy leaks (verified centrally).
- Notable: P-0067 origin **Ouro → Itu (Ytù)** (PAR-0025 re-read); P-0035 Rosa Eugenia death now
  held (PAR-0058, 1919) + widowhood 1888 (PAR-0055); P-0030/P-0031 1884 marriage (PAR-0056);
  P-0028 Valentim marriage+death `[PROVEN]` (PAR-0064/0065); Toledo cluster date 1786 → 1783.
- Agents **corrected, not imported,** several research-profile errors (a will the source negates;
  a Rio birthplace the source places in Eugenópolis; date misreads) and fixed a pre-existing
  overclaim in P-0019 (illegible sibling name → `[LEAD]`). Several research-vs-source conflicts
  flagged for follow-up (e.g. PAR-0067 "Kirchenvorsteher/[Bürger?]" rank; PAR-0037/P-0053
  structural-link gaps).
- **Family Story** (`family-story.yaml`) reviewed against every changed fact — already consistent
  (Itu, 1783, Valentim's 1868 baptism date were the repo's established position; only the profiles
  lagged), so no narrative edit was warranted.
- Viewer help expanded in the same session: `?` in the Novidades and Family Story panels; the
  portrait help now explains the `[Maps]`/"Where to go today" links; language selector simplified
  to English / Português.
- GEDCOM regenerated for the changed `notes`. `make check` green (75 tests, validate clean;
  122 people / 61 families / 122 events / 142 sources / 205 scans).

**Follow-up (separate ingestion pass, not done here):** promote newly-cited sources
(PAR-0056/0058, child baptisms) into the relevant entities' structured `source_ids`/`event_ids`
and family `documented_children`; reconcile the flagged research-vs-source conflicts; consider a
re-read of PAR-0067's rank word.

## 2026-09-11 — Read-only web pass on Simplício (P-0016) parentage — confirmatory negative

Ran an authorized read-only public-web pass (WebSearch/WebFetch) on the family's central gap,
Simplício José Ferreira Armond's (P-0016) unknown parentage. Sources: alemparaibahistoria.blogspot.com
("Ferreira Armond — Uma Família Mineira", Mauro Senra) and jornalrol.com.br (Afrânio-Mello Armond note).
Result: no new information — both only re-state leads already held (the daughter Marfisa's 15 Feb 1873
Piacatuba/Leopoldina baptism naming "Simplicio Ferreira Armond e Elisa Balbina Tolledo"; Eliza = Eliza
Balbina de Toledo, already modelled as P-0017 with parentage confirmed to P-0054×P-0055 via PRB-0006).
The blog does not name the married Simplício's own parents (only the unrelated suicide-namesake's). The
decisive record remains the archive-gated Simplício × Elisa Balbina marriage. Recorded in
data/record-coverage.yaml (P-0016) with a "do not re-run" note; no data changed, nothing promoted.

## 2026-09-11 — Drop ingestion: 3 proven Bohrer siblings of Iris (P-0007) → documented_children

Value-gated (opened + read each image) and catalogued three records from the 2026-09-11 retrieval
drop, each naming "filho/a de João Gonçalves Bohrer × Celina" → PROVEN siblings of Iris (P-0007),
added as documented_children on F-0005: CIV-0038 (Senira, 1923 NF birth — also corroborates both
grandparent couples P-0028×P-0029 and P-0030×P-0031, linked to all four); CIV-0039 (Alício, 2005 VR
death, private — living descendants + IDs redacted; stated 1924 birth conflicts with Eunir's held
birth act, flagged); CIV-0040 (Ivanyr, 1992 Barra Mansa death, private — declarant ID redacted).
Iris now shows 6 documented siblings. Profiles synced EN/PT (P-0007, P-0014, P-0015). Not promoted
(leads): Houver Engrácio (record proves marriage, not parents → sibling-link tree-asserted); Rozalina/
Agenor/Thereza/Nestor (Antenor's side); Cinésio/Maria Adyr/Ivan (Ivan = probable dup of Ivanyr) —
off-tool or tree-only. José Olavo (P-0018) already modelled; his 1975 banns not yet catalogued (still
in drop — a follow-up for the ancestors' evidence layer). make check green; 145 sources / 208 scans.

## 2026-09-11 — Drop ingestion: great-grandparents' siblings (5 PROVEN of 10 catalogued; 5 rejected at the value gate)

Value-gated + catalogued 5 new PROVEN great-grandparent-siblings via 4 parallel agents (by family,
disjoint ID blocks), each confirming BOTH parents named against the image before promoting:
- CIV-0041 Ritta Muniz Bittencourt (1890 birth, Sapucaia; names both parents + all 4 grandparents) → F-0007.
- CIV-0042 Ana dos Santos Ferreira (1950 óbito, Guaçuí-ES; private) → UPDATED the existing "Anna" F-0007 entry.
- CIV-0043 Teodolina Engracia de Souza (1962 óbito, Itaperuna; private) → F-0015.
- CIV-0045 Maria Felomena Bohrer (1891 birth, 2pp; names both parents + all 4 grandparents) → F-0013.
- CIV-0047 Maria Bohrer Teixeira (2003 death; private) → F-0013.

REJECTED at the value gate (drop manifest marked "PROVEN" but the held images did not support it — NOT promoted):
- Alcida Fernandes de Azevedo (1975 óbito): mother matches (Thereza P-0039) but father recorded (twice,
  deliberately) as "Ascendino Maria de Azevedo" ≠ José Secundino (P-0038). Father-name conflict → LEAD to reconcile.
- Joaquim Carlos (1896) + Renato (1898) baptisms: wrong-folio crops (image shows the folio before the target
  entry). RE-PULL the next folio.
- João Bohrer 1891: byte-identical to held CIV-0020; child's name still off the captured frame; "João" is a
  retrieval-agent inference → LEAD. Needs the continuation folio (page 82).
- Adelaide + Carolina twins (1899 baptism): image is a 1900 folio (records 767–777), none the twins nor children
  of Valentim × Carolina → IMAGE MISMATCH. RE-PULL.

CIV-0044 + CIV-0046 (pre-allocated for Alcida/João, not used) retired in the id-ledger. Profile P-0012 synced
(EN+PT) with the new sisters; F-0007/F-0013/F-0015 documented_children updated. Curated "What's new" milestone
added. make check green; 150 sources / 214 scans.

## 2026-09-18 — COARPE batch received and value-gated (55816018 + 39807751)

Two COARPE/TJMG records requested 2026-08-07 arrived by email. Both were read, transcribed by the retrieval agent (full receipts in research/from-retrieval/output/receipts/), and value-gated here.

**COARPE 55816018** — Lino José Ferreira Armonde × Fortunato de Oliveira Silva, ação de cobrança de dívida, Comarca do Rio Paubuna (= Rio Pomba), 5 pages, 1841–42. Underlying promissory note dated 10 Aug 1834, "Belo Monte" / Dist. do Espírito Santo, 200,000 réis at 1%/month. Reconciliation Oct 1841 (500k réis with interest; debt confessed but debtor pleaded inability); execution filed Jan 1842. Lino acted as plaintiff/creditor through attorney Marianno Dutra de Moraes. KEY FACT: Lino was commercially active in the Zona da Mata / Rio Pomba corridor 1834–42 — the same Zona da Mata corridor where Simplício (P-0016) later lived. Consistent with but not proving the natural-son hypothesis. No child named. Disposition: FAN context record but no modelled participant → NOT promoted to data layer. Facts noted in record-coverage.yaml P-0016 notes. Lino's FINDINGS profile (research layer) already updated by the retrieval agent.

**COARPE 39807751** — Mello & Armond × Matheus de Aquino Nogueira, carta de sentença, Juízo Municipal da 1ª Lei, Mar de Espanha, ~28 pages, 1863. Plaintiffs "Mello & Armond" (Rio de Janeiro commercial house) pursued a debt of 8:935,001 réis (merchandise credit 1860–62 + a bill of exchange). Judgment: 20:020,093 réis. Property attachment 23 Nov 1863 at Fazenda do Monte e Alhos (30,000 coffee plants + townhouse + senzala). The "Armond" partner is NOT individually named. Disposition: collateral commercial context with no modelled participant → NOT promoted. Facts noted in record-coverage.yaml P-0016 notes.

No data-layer entities created. Triage ledger updated. CHANGELOG updated. make check green.
