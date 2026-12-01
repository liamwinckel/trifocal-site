/* Trifocal Media — site behaviour (redesign, 2026). No libraries. */
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const hoverable = matchMedia("(hover: hover) and (pointer: fine)").matches;

  document.querySelectorAll("[data-year]").forEach(e => (e.textContent = new Date().getFullYear()));

  /* ---- Nav: transparent over the reel, solid once past it ---- */
  const nav = document.querySelector(".nav");
  const hero = document.querySelector(".hero");
  if (nav && hero) {
    let ticking = false;
    const update = () => {
      ticking = false;
      // see-through only while the top of the reel is behind the bar
      nav.classList.toggle("is-over", scrollY < hero.offsetHeight * 0.45);
    };
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  /* ---- Phone menu ---- */
  const toggle = document.querySelector(".nav__toggle");
  const sheet = document.querySelector(".sheet");
  if (toggle && sheet) {
    const close = sheet.querySelector(".sheet__close");
    const set = open => {
      sheet.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
      sheet.inert = !open;
      (open ? close : toggle).focus();
    };
    sheet.inert = true;
    toggle.addEventListener("click", () => set(true));
    close.addEventListener("click", () => set(false));
    sheet.addEventListener("click", e => { if (e.target.closest("a")) set(false); });
    addEventListener("keydown", e => { if (e.key === "Escape" && sheet.classList.contains("is-open")) set(false); });
  }

  /* ---- Hero reel: picks the cut for the screen shape, runs a timecode and the client credit ---- */
  const film = document.querySelector(".hero__film");
  if (film) {
    const tall = matchMedia("(max-aspect-ratio: 4/5)");
    const vids = [...film.querySelectorAll("video")];
    const tc = document.querySelector("[data-timecode]");
    const now = document.querySelector("[data-now]");
    const pause = document.querySelector(".pause");
    let paused = reduce;
    const active = () => vids.find(v => v.classList.contains(tall.matches ? "tall" : "wide"));
    const start = () => {
      vids.forEach(v => { if (v !== active()) v.pause(); });
      const v = active();
      if (!v) return;
      if (!v.src) v.src = v.dataset.src;
      if (!paused) v.play().catch(() => setPaused(true));
    };
    const setPaused = p => {
      paused = p;
      const v = active();
      if (v) p ? v.pause() : (v.src || (v.src = v.dataset.src), v.play().catch(() => {}));
      if (pause) {
        pause.setAttribute("aria-pressed", String(p));
        pause.setAttribute("aria-label", p ? "Play the reel" : "Pause the reel");
        pause.innerHTML = p
          ? '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9.5-5.5z"/></svg>'
          : '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5h3v11H3zm5 0h3v11H8z"/></svg>';
      }
    };
    pause && pause.addEventListener("click", () => setPaused(!paused));
    tall.addEventListener("change", start);
    const pad = n => String(Math.floor(n)).padStart(2, "0");
    const tick = () => {
      const v = active();
      if (v && tc) {
        const t = v.currentTime;
        tc.textContent = `00:00:${pad(t)}:${pad((t % 1) * 30)}`;
        if (now) {
          const cuts = JSON.parse(v.dataset.cuts || "[]");
          const cut = cuts.find(c => t >= c[0] && t < c[1]);
          const name = cut ? cut[2] : "";
          if (now.textContent !== name) now.textContent = name;
        }
      }
      requestAnimationFrame(tick);
    };
    setPaused(paused);
    start();
    requestAnimationFrame(tick);
  }

  /* ---- Film cards: silent preview on hover, the full film with sound on click ---- */
  document.querySelectorAll(".film__frame").forEach(frame => {
    const src = frame.dataset.film;
    const prevSrc = frame.dataset.preview;
    let preview;
    if (hoverable && !reduce && prevSrc) {
      const on = () => {
        if (frame.classList.contains("is-playing")) return;
        if (!preview) {
          preview = document.createElement("video");
          Object.assign(preview, { muted: true, loop: true, playsInline: true, preload: "auto", className: "preview" });
          preview.setAttribute("aria-hidden", "true");
          preview.src = prevSrc;
          frame.insertBefore(preview, frame.querySelector(".film__play"));
        }
        preview.play().then(() => frame.classList.add("is-previewing")).catch(() => {});
      };
      const off = () => { frame.classList.remove("is-previewing"); preview && preview.pause(); };
      frame.addEventListener("pointerenter", on);
      frame.addEventListener("pointerleave", off);
      frame.addEventListener("focus", on);
      frame.addEventListener("blur", off);
    }
    frame.addEventListener("click", () => {
      if (frame.classList.contains("is-playing")) return;
      document.querySelectorAll(".film__frame.is-playing video.full").forEach(v => v.pause());
      const v = document.createElement("video");
      Object.assign(v, { controls: true, playsInline: true, autoplay: true, className: "full", src });
      v.setAttribute("aria-label", frame.getAttribute("aria-label") || "Film");
      frame.classList.remove("is-previewing");
      preview && preview.pause();
      frame.appendChild(v);
      frame.classList.add("is-playing");
      v.play().catch(() => {});
    });
  });

  /* ---- Forms: open the visitor's email app with their answers (no form service yet) ---- */
  document.querySelectorAll("form[data-mailto]").forEach(form => {
    const status = form.querySelector("[role=status]"), fallback = status && status.innerHTML;
    form.querySelectorAll("[required]").forEach(el => el.addEventListener("input", () => el.removeAttribute("aria-invalid")));
    form.addEventListener("submit", e => {
      e.preventDefault();
      // the browser's own checks are off (novalidate), so check required fields and the email address here
      const bad = [...form.querySelectorAll("[required]")].filter(el => !el.value.trim() || !el.checkValidity());
      form.querySelectorAll("[required]").forEach(el => el.toggleAttribute("aria-invalid", bad.includes(el)));
      if (bad.length) {
        bad[0].focus();
        if (status) status.innerHTML = (bad[0].type === "email" && bad[0].value.trim() ? "Please check your email address. " : "Please fill in the highlighted fields. ") + fallback;
        return;
      }
      const data = new FormData(form);
      const lines = [];
      for (const [k, v] of data.entries()) if (String(v).trim()) lines.push(`${k}: ${v}`);
      const subject = `${form.dataset.subject || "Website enquiry"}${data.get("Name") ? " from " + data.get("Name") : ""}`;
      location.href = `mailto:${form.dataset.mailto}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\n\n"))}`;
      if (status) status.innerHTML = "Your email app should open with your message filled in. Press send there to reach us. " + fallback;
    });
  });
})();
