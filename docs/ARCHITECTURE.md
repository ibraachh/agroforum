# agrobusiness.az — architecture (2027 restructure)

Static site, no CMS/DB. Content lives in JSON (one file per forum edition + one site file).
A dependency-free Python 3 generator (`build/build.py`, stdlib only) renders every page in
AZ / EN / TR into `site/`. Generated HTML is committed, so deploy stays `git pull` (deploy.sh unchanged).

Audit reports with every source fact: `docs/audit/*.md` (read them — they cite file:line and PDF pages).

## 1. URL map (AZ at the root, EN/TR prefixed; trailing slash; directory index.html)

| Page | AZ | EN | TR | Template |
|---|---|---|---|---|
| Home (active forum = 2027) | `/` | `/en/` | `/tr/` | home |
| About | `/about/` | `/en/about/` | `/tr/about/` | about |
| Forum 2027 (active/upcoming) | `/forums/2027/` | `/en/forums/2027/` | `/tr/forums/2027/` | forum-upcoming |
| Previous forums index | `/forums/` | `/en/forums/` | `/tr/forums/` | forums-index |
| Forum 2026 / 2024 / 2023 | `/forums/2026/` … | `/en/forums/2026/` … | `/tr/forums/2026/` … | forum-archive |
| Gallery | `/gallery/` | `/en/gallery/` | `/tr/gallery/` | gallery |
| 404 | `/404.html` (AZ+EN+TR text on one page) | | | 404 |

Plus `site/sitemap.xml` (all pages × 3 langs with `xhtml:link` alternates) and `site/robots.txt`.
All asset/link paths are root-absolute (`/assets/...`, `/forums/2026/`).
Which forum is "active" comes from `content/site.json → activeForum`. For 2028: add `content/forums/2028.json`
with status `upcoming`, set 2027 to `completed`, set `activeForum: 2028`, run the build. Nothing else changes.

## 2. Navigation (same on every page)

Header (sticky): logo (→ home) · nav · language switch (links to the SAME page in az/en/tr, `hreflang` attrs) · primary CTA.
Nav items: About · Forum 2027 · Previous forums ▾ (2026, 2024, 2023, All forums) · Gallery · Partners (→ `/forums/2027/#partners`) · Contact (→ `#contact` = footer).
Primary CTA: "Bilet al / Buy a ticket / Bilet al" → active forum `registration.url[lang]` (only if `registration.status == "open"`; otherwise "Contact organisers" → `#contact`).
Mobile ≤ 1024px: burger button (`aria-expanded`, `aria-controls`) → drawer; dropdown becomes an expandable group. Current page gets `aria-current="page"`.
Skip link "Skip to content" → `#main`.

## 3. Page compositions

**home** (2027 focus): 1 Hero (real past-forum photo, H1 = active forum title, date · time · venue, short text, CTA primary = tickets, secondary = "Become a partner" → `/forums/2027/#partners`), countdown strip ·
2 News (compact: 3 latest items from forums' `news`, newest first) · 3 About (short + link /about/) · 4 Why attend (6 audience cards) ·
5 What to expect at 2027 (formats from previous editions — opening, panels, B2B, exhibition, networking — explicitly labelled "format of previous editions; the 2027 programme will be announced") ·
6 Forum in numbers (per-edition stat table, NO summed totals; plus "3 editions held") · 7 Previous editions (3 cards → archive pages) ·
8 Partners 2027 (confirmed only: organisers Biznes TV, Türk Dünyası Tarım Birliyi; ticketing partner BirBilet; + "partnership enquiries" card) ·
9 Gallery highlights (≤ 8 photos + reels strip with Geri/İrəli) → `/gallery/` · 10 Final CTA (tickets + partner/sponsor + contact).
Legacy hash redirects run ONLY on home (see §7).

**about**: H1, what the forum is, aims (2027 deck p2), who it is for, why it matters, history timeline (from all forum files), international scale (per-edition countries), formats/directions, organisers of the active forum, CTA.

**forum-upcoming** (`/forums/2027/`): hero (date/time/venue, tickets CTA), key facts, tickets block (`#tickets`: BirBilet CTA + 3D ticket with days-left), programme = coming soon, speakers = coming soon,
partners (`#partners`: confirmed groups + coming-soon card), sponsorship (`#sponsorship`: participation forms from the 2027 deck, packages as names + what they include; prices NOT published — link "request the offer" to email/phone + PDF), documents (2027 deck PDFs az/en), FAQ, contact CTA. Breadcrumbs.

**forum-archive** (`/forums/YYYY/`, one shared template, unique data): 1 hero (title, edition label, date, venue, "completed" badge) · 2 overview · 3 confirmed stats (with source note) ·
4 programme/agenda (if data) and panels/seminars (posters + moderator + speakers) · 5 speakers & honorary guests · 6 organisers/partners/sponsors OF THAT YEAR by role ·
7 photo gallery (lightbox) · 8 videos (if any) · 9 documents/press (if any) · 10 other editions (prev/next + all) · 11 CTA → active forum. Breadcrumbs. No ticket-selling CTAs for the archived year.

**forums-index**: H1 "Previous forums", one card per completed edition (newest first) + active forum banner.

**gallery**: tabs/sections per year (photos with lightbox) + reels/videos (+ YouTube feed `assets/data/youtube.json` if non-empty).

## 4. Data schema

Every human-readable field is `{"az": "...", "en": "...", "tr": "..."}` ("L" below). Proper names stay plain strings.
Images: `{"src": "/assets/...", "width": int, "height": int, "alt": L}` (real pixel sizes — use `sips -g pixelWidth -g pixelHeight`).

`content/forums/YYYY.json`
```json
{
  "year": 2026, "edition": 3, "status": "completed",        // "upcoming" | "active" | "completed"
  "title": L,                     // "International Agro Business Forum 2026" in all langs (brand name)
  "editionLabel": L,              // "III Beynəlxalq Aqrar Biznes Forumu" / "3rd International Agro Business Forum" / "3. Uluslararası Agro İş Forumu"
  "dates": {"start": "2026-10-09", "end": "2026-10-09", "startTime": null, "display": L},
  "venue": {"name": "Radisson Hotel Baku", "city": L, "address": null},
  "summary": L,                   // 1–2 sentences for cards
  "overview": [L, ...],           // archive/upcoming page paragraphs
  "heroImage": IMG, "cardImage": IMG,
  "stats": [{"value": "8", "label": L, "source": "abf-2027-az.pdf p6"}],
  "agenda": [{"time": "10:00", "title": L, "people": [L or "Name — role"]}],   // optional
  "panels": [{"kind": "opening|panel|seminar", "no": L, "title": L, "date": L|null,
              "moderator": {"name": "...", "role": L} | null,
              "speakers": [{"name": "...", "role": L}], "poster": IMG|null}],
  "speakers": [{"name": "...", "role": L, "photo": IMG|null, "group": "opening"}],
  "partners": [{"role": L, "items": [{"name": "...", "logo": IMG|null, "url": "https://..."|null, "note": L|null}]}],
  "gallery": [IMG], "videos": [{"src": "/assets/video/...mp4", "poster": "/assets/...jpg", "title": L}],
  "documents": [{"title": L, "href": "/assets/docs/...", "lang": "az"}],
  "news": [{"date": "2026-10-09", "tag": L, "title": L, "text": L, "href": "/forums/2026/"}],
  "registration": {"status": "open|soon|closed", "provider": "BirBilet", "url": L|null},
  "comingSoon": ["programme", "speakers", "partners"],     // upcoming only
  "expected": null,                                          // organiser targets only if labelled as such
  "seo": {"title": L, "description": L},
  "sources": ["free-text list of where each fact comes from"]
}
```
`content/site.json`: org info, contacts (email `agrobiznesforum@gmail.com`, phone `+994 99 373 52 26`, socials),
`activeForum`, home/about copy, why-attend items, formats, FAQ, footer, all UI strings (buttons, labels, nav, breadcrumbs,
coming-soon, 404), default SEO, OG image.

## 5. Facts policy (non-negotiable)

- 2027 CONFIRMED only: 18 May 2027 (Tuesday) 09:00 Baku time; Radisson Hotel Baku; organisers Biznes TV + Türk Dünyası Tarım Birliyi
  (EN "Turkic World Agricultural Union"); ticketing partner BirBilet; ticket URL az `https://birbilet.az/az/tedbir/iv-beynelxalq-aqrar-biznes-forum`,
  en `https://birbilet.az/en/tedbir/iv-beynelxalq-aqrar-biznes-forum`; tickets on sale. Official EN name "4th International Agro Business Forum".
- NOT confirmed (show "coming soon", never invent): programme, themes, speakers, moderators, partners/sponsors/media beyond the above, number of days/end time, attendance.
  "12 countries / 250 participants" may appear only labelled as the organisers' target, or not at all. No prices on the site (link to BirBilet / offer on request).
- Per-year stats (docs/audit/content-2027-stats.md §B4): 2023 = 28 Feb–1 Mar 2023, Baku Marriott Boulevard, 10 countries, 55 companies, 6 sessions, 900 participants, 2 days.
  2024 = 20–21 Feb 2024, Baku Marriott Boulevard, 10 countries, 30 companies ("about 30", never "30+"), 2000 participants (organiser decks), 10 honorary opening speakers, 3 panels documented.
  2026 = 9 Oct 2026 (ONE day; fix every "8–9 Oktyabr"), Radisson Hotel Baku, organisers ATİB + Biznes TV + Agriconnect, 8 countries, 64 companies, 280 participants, opening + 3 panels.
  Use "participants" (iştirakçı / katılımcı). NEVER show summed totals (3K+, 85+, 10+, "2 forums").
- Partners are per year. Never copy 2026 partners into 2027.

## 6. Front-end contract (class names / hooks shared by generator, CSS and JS)

Files: `site/assets/css/site.css` (new design system, replaces style.css on generated pages), `site/assets/js/site.js` (vanilla, `defer`, each module guarded by `if (!el) return`).
No client-side translation on generated pages. The legacy style.css / main.js / i18n.js were moved out of the deploy root to `legacy/assets/` and must not be served.

Layout: `a.skip-link` · `header.site-header` > `.container.site-header__inner` > `a.brand` (img) + `nav.nav#site-nav[aria-label]` > `ul.nav__list` > `li.nav__item` > `a.nav__link[aria-current]`;
dropdown `li.nav__item.nav__item--sub` > `button.nav__toggle[aria-expanded][aria-controls]` + `ul.nav__sub#…` ; `.lang` > `a.lang__link[hreflang][lang][aria-current]`; `a.btn.btn--primary.site-header__cta`;
`button.nav-burger[aria-expanded][aria-controls="site-nav"]`. `main#main` · `footer.site-footer#contact`.
Sections: `section.section` (`.section--tint` | `.section--dark`) > `.container` > `.section-head` (`.eyebrow`, `h2`, `p.lead`).
Buttons: `.btn` + `.btn--primary` | `.btn--secondary` | `.btn--ghost` | `.btn--on-dark`. Breadcrumbs: `nav.breadcrumbs[aria-label] ol li a`.
Hero: `section.hero` > `.hero__media` (picture/img, eager, fetchpriority=high) + `.container.hero__content` (`.badge`, `h1`, `.hero__meta` (`span.meta-item` with svg), `p.hero__lead`, `.hero__actions`).
Countdown: `.countdown[data-countdown="ISO"]` with `[data-cd="days|hours|mins|secs"]`. Ticket: `a.ticket3d[data-ticket3d]` with `[data-ticket-days]`.
Cards: `.card`, `.edition-card` (`.edition-card__media img`, `.edition-card__year`, body, `.stat-inline`), `.feature-grid > .feature` (svg icon, h3, p), `.news-list > article.news-item`.
Stats: `.stat-grid > .stat` (`b.stat__value`, `span.stat__label`) and `table.stat-table` (per-edition comparison, `caption`).
Partners: `.partner-group` (`h3.partner-group__title`) > `.partner-grid` > `.partner-card` (`.partner-card__logo img`, `.partner-card__name`, `.partner-card__note`); `.partner-card--placeholder`.
Programme: `ol.agenda > li.agenda__item` (`time`, `.agenda__title`, `.agenda__people`); panels `.panel-list > article.panel` (`a.panel__poster[data-lightbox="panels-YYYY"] img`, `.panel__no`, `h3`, `.panel__mod`, `ul.speaker-list li`).
Speakers: `.speaker-grid > .speaker-card` (`.speaker-card__photo img` or `.speaker-card__initials`, `.speaker-card__name`, `.speaker-card__role`).
Gallery/lightbox: `.gallery-grid > a.gallery-item[href=full][data-lightbox="group"] > img`; one `dialog#lightbox` created by JS.
Reels: `section[data-reels]` > `.reels__viewport` > `.reels__track` > `button.reel[data-src][data-poster]` + `button[data-reels-prev]` / `button[data-reels-next]`; YouTube cards prepended from `/assets/data/youtube.json`; `dialog#reel-player`.
Other: `.coming-soon` (icon + text), `details.faq__item > summary`, `.doc-list > a.doc[hreflang]`, `.edition-nav` (prev/next), `.cta-band`, `.timeline > li`, `.badge`, `.badge--done`, `.badge--upcoming`.
Legacy redirects: `<script>` inline on home only (tiny), maps old hashes → new URLs (§7).

## 7. Legacy hash redirects (home only, `location.replace`)
`#y2026 #f2026` → /forums/2026/ · `#y2024 #f2024 #panels #speakers` → /forums/2024/ · `#y2023 #f2023 #seminars-2023 #speakers-2023` → /forums/2023/ ·
`#sponsors #sponsorship` → /forums/2027/#sponsorship · `#partners` → /forums/2027/#partners · `#tickets` → /forums/2027/#tickets · `#gallery #reels` → /gallery/ ·
`#about` → /about/ · `#editions` → /forums/ · (`#contact`, `#news`, `#top` stay on home). Language prefix preserved (/en/#y2024 → /en/forums/2024/).

## 8. SEO
Per page & language: unique `<title>` (≤ 60), meta description (≤ 155), `<html lang>`, canonical (self, https://agrobusiness.az + path),
`hreflang` az/en/tr + `x-default` (= az), OG (title, description, url, image 1200×630-ish, locale az_AZ/en_US/tr_TR + alternates), Twitter card.
One H1 per page, no skipped levels. JSON-LD: `Organization` (site-wide), `Event` per forum page (startDate/endDate, location Place+PostalAddress Baku AZ,
organizer, eventStatus EventScheduled, eventAttendanceMode Offline, offers url for upcoming), `BreadcrumbList` on sub-pages, `WebSite` on home.
Images: width/height, `loading="lazy" decoding="async"` below the fold, meaningful alt per language.

## 9. Build & checks
`python3 build/build.py` → writes all pages + sitemap.xml + robots.txt, prints a summary, exits non-zero on any missing translation, missing image file, or broken internal link.
`python3 build/check.py` → validates generated HTML: internal links/anchors resolve, one H1, title/description lengths, canonical/hreflang complete, JSON-LD parses, no AZ-only strings on EN/TR pages (heuristic: Azerbaijani letters ə/ğ in visible text outside proper names), every img has width/height/alt.
