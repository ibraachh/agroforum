DESIGN AUDIT: site/assets/css/style.css (1606 lines) checked against site/index.html (1465 lines) and assets/js/main.js
This was an audit only. No project files were changed. Paths below are under /Users/ibrahim/Desktop/projects/agroforum/site/ and "css:N", "html:N" and "js:N" are line numbers. The stylesheet is loaded as style.css?v=35 (html:11). The only font is Manrope 400–800 from Google Fonts (html:10).

How it was checked: a script pulled every .class and #id token from every CSS selector (comments ignored) and compared it with the class/id attributes in index.html and with the strings in main.js and i18n.js. Anything that only looked like a JS match was then checked by hand. Contrast ratios were calculated with the WCAG 2.x formula. I could not check the rendered page in a browser: the file:// preview loaded without CSS, and starting a server would have meant adding .claude/launch.json to the project. So every layout claim below comes from reading the code.

====================================================================
1. FILE STRUCTURE: THE BASE AND THE LAYERS ADDED LATER
====================================================================
- L0, the base system (css:1–881): tokens (6–38), reset (40–57), section/eyebrow (59–69), year divider (71–83), per-year tones (85–122), section-head (124–128), header and nav (130–197), hero (199–264), about (266–282), editions (284–307), doclist (309–327), 2026 leftovers (329–390), panels (392–452), speakers (454–532), gallery and lightbox (534–559), partners (561–586), sponsorship (588–625), CTA and ticket box (627–656), footer (658–676), totop and reveal (678–685), search (687–735), responsive rules (737–881).
- L1, the "Task" layers (css:883–1010): sticky red CTA "Task 1" (883–900), program "Task 2" (902–919, all dead), sponsor logo wall "Task 5" (921–932, all dead), countdown (934–954), ticket banner v1 (956–981), partner groups (983–1010).
- L2 (css:1012–1176): program CTA and modal (1012–1065), reels (1067–1104), sponsorship band "Task 4" (1106–1115), BagTech credit (1117–1127), anchor alias (1129–1130), news (1132–1159), compact #partners (1161–1176).
- L3, a patch layer (css:1179–1389) that re-declares many earlier components:
  - reels nav (1179–1188) and YouTube cards (1190–1194)
  - ticket banner v2 (1196–1211)
  - sticky CTA rewrites (1213–1220, 1233–1235, 1386–1389)
  - brand-chip (1222–1226)
  - poster hidden (1237–1238)
  - logo marquee (1240–1256)
  - banner actions (1258–1267)
  - hero brand slide (1269–1273)
  - desktop nav (1275–1279)
  - bigger BirBilet logo (1281–1284)
  - 3D ticket (1286–1329)
  - hero has-poster (1331–1359)
  - hero glow (1361–1379)
  - 2026 poster size (1381–1384)
- L4, merged from a teammate (css:1391–1606). It has 70 of the file's 74 !important declarations, with comments in Azerbaijani. It contains:
  - "2023 speaker shrink" (1392–1420)
  - "unified opening speakers" (1421–1463)
  - "2023 speaker cards full width" (1464–1568, 68 !important)
  - stray rules with no header: #partners logo mix-blend (1569–1572), .speaker-list (1573–1604), 2023 vignette off (1605–1606).

Where the 74 !important declarations are:
- css:91, 98, 104 (per-year ribbon and avatar tones). They are needed only because index.html puts inline background:var(--green-700) on the ribbons (html:499, 727, 893).
- css:1329 (reduced motion).
- css:1409–1410.
- css:1468–1566 (68 declarations).

====================================================================
2. DESIGN TOKENS (:root, css:6–38)
====================================================================
Defined tokens:
- Greens: --green-900 #0c3d22 through --green-400 #45b562.
- Accents: --lime-500 #a9c21f, --lime-400 #c2d637, --mint-300, --mint-100.
- Ink: --ink-900/700/500/300.
- Surfaces: --paper #fff, --paper-2 #f4f7f4, --paper-3 #eef2ee, --line #dfe6df.
- Shadows: --shadow-sm/md/lg.
- Layout and type: --maxw 1200px, --radius 14px, --serif, --sans.

Problems:
- Unused tokens: --green-400, --mint-300 and --serif have 0 uses. --maxw and --sans are used once each.
- Undefined token: var(--ink) at css:703, 711 and 724 (search input, close button hover, hit title). That colour falls back to inherited text.
- There is no spacing, type-scale, radius-scale, z-index or focus-ring token.
- The file has about 80 distinct hex colours (85 matches, minus #f2024/#f2023/#f2026, which are ID selectors). Colours outside the palette:
  - Gold/yellow: #ffd44d, #f4b019, #e0a400, #b8860b, #f0c24b, #3a2c00, #8a6a12, #1c1400, #fff7e2, #ffe7b0, #ffe07a, #f6bd3c, #fffdf5, #fffef8, #f6f3e4 (css:937–946, 996–1001, 1109–1115, 1152, 1197–1208, 1294–1322).
  - Red: #d92d20 and #b42318 (css:889, 895, 1092, 1192).
  - Blue: #2563eb, #12467a, #e6f0fb (css:574, 584).
  - Bootstrap/Tailwind values from the teammate merge: #198754, #146c43, #166534, #111827, #4b5563, #5b665e, #162119, rgba(25,135,84,.12), rgba(15,81,50,.12/.14) (css:1425, 1459–1460, 1482, 1508, 1552, 1559, 1587, 1598, 1602).
  - 2023 teal: #14514a, #1f8a7c, #1d7568, #123f39, #b6e6d2, #e8f3f2 (css:101–111).
  - 2024 green: #23583c, #3c9060, #2f7a50, #edf4ef (css:89–98).
  - Search greys: #e6ece8, #8fa398, #7f9287, #f0f4f1, #f2f8f4, #6f8479 (css:700–725).
  - About 12 hard-coded pale greens for text on dark: #a9cbb4, #8fb79c, #7ba98a, #cfe6d6, #d7ecdd, #dcefe1, #eafaef, #c3e2cd, #cfe8d7, #9fc5ad, #dfeee4, #cfe8d7.
- Stale comment: css:86 says 2023 is "mint leaf #90D8B4", but the code uses teal #1f8a7c (css:101).

====================================================================
3. TYPOGRAPHY AND SPACING
====================================================================
- There are 65 distinct font-size values (.6rem to clamp(2.6rem,7vw,4.4rem), plus a stray 13px at css:1585).
- Section titles use 8 different clamp() values:
  - .section-head h2 1.7/3.4vw/2.5 (125)
  - inline about h2 1.7/3.4vw/2.4 (html:300)
  - .sponsor-cta h2 1.7/3.4/2.4 (592), overridden to 1.9/3.6/2.7 (1114)
  - .cta h2 1.6/3.2/2.3 (638)
  - .ticket-promo__title 1.7/3.6/2.6 (963)
  - .materials-head h3 1.4/2.6/1.9 (371)
  - .news-card--lead h3 1.3/2.4/1.75 (1151)
  - slide h2 1.9/4.6/3.4 (224); mobile 1.7/7.4vw/2.2 (833)
  - year 2.6/7/4.4 (81)
- All headings are weight 800 (css:55). There is no <h1> on the page (0 matches in index.html). The masthead title (html:53) is a <strong> and the hero titles are <h2>.
- Micro text below 10px, uppercase, wide tracking:
  - .6rem: css:358 (dead), 581 (dead), 1265 (live: "Rəsmi bilet tərəfdaşı" in the ticket banner)
  - .62rem: css:650, 655, 1192, 1313
  - .66rem: css:1053
- Uppercase letter-spacing takes 11 different values (.03em to .22em).
- Spacing has no scale:
  - .section is 74px (59) and 52px at ≤560 (870). Year blocks are 32/54/58px through ID overrides (116–122).
  - .section-head margin-bottom is 40px (124) or 26px inside year blocks (120–121).
  - 38px gaps are hard-coded inline (html:499, 508, 727, 893) and at css:338.
  - .materials-head uses 36/20px (370).

====================================================================
4. RADII, SHADOWS, HOVER: INCONSISTENCIES
====================================================================
- Radii: 23 distinct values.
  - var(--radius)=14px ×10, 12px ×9, 100px ×8 and 999px ×4 (both pill), 8px ×6, 10px ×6, 16px ×6, 20px ×3, 18px ×3, 7px, 6px, 14px literal, 5px, 4px, 3px, 2px, 24px (632), 26px (485).
  - Cards alone use 12/14/16/18/20px: partner 14 (566) then 12 (1168); news 14; teaser 16; reg/sponsor card 20; ticket3d 18; reel 16.
- Shadows: --shadow-sm/md are used ×30, but there are 22 one-off box-shadows besides. Examples: coloured glows 0 8px 22px rgba(194,214,55,.3) at 969 and rgba(244,176,25,.4) at 1205; the red glow at 890; the gold ring 0 0 0 3px #f4b019 at 1200; the drop-shadow glow at 1370.
- Hover lift: -1px, -2px, -3px, -4px (470, 926, 1137), -5px (515, 575) and -6px (292).
- Image zoom on hover: 1.06 (295), 1.07 (544), 1.04 (1140).

====================================================================
5. COMPONENT-BY-COMPONENT
====================================================================
Buttons (css:230–241, 643–644, 969–971, 1205–1206, 1229–1231, 1260):
- .btn base, plus primary, ghost, dark (dead) and ticket. .btn--ticket (643) duplicates .btn--primary (236) almost exactly.
- .btn--buy is defined three times: lime (969), then a gold gradient (1205), then a 58px height inside the banner (1260).
- Inside .reg-card and .sponsor-card, .btn--primary is forced to white (355, 617).
- Inline styles on the button rows: html:133, 161, 1266.
- White text on the hover colour green-500 is 3.43:1 (237), which fails AA.

Section patterns:
- .section, .section--tint and .section-head are fine. .section--dark (61, 69, 127, 128) is dead.
- .eyebrow (63–69) is the label primitive, but about 9 other label variants re-implement it: .year-divider__label 80, .reg-card__label 347, .sponsor-card__label 610, .countdown__eyebrow 941, .ticket-promo__eyebrow 962, .partner-group__title 988, .ticket3d__kicker 1309, .searchbox__ctx 720, .speaker-stage__badge 494.
- There are also about 10 pill/tag implementations: .slide__tag 219, .doctag__type 319, .doctag__sub 323, .news-card__tag 1143, .agenda-panel 1050, .ticket-promo__soon-tag 976, .partner__role 580, .soon-banner__badge 376, .reel-card__yt 1192, #programModal .agenda-role 1454.

Year dividers (css:71–83, 89, 101–102):
- Each is a gradient band with decorative circles in ::before/::after (76–77).
- Edition colours are applied by ID (#y2024, #y2023, #f2024, #panels, #speakers, #f2023, #seminars-2023, #speakers-2023, css:88–122). That cannot carry over to generated per-forum pages; it should become a [data-edition] or --edition-accent custom property.
- 2026 has no tone (it uses the brand default). #f2026 stays white while the 2024/2023 blocks are tinted.

Ribbons (stat strips, css:258–264, 821–823, 842–845):
- The edition ribbons are built with inline style and a nested .container with padding:0 (html:499–500, 727–728, 893–894). The !important at 91/104 is only there to beat that inline style. This needs a .ribbon--inset variant.
- Stats appear in 4 other shapes as well: .sponsor-stats (595–597), .about-media__badge (277–282), .cd-cell (944–946), .ticket3d__days (1320).

Doclists (css:309–327, 867–868, 94, 107):
- Clean "president.az rows" pattern. Used in #f2026, #f2024 and #f2023 (html:508, 736, 902).
- .doctag__type is also borrowed as a label in .program-cta (html:546) and .pmodal (html:1344).

Panel sliders (css:400–434, 95–97, 108–110, 414):
- .panel-slider, .panel-track and .panel-slide are good and reusable.
- The poster ratio changes by ID: #f2026 is 4:5 contain (414); others are 1:1 cover (412). This needs a modifier.
- .pslider-arrow sits at a fixed top:180px (426), so it is not centred on the 2026 4:5 posters. The arrows are hidden at ≤760 (434).
- Speaker lists use two components:
  - 2026 uses the teammate's .speaker-list (html:574 and others; css:1573–1604, px font size, Bootstrap green dot #198754).
  - 2024 and 2023 use .panel__speakers (html:796 and others; css:448–452, 424).
- .panel__no defaults to --lime-500 (444). Only #panels and #seminars-2023 override it, so in #f2026 the labels "Açılış"/"Panel 1" render lime on white at 2.01:1.
- Dead parts: .panels, .panels--2col, .panel, .panel__head (436–447 partly) and .panel-slide__media--empty (415–420).

Speakers:
- 2024: .speaker cards (466–479). Rewritten three more times: tone (98, !important), mobile (857–861), teammate (1422–1437).
- 2023: the "leaf/lens stage" (482–532, 111–112) is first shrunk (1393–1420) and then fully neutralised with !important into white row cards (1465–1568), plus 1606. The 2023 stage design is therefore dead weight, but it is still parsed and fought. The two speaker grids also respond differently:
  - 2024: auto-fill minmax(230px)
  - 2023: 3 columns, dropping straight to 1 at ≤960 (1564)
- The teammate block (1439–1452) turns the modal's .agenda-speakers into a card grid. The base bullet li::before (1056, left:0) was not removed, so the dot sits at the edge of each card.

Partners (css:561–586, 847–854, 983–1010, 1161–1176, 1569–1572):
- Base .partner is 190px wide (566). #partners overrides it to 156px (1168) with ID specificity, and that is the only place .partner is used. The 2026 partner list uses .logo-chip and the marquee instead (1240–1256).
- .partner--ticket::before is blue #2563eb (574).
- Dead: .partner-group--hero (995–1010), .partner__role and .is-ticket (580–584).
- css:1569 adds mix-blend-mode:multiply to the logos.
- The 2026 marquee clones carry aria-hidden and tabindex=-1, which is good. tabindex on the <div> clones is pointless (html:685 and others).

Galleries (css:534–559, 742, 865–866):
- CSS columns masonry 4/3/2. Captions appear only on hover (546–550), so they are invisible on touch and to keyboard users.
- The lightbox (553–559) is reused for the posters.

Footer (css:658–676, 653–656, 1117–1127, 824, 873–880): consistent and fine. Tap targets are 34px (674).

Nav, desktop (css:171–197, 1275–1279): sticky green bar. .navlist uses flex-wrap:wrap (177), so 11 links in EN/TR can wrap onto two rows. This is not verified in a browser.

Nav, mobile (css:746–803, 804–825):
- The burger appears at ≤1100px (748), not 1024. The 1024 query (740) only handles grids. .mainnav__brand only shows at ≤860 (818), so between 861 and 1100 the bar is empty apart from the burger.
- Bug: the @media (min-width:1025px) rule .navlist a {padding-left/right:8px} (1276–1277) comes after the ≤1100 rule .navlist a {padding:14px 22px} (766). In the 1025–1100px range the open dropdown therefore gets 8px side padding.
- Fragile details: the dropdown height is hard-coded as calc(100dvh - 62px) (760), and an nth-last-child(2) border hack sits at 769.

Modals:
- .searchbox (690–725, backdrop blur at 692)
- .pmodal (1024–1065, blur at 1026)
- .reel-modal (1095–1104, 1193–1194)
- .lightbox (553–559)

Close buttons:
- .lightbox__close: no padding (556)
- .searchbox__close / .pmodal__close: padding 0 4px (707, 1041)
- .reel-modal__close: 44px (1101)

None of the modals move focus into themselves, trap focus or return it on close (js:586–597, js:143–147). The lightbox has no role="dialog" (html:1455) and its image alt is always empty (html:1458).

z-index values: nav 60, totop 80, sticky-cta 90, search 120, pmodal 130, reel 140, lightbox 200. There are no tokens for them.

Other components:
- Countdown (934–954): a yellow gradient band, off palette.
- Ticket promo (956–981, 1196–1211, 1258–1267, 1282–1283, 1289–1290): rewritten across 5 layers. Its grid (961, 980) is replaced by flex (1199, 1209), and it has yellow inset side lines (1197, 1208).
- 3D ticket (1286–1329): tilt, float animation, a mix-blend shine and drop-shadow.
- Hero 2027 slide (1269–1273, 1331–1379): glowing mark with drop-shadow glow, concentric rings and a float animation (1361–1379). The has-poster branch (1331–1359) is dead: nothing in the JS adds .has-poster, and .slide__poster is not in the HTML.
- Sticky CTA (886–900, 1213–1220, 1233–1235, 1386–1389): padding, gap and alignment are redefined 4 times. The final values come from 1387 and 1234. The span border added at 1216 is undone at 1235.
- .brand-chip img height is set 4 times (1224, 1267, 1283; --sm at 1226 and 1284, dead).
- Gold sponsorship band (#sponsors.sponsorship--spot, 1106–1115).
- .reg-card (340–359, dead) is a copy of .sponsor-card (603–622).

Decorative circle blobs appear in 8 places: 76–77, 345, 608, 635–636, 938, 959, 1111, plus the stage texture at 487–493.

====================================================================
6. DEAD SELECTORS (not in index.html and never added by JS)
====================================================================
- .section--dark (61, 69, 127, 128)
- .btn--dark (240–241)
- .edition__year.is-next (300)
- .teaser-grid, .teaser-tile, .teaser-tile--light, .teaser-tile--green (330–336)
- .reg-card, .reg-card__label, .reg-card__partner (340–359)
- .soon-banner, .soon-banner__badge and @keyframes soonPulse (374–384)
- .photostrip, .photostrip__cap (386–390)
- .panelyear__title (396–399)
- .panel-slide__media--empty (415–420)
- .panels, .panels--2col, .panel, .panel__head (436–445). The JS matches for these were false positives.
- .speaker-tabs (457–462)
- .speaker-group (464–465). The JS that drives it (js:121–133) is also dead, because #speakerTabs does not exist.
- .partner__role, .is-ticket (580–584)
- .program, .program__head, .program__note, .program__list, .program__time, .program__act (905–919)
- .sponsors-grid, .sponsor-logo (924–932)
- .partner-group--hero (995–1010)
- .pmodal__note (1044)
- .reels-marquee.is-animated and @keyframes reelscroll (1077–1079). The reels are now driven by JS (js:455+).
- .ticket-promo__poster (1200–1202, 1210, 1238)
- .sticky-cta__logo (1215, 1220)
- .brand-chip--sm (1225–1226, 1284)
- .slide__poster and .has-poster (1331–1359)

Effectively dead because later rules override everything: the 2023 stage styling (111–112, 482–532, 1393–1420). The .speaker-stage::before texture is cancelled at 1466–1468.

All IDs used in CSS exist in the HTML.

Rough total: about 260 lines of the file are dead or fully overridden (329–390, 436–447, 457–465, 482–532, 902–932, 995–1010, 1331–1359, 1393–1420, plus scattered rules).

====================================================================
7. ACCESSIBILITY
====================================================================
Contrast failures (WCAG AA 4.5:1 for normal text):
- --ink-300 #8a978f, used for dates, meta and small captions (169, 302, 324, 586, 650, 908, 1044, 1057, 1144, 1265, 1313):
  - on white: 3.04
  - on --paper-2: 2.82
  - on the 2024 tint: 2.72
  - on the ticket stub #f6f3e4: 2.73
- .panel__no lime-500 on white in #f2026: 2.01 (444).
- Ribbon labels #a9cbb4 (264):
  - on green-700 (the 2026 inline ribbon): 4.22
  - on 2024 #2f7a50: 2.96
  - on 2023 #1d7568: 3.13
- Year-divider meta (82), placed by space-between on the light end of each gradient:
  - 2024: #cfe6d6 on #3c9060 = 2.98; label lime-400 on #3c9060 = 2.42
  - 2023: #cfe6d6 on #1f8a7c = 3.20; label #b6e6d2 = 3.06; white year = 4.21
- Countdown eyebrow green-700 on #f4b019: 3.93 (941).
- Sponsorship eyebrow #b8860b on #fff7e2–#ffe7b0: 3.05–2.68 (1113).
- Search: snippet #6f8479 = 4.00, empty state #7f9287 = 3.30, close #8fa398 = 2.67 (708, 713, 725).
- Ticket lead #c3e2cd on the green-600 end: 3.87 (964).
- .btn--primary:hover white on green-500: 3.43 (237).
- Opacity lowers contrast further on .topbar__left a (.85, 140), .lang button (.7, 145) and .footer__ticket (.8, 653).

Passing pairs: white on green-600/700, footer links (6.97), nav (6.90), the buy button (7.19).

Focus states:
- Only one custom focus style exists: .ticket3d:focus-visible (1326).
- Focus outlines are removed on the search input (703) and on .searchbox__hit:focus (719), with only a light background as replacement.
- Everything else relies on the browser default ring, with no token, which is poorly visible on the dark green bands and the yellow button.

Keyboard access:
- The poster triggers are <a class="panel-slide__media" data-src> with no href (html:493, 567, 588, 605, 622, 789, 807, 825, 955, 973, 990, 1008, 1025), so they cannot be focused.
- Gallery <figure> items (html:1207–1244) are click-only.

Motion:
- The hero auto-advances every 6.5s with no pause control and no reduced-motion check (js:33). This is a WCAG 2.2.2 issue.
- Reduced motion is honoured only by the logo marquee (1256), the 3D ticket (1329), the hero mark (1379) and the reels JS (js:463). It is not honoured by .reveal (684), smooth scroll (42), the slide fade (205) or the hover transforms.
- .reveal hides content at opacity 0 until IntersectionObserver fires (684; fallback at js:171).

Tap targets under 44px:
- .dot 34×5px (255), used on mobile
- .socials a 26px (152) and .lang button about 22px (145), desktop only
- .footer__socials 34px (674)
- .reels-nav__btn about 40px (1182)
- .navlist__media a about 33px (796)
- the modal close buttons (556, 707, 1041)

Structure: no <h1>. The footer uses <h4> without any h2/h3 above it in the footer.

====================================================================
8. RECOMMENDATION FOR A CLEANER DESIGN SYSTEM
====================================================================
Goal: a premium international B2B event site, restrained, with no glassmorphism or glows.

Start a fresh stylesheet, split into tokens, base, components and utilities. Do not try to clean up these layers in place.

Tokens to define:
- Keep the green scale 900/800/700/600 and --ink-900/700/500, --paper, --paper-2, --line.
- Replace --ink-300 with a muted ink of at least 4.5:1, for example around #5f6d65.
- Keep one accent, lime, used only on dark backgrounds.
- If the client's ticket spec (the "TZ #1" comment at 1196) requires yellow, keep a single --accent-ticket token with a dark-text pair. Drop red, blue and the Bootstrap colours.
- Add a spacing scale (4/8/12/16/24/32/48/72).
- Add a type scale of about 8 steps, with one h2 clamp and no sizes below .75rem.
- Radii: 6/10/14 plus pill.
- Shadows: sm, md and an overlay shadow only.
- z-index tokens.
- A global :focus-visible ring token.

Keep (refactor) as the base:
1. .container, .section/.section--tint, .section-head, .eyebrow as the single label primitive, and one .tag/pill primitive.
2. .btn plus primary, ghost-on-dark and secondary-on-light, and one flat ticket/accent variant to replace .btn--buy, .btn--ticket and the gradients.
3. .year-divider without the blobs, driven by --edition-accent from [data-edition]. Use it as the archive page header (/forums/2026, 2024, 2023).
4. .ribbon stat strip with an inset variant, replacing the inline styles.
5. .doclist/.docrow/.doctag for the archive "what happened" rows.
6. .panel-slider/.panel-slide with a portrait modifier, merging .speaker-list into .panel__speakers. Put the lightbox hook on a data attribute on a real <button> or <a href>.
7. .speaker card (the 2024 style) as the only speaker component, with optional photo. Move the 2023 markup to it.
8. .partner card (the compact #partners size as default) plus .partner-group. .logo-chip as a static wall on archive pages; the marquee is optional.
9. .news-card and .edition card (the archive index).
10. .gallery plus the lightbox, with keyboard support and visible captions.
11. .footer.
12. .mainnav/.navlist with the mobile dropdown and the 1025–1100 bug fixed. Use one breakpoint, set by the shorter new nav (Home, About, Forum 2027, Archive, Partners, Gallery, Contact).
13. .agenda-item, rendered inline on the Forum 2027 and archive pages rather than only in a modal.
14. .pmodal, .searchbox and .lightbox as one modal primitive with a focus trap and no backdrop blur.
15. .countdown, restyled in brand colours as a calm inline strip.
16. A single .cta band plus .ticket-box.

Remove:
- Everything in section 6.
- The 2023 leaf stage and the whole L4 !important block (1391–1606). Keep only the ideas that are actually used.
- .ticket3d (1286–1329).
- The hero glow, rings and float, and the has-poster branch (1331–1379).
- All decorative circle ::before/::after blobs.
- backdrop-filter at 248, 692 and 1026.
- The yellow inset side lines (1197, 1208) and the gold #sponsors band (1106–1115).
- The red sticky CTA colour (889). Keep the CTA in the accent colour.
- The blue .partner--ticket bar (574).
- Hover image zooms and the varied lift values. Use a single subtle hover, or none.
- ID-scoped styling (#f2024, #panels, #speakers, #partners, #sponsors, #speakers-2023, #programModal, #f2026). Every template and every per-forum data page needs class or data-attribute hooks instead.
- All 20 inline style attributes in index.html (html:133, 161, 300, 499, 500, 508, 727, 728, 893, 894, 1062–1092 [the 7 speaker photos, replaced by <img> or a CSS variable], 1254, 1256, 1266).