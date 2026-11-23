AUDIT: i18n-js. Read-only audit: no project files were changed. My helper scripts are in /private/tmp/claude-501/-Users-ibrahim-Desktop-projects-agroforum/e4205d32-2982-408a-8ebb-efd1dce77ceb/scratchpad/
- extract.js turns DICT into dict.json and finds duplicate keys.
- walk.py walks the body text nodes and attributes of index.html, checks them against DICT, and lists unused keys. Its full output is in walk.out.

==================================================================
1. LOAD ORDER AND GLOBAL STRUCTURE
==================================================================
- Scripts load at site/index.html:1462 (`assets/js/i18n.js?v=12`) and :1463 (`assets/js/main.js?v=14`), at the end of body with no defer.
- Load order matters:
  - Both run while readyState is "loading", so i18n's `init()` waits for DOMContentLoaded (i18n.js:583).
  - main.js therefore runs fully before i18n collects text nodes. Its first `sync()`/render calls see lang = "az".
  - The `iabf:langchange` event that i18n fires on init (i18n.js:563, fired even for "az") then re-syncs the PDF link and search.
- main.js is ONE outer IIFE (main.js:4–645), and the inner modules are plain blocks or nested IIFEs. Any uncaught throw at load time stops every module after it. This is the main multi-page risk (see section 3).
- The only shared contract between the files is `window.IABF_I18N = {translate, current(), t}` (i18n.js:592) plus the DOM event `iabf:langchange` (detail.lang).
  - main.js uses `t()` in search (main.js:228, 287, 302).
  - main.js uses `current()` in the PDF sync (main.js:637).
  - The event is listened to at main.js:367 (search) and :643 (PDF).

==================================================================
2. MODULE INVENTORY: site/assets/js/main.js
==================================================================
Each module lists: DOM it uses / guard / what happens if the element is absent / which pages need it.

M1 HERO SLIDER (main.js:7–55)
- DOM: `.slide` (all), `#dots`, `#next`, `#prev`, `.slider` (swipe). Classes it adds: `.dot`, `is-active`. Autoplay every 6500 ms (main.js:33).
- Guard: `if (slides.length && dotsWrap)` (main.js:13); next/prev/slider are each guarded (37–38, 43).
- If absent: the module does nothing. If `.slide` elements exist without `#dots`, there is no rotation and only the slide with markup-set `is-active` shows.
- Dots get aria-label `"Slayd " + n` (main.js:17). That string is not in DICT, so it stays AZ in EN/TR.
- `go/next/prev/restart` are function declarations inside the if block (block-scoped in strict mode). That is fine today; reading it as reusable is a trap.
- Pages: home only. Markup at index.html:116–212 (slides 119/145/169/187, dots 205, arrows 208–209).

M2 MOBILE NAV (main.js:57–73)
- DOM: `#navToggle`, `#navlist`; class `is-open`. A click on any `<a>` inside navlist closes the menu.
- Guard: yes (main.js:60).
- Pages: ALL.

M3 STICKY NAV / TO-TOP / STICKY CTA (main.js:75–88)
- DOM: `#mainnav` (`is-stuck` when y>260), `#totop` (`is-visible` when y>600, smooth scroll to top), `#stickyCta` (`is-visible` when y>520).
- Guard: each element is guarded separately. The scroll listener is always attached and is not passive.
- Pages: ALL. Markup: nav index.html:68, totop :1331, stickyCta :1334.

M4 SCROLLSPY (main.js:90–119)
- DOM: `.navlist > li > a`. For each link it runs `document.querySelector(l.getAttribute("href"))` (main.js:98). Class `is-active`. At the bottom of the page the last nav entry becomes active (111–113).
- Guard: missing targets are filtered out (99–101). Invalid selectors are NOT guarded.
- If any top-level nav href is not a valid CSS selector, querySelector throws SyntaxError and the outer IIFE aborts. Examples: `/about`, `/forums/2026`, `https://…`, a bare `#`. (`about.html` happens to be a valid selector and returns null.)
- After that abort, all later modules die: tabs, lightbox, REVEAL, panel sliders, search, ticket, reels, program, countdown, PDF.
- Because `.reveal { opacity:0 }` (style.css:684) only becomes visible via `.is-in` (style.css:685), every `.reveal` block on the page would stay invisible.
- Pages: ALL, but it must be rewritten for multi-page: only spy on `href^="#"`, wrap the lookup in try/catch, and mark the current page link from location.pathname.
- Today all 11 nav targets exist (index.html:79–89 → #top #about #news #editions #y2026 #y2024 #y2023 #partners #sponsors #gallery #contact).

M5 SPEAKER TABS (main.js:121–133)
- DOM: `#speakerTabs`, `.speaker-group`, `data-group`.
- Guard: yes.
- DEAD CODE: there is no `#speakerTabs`, `.speaker-group` or `data-group` in index.html. Only the CSS remains (style.css:464–465). Delete it or leave it; it is harmless.

M6 GALLERY LIGHTBOX (main.js:135–159)
- DOM:
  - Sources: `#gallery-grid figure` plus `.panel-slide__media[data-src]` (main.js:136), each read via `dataset.src`.
  - Box: `#lightbox`, `#lbImg`, `#lbClose`, `#lbNext`, `#lbPrev`. Class `is-open`. Keyboard: Esc and arrow keys.
- Guard: only `figures.length && lb` (main.js:140).
  - `#lbClose`/`#lbNext`/`#lbPrev` use `.addEventListener` with no null check (149–151). If `#lightbox` exists without all three buttons, TypeError aborts reveal and everything after it.
  - A missing `#lbImg` throws at click time (144).
- Behaviour: it builds ONE image sequence in document order, which today mixes every poster from all years and then the gallery. Sources: f2026 poster (index.html:493), the 2026/2024/2023 panel posters, then gallery 1207–1244. On per-forum pages this naturally becomes per-forum.
- It does not lock body scroll (the other modals do).
- Pages: every archive page (posters plus gallery), plus home if it keeps a gallery. Lightbox markup (index.html:1455–1460) must be included on every such page.

M7 REVEAL ON SCROLL (main.js:161–172)
- DOM: `.reveal` gets `.is-in` (IntersectionObserver, threshold 0.12, unobserve after). Fallback without IO: reveal all.
- Guard: not needed.
- Pages: ALL. It is critical because content is invisible without it. It should be the FIRST thing in main.js, or CSS should only hide `.reveal` under a `.js` class.

M8 PANEL SLIDERS (main.js:174–217)
- DOM, per `.panel-slider-wrap`: `.panel-slider`, `.panel-track`, `.panel-slide`, `.pslider-arrow--prev/--next`. Class `is-dragging`.
- Behaviour:
  - Transform-based drag and arrow buttons; step = card width + 22.
  - A capture-phase click handler suppresses lightbox clicks after a drag (211–213).
  - It exposes `wrap.__showSlide(el)` for search (216).
- Guard: per wrap (178).
- Each wrap adds its own document pointermove/pointerup/pointercancel listeners and a window resize listener (200–214). Today there are 3 wraps, so 3 of each.
- Pages: /forums/2026 (index.html:561), /forums/2024 (783), /forums/2023 (949).

M9 SITE SEARCH (main.js:219–370)
- DOM: `#searchbox`, `#searchInput`, `#searchResults`, `#navSearch` (required); `#searchClose`, `#menuSearch` (optional).
- Index sources:
  - `section[id]` that have an h2 (243–254).
  - Blocks `.docrow, .panel-slide, .speaker, .leaf-person, .partner, .edition` (236).
  - Classes used: `.searchbox__hit/__ctx/__snip/__empty`, `is-found` (2.2 s).
- Guard: `if (!box || !input || !out || !openBtn) return` (226).
- Behaviour:
  - The index is rebuilt from the live DOM on every open, so it searches the current language.
  - Diacritics are folded (231–234).
  - Results are injected with innerHTML built from textContent (309–312). That is fine for own content, but a literal "<" in text would be parsed.
  - It does not index `.pmodal` (program), news cards, gallery captions or reels.
  - It uses `t()` for two runtime strings: "Ən azı 2 hərf yazın" and "Nəticə tapılmadı" (i18n.js:366–367).
- Multi-page: it ONLY searches the current page. A cross-page search would need a prebuilt JSON index, which per-forum data files make easy.
- Pages: ALL (the button sits in the nav). Overlay markup is at index.html:1443–1452.

M10 3D TICKET (main.js:372–405)
- DOM: `.ticket3d`, `.ticket3d__card`, `#ticketDays`. Class `is-tilting`, CSS vars --rx/--ry/--mx/--my.
- Hidden coupling: the days count reads `#countdown[data-target]` (main.js:378–379). On a page with the ticket but no countdown it shows "—" forever (index.html:283). Put the data-target on the ticket itself, or in a shared config.
- Guard: `.ticket3d` is guarded (375). A null `card` only throws inside the pointermove handler (392).
- Tilt runs only on fine pointers with no reduced-motion setting (388–390).
- `Math.floor` days update every 60 s.
- Pages: home and Forum 2027.

M11 REELS: YOUTUBE FEED (main.js:407–450)
- DOM: `#reelsTrack`. It creates `button.reel-card.reel-card--yt[data-yt][data-short]` with an i.ytimg.com thumbnail.
- `fetch("assets/data/youtube.json")` (main.js:441) uses a RELATIVE path, so it breaks on /forums/2026/ style URLs. Use an absolute path or `<base>`.
- Behaviour:
  - It starts the marquee after the fetch, or after a 2500 ms timeout (446).
  - IDs are validated with `/^[A-Za-z0-9_-]{11}$/` (421).
  - The current site/assets/data/youtube.json has `"videos": []`. It is fed by the server cron scripts/youtube-feed.sh.
- Guard: yes (413).
- Pages: home (and wherever reels appear).

M12 REELS MARQUEE + PLAYER (main.js:452–582, `initReels()`)
- DOM:
  - Marquee: `#reelsMarquee`, `#reelsTrack` (cards duplicated via cloneNode for a seamless loop, 461).
  - Buttons: `#reelsPrev`, `#reelsNext`.
  - Modal: `#reelModal`, `#reelVideo`, `#reelClose`, `.reel-modal__stage` (class `is-wide`), `iframe.reel-modal__yt` (youtube-nocookie).
- Behaviour:
  - rAF-driven offset, paused on hover or when off-screen (IntersectionObserver), with reduced-motion support.
  - Muted previews autoplay in view. The `data-s` lazy-src branch (524) is unused because markup sets `src` directly (index.html:332…356) and preload=none.
- Guard: yes for all elements (456, 458, 538, 546, 560).
- i18n interaction: clones are made AFTER i18n has collected attributes, so cloned cards' aria-label "Videonu aç" is never tracked.
  - With a saved EN preference the clones copy the already-translated EN label and stay EN when the user switches back to AZ.
  - With AZ at load they stay AZ in EN/TR.
  - The iframe title "YouTube video" (550) and YT card labels (v.title) are never localised.
- Pages: home.

M13 PROGRAM MODAL (main.js:584–598)
- DOM: `#programModal`, `#openProgram` (required), `#programClose`. Class `is-open`; locks body scroll; closes on Esc.
- Guard: yes (589).
- The content is hard-coded 2026 programme markup (index.html:1340–1432). Its header says "9 Oktyabr 2026" (1346) while the forum was 8–9 Oct.
- Pages: /forums/2026 (and Forum 2027 once a programme exists). It should be generated from forum data.

M14 COUNTDOWN (main.js:600–630)
- DOM: `#countdown[data-target]` (index.html:226: `2027-05-18T09:00:00+04:00`), `#countdownGrid`, `#countdownLive`, `#cd-days`, `#cd-hours`, `#cd-mins`, `#cd-secs`.
- Guard: the root is guarded (603), and an invalid date returns (605). `#cd-*` are NOT guarded (623–626).
  - If `#countdown` exists without the four cells, `tick()` throws synchronously. The throw propagates out of the outer IIFE and kills M15 (PDF).
- After the target time it hides the grid and shows "Forum başladı!" (238).
- Pages: home and Forum 2027.

M15 LANGUAGE-AWARE PDF (main.js:632–644)
- DOM: `#forumInfoPdf[data-pdf-az][data-pdf-en]` (index.html:1182 → assets/docs/abf-2027-az.pdf / abf-2027-en.pdf, both present).
- TR falls back to EN (638–639).
- Guard: yes. It re-syncs on `iabf:langchange`.
- Old files iabf-2026-az.pdf / iabf-2026-en.pdf and agro-forum-3-program.docx are in assets/docs but unreferenced (useful for /forums/2026).
- Pages: About / Forum 2027 / sponsorship block.

Other interactions:
- Body scroll lock (`document.body.style.overflow`) is shared by search (338/345), reel modal (541/557/568) and program modal (590/591), with no stack. Opening one over another and closing it unlocks the page.
- Escape is handled by 4 separate document keydown listeners (153, 364, 579, 595).

Multi-page checklist:
- MUST be multi-page safe: M2, M3, M4 (fix), M7, M9, plus i18n.
- Per page type:
  - home: M1, M10, M11/12, M14.
  - forum-2027: M10, M14, M15, later M13.
  - archives: M6, M8, M13 (2026).
- Absolute asset paths are needed for fetch (main.js:441) and for every relative `assets/...` URL in markup and data attributes.

Load-time throw risks (they stop everything after them):
- (a) main.js:98, non-selector nav hrefs. This is the most likely failure after restructure.
- (b) main.js:149–151, partial lightbox markup.
- (c) main.js:623–626, partial countdown markup.
Recommendation: split main.js into independent try/catch-wrapped init functions, or one file per module with data-attribute hooks.

==================================================================
3. site/assets/js/i18n.js
==================================================================
Size and shape:
- 593 lines, 60,604 bytes. Loaded on every page with no cache split.
- DICT (i18n.js:10–507) is a plain object literal: comments plus `"AZ exact text": { en: "...", tr: "..." }`. There are no computed values.
- 354 source entries and 352 unique keys.
  - One duplicate: "Açılış" at i18n.js:170 and :316. The two are identical, so the later one silently wins.
  - Every key has both en and tr.
  - 9 keys are identical in all languages: Video, Panel, 2024 · Panel, 2024 · B2B, 2023 · Panel, Forum 2026, Forum, Forum 2027, Sponsor.
  - No value contains "$" (relevant to the replace() note below).
  - DICT serialised as JSON is about 52.9 KB.

How it works:
- `collect()` (516–527): a TreeWalker over `document.body` text nodes only.
  - It skips script/style parents and keeps a node only if `DICT[node.textContent.trim()]` is truthy.
  - It stores `{node, az: original text with whitespace}`.
  - The match is exact, on the whole text node. Inline elements split sentences into fragment keys, e.g. the CTA paragraph index.html:1256 maps to keys i18n.js:457 "IV Beynəlxalq Aqrar Biznes Forumun biletləri" plus :458 "üzərindən satışdadır. …", and EN rebuilds the sentence around `<b>birbilet.az</b>` ("…on sale via" + "— contact us…").
  - Fragments are fragile: reordering markup breaks the grammar.
- `collectAttrs()` (529–538): `aria-label`, `placeholder`, `title` only (ATTRS, 509). `alt` is NOT translated, and neither are `<title>`, `<meta name=description>` or data-* attributes.
- `translate(lang)` (540–564):
  - It always translates from the stored AZ source: `item.az.replace(key, out)`. That is String.replace with a string pattern, so a future translation containing `$&`/`$1` would be mangled.
  - It sets `<html lang>` and the `is-active` state of `.lang [data-lang]` buttons.
  - It saves to localStorage and fires `iabf:langchange`.
- `init()` (566–581): it collects once, binds every `.lang [data-lang]` button (two switchers: index.html:30–34 and :91–95), then reads localStorage.
- localStorage:
  - Key "iabf-lang" (511). Read at 578, written at 562 on EVERY translate, including the initial "az". Both are wrapped in try/catch.
  - The choice persists across pages on the same origin, so client-side switching keeps working on a multi-page site.
- `t(az)` (587–590): translates runtime strings. It is used only by search.
- Limits:
  - Collection happens once at DOMContentLoaded. Anything inserted later is never translated: slider dots (runs before init, but "Slayd N" has no key), YouTube cards, reel clones, search results (except via `t()`).
  - On reload with EN saved, the AZ page paints first and is swapped at DOMContentLoaded (flash of AZ).
  - EN/TR content is invisible to crawlers: same URL, no hreflang, no translated `<title>`/meta.
  - `DICT[t]` on a plain object: a text node equal to "constructor"/"toString" would match the prototype. Use hasOwnProperty or a Map in any rewrite.

Server-side reuse (pre-rendering EN/TR):
- Feasible and easy. DICT is pure data. I extracted it by slicing from `var DICT = ` to the first `\n  };` and evaluating it (scratchpad extract.js → dict.json).
- Recommended steps:
  1. Move DICT to a JSON file (e.g. site/assets/i18n/dict.json, or per-forum message files) and have both the browser script and the generator read it.
  2. The generator can apply the same algorithm to HTML: walk text nodes, exact trim match, keep surrounding whitespace, do the same for aria-label/placeholder/title, and ADD alt, `<title>` and meta description.
  3. Better for the new data-driven pages: store translatable fields per language in the per-forum data files ({az,en,tr}) instead of AZ-text keys. Reuse DICT only for the shared chrome (nav, footer, buttons, labels).
- Caveats for reuse:
  - One AZ string maps to exactly one translation regardless of context ("Forum günü", "Panel", "Xəbər").
  - Fragment keys (i18n.js:97–98, 332–334, 457–460) only make sense next to specific markup.
  - 63 keys are stale (below).
- Once pages are pre-rendered per language, the current client swapper must not run on /en/ and /tr/ pages:
  - It would find no AZ keys and do nothing.
  - The saved "iabf-lang" would no longer reflect the page.
  - Replace the switcher with links to the language URL. Optionally keep localStorage only for redirecting `/` to the preferred language.
- Deployment is a git pull with no build (README), so generated pages must be committed or built on the server.

Untranslated visible strings in index.html (from walk.py; full raw list in scratchpad walk.out). Totals: 699 non-empty body text nodes, 367 matched, 332 unmatched; 43 tracked attributes, 12 unmatched; 98 alt attributes, none translated by design.

A) Real AZ prose with NO translation (shows AZ in EN/TR), about 56 text nodes:
- index.html:437 "8–9 Oktyabr 2026 · Radisson Hotel". The stale key i18n.js:73 is the old "8–10 …".
- index.html:439 2026 edition card text "ATİB, Biznes TV və Agriconnect Türkiye-nin təşkilatçılığı ilə; 8 ölkə, 64 … B2B görüşləri."
- index.html:478 "8–9 Oktyabr 2026 · Radisson Hotel, Bakı". The stale key i18n.js:90 is "8–10 …".
- index.html:489 the whole /f2026 lead paragraph "3-cü Beynəlxalq Aqro Biznes Forum 8–9 oktyabr 2026-cı il … təşkil olunub." The stale future-tense key is i18n.js:92.
- index.html:575–582, 2026 opening speaker roles (8 nodes). Examples: "— Layihə rəhbəri, Biznes TV-nin Baş direktoru", "— ATİB İdarə Heyətinin sədri", "— Prof.Dr Türkiyənin Azərbaycanda Fövqaladə və Səlahiyyətli səfiri", "— Aqrar Kredit və İnkişaf Agentliyinin sədri", "— Aqrar İnnovasiya Mərkəzinin rəhbəri", "— Türk Dünyası Tarım Birliyi-nin sədri", "— “Ziraat Bank Azərbaycan” ASC-nin İdarə heyətinin sədri", "— AmCham Azerbaijan-ın İcraçı direktoru".
- 2026 Panel 1 roles: index.html:594 "— Biznes TV İdarə Heyətinin sədri", 596–599 (4 roles).
- 2026 Panel 2 roles: index.html:611 "— Fayda İş Adamları Platformasının rəhbəri", 613–616 (4 roles).
- 2026 Panel 3 roles: index.html:628 "— ASK Baş katibi", 630, 631 (Turkish: "— Sezer tarım ve sağım teknolojileri yöneticisi"), 633 ("632 — Farmwell CEO" is neutral).
- index.html:646 "Təşkilatçılar, sponsorlar və tərəfdaşlar".
- Program modal (all 2026 speaker lines and talk titles): index.html:1361–1368 (8), 1379, 1381–1384, 1395, 1397–1400 (name lines plus `.t` talk titles such as "Rəqabət sahədən əvvəl başlayır: …", "Azərbaycanda Pivot suvarma sistemləri", "Dəqiq əkinçilik", "Toxum, gübrə, pestisid"), 1416, 1418–1421 (plus titles; the 1420 title is already English).
- AZ-language organisation names (judgement call): "Aqrar Sığorta Fondu" index.html:655/681 (alt :655), "Aqrar İnnovasiya Mərkəzi" alt :654, "Zirvə Agro" :665/691.
- Note: the 2024/2023 speaker roles ARE translated (role keys at i18n.js:196–238). Only the 2026 data is missing, so the 2026 archive page would be mostly AZ in EN/TR today.

B) Attributes not translated:
- aria-label index.html:226 "Foruma geri sayım", :243 "IV forum biletləri", :268 "Bilet al — BirBilet". The rest are brand names (Instagram/YouTube/Facebook/LinkedIn/BagTech).
- Dynamic aria-label "Slayd N" (main.js:17) and cloned reel labels (see M12).

C) Never translated by design gap:
- index.html:6 `<title>` "İnternational Agro Business Forum — Rəsmi sayt". The title also has the typo "İnternational".
- index.html:7 meta description. It still says "2023, 2024 və 2026 forumları" and does not mention 2027.
- About 29 AZ `alt` texts: index.html:170, 188, 310, 383, 494, 568, 589, 606, 623, 790, 808, 826, 956, 974, 991, 1009, 1026, 1233–1244.

D) Intentionally untranslated (fine):
- Person names, speaker initials (859–868), brand chips (650–701), numbers, dates in dd.mm.yyyy form, times (1352…1427), symbols (‹ › × ❮ ❯ + · —), "International Agro Business Forum 20xx" headings, AZ/EN/TR buttons, e-mail and phone.

Stale or unused DICT keys: 65 keys never appear in index.html. 2 of them are runtime-only search strings (i18n.js:366–367), so 63 are truly stale:
- Old "next forum 2026" copy and registration: i18n.js:17, 28, 72–75, 89–92, 95–98, 100–102, 104–107, 110–112, 116–117.
- Old partners: 124, 127–132, 134–135.
- Sponsorship: 156.
- 2026 CTA: 330, 332–333.
- Old programme: 370, 373–374, 376–378, 380–383, 385.
- Other: 407, 434, 464–468, 470–473, 502–504.
They are harmless, but they are dead weight and can be dropped when moving to data files.

==================================================================
4. MIXED-LANGUAGE AND CONSISTENCY ISSUES (source AZ)
==================================================================
- Turkish inside AZ source: index.html:631 "Sezer tarım ve sağım teknolojileri yöneticisi"; :1419 mixes both ("Sezer Tarım və Sağım Teknolojileri yöneticisi"). English inside AZ: :1420 "Farmers’ Cooperatives: A Pathway…".
- The same person is spelled three ways: "Dr.Selçuk Demir" (581), "Dr. Selçuq Dəmir" (798), "Dr. Selçuk Demir" (1367). "Fövqaladə" (577) vs "Fövqəladə" (1363). "Türk Dünyası Tarım Birliyi-nin" (580) vs "Birliyinin" (1366) vs Turkish "Türk Dünyası Tarım Birliği" (658, 1121). Because keys are exact text, each variant needs its own DICT entry. Normalise these in the data files.
- "IV Beynəlxalq Aqrar Biznes Forum" (246, alt 383) vs "…Forumu" (128, 386); "Aqro Biznes Forum" (489).
- The About text (index.html:302, EN/TR at i18n.js:59–61) still names KOBİA/KOBSKA/"Agro TV Azərbaycan" as partners and organisers. That is outdated for a 2027-focused About page, where the organisers are Biznes TV + Türk Dünyası Tarım Birliyi.
- Copyright "© 2023–2026 …" (index.html:1313, key i18n.js:354): changing the year range requires changing the key.
- The `.reel-card--yt` badge "YouTube" and the iframe title "YouTube video" are English in all languages.
- TR has no PDF; it falls back to EN (main.js:638).

==================================================================
5. DATE LOCALISATION
==================================================================
- There is no programmatic date formatting. Every date form is a literal string and needs its own DICT key:
  - "8–9 Oktyabr 2026" (i18n.js:15)
  - "20–21 Fevral 2024" (:38)
  - "28 Fevral – 1 Mart 2023" (:45)
  - "18 May 2027" (:394; EN identical, TR "18 Mayıs 2027")
  - "9 Oktyabr 2026 · Radisson Hotel, Bakı" (:483)
  - "Seminar N · 28 Fevral / 1 Mart" (:283–287)
  - plus the venue-suffixed combinations (:73, :90, :160, :259)
- Any new combination silently stays AZ (index.html:437, :478 are live examples).
- AZ capitalisation is inconsistent. Standard AZ spelling writes month names in lower case.
  - Capitalised: "8–9 Oktyabr 2026" (158, 394, 437, 478, 1346), "20–21 Fevral 2024", "18 May 2027" (59, 130, 230, 250, 385).
  - Lower case: "8–9 oktyabr 2026-cı il" (489), "18 may 2027-ci ildə" (128).
- Numeric dates (index.html:277 "18.05.2027", doctag dates 513/524/535/741/752/763/907/918/929) are language-neutral but not localised.
- Countdown and ticket-days numbers are neutral; the labels Gün/Saat/Dəqiqə/Saniyə/"gün qaldı" are in DICT (i18n.js:389…, 422). Countdown target: index.html:226 `2027-05-18T09:00:00+04:00`.
- Recommendation: store ISO dates and ranges in the per-forum data and format at build time with Intl. Node ICU handles all three locales, tested here (with timeZone Asia/Baku):
  - az: "18 may 2027"
  - en-GB: "18 May 2027"
  - tr: "18 Mayıs 2027"
  Ranges like "8–9" need a small helper or Intl.DateTimeFormat#formatRange.

==================================================================
6. KEY TAKEAWAYS FOR THE RESTRUCTURE
==================================================================
1. Before any page uses non-hash nav links, fix scrollspy (main.js:98). Also make reveal (main.js:161) unable to be blocked by earlier throws. Otherwise every `.reveal` section on the new pages renders invisible.
2. Wrap each module separately. Remove the countdown → ticket coupling (main.js:378). Guard the lightbox buttons (149–151) and the countdown cells (623–626). Use absolute asset URLs (main.js:441 and all markup and data paths).
3. Search is per-page only. Use a generated JSON index if cross-site search is wanted.
4. Pre-rendering EN/TR is straightforward. DICT is pure data (352 keys, ~53 KB) and converts cleanly to JSON. The generator must also translate alt, `<title>`, meta and hreflang. Once pages are per-language URLs, replace the client swapper and localStorage logic.
5. Translation gaps to fill:
   - All 2026 content: speaker roles, panel moderator roles, edition card, f2026 lead, the 8–9 Oct date+venue strings, "Təşkilatçılar, sponsorlar və tərəfdaşlar", and the whole programme modal.
   - 3 aria-labels, ~29 alts, title and meta.
6. Drop the 63 stale keys and the duplicate "Açılış". Normalise name and spelling variants in the forum data files.