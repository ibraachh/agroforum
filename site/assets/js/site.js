/* Agro Biznes Forum — site.js (vanilla, defer) */
(function () {
	"use strict";
	var d = document, R = d.documentElement, W = window;
	var mq = function (q) { return !!(W.matchMedia && W.matchMedia(q).matches); };
	var reduce = mq("(prefers-reduced-motion: reduce)");
	var $$ = function (s, c) { return [].slice.call((c || d).querySelectorAll(s)); };
	var on = function (n, e, f, o) { n.addEventListener(e, f, o); };
	var at = function (n, k) { return n.getAttribute(k); };
	var YT = /^[A-Za-z0-9_-]{11}$/;
	var FOC = 'a[href],button:not([disabled]),input,select,textarea,[tabindex]:not([tabindex="-1"])';
	var L = { az: ["Bağla", "Əvvəlki", "Növbəti", "Şəkil baxışı", "Video"], en: ["Close", "Previous", "Next", "Image viewer", "Video"], tr: ["Kapat", "Önceki", "Sonraki", "Görsel görüntüleyici", "Video"] };
	L = L[(R.lang || "az").slice(0, 2)] || L.az;
	function el(tag, cls, at) {
		var n = d.createElement(tag);
		if (cls) n.className = cls;
		for (var k in at) n.setAttribute(k, at[k]);
		return n;
	}
	function btn(cls, label, path) {
		var b = el("button", cls, { type: "button", "aria-label": label });
		b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + path +
			'" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
		return b;
	}
	/* modal <dialog>: backdrop click closes, focus returns to opener */
	function dialog(id, onClose) {
		var g = el("dialog", id, { id: id });
		g.opener = null;
		d.body.appendChild(g);
		on(g, "click", function (e) { if (e.target === g) shut(g); });
		on(g, "close", function () {
			R.classList.remove("has-dialog");
			onClose();
			if (g.opener) g.opener.focus();
			g.opener = null;
		});
		var x = btn(id + "__close", L[0], "M6 6l12 12M18 6L6 18");
		on(x, "click", function () { shut(g); });
		g.x = x;
		return g;
	}
	function show(g, from) {
		g.opener = from && at(from, "aria-hidden") !== "true" ? from : null;
		if (!g.open) g.showModal();
		R.classList.add("has-dialog");
		g.x.focus();
	}
	function shut(g) { if (g.open) g.close(); }
	/* HEADER: burger drawer, dropdowns, shrink on scroll */
	(function () {
		var hd = d.querySelector(".site-header");
		if (!hd) return;
		var nav = d.getElementById("site-nav"), bg = hd.querySelector(".nav-burger");
		var tg = $$(".nav__toggle", hd), open = false;
		var sub = function (t) { return d.getElementById(at(t, "aria-controls")); };
		var links = function (t) { var s = sub(t); return s ? $$("a[href]", s) : []; };
		function setSub(t, on) {
			t.setAttribute("aria-expanded", String(on));
			var li = t.closest(".nav__item");
			if (li) li.classList.toggle("is-open", on);
		}
		function closeSubs(keep) { tg.forEach(function (t) { if (t !== keep) setSub(t, false); }); }
		tg.forEach(function (t) {
			on(t, "click", function () {
				var on = at(t, "aria-expanded") !== "true";
				closeSubs(t); setSub(t, on);
			});
			on(t, "keydown", function (e) {
				if (e.key !== "ArrowDown") return;
				e.preventDefault(); closeSubs(t); setSub(t, true);
				var a = links(t); if (a[0]) a[0].focus();
			});
			var s = sub(t);
			if (s) on(s, "keydown", function (e) {
				var a = links(t), n = a.length, i = a.indexOf(d.activeElement);
				if (n && (e.key === "ArrowDown" || e.key === "ArrowUp")) {
					e.preventDefault(); a[(i + (e.key === "ArrowDown" ? 1 : -1) + n) % n].focus();
				}
			});
			var li = t.closest(".nav__item");
			if (li) on(li, "focusout", function (e) {
				if (e.relatedTarget && !li.contains(e.relatedTarget)) setSub(t, false);
			});
		});
		function drawer(on, back) {
			open = on;
			bg.setAttribute("aria-expanded", String(on));
			nav.classList.toggle("is-open", on);
			R.classList.toggle("nav-open", on);
			if (on) { nav.scrollTop = 0; var f = $$(FOC, nav)[0]; if (f) f.focus(); }
			else { closeSubs(); if (back) bg.focus(); }
		}
		if (nav && bg) {
			on(bg, "click", function () { drawer(!open, true); });
			on(nav, "click", function (e) { if (open && e.target.closest("a[href]")) drawer(false); });
			on(d, "keydown", function (e) {
				if (!open || e.key !== "Tab") return; // focus trap
				var a = [bg].concat($$(FOC, nav).filter(function (n) { return n.offsetParent; }));
				var f = a[0], l = a[a.length - 1];
				if (e.shiftKey && d.activeElement === f) { e.preventDefault(); l.focus(); }
				else if (!e.shiftKey && d.activeElement === l) { e.preventDefault(); f.focus(); }
			});
			on(W, "resize", function () { if (open && W.innerWidth > 1024) drawer(false); });
		}
		on(d, "click", function (e) {
			if (!e.target.closest(".nav__item--sub")) closeSubs();
			if (open && !nav.contains(e.target) && !bg.contains(e.target)) drawer(false);
		});
		on(d, "keydown", function (e) {
			if (e.key !== "Escape") return;
			var t = tg.filter(function (x) { return at(x, "aria-expanded") === "true"; })[0];
			if (t) { setSub(t, false); t.focus(); } else if (open) drawer(false, true);
		});
		var tick = false, was = null;
		function chk() {
			tick = false;
			var s = W.pageYOffset > 24;
			if (s !== was) { was = s; hd.classList.toggle("is-scrolled", s); }
		}
		on(W, "scroll", function () { if (!tick) { tick = true; requestAnimationFrame(chk); } }, { passive: true });
		chk();
	})();
	/* COUNTDOWN */
	var when = function (s) { return new Date(s || "").getTime(); };
	(function () {
		$$("[data-countdown]").forEach(function (box) {
			var t = when(at(box, "data-countdown"));
			if (isNaN(t)) return;
			var f = {}, id;
			$$("[data-cd]", box).forEach(function (n) { f[at(n, "data-cd")] = n; });
			var pad = function (n) { return (n < 10 ? "0" : "") + n; };
			var set = function (k, v) { if (f[k] && f[k].textContent !== v) f[k].textContent = v; };
			function run() {
				var s = Math.max(0, Math.floor((t - Date.now()) / 1000));
				set("days", pad(Math.floor(s / 86400)));
				set("hours", pad(Math.floor(s % 86400 / 3600)));
				set("mins", pad(Math.floor(s % 3600 / 60)));
				set("secs", pad(s % 60));
				if (!s) { box.classList.add("is-live"); clearInterval(id); }
			}
			run();
			id = setInterval(run, 1000);
		});
	})();
	/* 3D TICKET: days left + tilt */
	(function () {
		$$("[data-ticket3d]").forEach(function (a) {
			var t = when(at(a, "data-ticket3d"));
			if (isNaN(t)) { var c = d.querySelector("[data-countdown]"); t = when(c && at(c, "data-countdown")); }
			var de = a.querySelector("[data-ticket-days]");
			if (de && !isNaN(t)) {
				var up = function () { var ms = t - Date.now(); de.textContent = ms > 0 ? String(Math.floor(ms / 86400000)) : "0"; };
				up(); setInterval(up, 60000);
			}
			if (reduce || !mq("(pointer: fine)")) return;
			var card = a.querySelector(".ticket3d__card") || a, st = card.style;
			function tilt(x, y) {
				st.setProperty("--ry", ((x - .5) * 18).toFixed(2) + "deg");
				st.setProperty("--rx", ((.5 - y) * 14).toFixed(2) + "deg");
				st.setProperty("--mx", (x * 100).toFixed(1) + "%");
				st.setProperty("--my", (y * 100).toFixed(1) + "%");
			}
			on(a, "pointermove", function (e) {
				var r = card.getBoundingClientRect();
				if (e.pointerType === "touch" || !r.width) return;
				a.classList.add("is-tilting");
				tilt((e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height);
			});
			on(a, "pointerleave", function () { a.classList.remove("is-tilting"); tilt(.5, .5); });
		});
	})();
	/* LIGHTBOX */
	(function () {
		if (!d.querySelector("[data-lightbox]") || !W.HTMLDialogElement) return;
		var g, img, cap, cnt, items = [], i = 0;
		function build() {
			g = dialog("lightbox", function () { img.removeAttribute("src"); });
			g.setAttribute("aria-label", L[3]);
			var fig = el("figure", "lightbox__figure");
			img = el("img", "lightbox__img", { alt: "", decoding: "async" });
			cap = el("figcaption", "lightbox__caption");
			cnt = el("p", "lightbox__count", { "aria-live": "polite" });
			var pv = btn("lightbox__prev", L[1], "M15 5l-7 7 7 7"), nx = btn("lightbox__next", L[2], "M9 5l7 7-7 7");
			on(pv, "click", function () { go(i - 1); });
			on(nx, "click", function () { go(i + 1); });
			fig.appendChild(img); fig.appendChild(cap);
			[fig, pv, nx, cnt, g.x].forEach(function (n) { g.appendChild(n); });
			on(g, "keydown", function (e) {
				if (e.key === "ArrowRight") { e.preventDefault(); go(i + 1); }
				if (e.key === "ArrowLeft") { e.preventDefault(); go(i - 1); }
			});
		}
		function go(k) {
			var n = items.length, a, im, c;
			i = (k + n) % n; a = items[i]; im = a.querySelector("img");
			c = at(a, "data-caption") || (im && im.alt) || "";
			img.src = at(a, "href"); img.alt = c;
			cap.textContent = c; cap.hidden = !c;
			cnt.textContent = n > 1 ? i + 1 + " / " + n : "";
			g.classList.toggle("is-single", n < 2);
		}
		on(d, "click", function (e) {
			var a = e.target.closest("a[data-lightbox]");
			if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
			e.preventDefault();
			if (!g) build();
			var k = at(a, "data-lightbox");
			items = $$("a[data-lightbox]").filter(function (x) { return at(x, "data-lightbox") === k; });
			go(items.indexOf(a));
			show(g, a);
		});
	})();
	/* REELS: marquee, YouTube feed, player */
	(function () {
		var sec = d.querySelector("[data-reels]"), tr = sec && sec.querySelector(".reels__track");
		if (!tr) return;
		var vp = sec.querySelector(".reels__viewport") || sec, started = false, g, stage;
		function ytCard(v) {
			var b = el("button", "reel reel--yt", { type: "button", "data-yt": v.id });
			var title = String(v.title || "").slice(0, 200);
			if (v.short) b.setAttribute("data-short", "1");
			b.setAttribute("aria-label", title ? "YouTube: " + title : "YouTube");
			b.appendChild(el("img", "reel__poster", { src: "https://i.ytimg.com/vi/" + v.id + "/hqdefault.jpg", alt: "", loading: "lazy", decoding: "async", width: "480", height: "360" }));
			var s = el("span", "reel__badge", { "aria-hidden": "true" });
			s.textContent = "YouTube";
			b.appendChild(s);
			b.appendChild(el("span", "reel__play", { "aria-hidden": "true" }));
			return b;
		}
		function start(list) {
			if (started) return;
			started = true;
			var fr = d.createDocumentFragment();
			(Array.isArray(list) ? list : []).forEach(function (v) {
				if (v && YT.test(v.id) && fr.childNodes.length < 12) fr.appendChild(ytCard(v));
			});
			tr.insertBefore(fr, tr.firstChild);
			marquee();
		}
		if (W.fetch) {
			fetch("/assets/data/youtube.json", { cache: "no-cache" })
				.then(function (r) { return r.ok ? r.json() : null; })
				.then(function (j) { start(j && j.videos); }, function () { start(); });
			setTimeout(start, 2500); // slow network fallback
		} else start();
		function marquee() {
			var cards = $$(".reel", tr);
			if (!cards.length) return;
			var fr = d.createDocumentFragment();
			cards.forEach(function (c) { // loop copy, inert for AT/Tab
				var k = c.cloneNode(true);
				k.classList.add("reel--clone");
				k.setAttribute("aria-hidden", "true");
				k.tabIndex = -1;
				$$(FOC, k).forEach(function (n) { n.tabIndex = -1; });
				fr.appendChild(k);
			});
			tr.appendChild(fr);
			var half = 0, off = 0, sp = 0, last = 0, tgt = null, hov = false, foc = false, vis = true, raf = 0, paused = false;
			function measure() { half = tr.scrollWidth / 2; sp = half / (cards.length * 7); }
			function step() { return cards[0].getBoundingClientRect().width + (parseFloat(getComputedStyle(tr).columnGap) || 0); }
			function paint() {
				if (half > 0) {
					while (off >= half) { off -= half; if (tgt !== null) tgt -= half; }
					while (off < 0) { off += half; if (tgt !== null) tgt += half; }
				}
				tr.style.transform = "translate3d(" + (-off).toFixed(1) + "px,0,0)";
			}
			function frame(t) {
				raf = 0;
				var dt = last ? Math.min((t - last) / 1000, .1) : 0;
				last = t;
				if (tgt !== null) {
					var dd = tgt - off;
					off += dd * Math.min(1, dt * 9);
					if (Math.abs(dd) < .5) { off = tgt; tgt = null; }
				} else off += sp * dt;
				paint(); loop();
			}
			function loop() { // rAF only while moving
				if (!raf && vis && !d.hidden && (tgt !== null || !(hov || foc || reduce || paused))) raf = requestAnimationFrame(frame);
				else if (!raf) last = 0;
			}
			function nudge(dir) {
				tgt = (tgt !== null ? tgt : off) + dir * step();
				if (reduce) { off = tgt; tgt = null; paint(); } else loop();
			}
			measure();
			on(W, "resize", measure);
			on(W, "load", measure);
			on(vp, "mouseenter", function () { hov = true; });
			on(vp, "mouseleave", function () { hov = false; loop(); });
			on(sec, "focusin", function (e) {
				foc = true;
				var c = e.target.closest(".reel");
				if (!c) return; // focused card into view
				var a = vp.getBoundingClientRect(), b = c.getBoundingClientRect();
				if (b.left < a.left || b.right > a.right) { off += b.left - a.left - 16; paint(); }
			});
			on(sec, "focusout", function (e) { if (!sec.contains(e.relatedTarget)) { foc = false; loop(); } });
			on(d, "visibilitychange", loop);
			if ("IntersectionObserver" in W) new IntersectionObserver(function (en) { vis = en[0].isIntersecting; loop(); }).observe(vp);
			var pv = sec.querySelector("[data-reels-prev]"), nx = sec.querySelector("[data-reels-next]");
			if (pv) on(pv, "click", function () { nudge(-1); });
			if (nx) on(nx, "click", function () { nudge(1); });
			var tg = sec.querySelector("[data-reels-toggle]"); // WCAG 2.2.2: explicit, persistent pause
			if (tg && !reduce) {
				tg.hidden = false;
				on(tg, "click", function () {
					paused = !paused;
					tg.setAttribute("aria-pressed", paused ? "true" : "false");
					loop();
				});
			}
			loop();
			on(tr, "click", function (e) {
				var c = e.target.closest(".reel"), y = c && at(c, "data-yt");
				if (!c) return;
				if (y && YT.test(y)) play(c, y, at(c, "data-short") === "1" ? 9 / 16 : 16 / 9);
				else if (at(c, "data-src")) play(c);
			});
		}
		function fit(ar) { // fits both axes
			stage.style.aspectRatio = String(ar);
			stage.style.width = "min(92vw, calc(86vh * " + ar.toFixed(4) + "))";
			stage.classList.toggle("is-wide", ar > 1);
		}
		function play(c, y, ar) {
			if (!W.HTMLDialogElement) return;
			if (!g) {
				g = dialog("reel-player", function () {
					var v = stage.querySelector("video");
					if (v) { v.pause(); v.removeAttribute("src"); v.load(); }
					stage.textContent = "";
				});
				g.setAttribute("aria-label", L[4]);
				stage = el("div", "reel-player__stage");
				g.appendChild(stage); g.appendChild(g.x);
			}
			stage.textContent = "";
			if (y) {
				fit(ar);
				stage.appendChild(el("iframe", "reel-player__frame", {
					src: "https://www.youtube-nocookie.com/embed/" + y + "?autoplay=1&rel=0&playsinline=1",
					title: "YouTube", allow: "autoplay; encrypted-media; picture-in-picture; fullscreen",
					allowfullscreen: "", referrerpolicy: "strict-origin-when-cross-origin"
				}));
			} else {
				fit(9 / 16);
				var v = el("video", "reel-player__video", { controls: "", playsinline: "", preload: "auto" });
				var po = at(c, "data-poster");
				if (po) v.poster = po;
				on(v, "loadedmetadata", function () { if (v.videoHeight) fit(v.videoWidth / v.videoHeight); });
				v.src = at(c, "data-src");
				stage.appendChild(v);
				var p = v.play(); if (p && p.catch) p.catch(function () {});
			}
			show(g, c);
		}
	})();
	/* CAROUSEL [data-carousel]: arrows, keys, "1–3 / 4" counter; scrolling itself is native (scroll-snap) */
	(function () {
		$$("[data-carousel]").forEach(function (c) {
			var tr = c.querySelector(".carousel__track");
			if (!tr || tr.children.length < 2) return;
			var cards = tr.children, n = cards.length, tick = false;
			var pv = c.querySelector("[data-carousel-prev]"), nx = c.querySelector("[data-carousel-next]");
			var ct = c.querySelector("[data-carousel-count]");
			function step() { return cards[1].offsetLeft - cards[0].offsetLeft || tr.clientWidth; }
			function update() {
				tick = false;
				var s = step(), x = tr.scrollLeft, max = tr.scrollWidth - tr.clientWidth - 8;
				var first = Math.min(n, Math.round(x / s) + 1), seen = Math.max(1, Math.floor((tr.clientWidth + 8) / s));
				if (x >= max) first = Math.max(1, n - seen + 1);
				var last = Math.min(n, first + seen - 1);
				c.classList.toggle("is-static", max <= 0);
				// aria-disabled (not .disabled): a natively disabled button would drop keyboard focus to <body>
				if (pv) pv.setAttribute("aria-disabled", x <= 8 ? "true" : "false");
				if (nx) nx.setAttribute("aria-disabled", x >= max ? "true" : "false");
				if (ct) ct.innerHTML = "<b>" + (first === last ? first : first + "–" + last) + "</b> / " + n;
			}
			function go(k) { // k cards forward/back
				tr.scrollBy({ left: k * step(), behavior: reduce ? "auto" : "smooth" });
			}
			function off(btn) { return btn.getAttribute("aria-disabled") === "true"; }
			if (pv) on(pv, "click", function () { if (!off(pv)) go(-1); });
			if (nx) on(nx, "click", function () { if (!off(nx)) go(1); });
			on(tr, "keydown", function (e) {
				if (e.target !== tr) return;
				var k = { ArrowLeft: -1, ArrowRight: 1, Home: -n, End: n }[e.key];
				if (k) { e.preventDefault(); go(k); }
			});
			on(tr, "scroll", function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
			on(W, "resize", update);
			update();
		});
	})();
	/* STICKY TICKET CTA [data-sticky-cta]: after the hero, hidden while the hero / CTA band / footer is on screen */
	(function () {
		var b = d.querySelector("[data-sticky-cta]");
		if (!b) return;
		var near = [], tick = false;
		function set() {
			tick = false;
			var show = W.pageYOffset > 400 && !near.some(function (v) { return v; });
			if (show !== b.classList.contains("is-visible")) b.classList.toggle("is-visible", show);
		}
		if ("IntersectionObserver" in W) {
			var io = new IntersectionObserver(function (en) {
				en.forEach(function (x) { near[x.target._sk] = x.isIntersecting; });
				set();
			}, { rootMargin: "-72px 0px 0px 0px" });
			$$(".hero, .cta-band, .site-footer, #tickets").forEach(function (n, i) { n._sk = i; near[i] = false; io.observe(n); });
		}
		on(W, "scroll", function () { if (!tick) { tick = true; requestAnimationFrame(set); } }, { passive: true });
		set();
	})();
	/* REVEAL [data-reveal] */
	(function () {
		var it = $$("[data-reveal]");
		if (!it.length || reduce || !("IntersectionObserver" in W)) return;
		R.classList.add("js-reveal");
		var io = new IntersectionObserver(function (en) {
			en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("is-visible"); io.unobserve(x.target); } });
		}, { rootMargin: "0px 0px -8% 0px", threshold: .08 });
		it.forEach(function (n) { io.observe(n); });
	})();
})();
