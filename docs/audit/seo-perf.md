SEO / PERFORMANCE AUDIT: agrobusiness.az (read-only, no project files modified)
Scope: site/index.html (1465 lines), site/assets/css/style.css (1606), site/assets/js/main.js (645), site/assets/js/i18n.js (593), deploy.sh, and live HTTP checks against https://agrobusiness.az. The live HTML matches local index.html. The only differences are Cloudflare's injections, listed in section 6.

================================================================
1. <head> (site/index.html:1-13)
================================================================
- index.html:2 `<html lang="az">`. This is correct for the source. i18n.js:557 rewrites it at runtime to en or tr.
- index.html:4 charset UTF-8 and :5 viewport are present.
- index.html:6 title "İnternational Agro Business Forum — Rəsmi sayt" (46 chars).
  - It uses a Turkish dotted "İnternational", while the rest of the site writes "International".
  - It has no "2027", "Bakı" or "Aqrar Biznes Forumu" (the AZ name used at index.html:54).
- index.html:7 meta description (176 chars, over the ~155 Google shows). It names "2023, 2024 və 2026 forumları" but not the upcoming 2027 forum.
- MISSING:
  - canonical
  - hreflang alternates (az/en/tr/x-default)
  - all Open Graph tags (og:title/description/image/url/locale) and all Twitter card tags
  - JSON-LD of any kind (no Organization, WebSite or Event)
  - meta robots, theme-color, apple-touch-icon, web manifest
  - any preload or fetchpriority
  - Search Console / analytics verification. There is no analytics at all.
- index.html:12 favicon is assets/img/logo/logo.png: 2560x1440, 161 KB, not square, no `sizes`. Every visitor downloads it.
- index.html:8-10: Google Fonts Manrope 400–800 with display=swap. Preconnects to fonts.googleapis.com and fonts.gstatic.com. The CSS link blocks rendering.
- index.html:11: style.css?v=35 blocks rendering (92 KB raw / 18.8 KB gzip).
- index.html:1462-1463: i18n.js?v=12 and main.js?v=14 are classic scripts at the end of body, without defer.
- og:image candidates:
  - assets/img/2027/forum-2027.jpg: 1600x900, 218 KB, the official 2027 creative. It is already used at index.html:383.
  - assets/img/2027/forum-2027-square.jpg: 1080x1080, 193 KB. Currently unused. It fits JSON-LD `image`.

================================================================
2. HEADINGS (site/index.html)
================================================================
Counts: H1 = 0, H2 = 23, H3 = 23, H4 = 15. There is no H1 anywhere. The natural one is the brand text at index.html:53 or the hero title.

Order (line: level, text):
- Hero slider. Only the first slide is visible, the others are display:none.
  - 127 H2 International Agro Business Forum 2027
  - 155 H2 International Agro Business Forum 2026
  - 175 H2 International Agro Business Forum 2024
  - 193 H2 International Agro Business Forum 2023
- 247 H2 Biletinizi indidən əldə edin
- 300 H2 Aqrar biznesin beynəlxalq görüş nöqtəsi (has an inline style font-size)
- 325 H2 Forum anları
- 378 H2 Forumdan son xəbərlər
  - 386 H3 IV Beynəlxalq Aqrar Biznes Forumu Bakıda keçiriləcək
  - 395 H3 International Agro Business Forum 2026
  - 404 H3 International Agro Business Forum 2024
  - 413 H3 International Agro Business Forum 2023
- 427 H2 Forumun buraxılışları
  - 438 H3 Üçüncü buraxılış
  - 450 H3 İkinci buraxılış
  - 462 H3 İlk beynəlxalq forum
- 476 H2 "2026" (year divider, a bare number)
- 488 H2 International Agro Business Forum 2026
  - 516 H3 Rəsmi açılış mərasimi
  - 527 H3 Üç istiqamətdə panel müzakirələri
  - 538 H3 Şəbəkələşmə və sərgi imkanları
  - 557 H3 Açılış və panel müzakirələri
    - 572 H4 Rəsmi açılış mərasimi
    - 593 H4 Aqrar sahədə dövlət dəstəyi və maliyyə imkanlarına çıxış
    - 610 H4 Aqrar istehsal vasitələri ilə təminat
    - 627 H4 Aqrar sahədə daxili və xarici bazarlara çıxışın asanlaşdırılması
  - 646 H3 Təşkilatçılar, sponsorlar və tərəfdaşlar
- 712 H2 "2024"
- 723 H2 International Agro Business Forum 2024
  - 744 H3 Açılış nitqi spikerləri və fəxri qonaqlar
  - 755 H3 Üç istiqamətdə panel müzakirələri
  - 766 H3 Beynəlxalq şirkət təqdimatları
- 779 H2 Panel müzakirələri
  - 794 / 812 / 830 H4 (the 3 panels of 2024; H3 is skipped)
- 855 H2 Açılış mərasimi spikerləri
- 878 H2 "2023"
- 889 H2 International Agro Business Forum 2023
  - 910 H3 Rəsmi açılış mərasimi və fəxri qonaqlar
  - 921 H3 Türkiyə və Azərbaycanın aqrar baxışı və müştərək hədəflər
  - 932 H3 Şəbəkələşmə və sərgi imkanları
- 945 H2 Seminar müzakirələri
  - 960 / 978 / 995 / 1013 / 1030 H4 (the 5 seminars of 2023; H3 is skipped)
- 1054 H2 Açılış mərasimi spikerləri
- 1107 H2 Təşkilatçılar və tərəfdaşlar
  - 1113 H3 Təşkilatçılar
  - 1128 H3 Bilet tərəfdaşı
  - 1140 H3 Tərəfdaşlar
- 1160 H2 Foruma sponsor olun
  - 1180 H3 Şərtləri öyrənin
- 1203 H2 Forumdan görüntülər
- 1255 H2 Növbəti Foruma biletlər
  - 1281 / 1291 / 1300 H4 Forum / Bölmələr / Əlaqə (footer; skips H3)
- 1345 H3 Forum proqramı (inside the modal)

Problems:
- Heading levels are skipped at 779→794, 945→960 and 1255→1281.
- Duplicate heading texts:
  - "International Agro Business Forum 2026/2024/2023" appears 3 times each (hero, news, detail section).
  - "Açılış mərasimi spikerləri" ×2 (855, 1054).
  - "Üç istiqamətdə panel müzakirələri" ×2 (527, 755).
  - "Şəbəkələşmə və sərgi imkanları" ×2 (538, 932).
- The year-divider H2s (476, 712, 878) are bare numbers.
- The restructure should give each page exactly one H1:
  - home: 2027 hero
  - /forums/YYYY: "International Agro Business Forum YYYY"
  - About: "Forum haqqında"

================================================================
3. ANCHORS / IDS
================================================================
Navigation-target ids, with who links to each (index.html line numbers):
- #top (116, the hero section): brand 48, nav brand 70, nav "Ana səhifə" 79
- #countdown (226): NOT linked
- #tickets (243): hero "Ətraflı məlumat" 138, news lead card 382, footer "2027 forumu" 1284
- #about (295): nav 80, footer 1283
- #reels (321): topbar "Video" 24, mobile-menu Video 101
- #news (374): nav 81
- #editions (423): nav 82
- #y2026 (472): nav 83 only
- #f2026 (483): hero 162, news 391, editions 440, footer 1285
- #y2024 (708): nav 84 only
- #f2024 (719): hero 181, news 400, editions 452, footer 1286
- #panels (775, 2024 panels only): footer "Panellər" 1293 only. The label implies all years.
- #speakers (851, 2024 speakers only): footer "Spikerlər" 1294 only
- #y2023 (874): nav 85 only
- #f2023 (885): hero 199, news 409, editions 464, footer 1287
- #seminars-2023 (941): NOT linked
- #speakers-2023 (1050): NOT linked
- #partners (1103): nav 86, footer 1296
- #sponsors (1154): nav 87 only
- #sponsorship (1155, empty alias span `class="anchor-alias"`): no internal link. It is kept for old external links, and the README mentions #sponsorship.
- #gallery (1199): topbar "Foto" 20, nav 88, mobile-menu Foto 97, footer 1295
- #cta (1250): NOT linked
- #contact (1273, the footer): nav 89, CTA "Tərəfdaşlıq üçün əlaqə" 1266

Who links where:
- Main nav (79-89) has 11 hash links.
- Footer (1283-1296) has 9 hash links. It links f-sections and panels/speakers. It does not link y-dividers, sponsors, news or reels.

JS-hook ids, not navigation:
- mainnav, navToggle, navlist, menuSearch, navSearch
- slider, dots, prev, next
- countdownGrid, cd-days, cd-hours, cd-mins, cd-secs, countdownLive, ticketDays
- reelsMarquee, reelsTrack, reelsPrev, reelsNext
- openProgram, forumInfoPdf, gallery-grid, totop, stickyCta
- programModal, programClose, reelModal, reelClose, reelVideo
- searchbox, searchInput, searchClose, searchResults
- lightbox, lbClose, lbPrev, lbImg, lbNext

What will break or matter in the restructure:
- main.js:94-101: scrollspy calls `document.querySelector(l.getAttribute("href"))` on every `.navlist > li > a`. A real URL such as "/forums/2026/" is not a valid selector, so it throws a SyntaxError and stops the rest of main.js. It must be guarded, for example by filtering on href starting with "#".
- The comment at main.js:91-93 is stale: it says #editions, while the shortcuts now point to #reels.
- Site search (main.js:220-370) indexes only the current page's DOM. On separate pages it can no longer find archive content unless a prebuilt JSON index is added.
- URL fragments never reach the server, so old links (#f2026, #y2024, #panels, #speakers-2023, #sponsorship…) cannot be 301-redirected. The new home needs a small JS hash→URL map:
  - #f2026, #y2026 → /forums/2026/
  - #f2024, #y2024, #panels, #speakers → /forums/2024/
  - #f2023, #y2023, #seminars-2023, #speakers-2023 → /forums/2023/
  - #tickets → Forum 2027 page
  - #about → About page
  - #sponsors, #sponsorship → wherever sponsorship lives

================================================================
4. ROBOTS / SITEMAP / URLS / HOSTING (live checks)
================================================================
- There is no robots.txt or sitemap.xml in the repo (`ls site/robots.txt site/sitemap.xml` reports both missing).
- Live https://agrobusiness.az/robots.txt returns 200, cache-control max-age=14400. It is Cloudflare's managed "content signals" preamble: 24 lines, all comments, no User-agent/Allow/Disallow/Sitemap directive. Cloudflare generates it; the origin has none.
- Live /sitemap.xml returns 404. The 404 is nginx's default page and shows "nginx/1.24.0 (Ubuntu)". There is no custom 404.html.
- Live /forums/2026 returns 404 today. The new paths need either directory/index.html output or nginx try_files. The nginx config is not in the repo: deploy.sh:16-20 only runs `nginx -t` and `systemctl reload nginx`.
- deploy.sh:13-14 runs `git fetch --prune` + `git reset --hard origin/main` in /var/www/agroforum.
  - The nginx docroot is evidently site/: live /README.md, /deploy.sh, /site/index.html and /.git/HEAD all return 404, which is good.
  - Because of reset --hard, generated pages must either be committed or built on the server. There is no build step today.
  - There is no Cloudflare cache purge after deploy.
- Duplicate hosts:
  - https://www.agrobusiness.az/ returns 200 with the same page, not a redirect.
  - /index.html returns 200.
  - http:// → https:// returns 301 (Cloudflare).
  - With no canonical, the www/apex/index.html variants can all be indexed. Add a canonical and a Cloudflare redirect rule www→apex.
- Caching:
  - HTML: cf-cache-status DYNAMIC, no cache-control (not edge-cached).
  - CSS, JS, JPG, MP4: cache-control max-age=14400 (4 h), cf HIT, brotli on text.
  - Cache-busting is by manual query strings only: style.css?v=35 (index.html:11), i18n.js?v=12 (1462), main.js?v=14 (1463), ziraat.png?v=2 (653, 679). No other image or video is versioned.
  - No HSTS header was returned.
- All asset paths are relative ("assets/…"), at index.html:11, 12, 1462, 1463, every img/src, data-src and data-pdf-*, and main.js:441 `fetch("assets/data/youtube.json")`. On pages at /forums/2026/ they will resolve to /forums/2026/assets/… and break. Use root-absolute /assets/… or a <base>.

================================================================
5. LANGUAGE SWITCHING AND SEO
================================================================
- The switchers are <button data-lang> elements (index.html:31-33, 92-94), not links. No URL changes and no per-language URL exists.
- The choice is stored in localStorage key "iabf-lang" (i18n.js:511, 562, 578).
- translate() (i18n.js:540-564):
  - swaps body text nodes whose trimmed text exactly matches a DICT key, collected once in collect() (i18n.js:516-527)
  - plus the attributes aria-label, placeholder and title (i18n.js:509)
  - sets html lang (i18n.js:557)
- It never translates <title>, the meta description or img `alt` ("alt" is not in ATTRS, i18n.js:509). Alt text stays AZ in EN/TR.
- Consequence: crawlers only ever see AZ. EN and TR content cannot be indexed, and there are no hreflang tags.
- Visitors who chose EN/TR see AZ text briefly, because translation runs after parse at the end of body.
- The dictionary has 353 keys. 50 of them (~14%) no longer match any string in index.html, for example "8–10 Oktyabr 2026 · Radisson Hotel", "Qeydiyyat açıqdır", "Sponsorlar · 2026" and "III forum Bakıda keçirildi".
  - "Nəticə tapılmadı" and "Ən azı 2 hərf yazın" are legitimately used at runtime by search (main.js:287, 302).
- The restructure should pre-render /, /en/, /tr/ (or /az/ /en/ /tr/) from the data files. Each page gets:
  - its own <title>, meta description, canonical
  - hreflang az/en/tr/x-default
  - og:locale az_AZ / en_US / tr_TR
  - The switcher becomes plain <a href> links. The runtime dictionary is then needed only for JS strings.

================================================================
6. CLOUDFLARE (live HTML vs local)
================================================================
Email obfuscation is ON. Live HTML differs from local in exactly these places:
- index.html:1184/1186 and :1303: the mailto links become `/cdn-cgi/l/email-protection#…` plus a `<span class="__cf_email__" data-cfemail=…>[email protected]</span>`.
- index.html:1462: Cloudflare injects `<script data-cfasync="false" src="/cdn-cgi/scripts/5c5dd728/cloudflare-static/email-decode.min.js">` immediately before i18n.js. It is a synchronous script and one extra request.

This will happen on every generated page that contains the email. Either disable it for the zone, or keep the injected root-absolute /cdn-cgi path in mind. Text that is not JS-decoded shows "[email protected]".

================================================================
7. THIRD-PARTY REQUESTS
================================================================
- fonts.googleapis.com: CSS, render-blocking (index.html:10).
- fonts.gstatic.com: Manrope variable woff2. Pages with Azerbaijani text need latin (24,436 B) and latin-ext (15,212 B, for ə ş ğ İ), about 39 KB.
- Cloudflare email-decode.min.js: same origin under /cdn-cgi.
- i.ytimg.com thumbnails (main.js:429): only if assets/data/youtube.json has videos. It is currently `{"channel":"UCjyY7hzq0x1bCNde1yjIOjw","videos":[]}`. The file is gitignored (.gitignore) and generated by scripts/youtube-feed.sh. It is fetched on every load with cache:"no-cache" (main.js:441).
- www.youtube-nocookie.com iframe: only when a YouTube reel is clicked (main.js:549).
- No analytics or tracking scripts.

================================================================
8. MEDIA INVENTORY (sizes from stat, pixels from sips/ffprobe)
================================================================
Totals: site/assets is 44 MB (img 15 MB, video 20 MB, docs 8.8 MB). Repo root photos/ is 3.6 MB, gitignored and not served.

Photos:
- 2023 (all 1600x1066/1068). Used: img1 184 KB, img3 463, img6 470, img7 370, img9 383, img10 450. Unused: img2 323, img4 200, img5 200, img8 188.
- 2024 (1600x894–1059). Used: img1 295, img2 340, img3 218, img5 332, img7 297, img8 323. Unused: img4 259, img6 206.
- 2026/banner.jpg: 1700x961, 486 KB.
- 2026/gallery: 25 files, g01–g28 (g15, g19 absent), 1040–1600 px wide, 49–340 KB each (g07 340, g08 214, g21 222, g25 213). About 3.6 MB together.
- 2026/teaser2.jpg (57 KB) and teaser3.jpg (64 KB): unused.
- 2027/forum-2027.jpg: 1600x900, 218 KB. 2027/forum-2027-square.jpg: 1080x1080, 193 KB, unused.

Panels:
- panels/2023 (5 files) and panels/2024 panel1–3: 1000x1000, 187–211 KB each.
- panels/2024/acilis.jpg: 226 KB, unused.
- panels/2026: acilis, panel1, panel2, panel3, poster are 800x1000, 77–122 KB.
- panels/2026/panel2.jpg.jpeg: 1280x1600, 310 KB, a stray duplicate, unused.

Speakers: speakers/2023 has 7 files at 500x462, 38–71 KB.

Logos:
- logo-trim.png: 1688x607, 81 KB. Displayed 62 px tall (style.css:161).
- logo-footer.png: 1680x599, 78 KB. Displayed 38/42 px (style.css:176, 819).
- logo-icon.png: 503x457, 41 KB.
- logo.png (favicon): 2560x1440, 161 KB.
- birbilet-logo.png: 700x259, 25 KB.
- birbilet-logo-trim.png: 664x181, 18 KB.
- birbilet-white.png: 2847x757, 33 KB. Displayed only 15 px tall (style.css:656).
- bagtech-white.png: 206x72, 8 KB.

Sponsors: 25 PNGs, 1.5 MB total. They are displayed at most 40–58 px tall (style.css:578, 1170, 1253), but:
- turkdunya.png 380x380 is 222 KB
- atib.png is 108 KB
- arb24 is 87 KB, aqromarket 80 KB
- ministry.png (105 KB) is unused

Videos: 7 reels, all h264 540x960 at 50–60 fps (60 fps: atib, dogan) with AAC 64 kbps, 20.5 MB total:
- reel-nigar-cagiris: 4.4 MB, 79 s
- reel-nigar-2: 3.3 MB, 51 s
- reel-dogan: 3.2 MB, 82 s
- reel-nigar-1: 3.1 MB, 55 s
- reel-atib: 2.8 MB, 79 s
- reel-hakan: 2.2 MB, 38 s
- reel-vidadi: 1.5 MB, 41 s
- Posters: 540x960, 27–48 KB each.

Docs:
- abf-2027-az.pdf 2.97 MB and abf-2027-en.pdf 3.44 MB: used (index.html:1182).
- Unused but deployed and public: iabf-2026-az.pdf 1.44 MB, iabf-2026-en.pdf 1.22 MB, agro-forum-3-program.docx 100 KB.

Unused files served publicly add up to about 5.3 MB: the 15 files listed above.

WebP: cwebp is at /opt/homebrew/bin/cwebp, and ffmpeg/ffprobe are also available. sips can read WebP but cannot write it; it can write AVIF and HEIC. Measured with cwebp -q75 (scratch copies only):
- banner.jpg: 486 KB → 166 KB full size → 54 KB at 800w
- 2023/img3: 463 → 173 → 66 KB
- 2023/img6: 470 → 180 → 70 KB
- 2024/img5: 332 → 104 → 39 KB
- gallery g07: 340 → 226 → 68 KB
- panels/2024/panel1: 208 → 69 → 47 KB
- PNG→WebP at q85: logo-trim 81→40, logo-footer 78→38, logo.png 161→46, birbilet-white 33→15, turkdunya 222→24, atib 108→25, logo-icon 41→21 KB. These are at original pixel size; resizing to display size would make them smaller still.

================================================================
9. IMAGE MARKUP
================================================================
- 127 <img>. 0 have width/height, 0 have decoding or fetchpriority. srcset appears only once: <picture> at index.html:147-150, where ≤640px swaps banner.jpg for 2023/img3.jpg.
- CSS aspect-ratio protects some containers from layout shift:
  - .edition__media (style.css:293)
  - .news-card__media (1138, 1149)
  - .panel-slide__media img (412, 414)
  - .reel-card (1081)
  - .leaf-photo (506)
- These have no protection, so they shift layout (CLS): gallery masonry (style.css:537-539, columns 4/3/2), about image (276), all logos.
- <img> without loading="lazy" (all load immediately):
  - 49 logo-trim, 70 logo-footer, 121 logo-icon (the hero image, which is fine eager)
  - 149 banner.jpg, 170 2024/img5, 188 2023/img6: slides 2–4. They sit in display:none slides but still download at load.
  - 272 logo-icon (ticket)
  - 310 2023/img3 (about)
  - 434 banner, 446 2024/img2, 458 2023/img9 (editions)
  - 1233–1244: all 12 gallery photos from 2023/2024. The 25 photos from 2026 above them ARE lazy.
  - 1262 birbilet-logo, 1277 logo-footer, 1308 birbilet-white, 1324 bagtech-white
  - 1458 lightbox `<img src="">`
- Other images that load immediately:
  - 2023 speaker photos are CSS background-image in inline style attributes (index.html:1062-1092), so they cannot be lazy-loaded.
  - The reel <video preload="none" poster=…> elements (index.html:332-356) fetch their 7 posters immediately.
- index.html:383 has an inline `onerror` fallback to 2026/gallery/g02.jpg.
- 20 inline style attributes in index.html.

================================================================
10. LCP AND FIRST-SCREEN WEIGHT
================================================================
The first active slide is the 2027 "brand" slide (index.html:119-143). It has no photo: a CSS radial-gradient background (style.css:1362-1366) plus logo-icon.png (index.html:121).
- On desktop the icon is 58% of a 420–640 px hero (style.css:205-206, 1368-1371). It has 2 drop-shadow filters and an infinite 7 s float animation, and is likely the LCP element.
- At ≤900px it fades to opacity .14 (style.css:1376). The LCP there is either that image or the H2 at index.html:127 (clamp 1.9–3.4rem, style.css:220), which depends on the Manrope swap.
- The masthead and topbar are hidden at ≤860px (style.css:807-808).

Critical bytes (HTML + CSS + JS + 3 logos + hero icon): 472 KB raw.
- Transfer for text: HTML 17.8 KB, CSS 18.8 KB, i18n 16.3 KB, main 7.7 KB gzip; live is brotli.
- Plus about 39 KB of fonts and the Google CSS.
- First-screen transfer is about 300 KB.

But everything without lazy loading is fetched in parallel at load, competing with the hero:
- about 5.9 MB on desktop, about 43 requests
- including 1.29 MB of the three hidden slide photos
- 2.4 MB of eager gallery images (2023/2024)
- 463 KB about photo, 1.1 MB of edition cards
- 161 KB favicon, 281 KB of reel posters, about 320 KB of speaker backgrounds
- Mobile is about 0.5 MB less, because img3 replaces banner.jpg.

Further weight on scroll:
- About 7.4 MB of lazy images (2026 gallery, panels, sponsors, 2027 creative).
- The reels, which are the biggest risk. When the marquee is visible, main.js:518-529 IntersectionObserver calls play() on every visible card's full MP4, i.e. 1.5–4.4 MB each, streamed and looping.
- main.js:461 clones every card, so there are 14 <video> elements.
- Total video exposure is up to 20.5 MB.

================================================================
11. CSS / JS COST AND HEAVY EFFECTS
================================================================
CSS: 91,962 B, 1606 lines.
- 32 of 261 class selectors match nothing in the HTML or JS. Examples: soon-banner*, teaser-*, reg-card*, program__*, photostrip*, slide__poster, ticket-promo__poster, speaker-tabs, sponsors-grid, sponsor-logo, partner-group--hero, section--dark, btn--dark.
- .is-animated (style.css:1077-1079) and .has-poster (1333-1359, including the :has() selector at 1358-1359) are never added by JS either.
- Many override layers were appended over time:
  - .sticky-cta is redefined at 886, 1214, 1219, 1234 and 1387.
  - .slide__media--brand img appears at 1271, then 1333 and 1368.
- The restructure is a good moment to consolidate.

JS: i18n.js is 60,604 B (mostly the dictionary) and main.js is 27,245 B. Both load on every page with no defer (index.html:1462-1463).

Heavy effects:
- backdrop-filter: blur at style.css:248 (.arrow on the hero), 692 (.searchbox overlay) and 1026 (.pmodal overlay).
- filter drop-shadow:
  - style.css:512 .leaf-photo: 7 circles; on hover it also transforms.
  - style.css:1297 .ticket3d__card: drop-shadow + mask (1299-1302) + preserve-3d + will-change (1296), running an infinite 6 s animation (1304-1305). The filter and mask are re-rasterized on every frame.
  - style.css:1370 hero icon: double drop-shadow + an infinite markfloat animation (1371-1373).
- mask-image at style.css:1073-1074 (reels edges), 1243-1244 (logo marquee), 1299-1302 (ticket) and 1341 (unused has-poster rule). mix-blend-mode soft-light on .ticket3d__shine (around style.css:1325).
- Infinite animations:
  - logoscroll 42 s (style.css:1246; reduced-motion respected at 1256)
  - ticketfloat (1304; reduced-motion at 1329)
  - markfloat (1371; reduced-motion at 1379)
  - soonPulse (382) and reelscroll (1077) are dead.
- There is no global prefers-reduced-motion rule. The hero fade (205-206) and the .reveal transitions ignore it.
- Big shadows:
  - 60 box-shadow declarations in total
  - --shadow-lg 0 24px 60px (style.css:30)
  - style.css:698 0 24px 60px
  - style.css:1032 0 26px 70px
  - style.css:1200 (unused class)
- Hover scale on images: .edition:hover img (295), gallery figure:hover img (544) and news-card:hover img (1140).
- JS loops:
  - The reels requestAnimationFrame loop (main.js:483-498) reschedules itself on every frame forever, even when the marquee is off-screen. It only skips the transform then.
  - Countdown setInterval 1 s (main.js:629), slider 6.5 s (main.js:33), ticket days 60 s (main.js:386).
  - Two scroll listeners without passive (main.js:79, 118). spy() reads getBoundingClientRect on about 11 targets per scroll event.

================================================================
12. CONTENT ISSUES THAT AFFECT SEO COPY
================================================================
- Hero ribbon (index.html:217-220): "2 Beynəlxalq forum" while 3 editions are completed. "85+ şirkət" and "3K+ ziyarətçi" do not add up from the per-edition figures, which are 55 + 30+ + 64 companies and 900+ / 900+ / 280 visitors (895-898, 730-731, 503-504). The same 3K+/85+/10+ figures repeat at 1164-1166.
- About text (302) names KOBSKA and Agro TV as organizers. The 2027 organizers are Biznes TV + Türk Dünyası Tarım Birliyi (1115-1122).
- The about badge reads "2023–2026" (312).
- The program modal date "9 Oktyabr 2026" (1346) conflicts with "8–9 Oktyabr 2026" everywhere else.
- The footer labels "Panellər" and "Spikerlər" (1293-1294) point to the 2024-only sections.

================================================================
13. RECOMMENDED OPTIMISATIONS (concrete)
================================================================
SEO:
1. One H1 per page, and no skipped heading levels.
2. Unique title (≤60 chars) and description (≤155) per page per language. Example for home: "IV Beynəlxalq Aqrar Biznes Forumu — 18 May 2027, Bakı". Fix the "İnternational" spelling.
3. Self-referencing canonical on the apex host, plus a 301 www→apex and /index.html→/ (Cloudflare redirect rule or nginx).
4. Pre-rendered language URLs with hreflang az/en/tr/x-default and <a> language links. The canonical for each language is its own URL.
5. OG/Twitter tags: og:image for 2027 from forum-2027.jpg (1600x900, or export 1200x630), og:type website, og:locale plus alternates.
6. JSON-LD:
   - home: Organization + WebSite
   - Forum 2027 page: Event with
     - name "IV International Agro Business Forum"
     - startDate 2027-05-18T09:00+04:00 (from data-target, index.html:226)
     - eventStatus EventScheduled, eventAttendanceMode OfflineEventAttendanceMode
     - location Place "Radisson Hotel", Bakı, AZ
     - organizer [Biznes TV, Türk Dünyası Tarım Birliği]
     - offers.url https://birbilet.az/az/tedbir/iv-beynelxalq-aqrar-biznes-forum
     - image: the 2027 creative plus the square version
   - archive pages: Event (past dates 2026-10-08/09, 2024-02-20/21, 2023-02-28 to 03-01; venues Radisson Hotel / Baku Marriott Boulevard) + BreadcrumbList.
7. Commit a site/robots.txt with `Sitemap: https://agrobusiness.az/sitemap.xml`, and check the Cloudflare managed-robots setting so it merges rather than replaces. Generate sitemap.xml with xhtml:link alternates for all pages × 3 languages.
8. Custom 404.html (nginx error_page) and nginx try_files for directory URLs.
9. A hash-redirect map on the home page for legacy anchors (section 3).
10. Guard main.js:98 against non-hash hrefs.
11. Use root-absolute asset paths.
12. Add "alt" to the i18n ATTRS, or render alts per language.
13. Proper favicon set: a square icon derived from logo-icon.png (32 px ICO/PNG, 180 px apple-touch-icon, optionally SVG) instead of the 2560x1440 logo.png.

Performance:
1. Hero:
   - Add fetchpriority="high" to logo-icon.png (index.html:121) and convert it to WebP (~21 KB), or inline it as SVG.
   - Self-host Manrope latin + latin-ext woff2 (~39 KB) with a <link rel="preload"> for latin-ext/latin. This drops the two Google origins and the render-blocking CSS.
   - Preload the hero photo only if the 2027 slide ever uses one.
2. Do not load the images of slides 2–4 up front. Use loading="lazy" (index.html:149, 170, 188) or let JS set src on first advance. This saves about 1.29 MB of the initial load.
3. Add loading="lazy" decoding="async" to every below-fold <img>:
   - 310, 434, 446, 458, 1233–1244, 1262, 1277, 1308, 1324
   - and the 2023 speakers (switch from background-image to <img>, index.html:1062-1092)
4. Add width and height to every <img>. The per-forum data files should carry dimensions, so the generator can emit them automatically.
5. Generate responsive WebP (or AVIF via sips) at about 480/800/1200/1600w with JPEG fallback in <picture>/srcset + sizes:
   - gallery tiles are about 290 px wide at 4 columns, so 600w covers 2x
   - news/edition cards: 800w
   - lightbox: 1600w
   - Measured savings are 60–90% per photo (section 8).
6. Resize logos to about 2× their display size:
   - logo-trim to ~350x126, logo-footer to ~300x107, birbilet-white to ~120x32
   - sponsors to ≤160 px tall WebP (turkdunya 222 KB → ~10 KB)
7. Reels:
   - Show the poster only. Load and play the MP4 on hover/click, or use dedicated 5–8 s, 30 fps, ~360w, audio-less preview clips (~150–300 KB) and load the full MP4 only in the modal (main.js:537-543).
   - Re-encode the full reels at 30 fps (currently 50/60).
   - Stop the rAF loop while the marquee is off-screen.
   - Avoid cloning <video> elements (main.js:461); clone posters instead.
8. Effects:
   - Pause the ticketfloat, markfloat and logo-marquee animations when off-screen (IntersectionObserver + a class).
   - Drop drop-shadow filters on animated elements (style.css:1297, 1370) in favour of a static shadow layer.
   - Add a global prefers-reduced-motion rule.
   - Mark the scroll listeners passive and move scrollspy to IntersectionObserver.
9. CSS/JS:
   - Remove the 32 dead classes and the duplicate override blocks.
   - Once languages are pre-rendered, ship i18n.js only for runtime strings, or drop it.
   - Load scripts with defer.
10. Caching and deploy:
    - Use fingerprinted asset names, or keep ?v= but extend it to images.
    - Serve /assets/ with `Cache-Control: public, max-age=31536000, immutable` from nginx and give HTML a short TTL.
    - Add a Cloudflare cache rule for HTML and a purge step in deploy.sh.
11. Remove the unused public files: about 5.3 MB, including the stray panels/2026/panel2.jpg.jpeg, the 2026 PDFs and the .docx (section 8).

Live checks were plain curl requests to agrobusiness.az, www.agrobusiness.az and fonts.googleapis.com. Scratch outputs (live.html, WebP test files) are in /private/tmp/claude-501/-Users-ibrahim-Desktop-projects-agroforum/e4205d32-2982-408a-8ebb-efd1dce77ceb/scratchpad/ and are not part of the project.