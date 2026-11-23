AUDIT: content-2027-stats. Read-only audit; no project files were changed.
Sources checked:
- site/index.html (1465 lines), site/assets/js/i18n.js, site/assets/js/main.js, README.md
- site/assets/docs/abf-2027-{az,en}.pdf (12 pages each, read with pdftotext -layout; pages 9–11 also rendered as images to read the check-mark grids)
- site/assets/docs/iabf-2026-{az,en}.pdf (the 2026 pre-event deck, 14 pages) and agro-forum-3-program.docx
- assets/img/2027/forum-2027.jpg and assets/img/panels/2026/poster.jpg
- The live BirBilet page, fetched on 2026-11-23 (HTTP 200). I read its JSON-LD and its Next.js page data.
- git history of the stats (git log -S)
Page numbers "pN" refer to the PDF page.

==================================================================
PART A — FACTS ABOUT THE IV FORUM (2027)
==================================================================

A1. CONFIRMED facts

1. Name
   - AZ: "IV Beynəlxalq Aqrar Biznes Forum". Sources: abf-2027-az p1 and p9–12; BirBilet `<title>`, JSON-LD "name" and on-page h1.
   - EN: "4th International Agro Business Forum". Sources: the creative (forum-2027.jpg) and abf-2027-en p1.
   - The site's EN translation is "IV International Agro Business Forum" (i18n.js:398, 430, 457). The official EN form is "4th …", so this should change.
   - Numbering: 2023 = I, 2024 = II, 2026 = III (the 2026 poster says "III BEYNƏLXALQ AQRAR BİZNES FORUM"), 2027 = IV.

2. Date: 18 May 2027, a Tuesday.
   - Sources: the creative ("18 may 2027"); abf-2027-az/en p7; BirBilet JSON-LD startDate "2027-05-18T09:00:00"; BirBilet visible text "18 May 2027, Ç.a" (Ç.a = Tuesday).
   - On the site: index.html:59, 128, 130, 230, 250, 277, 385.

3. Start time: 09:00, Baku time.
   - Source: BirBilet (JSON-LD and the visible "09:00").
   - The site countdown uses data-target="2027-05-18T09:00:00+04:00" (index.html:226), which matches.
   - No end time has been published. BirBilet's calendar export has 05:00–07:00Z (09:00–11:00), which looks like a default 2-hour block. Do not publish it as an end time.

4. Venue: "Radisson Hotel Baku".
   - Sources: creative; PDF p7; BirBilet location.name.
   - On the site: index.html:60, 131, 251, 278, 387.
   - BirBilet gives the address as "Park Inn Radisson, Neftçilər prospekti, Səbail rayonu, 1010, Azərbaycan" (geo 40.3715648, 49.8489538).
   - The exact property (Park Inn by Radisson vs. another Radisson in Baku) is ambiguous. Publish the venue name only, and add the street address after the organizers confirm it.

5. Organizers: Biznes TV and Türk Dünyası Tarım Birliği.
   - Sources: creative; abf-2027-az p8 "Təşkilatçılar"; EN p8 "Organizers: Biznes TV, Turkic World Agricultural Union".
   - On the site: index.html:1112–1124.
   - Spelling varies: the site uses "Birliği" (TR form) at 658 and 1121, and "Birliyi" at 580. The program docx uses "Birliyi". The EN name in the PDF is "Turkic World Agricultural Union"; the logo ring reads "Agricultural Union of the Turkic World".

6. Ticketing partner: BirBilet (birbilet.az).
   - Source: the creative ("Ticketing partner: [1]bilet.az" logo).
   - Ticket page: https://birbilet.az/az/tedbir/iv-beynelxalq-aqrar-biznes-forum.
   - BirBilet also declares an EN alternate (hreflang) at https://birbilet.az/en/tedbir/iv-beynelxalq-aqrar-biznes-forum. The EN site could link there.
   - BirBilet's footer names its operator as "BAGTECH" MMC, the same company credited as the site's builder (index.html:1323). This is context only.

7. Tickets are on sale: true as of 2026-11-23.
   - Source: BirBilet JSON-LD offer availability = InStock.
   - This confirms the site's "satışdadır" claims (index.html:128, 248, 387, 1256).

8. Ticket tier shown on BirBilet: one tier, "Standart", 100 AZN.
   - Includes "Tədbirdə iştirak hüququ" (right to attend) and "2 dəfə çay/kofe fasiləsi və Lunch" (two tea/coffee breaks and lunch).
   - This matches abf-2027-az p10 "Forum iştirakçısı … 100 azn".
   - The price is shown on BirBilet, so it is a fact today. It can change, so link to BirBilet rather than hard-coding it.
   - The page data also holds capacity 200. That is internal; do not publish it.

9. Other BirBilet details:
   - Age limit "0+".
   - Category "Konfranslar".
   - Status "EventScheduled", offline event.

10. Aim. PDF p2 and the BirBilet description say the same thing: build lasting partnerships between agribusinesses, create a new environment for corporate cooperation, integrate innovation and advanced technology into agriculture, and act as a strategic platform for global competitiveness and direct investment.
   - BirBilet says "B2B/B2C tərəfdaşlıqları"; the PDF says only "B2B". The site's about list also has "B2B və B2C" (index.html:305).
   - Defect: in the 2027 deck, page 2 says "Beynəlxalq Aqrar Biznes Forum 2026-nın əsas məqsədi" / "International Agro Business Forum 2026", in both AZ and EN. This text was copied from the 2026 deck. Do not quote the year from this page.

11. Contacts:
   - Website agrobusiness.az (PDF p12; BirBilet links to it).
   - Phone +994 99 373 52 26 (PDF p12; site index.html:1188, 1304).
   - Instagram international.agroforum (PDF p12; site :36).

A2. UNCONFIRMED (nothing published anywhere)

- Number of days. Only one date is published (PDF p7, creative, BirBilet), which implies a single day. Unlike the 2026 deck, the 2027 deck has no "days" figure.
- End time, agenda, panel topics, themes, speakers, moderators. The site already says "tezliklə" (coming soon) at index.html:265. No 2027 PDF page lists themes.
- Partners, sponsors and media partners beyond the two organizers and BirBilet. The site's placeholder is at index.html:1139–1147.
- "Expected outcomes": 12 countries and 250 participants/companies (PDF p7 "Gözlənilən nəticələr"). These are organizer targets, not facts. The 2026 deck had the same targets (12 countries, 3 days, 250); the 2026 result was 8 countries, 1 day, 280. Publish them only if labelled as expected, and preferably not at all.
- Audience. The 2027 PDF does not define an audience beyond "agribusiness entities" (p2). The audience list on the site (state bodies, investors, producers, international companies; index.html:1161) is the site's own wording.
- "Aqrar Jurnal" and "Caspian Agro Week" appear only as package benefits (p10–11). Their link to the forum is not stated. Do not present them as partners.
- Whether participants receive data. "İştirakçı məlumatlarının paylaşılması" (participant data sharing) is a benefit of the General package only (p11). This is a privacy and wording issue for legal review, not website content.

A3. What the 2027 PDF says (AZ and EN versions have the same content)

- p1: title.
- p2: aim (see A1-10).
- p3: history of past editions:
  - 2023: 28 Feb–1 Mar 2023, Baku Marriott Boulevard Hotel
  - 2024: 20–21 Feb 2024, Baku Marriott Boulevard Hotel
  - 2026: "9 oktyabr 2026", Radisson Hotel Bakı
- p4–6: stats per edition (columns: countries / companies / panels / participants / days):

  | Edition | Countries | Companies | Panels | Participants | Days |
  |---|---|---|---|---|---|
  | 2023 | 10 | 55 | 6 | 900 | 2 |
  | 2024 | 10 | 30 | 6 | 2000 | 2 |
  | 2026 | 8 | 64 | 3 | 280 | 1 ("DAY") |

- p7: 18 May 2027, Radisson Hotel Bakı; expected 12 countries and 250 participants/companies.
- p8: organizers Biznes TV and Türk Dünyası Tarım Birliyi.
- p9: forms of participation: Participant, General sponsor, Sponsor, Supporter, Official partner, Partner, Media partner.
- p10: participant tiers.
  - "Forum participant": attendance and 2 tea/coffee breaks plus lunch.
  - "Premium participation package": the same, plus a 2-page interview in Aqrar Jurnal.
  - Prices: AZ "100 azn / 1850 azn"; EN "$100 / $1850".
- p11: sponsorship packages (Supporter / Sponsorship / General Sponsorship):
  - Quota: 3 / 5 / 7 people.
  - All three tiers: attend the forum; promo video on social media; logo on print materials, posters and the main screen; single-page ad in Aqrar Jurnal; panel speaker.
  - Sponsorship and General only: company video on the main screen; exclusive reels filmed during the forum; guest on a Biznes TV show; presentation table at the forum.
  - General only: 2-page interview in Aqrar Jurnal; live interview at Caspian Agro Week plus 2 reels; opening speech; participant data sharing.
  - Prices: AZ "2 000 / 5 000 / 10 000 AZN"; EN "$2 000 / $5 000 / $10 000".
- p12: contacts.

Currency defect. The AZ deck prices everything in AZN and the EN deck uses the same numbers in USD (p10–11). BirBilet's 100 AZN matches the AZ deck, so the USD figures are most likely wrong. The site serves the EN deck to EN visitors (index.html:1182, data-pdf-en), so EN visitors currently see $ prices. Do not publish any PDF package price on the site.

A4. 2027 claims on the site and their status

| Claim | Location | Status |
|---|---|---|
| Date and venue badge | :59–60 | CONFIRMED |
| Slide | :126–131 | CONFIRMED ("IV Forum", 18 May 2027, Radisson, tickets on sale) |
| Countdown | :226 | CONFIRMED (09:00 +04:00) |
| Ticket promo | :246–251, :273–279 | CONFIRMED |
| "Rəsmi bilet tərəfdaşı" (official ticketing partner) | :248, 259, 1261 | CONFIRMED (creative says "Ticketing partner") |
| News card | :385 | Date "18 May 2027" is the event date shown as the news date (minor) |
| Organizers | :1112–1124 | CONFIRMED |
| CTA | :1256 | CONFIRMED |
| Copyright "© 2023–2026" | :1313 | Fine as is; may be updated |

==================================================================
PART B — STATISTICS RECONCILIATION
==================================================================

B1. Every numeric claim on the site (index.html)

Aggregate claims:
- :217 "2 — Beynəlxalq forum" (EN "International editions", i18n.js:49). Present since the first commit (2938c56, 2026-07-08).
- :218 "10+ — İştirakçı ölkə" (participating countries).
- :219 "85+ — Yerli & xarici şirkət" (local and foreign companies).
- :220 "3K+ — Peşəkar ziyarətçi" (professional visitors). Commit 56964ae (2026-07-16) changed "1200+" to "3K+".
- :1164–1166 sponsorship block repeats the hero: "3K+ peşəkar ziyarətçi", "85+ yerli & xarici şirkət", "10+ iştirakçı ölkə" (commit 5169dd1, 2026-07-20).
- :312 about badge "2023–2026 Bakı Forumları"; :428 "2023-cü ildən bu yana" (since 2023); :1313 "© 2023–2026". These are fine.
- :301–302 about text: organizers given as KTN/KOBİA partnership with KOBSKA and Agro TV. That was the 2023/2024 set-up and does not describe 2026 (ATİB, Biznes TV, Agriconnect) or 2027 (Biznes TV, TDTB). This is outdated text for the new About page, not a number.

2026:
- :158, :394, :437, :478 "8–9 Oktyabr 2026"
- :489 "8–9 oktyabr 2026 … 8 ölkədən … 3 panel"
- :501 "2 Forum günü" (forum days)
- :502 "8 ölkə" (countries)
- :503 "64 şirkət" (companies)
- :504 "280 Ziyarətçi" (visitors)
- :396 and :439 "8 ölkə, 64 … şirkət, 280 ziyarətçi; … 3 panel"
- :513 "08.10.2026" (opening)
- :517 and :573 "8 ölkədən" (from 8 countries)
- :523 "3 sessiya"; :524 and :535 "08–09.10.2026"
- :539 "64 … şirkət"
- :558 "3 panel"
- :1346 "9 Oktyabr 2026" (program modal)
- :1352–1428 agenda times 09:00–17:00, with the opening at 10:00

2024:
- :176 and :405 "30-a yaxın şirkət, 3 panel" ("nearly 30 companies"; EN i18n.js:36 "nearly 30")
- :179 "3 panel · 30+ şirkət"
- :451 "30-a yaxın … 3 panel"
- :724 "30-a yaxın … 3 panel"
- :729 "2 Forum günü"
- :730 "30+ Sərgi iştirakçısı" (exhibitors)
- :731 "900+ Ziyarətçi". Commit 6d7dcbb (2026-07-16) added this in place of "3 Panel müzakirəsi"; no source is cited.
- :732 "10 Fəxri açılış spikeri" (honorary opening speakers). This matches the 10 names at :745 and :859–868.
- :752 "3 sessiya"; :780 "3 panel" (three panels are documented at :788–840)

2023:
- :194 and :414 "10 ölkə, 55 … şirkət, 900-dən çox peşəkar ziyarətçi" (10 countries, 55 companies, 900+ professional visitors)
- :463 "10 ölkə, 55 şirkət, 900-dən çox ziyarətçi … 6 seminar və panel"
- :895–898 ribbon "10 / 55 / 6 Seminar & panel / 900+ Peşəkar ziyarətçi"
- :946 "5 seminar". Only 5 seminars are documented (:954–1039). The "strategic panel" row at :921–922 has the same speakers as Seminar 1 (:959–967), so it looks like the same session rather than a sixth.

2027:
- 18 May 2027 and 09:00 (see A4). The site publishes no 2027 statistics, which is correct.

Stale and untranslated text in i18n.js:
- Dead keys with obsolete 2026 dates: i18n.js:73, 90, 92–94 and 101 use "8–10 Oktyabr 2026". Lines 72, 97, 100, 107 and 332 hold other 2026 pre-event keys. None of these strings are on the page now.
- The 2026 texts at index.html:439 and :489 have no i18n entries, so their numbers and wording stay in AZ on the EN and TR pages.
- Numbers inside `<b>` tags are not translated; they appear identically in all languages.

B2. Numeric claims in the PDFs

abf-2027 (az/en):
- p3: dates for 2023, 2024 and 2026, with 2026 given as 9 Oct.
- p4: 2023 = 10/55/6/900/2.
- p5: 2024 = 10/30/6/2000/2.
- p6: 2026 = 8/64/3/280/1.
- p7: 2027 expected 12 countries and 250 participants/companies.
- p10–11: prices and quotas 3/5/7.

iabf-2026 deck (pre-event, Sept 2026):
- Repeats 2023 = 10/55/6/900 and 2024 = 10/30/6/2000.
- 2026 forum given as "October 9".
- 2026 expected: 12 countries, 3 days, 250 participants/companies.
- Side events: 8 Oct "meeting with relevant institutions" and 10 Oct "regional visit".
- Lists 12 countries invited: AZ, TR, UZ, KZ, KG, TM, CN, ID, RU, BY, IR, IL.

Other 2026 sources:
- 2026 poster (assets/img/panels/2026/poster.jpg): "9 OKTYABR 2026, Radisson Hotel Bakı".
- agro-forum-3-program.docx: "9 oktyabr 2026", agenda 09:00–17:00.

B3. Contradiction table

| # | Claim on the site | Conflicts with | Notes |
|---|---|---|---|
| 1 | "2 Beynəlxalq forum" (:217) | 3 forums held (2023, 2024, 2026; :431–466; PDF p3), IV upcoming. 2023 is called "İlk beynəlxalq forum" (:462), so every edition counts as international. | Stale since 2938c56. Must change. |
| 2 | "3K+ peşəkar ziyarətçi" (:220, :1164) | Site per-year: 900+ (:898) + 900+ (:731) + 280 (:504) = about 2,080. PDF: 900 + 2000 + 280 = 3,180. | "3K+" was set in July 2026, before the 2026 forum. It equals 900 + 2000 = 2,900 (2023 + 2024 PDF numbers), rounded. It is true only if the PDF's 2024 figure of 2000 is used, and then it contradicts the site's own 2024 ribbon. The PDF says "participants", not "professional visitors". |
| 3 | "85+ şirkət" (:219, :1165) | 55 + 30 = 85 covers 2023 and 2024 only; 2026 adds 64 (a sum of 149). | The sum is not unique companies: Ernak, Mars Agro, AGV Technic, Ünlü, Daze, Topraq and others appear in both 2023 and 2024 (:981/815, :998/833, :1033/819, :1035/817, :1036/818, :1019/837). A cumulative unique-company count can't be backed up. |
| 4 | "10+ iştirakçı ölkə" (:218, :1166) | No edition had more than 10 (10 / 10 / 8). No cumulative list of distinct countries exists; the 2026 list of 12 was invited countries, not attendees. | "+" has no source. |
| 5 | 2024 "900+ Ziyarətçi" (:731) | Both organizer decks give 2024 = 2000 participants (abf-2027 p5; iabf-2026). | The site figure has no source (6d7dcbb) and may have been copied from 2023. |
| 6 | 2024 "30+" (:179, :730) | "30-a yaxın" / "nearly 30" (:176, :405, :451, :724; i18n.js:36, 163). PDF p5 says 30. | "30+" and "nearly 30" contradict each other. |
| 7 | 2024 "3 panel" (:176, :179, :451, :724, :752, :780) | PDF p5 says 6 panels. | The site documents exactly 3 panels with posters. |
| 8 | 2026 "8–9 Oktyabr" (:158, :394, :437, :478, :489) and "2 Forum günü" (:501) | "9 Oktyabr 2026" in the program modal (:1346), the poster, the program docx, abf-2027 p3 ("9 oktyabr") and p6 ("1 DAY"), and the iabf-2026 deck. | 8 Oct and 10 Oct were side events (institution meeting, regional visit). The forum itself was 9 Oct. |
| 9 | 2026 opening "08.10.2026" (:513); panels "08–09.10.2026" (:524, :535) | Program: opening at 10:00 and panels 11:00–15:30 on 9 Oct (:1346–1424; docx). | Same issue as row 8. |
| 10 | 2023 "6 seminar & panel" (:463, :897) | "5 seminar" (:946); only 5 documented sessions. The "strategic panel" (:921) duplicates Seminar 1. | PDF p4 also says 6. Either document the sixth session or reword. |
| 11 | 2023 "900-dən çox peşəkar ziyarətçi" / "900+" (:194, :414, :463, :898) | PDF p4: "900 participants". | Minor: "more than" and "professional visitors" go beyond the source. |
| 12 | "280 ziyarətçi" (visitors) for 2026 (:396, :439, :504) | PDF p6: 280 "İŞTİRAKÇI / PARTICIPANTS". | Label mismatch only. |
| 13 | 2027 PDF prices: AZN (AZ) vs $ (EN) for the same numbers (p10–11) | BirBilet: 100 AZN. | Do not publish PDF prices. Ask the organizers to fix the EN deck. |
| 14 | 2027 PDF p2 says "Forum 2026" | 2027 deck | Copy error in the source document. |
| 15 | EN name "IV International …" (i18n.js:398) | Creative and EN PDF: "4th International Agro Business Forum". | |

B4. Recommended per-year numbers (to go into the per-forum data files)

Label the people count "participants" everywhere (AZ "iştirakçı", TR "katılımcı"), because that is the source's term. Drop "professional visitors". Store a source reference with each number.

2023 (I):
- Dates: 28 Feb–1 Mar 2023, 2 days.
- Venue: Baku Marriott Boulevard Hotel.
- Countries 10; companies 55.
- Sessions 6. Either show 6 sessions or say "5 seminars + opening/strategic panel"; the current text has a 6-vs-5 mismatch.
- Participants 900. "900+" is acceptable only if the organizers confirm it.
- Source: abf-2027 p3–4; site :890–898.

2024 (II):
- Dates: 20–21 Feb 2024, 2 days.
- Venue: Baku Marriott Boulevard Hotel (PDF p3; :714).
- Countries 10 (PDF p5). The site doesn't state this yet.
- Companies 30. Use "30", or "about 30" to match "30-a yaxın"; never "30+".
- Panels: use 3 (documented on the site with posters) and get organizer confirmation of the PDF's "6".
- Participants: 2000 is the only documented figure (two separate organizer decks). Replace the unsourced "900+". If the organizers don't confirm 2000, leave the 2024 participant count out rather than show 900+.
- Honorary opening speakers 10 (documented).

2026 (III):
- Date: 9 Oct 2026, 1 forum day.
- Venue: Radisson Hotel Baku.
- Organizers: ATİB, Biznes TV, Agriconnect (poster).
- Countries 8; companies 64; panels 3 plus the official opening; participants 280.
- If wanted, mention side events separately: 8 Oct institutional meeting and 10 Oct regional visit. These are announced in the pre-event deck only; whether they took place is UNCONFIRMED.
- Fix every "8–9 Oktyabr", "2 Forum günü" and "08.10.2026" (see row 8).

2027 (IV):
- Facts to publish: 18 May 2027, Tuesday, 09:00 start, Radisson Hotel Baku, organizers Biznes TV + Türk Dünyası Tarım Birliyi, ticketing partner BirBilet, ticket link.
- No statistics. Do not show the 12 / 250 targets, or show them only as "expected" (organizer target).
- Leave program, speakers, themes and partners as "coming soon".

B5. Aggregate claims

Drop or reword all of these:
- "2 Beynəlxalq forum" → "3 forums held (2023, 2024, 2026)", or "4th edition — 2027".
- "10+ iştirakçı ölkə" → drop. If needed, use "up to 10 countries per edition", or state the per-year figures. There is no source for a cumulative distinct-country count.
- "85+ yerli & xarici şirkət" → drop. It is a 2023+2024 sum that leaves out 2026 and double-counts repeat exhibitors. If an aggregate is required, use "149 company participations across 3 forums" (55 + 30 + 64), labelled as participations, not companies.
- "3K+ peşəkar ziyarətçi" → keep "3,000+ participants across 3 forums" only if the 2024 = 2000 figure is adopted (900 + 2000 + 280 = 3,180). If the 2024 figure is dropped, use "2,000+" or remove the claim.
- The sponsorship block (:1163–1167) must use the same set as the hero. Better still, derive both from the per-forum data files, so totals are computed (sum of `participants`, count of editions) instead of typed by hand.

Data-model suggestion for the per-forum files. Each edition gets: number, year, dates, days, venue, organizers, countries, companies, sessions (each with a type), participants, and a source per field (for example "abf-2027 p5"). Aggregates are computed at build or render time, so the hero can't drift from the per-year pages again.

Working files (scratch, not in the project):
- /private/tmp/claude-501/-Users-ibrahim-Desktop-projects-agroforum/e4205d32-2982-408a-8ebb-efd1dce77ceb/scratchpad/bb/page.html (BirBilet snapshot)
- /private/tmp/claude-501/-Users-ibrahim-Desktop-projects-agroforum/e4205d32-2982-408a-8ebb-efd1dce77ceb/scratchpad/bb/page.html.flight.txt (decoded page data)
- /private/tmp/claude-501/-Users-ibrahim-Desktop-projects-agroforum/e4205d32-2982-408a-8ebb-efd1dce77ceb/scratchpad/en-09.png, en-10.png, en-11.png and az-11.png (rendered PDF pages)