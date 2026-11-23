AUDIT: content-2026 (III International Agro Business Forum). This was read-only; no project files were changed.
Paths are relative to /Users/ibrahim/Desktop/projects/agroforum. "idx" means site/index.html at HEAD (012e71e), "i18n" means site/assets/js/i18n.js, and "old" means `git show 14ec959:site/index.html`.

======================================================================
0. CONFLICTS TO RESOLVE BEFORE WRITING data/forums/2026
======================================================================
1. **Dates.** The site says 8–9 Oct 2026 in idx:158, 394, 437, 478, 489 and 524, and i18n:15. It shows "2 Forum günü" (two forum days) at idx:501 and dates the opening "08.10.2026" at idx:513. Every primary source says the forum day was 9 October 2026, and the opening ran 10:00–11:00 that day:
   - the program docx (assets/docs/agro-forum-3-program.docx, line 2: "9 oktyabr 2026")
   - the program modal (idx:1346, "9 Oktyabr 2026 · Radisson Hotel, Bakı")
   - poster.jpg ("9 OKTYABR 2026")
   - every reel overlay ("9 oktyabr")
   - both 2026 PDFs ("9 oktyabr 2026" / "October 9 2026")
   The PDFs also planned side events: a meeting with institutions on 8 Oct and a regional trip on 10 Oct, and expected 3 days. Before the forum the site said "8–10 Oktyabr 2026" (git 1a81f6e). Recommendation: the main forum day is 9 Oct; confirm with the client whether "8–9" should stay. If 9 Oct only, these are wrong: the opening row date "08.10.2026" (idx:513), the panels row "08–09.10.2026" (idx:524; all 3 panels were on 9 Oct) and the "2 days" stat (idx:501).
2. **Statistics.** The site gives 8 countries, 64 companies and 280 visitors (idx:396, 439, 489, 502–504, 517, 539). No file in the repo backs these up; they first appear in commit 418fc8c. The pre-event PDFs had "expected outcomes" of 12 countries, 3 days and 250 participants/companies.
3. **Panel 2 poster.** The site shows assets/img/panels/2026/panel2.jpg (idx:605–606). That file is not the panel poster: it is a single-speaker card for "Ramazan Karaşahin — Aqromarket Servis-in rəhbəri", 800x1000. The real full Panel 2 poster (moderator plus 4 speakers) is the stray file assets/img/panels/2026/panel2.jpg.jpeg (1280x1600). A teammate uploaded it in c276ab5 on 2026-11-23, and nothing references it. Use it, renamed, as the Panel 2 poster.
4. **Forum name variants.**
   - "3-cü Beynəlxalq Aqro Biznes Forum" (idx:489)
   - "3-cü Beynəlxalq Aqrar Biznes Forum" (docx)
   - "III BEYNƏLXALQ AQRO BİZNES FORUM" (2026 AZ PDF and the stage branding in the photos)
   - "III BEYNƏLXALQ AQRAR BİZNES FORUM" (poster.jpg)
   - "3rd International Agro Business Forum" (banner.jpg, reel overlays, alt text at idx:149 and 434)
   - The 2027 site uses "Aqrar".
5. **Organizer naming and Doğan Başaran's role.** The site writes "Agriconnect Türkiye" (idx:439, 489) and "Agriconnect" (marquee idx:652); the PDF writes "AgriConnect". The site gives Doğan Başaran as "Türk Dünyası Tarım Birliyi-nin sədri" (chair of TDTB; idx:580, 1366, docx). His reel overlay instead says "AGRICONNECT TÜRKİYƏNİN TƏSİSÇİSİ" (founder of Agriconnect Türkiye; reel-dogan.jpg).
6. **Possible missing supporter, FAYTON (low confidence).** A "FAYTON" logo appears under Dəstəkçilər (supporters) on the stage partner screen in gallery g01.jpg and the backdrop in g25.jpg. It is not on the site now and never was (`git log -S FAYTON` finds nothing). The images are low resolution, so confirm with the client.

======================================================================
1. CORE FACTS AS THE SITE STATES THEM
======================================================================
- **Edition and number:** "Üçüncü buraxılış" (third edition; idx:438) and "3-cü …" (idx:489). The page's own heading is "International Agro Business Forum 2026" (idx:488).
- **Venue:** Radisson Hotel, Bakı (idx:159, 437, 478, 489, 1346). The podium in the photos reads "Radisson BAKU".
- **Dates:** see conflict 0.1.
- **Organizers:** "ATİB, Biznes TV və Agriconnect Türkiye-nin təşkilatçılığı ilə" (organized by ATİB, Biznes TV and Agriconnect Türkiye; idx:439, 489).
- **Description (idx:489):** "3-cü Beynəlxalq Aqro Biznes Forum 8–9 oktyabr 2026-cı il tarixlərində Bakıda, Radisson Hotel-də ATİB, Biznes TV və Agriconnect Türkiye-nin təşkilatçılığı ilə keçirilib. Tədbirdə 8 ölkədən aqrar sektor nümayəndələri, şirkətlər və rəsmi qurumların təmsilçiləri iştirak ediblər. Forum çərçivəsində rəsmi açılış mərasimi, 3 panel müzakirəsi və B2B görüşləri təşkil olunub."
- **Short blurbs:**
  - Edition card (idx:439): "ATİB, Biznes TV və Agriconnect Türkiye-nin təşkilatçılığı ilə; 8 ölkə, 64 yerli və xarici şirkət, 280 ziyarətçi. Rəsmi açılış, 3 panel müzakirəsi və B2B görüşləri."
  - News card (idx:391–399): tag "Xəbər", date "8–9 Oktyabr 2026", body "8 ölkə, 64 yerli və xarici şirkət, 280 ziyarətçi; rəsmi açılış, 3 panel müzakirəsi və B2B görüşləri.", image 2026/gallery/g01.jpg.
  - Hero slide 2 (idx:145–167): tag "2026 · Retrospektiv", h2 "International Agro Business Forum 2026", p "Aqrar sahədə beynəlxalq əməkdaşlığın, innovasiyanın və investisiyanın Bakıda bir araya gəldiyi əsas platforma.", CTA "2026-ya bax" linking to #f2026. Image: 2026/banner.jpg on desktop; on mobile (≤640px) it shows 2023/img3.jpg (idx:148), which is a 2023 photo.
- **Year divider (idx:472–480):** label "Buraxılış", year "2026", meta "8–9 Oktyabr 2026 · Radisson Hotel, Bakı".
- **Statistics ribbon (idx:499–506):** 2 "Forum günü" (501), 8 "İştirakçı ölkə" (502), 64 "Yerli & xarici şirkət" (503), 280 "Ziyarətçi" (504).
- **Event rows (idx:508–542):**
  - "Xəbər / Açılış / 08.10.2026": "Rəsmi açılış mərasimi", "8 ölkədən dövlət, beynəlxalq təşkilat və sahə nümayəndələri" (509–519)
  - "Panel / 3 sessiya / 08–09.10.2026": "Üç istiqamətdə panel müzakirələri", followed by the three panel themes (520–530)
  - "Sərgi / B2B / 08–09.10.2026": "Şəbəkələşmə və sərgi imkanları", "64 yerli və xarici şirkətin iştirakı ilə B2B görüşləri təşkil olundu." (531–541)
- **Program CTA (idx:544–553):** "Forum proqramı", "Forum günü — tam cədvəl, panellər və spikerlər.", button #openProgram "Forum proqramına bax". Logic is in main.js:584–631.
- **Materials heading (idx:555–559):** "Materiallar / Açılış və panel müzakirələri / Rəsmi açılış və 3 panelin posterləri…".
- **Site-wide strings that will go stale with the restructure:**
  - Home ribbon "2 Beynəlxalq forum", 10+, 85+, 3K+ (idx:217–220). These omit 2026: 85 is roughly 55+30, and 3K roughly 900+2000.
  - Sponsorship stats repeat 3K+/85+/10+ (idx:1164–1166).
  - About badge "2023–2026" (idx:312).
  - The About text names the 2023/2024 organizers KOBSKA and Agro TV (idx:302), not the 2026 organizers.
  - meta description (idx:7) and footer © 2023–2026 (idx:1313).
  - Footer link "2026 forumu" pointing to #f2026 (idx:1285).
  - README.md:83–88 still describes 2026 as lorem placeholders, which is out of date.

======================================================================
2. ORGANIZERS AND PARTNERS BY ROLE
======================================================================
The roles come from old:445–620 (section #partners in 14ec959, "Tərəfdaşlar · 2026" / "Təşkilatçılar və tərəfdaşlar", intro "Forum dövlət qurumları, beynəlxalq təşkilatlar və sahə assosiasiyalarının birgə dəstəyi ilə keçirilir."). Format: name | logo | link | subtitle.

**Təşkilatçılar (organizers), old:455**
- ATİB | sponsors/atib.png | https://atib.az/ | "Azərbaycan Türkiyə İş Adamları Birliyi" (old:460)
- Biznes TV | sponsors/biznes-tv.png | https://biznestv.az/
- Agriconnect | sponsors/agriconnect.png | https://www.agriconnect.com/ | "Aqrobiznes platforması" (old:469)

**Baş sponsor (main sponsor), old:476**
- Ziraat Bank | sponsors/ziraat.png?v=2 | https://www.ziraatbank.az/ (the logo reads "Ziraat Bank Azərbaycan")

**Rəsmi tərəfdaş (official partner), old:487**
- Aqrar İnnovasiya Mərkəzi | sponsors/agrar-innovasiya.png | http://aim.gov.az/az | "Kənd Təsərrüfatı Nazirliyi" (old:492)

**Tərəfdaşlar (partners), old:499**
- Aqrar Sığorta Fondu | aqrar-sigorta.png | https://asf.gov.az/
- ASK | ask.png | https://ask.org.az/ | "Azərbaycan Sahibkarlar Konfederasiyası"
- AMCHAM | amcham.png | https://amcham.az/ | "American Chamber of Commerce"
- Türk Dünyası Tarım Birliği | turkdunya.png (class is-round) | https://www.tdtb.com.tr/ | "Agricultural Union of Turkic States"
- Fayda | fayda.png | no link | "İş Adamları Platforması"

**Sponsorlar (sponsors), old:530**
- ELBA | elba.png | no link | "Torpağınızın qoruyucusu"
- Agro Union | agro-union.png | https://agrounion.az/
- Aqromarket | aqromarket.png | https://agromarket.az/ | "Aqromarket Servis MMC"

**Dəstəkçilər (supporters), old:551**
- Moon Group | moongroup.png | https://moongroup.az/
- Agro Lid | agrolid.png | no link
- Zirvə Agro | zirva-agro.png | https://www.zirveagro.az/
- matrixpro | matrixpro.png | https://matrixpro.shop/
- Farmwell | farmwell.png | https://farmwell-advisory.com/ | "Agriculture Consultancy"
- Royaltech | royaltech.png | https://royaltech.net/ | "Technology for Agriculture"
- AKY Technology | aky.png | https://www.akytechnology.com/en/
- Sezer | sezer.png | https://www.sezermac.com/

**Bilet tərəfdaşı (ticket partner), old:592**
- BirBilet | logo/birbilet-logo.png | https://birbilet.az/az/ | "Bilet satışı". The old 2026 event page was https://birbilet.az/az/tedbir/beynelxalq-aqro-biznes-forum-2026 (old:62).

**Media tərəfdaşları (media partners), old:604**
- Biznes TV, also listed as organizer (biznes-tv.png)
- arb24 | arb24.png | https://arb24.az/
- Trend | trend.png | https://www.trend.az/ | "Trend News Agency"
- SeraHaber | serahaber.png | no link
- KY Agro Media | ky.png | no link

**Current HEAD.** idx:644–703 holds a role-less marquee titled "Tərəfdaşlar · 2026 / Təşkilatçılar, sponsorlar və tərəfdaşlar". It has 26 unique chips (650–675), duplicated for the loop with aria-hidden (676–701). They follow the same order as above, with Biznes TV listed once. The BirBilet chip links to the generic birbilet.az/az/. Fayda, ELBA, Agro Lid, SeraHaber and KY Agro Media are non-link <div>s.

**Cross-check against primary assets.**
- poster.jpg footer: Təşkilatçılar ATİB, Biznes TV, Agriconnect. Rəsmi tərəfdaş Aqrar İnnovasiya Mərkəzi. Tərəfdaşlar AMCHAM, TDTB. Baş sponsor Ziraat Bank. Sponsorlar Agro Union, ELBA, Aqromarket. Dəstəkçilər Royaltech, AKY, Sezer, Agro Lid. This is an earlier, shorter list.
- Panel posters (acilis/panel1/panel3/panel2.jpg.jpeg) footer: Tərəfdaşlar ASK, AMCHAM, TDTB. Sponsorlar Agro Union, ELBA, Aqromarket. Dəstəkçilər Moon Group, Zirvə Agro (green round logo), Agro Lid, matrixpro, Royaltech, Farmwell, Sezer, AKY.
- Stage screen in g01/g25: matches the site plus "FAYTON" under Dəstəkçilər, and shows Aqrar Sığorta Fondu and Fayda under Tərəfdaşlar.
- PDF iabf-2026-az: Organizers "Azərbaycan–Türkiyə İş Adamları Birliyi, AgriConnect, Biznes TV"; Rəsmi tərəfdaşlar "Aqrar İnnovasiya Mərkəzi"; Tərəfdaş "Türk Dünyası Tarım Birliyi". This is pre-event.

======================================================================
3. PANELS (idx:560–642) AND PROGRAM MODAL (idx:1340–1432)
======================================================================
Modal header: "Forum proqramı", date "9 Oktyabr 2026 · Radisson Hotel, Bakı" (1346). The agenda matches the docx exactly in structure and times.

**09:00–10:00 (1352–1353)** Qeydiyyat, qonaqların məkana gəlişi, çay-kofe ikramı.

**10:00–11:00 Rəsmi açılış mərasimi (1357–1370)**
Panel card: idx:566–585, poster acilis.jpg, h4 "Rəsmi açılış mərasimi", sub "8 ölkədən dövlət, beynəlxalq təşkilat və sahə nümayəndələri".
Speakers in order (card lines 575–582, modal 1361–1368):
1. Nigar Ələsgərova — Layihə rəhbəri, Biznes TV-nin Baş direktoru ("Açılış nitqi", the opening speech)
2. Mürsəl Rüstəmov — ATİB İdarə Heyətinin sədri. The card has a trailing space at 576.
3. Prof. Dr. Birol Akgün — Türkiyənin Azərbaycanda Fövqəladə və Səlahiyyətli səfiri. The card at 577 reads "Prof.Dr" and misspells "Fövqaladə"; the docx has the same typo.
4. Yalçın Camalov — Aqrar Kredit və İnkişaf Agentliyinin sədri
5. Anar Cəfərov — Aqrar İnnovasiya Mərkəzinin rəhbəri
6. Doğan Başaran — Türk Dünyası Tarım Birliyinin sədri. The card at 580 writes "Birliyi-nin".
7. Dr. Selçuk Demir — "Ziraat Bank Azərbaycan" ASC İdarə Heyətinin sədri
8. Zaur Kərimov — AmCham Azerbaijan İcraçı direktoru
Then: "Sponsor və tərəfdaşların mükafatlandırılması" (awarding of sponsors and partners; 1370).

**11:00–12:00, 1-ci Panel: "Aqrar sahədə dövlət dəstəyi və maliyyə imkanlarına çıxış" (card 587–602 with panel1.jpg; modal 1374–1387)**
Moderator: Hikmət Məmmədov — Biznes TV İdarə Heyətinin sədri.
Speakers:
- Anar Cəfərov — Aqrar İnnovasiya Mərkəzinin rəhbəri
- Murad Abdullayev — Azərbaycan Biznesinin İnkişafı Fondunun İdarə Heyəti sədrinin müavini
- Elnur Musayev — Aqrar Kredit və İnkişaf Agentliyinin sədr müavini
- Elxan Mikayılov — AmCham Azerbaijan Qida və Kənd Təsərrüfatı İşçi Qrupunun sədri

**12:00–13:00, 2-ci Panel: "Aqrar istehsal vasitələri ilə təminat" (card 604–619 with panel2.jpg, see conflict 0.3; modal 1389–1404)**
Subtitle: "Toxum, su, gübrə, yem, baytarlıq, pestisid, aqrar texnika" (1394).
Moderator: Sakit Səmədov — Fayda İş Adamları Platformasının rəhbəri.
Speakers and topics (topics appear only in the modal, as span.t):
- Hakan Özbek — "Elba Chem" QSC direktoru: "Rəqabət sahədən əvvəl başlayır: gübrə təchizatı və regionda istehsal imkanı"
- Ramazan Karaşahin — "Aqromarket Servis" rəhbəri: "Azərbaycanda Pivot suvarma sistemləri"
- Ramil Məmmədov — Agro Dairy Qrupu, Bitkiçilik Bölməsi üzrə İdarəedici Direktor: "Dəqiq əkinçilik"
- Mansur Məhsulov — "Zirvə Agro" MMC direktoru: "Toxum, gübrə, pestisid"
Then: "Dəstəkçilərin mükafatlandırılması" (awarding of supporters; 1402). In the docx this line sits under the Panel 2 heading.

**13:00–14:30 (1407–1408)** Nahar fasiləsi.

**14:30–15:30, 3-cü Panel: "Aqrar sahədə daxili və xarici bazarlara çıxışın asanlaşdırılması" (card 621–636 with panel3.jpg; modal 1411–1424)**
Moderator: Ziya Hacılı — Azərbaycan Sahibkarlar Konfederasiyasının (ASK) Baş katibi. The card at 628 shortens this to "ASK Baş katibi".
Speakers:
- Vidadi Məmmədov — "Agro Union" MMC direktoru: "İstehsalçıdan istehlakçıya birbaşa çıxış mexanizmlərinin inkişafı". The docx wording is "Kənd təsərrüfatı istehsalçılarından istehlakçılara birbaşa çıxış mexanizmlərinin inkişafi".
- Kağan Hişim — Sezer Tarım və Sağım Teknolojileri yöneticisi: "Azərbaycan–Türkiyə iş birliyi ilə qida təhlükəsizliyi üçün ortaq istehsal modeli". The docx has this in Turkish: "Azerbeycan - Türkiye iş birliği ile gıda güvenliği için ortak üretim modeli". The card at 631 keeps the Turkish "Sezer tarım ve sağım teknolojileri yöneticisi".
- Younus Sandeela — Farmwell CEO: "Farmers' Cooperatives: A Pathway to Stronger Market Access for Farmers" (English in the source)
- Ülvi Ocaqlı — "Sara Logistics" rəhbəri: "Aqrar sahədə bazarlara çıxış: müasir logistika və tədarük zənciri həlləri"

**15:30–17:00 (1427–1428)** Çay-kofe fasiləsi, B2B görüşlər.

Panel slider arrows are at idx:562 and 640. Lightbox and slider logic is in main.js:135–200; the search index takes .panel-slide and .docrow blocks from the DOM (main.js:236).

======================================================================
4. DOCUMENTS (site/assets/docs)
======================================================================
- **agro-forum-3-program.docx** (100 KB, dated Oct 8). This is the final program, titled "3-cü Beynəlxalq Aqrar Biznes Forum / 9 oktyabr 2026 / TƏDBİRİN PROQRAMI". Its content is identical to the modal above, including speaker numbering "Çıxış 1–7" and topics. It has never been linked from HTML (`git log -S` finds nothing).
- **iabf-2026-az.pdf** (14 pages, title "ABF AZ"). This is a pre-event sponsor deck: "III BEYNƏLXALQ AQRO BİZNES FORUM".
  - Goal statement on B2B partnerships, innovation and investment.
  - History slide: 2023 = 10 countries / 55 companies / 6 panels / 900 participants; 2024 = 10 / 30 / 6 / 2000. Venue for both years is Baku Marriott Boulevard.
  - "9 oktyabr 2026, Radisson Hotel Bakı".
  - Expected outcomes: 12 countries, 3 days, 250 participants/companies.
  - Organizers and partners as in section 2.
  - 12 countries: Azərbaycan, Türkiyə, Özbəkistan, Qazaxıstan, Qırğızıstan, Türkmənistan, Çin, İndoneziya, Rusiya, Belarusiya, İran, İsrail.
  - Participation tiers. Tickets: Standart 100, Biznes 150, Premium 200 AZN. Packages: Dəstəkçi 1 000, Sponsorluq 5 000, Baş Sponsorluq 10 000 AZN.
  - Side events: 8 Oct meeting with institutions, 10 Oct regional trip.
  - Contacts: https://agrobusiness.az, international.agroforum, 994 99 373 52 26.
- **iabf-2026-en.pdf** (14 pages). The same deck in English, with differences: ticket tiers are Business $200 and Premium $2,000 (adds airport transfer and hotel), and packages are $1,000 / $5,000 / $10,000.
  - Both PDFs were linked from the "Forum haqqında (PDF)" button (old:660). Commit 652bd4d switched that button to abf-2027 (idx:1182), so they are now unreferenced.
  - Their prices and expected figures are pre-event commercial content. Do not present them as archive facts.

======================================================================
5. IMAGES
======================================================================
**Posters (assets/img/panels/2026, all 800x1000 except one)**
- poster.jpg (idx:493–494, aside next to the description): "III BEYNƏLXALQ AQRAR BİZNES FORUM · 9 OKTYABR 2026 · Radisson Hotel Bakı" with the early partner block.
- acilis.jpg (568): "Rəsmi açılış mərasimi" with the 8 speakers.
- panel1.jpg (589): Panel 1, moderator plus 4 speakers.
- panel2.jpg (606): actually a one-speaker card for Ramazan Karaşahin (wrong asset).
- panel3.jpg (623): Panel 3, moderator plus 4 speakers.
- panel2.jpg.jpeg (1280x1600): the correct Panel 2 poster, unreferenced.
- The CSS keeps a 4:5 aspect for these (style.css:414).

**Other 2026 images (assets/img/2026)**
- banner.jpg (1700x961): an aerial field with the white "3rd INTERNATIONAL AGRO BUSINESS FORUM" logo baked in. Used at idx:149 (hero) and idx:434 (edition card).
- teaser2.jpg and teaser3.jpg: generic logo cards on white and on green. They are unreferenced since 418fc8c and were the pre-event teaser.

**Gallery (assets/img/2026/gallery)**
There are 26 photos, g01–g28; g15 and g19 are absent. Their markup is idx:1207–1232. Every one has alt "2026 forum" and caption "2026 · Forum".
- g01 (1040x847): children's choir on stage. The partner screen behind shows the full role-grouped logo wall, including FAYTON, and the Radisson podium.
- g02: panelist on stage, green panel box with no legible text.
- g03: panelist. The box reads "III BEYNƏLXALQ AQRO BİZNES FORUM" with a "Moderator" card. **III branding.**
- g04: panelist gesturing. Box reads "III BEYNƏLXALQ AQRO BİZNES FORUM". **III branding.**
- g05: two panelists, no legible branding.
- g06: panelist; small "III BEYNƏLXALQ AQRO BİZNES FORUM" at the frame edge. **III branding, partial.**
- g07: wide shot of the hall with the audience standing.
- g08: front-row guests seated.
- g09: female speaker at the Radisson Baku podium.
- g10, g11, g12, g13, g16: speakers at the Radisson Baku podium against the green leaf backdrop, no "III" text. These are the opening speeches.
- g14: speaker at the podium; the screen shows the "INTERNATIONAL AG[RO] BUSINESS FORUM" logo, with no "III".
- g17: panelist; the box is cropped to "III BEYNƏLXALQ A… BİZNES FORUM". **Partial III.**
- g18: panel stage from the audience; text cropped to "…XALQ AQRO … UM". **Partial.**
- g20: panelist or moderator with a name badge.
- g21: Panel 2 in session. The screen shows "Aqrar istehsal vasitələri ilə təminat" with moderator and speaker photos, and the Radisson podium.
- g22: panelist. Box reads "III BEYNƏLXALQ AQRO BİZNES FORUM" with a "Moderator" card. **III branding.**
- g23, g24, g26, g28: panelists in front of "III BEYNƏLXALQ AQRO BİZNES FORUM" boxes. **III branding.**
- g25: group photo of 8 men in front of the large "III BEYNƏLXALQ AQRO BİZNES FORUM" backdrop, with the partner logo strip on top (includes FAYTON). **The strongest III branding.**
- g27: panelist; boxes show the "III BEYNƏLXALQ AQRO BİZNES FORUM" cards for Panel 3 speakers "Kağan Hişim" and "Younus Sandeela". **III branding.**

Clearly legible "III" forum branding: g03, g04, g22, g23, g24, g25, g26, g27, g28. Partial: g06, g17, g18. The rest have Radisson, leaf-backdrop or generic logo context only.

Other uses: g01 is the image for news card idx:392, and g02 is the onerror fallback for the 2027 news image (idx:383).

======================================================================
6. REELS (assets/video/reels; idx:329–360)
======================================================================
All 7 are pre-event promo or invitation clips (files dated Oct 3), 540x960. The overlays read "3rd International Agro Business Forum · 9 oktyabr · Radisson Hotel Baku". The section is generic: "Video / Forum anları / Foruma dair qısa videolar — reel formatında." (idx:324–326). Nothing marks them as 2026.

| File | Line | Length | On-screen caption or context |
|---|---|---|---|
| reel-nigar-cagiris | 331 | 79s | "NİGAR ƏLƏSGƏROVA / LAYİHƏ RƏHBƏRİ" |
| reel-dogan | 335 | 82s | "DOĞAN BAŞARAN / AGRICONNECT TÜRKİYƏNİN TƏSİSÇİSİ" |
| reel-nigar-1 | 339 | 55s | Nigar Ələsgərova caption |
| reel-atib | 343 | 79s | "Mürsəl Rüstəmov / ATİB İdarə Heyətinin sədri" |
| reel-nigar-2 | 347 | 51s | Nigar Ələsgərova caption |
| reel-hakan | 351 | 38s | "HAKAN ÖZBEK / ELBA CHEM QSC-NİN DİREKTORU", ELBA logo |
| reel-vidadi | 355 | 41s | "VİDADİ MƏMMƏDOV / AGRO UNION MMC-nin direktoru", Agro Union logo |

Each reel has a .jpg poster next to it. main.js:407–450 places YouTube channel videos (assets/data/youtube.json, currently `"videos": []`) ahead of these local reels.

======================================================================
7. EN/TR COVERAGE (i18n.js)
======================================================================
How it works (i18n:513–524, 532–547): only whole, trimmed text nodes that exactly match a DICT key are translated, plus aria-label, placeholder and title (i18n:511). **alt text is never translated.**

**Covered (DICT line numbers)**
- 2026 hero slide: "2026 · Retrospektiv" 408; the platform sentence 29; "8–9 Oktyabr 2026" 15; "Radisson Hotel, Bakı" 32; "2026-ya bax" 409.
- News card: "Xəbər" 169; the stats sentence 435; "Ətraflı bax" 78.
- "Üçüncü buraxılış" 315 (TR "Üçüncü sayı" is an odd choice).
- "Buraxılış" 159; "Buraxılış · 2026" 91 (TR "Dönem · 2026").
- Stat labels: "Forum günü" 165 (EN "Forum days"), "İştirakçı ölkə" 50, "Yerli & xarici şirkət" 51, "Ziyarətçi" 167.
- Event rows: "Açılış" 170/316 (duplicate key), "Rəsmi açılış mərasimi" 379, "8 ölkədən…" 451, "Panel" 175, "3 sessiya" 176, "Üç istiqamətdə…" 177, the three-theme sentence 452, "Sərgi" 115, "Şəbəkələşmə və sərgi imkanları" 274, "64 yerli…B2B" 455.
- Program CTA and modal: 375, 481, 482; "9 Oktyabr 2026 · Radisson Hotel, Bakı" 483; agenda labels 484–496 (panel titles 492/493/495, subtitle 494, "Nahar fasiləsi" 384, "Moderator:" 191).
- Materials: 310–312.
- Partners: "Tərəfdaşlar · 2026" 122, "Aqrar İnnovasiya Mərkəzi" 133.
- Gallery heading and intro: 306–309.
- Old role headings, ready for reuse: Təşkilatçılar 463, Baş sponsor 467, Rəsmi tərəfdaş 130, Tərəfdaşlar 21, Sponsorlar 503, Dəstəkçilər 468, Bilet tərəfdaşı 469, Media tərəfdaşları 466, "Təşkilatçılar və tərəfdaşlar" 123, the partners intro 124.
- Old partner subtitles: 128 (ATİB), 129 (Aqrobiznes platforması), 131 (Kənd Təsərrüfatı Nazirliyi), 471 (ASK), 470 (ELBA), 472 (Aqromarket), 473 (Agriculture Consultancy), 136 (Bilet satışı).

**Missing: these stay in AZ under EN/TR**
- **The main description paragraph (idx:489).** DICT holds only the stale pre-event "Növbəti Forum 8–10…" text (i18n:92–94).
- Edition card date "8–9 Oktyabr 2026 · Radisson Hotel" (idx:437); DICT only has the "8–10…" version at 73.
- Edition card blurb (idx:439).
- Divider meta "8–9 Oktyabr 2026 · Radisson Hotel, Bakı" (idx:478); DICT only has "8–10…" at 90.
- Marquee heading "Təşkilatçılar, sponsorlar və tərəfdaşlar" (idx:646).
- Gallery captions "2026 · Forum" (idx:1207–1232).
- Every speaker role, both in the panel cards (575–633, split as <b>name</b> + "— role" nodes) and in the modal lines (1361–1421).
- All Panel 2 and Panel 3 speaker topics (1397–1421).
- "Panel 1", "Panel 2" and "Panel 3" labels in the cards (592, 609, 626).
- Old partner subtitles: "İş Adamları Platforması", "American Chamber of Commerce", "Agricultural Union of Turkic States", "Technology for Agriculture", "Trend News Agency".
- Numbers and dates (fine as they are).

**Orphan or stale 2026 keys:** i18n:72–75, 88–119 (the pre-event "Yeni/Növbəti/8–10/Qeydiyyat açıqdır/İlkin…" set), 107–119, 330–332, 369–383 (preliminary program), and 434 ("III forum Bakıda keçirildi", no longer used in HTML).

**PDF language handling:** only AZ and EN PDFs exist; TR falls back to EN (main.js:632–645).

======================================================================
8. RECOMMENDED SOURCE OF TRUTH FOR /forums/2026 DATA
======================================================================
- **Agenda, speakers and topics:** the docx and the modal (identical). Use the modal's cleaned AZ spellings and fix "Fövqaladə".
- **Partners:** the old:445–620 role groups. Add FAYTON only after the client confirms it.
- **Posters:** poster.jpg, acilis.jpg, panel1.jpg, panel2.jpg.jpeg (rename it) and panel3.jpg. The current panel2.jpg is a speaker card and should not be used as the Panel 2 poster.
- **Gallery:** the 26 photos. Lead with g25 or g22 for the strongest "III forum" identity.
- **Dates and stats:** confirm "9 Oct" versus "8–9 Oct", and where 8/64/280 came from, before publishing.
- **Translations:** all new AZ strings need EN/TR entries. The current paragraph-level 2026 texts have none.
