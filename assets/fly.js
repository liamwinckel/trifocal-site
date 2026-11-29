/* Trifocal Media — home page fly-through. A camera moves forward through the chapters as the page scrolls. */
(() => {
  const root = document.documentElement;
  const world = document.querySelector(".world");
  if (!world) return;
  const NAMES = ["Intro", "Make", "Post", "Grow", "Build", "Automate", "Start"];
  const GLOW = ["rgba(255,90,46,.26)", "rgba(255,150,60,.24)", "rgba(80,170,255,.22)", "rgba(120,220,120,.2)",
                "rgba(255,90,46,.24)", "rgba(80,220,200,.2)", "rgba(255,90,46,.34)"];
  const GAP = 2200;            // distance between chapters
  const N = NAMES.length;
  root.style.setProperty("--stations", N);

  if (matchMedia("(prefers-reduced-motion: reduce)").matches) { root.classList.add("flat"); return; }

  const runway = document.querySelector(".runway");
  const nav = document.querySelector(".nav");
  const chrome = [...document.querySelectorAll(".chapters, .depth")];
  const dv = document.querySelector(".dv"), hint = document.querySelector(".hint"), glow = document.querySelector(".glow");
  const els = [...document.querySelectorAll(".el")].map(n => ({
    n, x: +n.dataset.x, y: +n.dataset.y, z: +n.dataset.z - (+n.dataset.s) * GAP, vids: [...n.querySelectorAll("video")]
  }));

  const length = () => runway.offsetTop + runway.offsetHeight - innerHeight;
  const chapters = document.querySelector(".chapters");
  NAMES.forEach((name, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = `0${i} ${name}`;
    b.addEventListener("click", () => scrollTo({ top: i / (N - 1) * length(), behavior: "smooth" }));
    chapters.appendChild(b);
  });
  const btns = [...chapters.children];

  let cam = 0, target = 0, last = -1, past = false;
  const read = () => {
    const L = length();
    const p = L > 0 ? Math.min(1, Math.max(0, scrollY / L)) : 0;
    target = p * (N - 1) * GAP;
    const over = scrollY > L + 40;
    if (over !== past) { past = over; chrome.forEach(c => (c.style.opacity = over ? 0 : 1)); }
    nav.classList.toggle("is-solid", over);
  };
  addEventListener("scroll", read, { passive: true });
  addEventListener("resize", read);
  read(); cam = target;

  // the camera eases into each chapter and holds there, then moves on quickly
  const settle = z => { const s = z / GAP, i = Math.round(s), f = s - i; return (i + Math.sign(f) * Math.pow(Math.abs(f * 2), 1.6) / 2) * GAP; };

  const frame = () => {
    cam += (target - cam) * 0.085;
    if (Math.abs(target - cam) < 0.5) cam = target;
    const c = settle(cam), vh = innerHeight / 100;
    const vw = innerWidth / 100 * (innerWidth < 600 ? 0.7 : 1);   // pull things toward the middle on phones
    world.style.transform = `translate3d(0,0,${c}px)`;
    for (const e of els) {
      const d = e.z + c;      // below 0: still ahead of the camera; above 0: flown past
      let o = d > 0 ? 1 - d / 380 : 1 - (-d - 700) / 800;
      o = Math.max(0, Math.min(1, o));
      const s = e.n.style;
      s.opacity = o.toFixed(3);
      s.visibility = o < 0.01 ? "hidden" : "visible";
      s.pointerEvents = o > 0.85 ? "auto" : "none";
      s.transform = `translate3d(calc(${e.x * vw}px - 50%), calc(${e.y * vh}px - 50%), ${e.z}px)`;
      for (const v of e.vids) {
        if (o > 0.05 && !past) { if (v.paused) v.play().catch(() => {}); }
        else if (!v.paused) v.pause();
      }
    }
    const st = Math.min(N - 1, Math.max(0, Math.round(cam / GAP)));
    if (st !== last) {
      last = st;
      btns.forEach((b, i) => { b.classList.toggle("on", i === st); b.toggleAttribute("aria-current", i === st); });
      glow.style.setProperty("--glow", GLOW[st]);
    }
    dv.textContent = String(Math.round(cam / 10)).padStart(4, "0");
    hint.style.opacity = cam > 200 || past ? 0 : 1;
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
})();
