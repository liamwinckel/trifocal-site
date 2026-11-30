/* Trifocal concepts: live demo widgets. Any element with data-kit="browser|social|ads|inbox|need" is filled in. */
(() => {
  const M = "/assets/media/";
  const SITES = {
    barber: { url: "fadeandco.ca", tab: "Barber" },
    realty: { url: "harbourandpine.ca", tab: "Realtor" },
    smokehouse: { url: "emberandoak.ca", tab: "Restaurant" },
  };
  // assets Liam has been asked for; placeholders show these until the files arrive
  const ASSETS = {
    A1: ["Behind the scenes", "You or the crew filming: gimbal, drone, lights", "16:9 video loop, 8–12 seconds"],
    A2: ["Your design work", "Logos, brand kits or thumbnails you designed", "3–6 images, any shape"],
    A3: ["Client logos", "The logos of the clients you list", "SVG or PNG, one per client"],
  };
  const near = (el, fn) => {
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); fn(); } }, { rootMargin: "400px" });
    io.observe(el);
  };
  const quiet = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const seen = new WeakMap(), watchers = [];
  const vio = new IntersectionObserver(es => es.forEach(e => seen.set(e.target, e.isIntersecting)), { rootMargin: "60px" });
  const watch = (el, fn) => { vio.observe(el); watchers.push({ el, fn, on: null }); };
  const check = () => watchers.forEach(w => {
    const on = !document.hidden && seen.get(w.el) === true && !w.el.closest("[data-idle]") && getComputedStyle(w.el).visibility !== "hidden";
    if (on !== w.on) { w.on = on; w.fn(on); }
  });
  setInterval(check, 300); document.addEventListener("visibilitychange", check);

  const kits = {
    browser(el) {
      const keys = (el.dataset.sites || "barber").split(",");
      el.classList.add("kit", "kit-browser"); const W0 = el.dataset.device === "phone" ? 390 : 1280; if (W0 === 390) el.classList.add("is-phone");
      el.innerHTML = `<div class="kb-bar"><i></i><i></i><i></i><span class="kb-url"></span>${keys.length > 1 ? `<span class="kb-tabs">${keys.map(k => `<button type="button" data-k="${k}">${SITES[k].tab}</button>`).join("")}</span>` : ""}</div>
        <div class="kb-vp"><iframe title="Demo website" loading="lazy" tabindex="-1" aria-hidden="true"></iframe><a class="kb-open" target="_blank" rel="noopener">Open the demo ↗</a></div>`;
      const vp = el.querySelector(".kb-vp"), fr = el.querySelector("iframe"), url = el.querySelector(".kb-url"), open = el.querySelector(".kb-open");
      const fit = () => { const base = W0 === 390 || vp.clientWidth < 520 ? 390 : 1280; fr.style.width = base + "px"; const s = vp.clientWidth / base; fr.style.transform = `scale(${s})`; fr.style.height = (vp.clientHeight / s) + "px"; };
      new ResizeObserver(fit).observe(vp);
      let cur = -1, timer, live = false;
      const tell = () => { try { fr.contentWindow.postMessage({ kit: live ? "play" : "pause" }, "*"); } catch (e) {} };
      const go = i => {
        cur = (i + keys.length) % keys.length; const k = keys[cur];
        url.textContent = SITES[k].url; open.href = `/concepts/sites/${k}/`;
        el.querySelectorAll(".kb-tabs button").forEach(b => b.classList.toggle("on", b.dataset.k === k));
        fr.style.opacity = 0;
        setTimeout(() => { fr.src = `/concepts/sites/${k}/?tour`; fr.onload = () => { fr.style.opacity = 1; tell(); }; }, 250);
      };
      el.querySelectorAll(".kb-tabs button").forEach((b, i) => b.addEventListener("click", () => { go(i); clearInterval(timer); }));
      near(el, () => { go(0); fit(); if (keys.length > 1 && !quiet) timer = setInterval(() => { if (live) go(cur + 1); }, +(el.dataset.cycle || 11000)); });
      watch(el, on => { live = on; tell(); });
      el.kitGo = go;
    },

    social(el) {
      const imgs = (el.dataset.imgs || "").split(",").filter(Boolean);
      el.classList.add("kit", "kit-social");
      el.innerHTML = `<div class="ks-phone"><div class="ks-screen">
        <div class="ks-top"><span class="ks-av"><b style="background-image:url(${M}${imgs[0]})"></b></span><span class="ks-name">${el.dataset.handle || "@yourbusiness"}<small>Managed by Trifocal</small></span></div>
        <div class="ks-tabs"><span class="on">Posts</span><span>Reels</span><span>Scheduled</span></div>
        <div class="ks-grid"></div>
        <div class="ks-toast"><i></i><span></span></div></div></div>`;
      const grid = el.querySelector(".ks-grid"), toast = el.querySelector(".ks-toast"), msg = toast.querySelector("span");
      const add = (src, isNew) => { const d = document.createElement("div"); d.style.backgroundImage = `url(${M}${src})`; if (isNew) d.className = "new"; grid.prepend(d); };
      const notes = ["Scheduled for Tuesday, 6:00 pm", "Reel cut from Saturday’s shoot", "Replied to 4 comments", "Story queued for Friday", "Scheduled for Thursday, noon"];
      const base = Math.min(6, imgs.length - 1);
      imgs.slice(1, base + 1).reverse().forEach(s => add(s));
      let k = base + 1, n = 0;
      let live = false; watch(el, on => (live = on));
      near(el, () => { if (quiet) return; setInterval(() => { if (!live) return;
        if (k >= imgs.length) { grid.innerHTML = ""; imgs.slice(1, base + 1).reverse().forEach(s => add(s)); k = base + 1; }
        add(imgs[k++], true); msg.textContent = notes[n++ % notes.length]; toast.classList.add("on");
        setTimeout(() => toast.classList.remove("on"), 1900);
      }, 2600); });
    },

    ads(el) {
      const heads = (el.dataset.heads || "Your offer, in front of buyers|Book this week and save|Ottawa’s favourite, now booking").split("|");
      const media = el.dataset.media || "";
      const vid = /\.mp4$/.test(media);
      el.classList.add("kit", "kit-ads");
      el.innerHTML = `<div class="ka-ad"><div class="ka-hd"><i></i><div>${el.dataset.name || "Your business"}<small>Sponsored</small></div></div>
        <div class="ka-im">${vid ? `<video src="${M}${media}" muted loop playsinline preload="none"></video>` : `<img src="${M}${media}" alt="">`}</div>
        <div class="ka-hl"></div><div class="ka-cta"><span>${el.dataset.site || "yourbusiness.ca"}</span><b>Book now</b></div></div>
        <div class="ka-side"><h6>Testing 3 headlines</h6>${heads.map((h, i) => `<div class="ka-v"><b>${"ABC"[i]}</b>${h}</div>`).join("")}
        <h6 class="ka-aud">Audience</h6><div class="ka-chips"><span class="on">Within 25 km</span><span>Ages 25–54</span><span class="on">Home owners</span><span>Past visitors</span></div>
        <h6>Daily budget</h6><div class="ka-bud"><i style="width:40%"></i></div><div class="ka-row"><span>Instagram · Facebook · Google</span><b class="ka-b">$25</b></div></div>`;
      const vs = [...el.querySelectorAll(".ka-v")], hl = el.querySelector(".ka-hl"), bud = el.querySelector(".ka-bud i"), b = el.querySelector(".ka-b"), chips = [...el.querySelectorAll(".ka-chips span")];
      let i = 0;
      const step = () => {
        vs.forEach((v, j) => v.classList.toggle("on", j === i % 3));
        hl.style.opacity = 0; setTimeout(() => { hl.textContent = heads[i % 3]; hl.style.opacity = 1; }, 250);
        const amt = [25, 40, 30][i % 3]; bud.style.width = amt * 1.6 + "%"; b.textContent = "$" + amt;
        chips.forEach((c, j) => c.classList.toggle("on", (j + i) % 3 !== 0));
        i++;
      };
      new ResizeObserver(() => el.classList.toggle("narrow", el.clientWidth < 520)).observe(el);
      let live = false; const v = el.querySelector("video");
      if (v) { v.removeAttribute("autoplay"); v.preload = "none"; v.pause(); }
      watch(el, on => { live = on; if (v) on ? v.play().catch(() => {}) : v.pause(); });
      step(); near(el, () => { if (!quiet) setInterval(() => { if (live) step(); }, 2400); });
    },

    inbox(el) {
      const T = [
        ["Sarah M.", "Do you have anything Saturday morning?", "Hi Sarah, we have 9:30 and 11:00 open this Saturday. Want me to hold one for you?"],
        ["Dan from Northgate", "Can you send the invoice again?", "Hi Dan, here’s invoice 1042 again. It’s due on the 15th. Thanks for the reminder!"],
        ["Priya K.", "What’s your price for a full detail?", "Hi Priya, a full detail starts at $189 for a sedan. I can book you in this week if that works."],
      ];
      el.classList.add("kit", "kit-inbox");
      el.innerHTML = `<div class="ki-list"><div class="ki-h">Inbox<span>3 drafted</span></div>${T.map(t => `<div class="ki-m"><b>${t[0]}</b><span>${t[1]}</span></div>`).join("")}</div>
        <div class="ki-read"><div class="ki-q"><small></small><span></span></div><div class="ki-d"><small>Reply drafted for you</small><span class="tx"></span><span class="c"></span></div>
        <div class="ki-btns"><span>Approve and send</span><span>Edit</span></div><div class="ki-rc"></div></div>`;
      const ms = [...el.querySelectorAll(".ki-m")], q = el.querySelector(".ki-q"), tx = el.querySelector(".tx"), ok = el.querySelector(".ki-btns span"), rc = el.querySelector(".ki-rc");
      const R = ["Receipt sorted: Fuel · HST $8.32", "Booking added: Sat 9:30", "Invoice 1042 resent"];
      let i = 0, live = false, waiting = false;
      watch(el, on => { live = on; if (on && waiting) { waiting = false; run(); } });
      const run = () => {
        if (!live) { waiting = true; return; }
        const k = i % 3; if (k === 0) { ms.forEach(m => m.classList.remove("done")); rc.innerHTML = ""; }
        ms.forEach((m, j) => m.classList.toggle("on", j === k));
        q.querySelector("small").textContent = T[k][0]; q.querySelector("span").textContent = T[k][1];
        tx.textContent = ""; let c = 0; const full = T[k][2];
        const ty = setInterval(() => { tx.textContent = full.slice(0, c += 2); if (c >= full.length) {
          clearInterval(ty);
          setTimeout(() => { ok.classList.add("press"); ms[k].classList.add("done"); rc.insertAdjacentHTML("beforeend", `<span>${R[k]}</span>`); }, 700);
          setTimeout(() => { ok.classList.remove("press"); i++; run(); }, 1700);
        } }, 28);
      };
      if (quiet) { q.querySelector("span").textContent = T[0][1]; tx.textContent = T[0][2]; } else near(el, () => { waiting = true; check(); });
    },

    need(el) {
      const [t, d, f] = ASSETS[el.dataset.need] || ["Asset needed", "", ""];
      el.classList.add("kit-need");
      el.innerHTML = `<div><b>Asset ${el.dataset.need} needed</b><span>${t}</span><small>${d}<br>${f}</small></div>`;
    },
  };

  const init = (root = document) => root.querySelectorAll("[data-kit]:not([data-kit-on])").forEach(el => { el.dataset.kitOn = 1; kits[el.dataset.kit]?.(el); });
  window.TrifocalKit = { init, ASSETS };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", () => init()); else init();
})();
