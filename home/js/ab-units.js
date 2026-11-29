/* AROGYATI — About: our units across Kolhapur. A dotted route joins the five units; as the section scrolls, the route draws in,
   a small van travels along it and each unit lights up as the van reaches it. The route is rebuilt from the real pin positions,
   so it follows the layout at every size (a wave across on desktop, a line down the side on phones). */
(() => {
  const d = document, sec = d.querySelector('.abu'); if (!sec) return;
  const track = sec.querySelector('.abu__track'), svg = sec.querySelector('.abu__route');
  const base = svg.querySelector('.abu__base'), prog = svg.querySelector('.abu__prog'), van = svg.querySelector('.abu__van');
  const items = [...sec.querySelectorAll('.abu__item')], pins = items.map((li) => li.querySelector('.abu__pin'));
  const g = window.gsap, ST = window.ScrollTrigger, RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!g || !ST || RM) { sec.classList.add('abu--static'); items.forEach((li) => li.classList.add('is-on')); return; }

  let L = 0, at = [], p = 0;
  const build = () => {
    const r = track.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${r.width} ${r.height}`);
    const pts = pins.map((e) => { const b = e.getBoundingClientRect(); return [b.left + b.width / 2 - r.left, b.top + b.height / 2 - r.top]; });
    const across = pts.length > 1 && Math.abs(pts[1][0] - pts[0][0]) > Math.abs(pts[1][1] - pts[0][1]);
    // lead in from the edge and out to the far edge, so the road runs through the section rather than starting at a dot
    const start = across ? [0, pts[0][1]] : [pts[0][0], 0];
    const last = pts[pts.length - 1], end = across ? [r.width, last[1]] : [last[0], r.height];
    const all = [start, ...pts, end];
    const seg = (a, b) => across
      ? `C${(a[0] + b[0]) / 2},${a[1]} ${(a[0] + b[0]) / 2},${b[1]} ${b[0]},${b[1]}`
      : `C${a[0]},${(a[1] + b[1]) / 2} ${b[0]},${(a[1] + b[1]) / 2} ${b[0]},${b[1]}`;
    let dstr = `M${start[0]},${start[1]}`; const prefix = [];
    for (let i = 1; i < all.length; i++) { dstr += seg(all[i - 1], all[i]); prefix.push(dstr); }
    base.setAttribute('d', dstr); prog.setAttribute('d', dstr);
    L = prog.getTotalLength();
    const tmp = d.createElementNS('http://www.w3.org/2000/svg', 'path'); svg.appendChild(tmp);
    at = pts.map((_, i) => { tmp.setAttribute('d', prefix[i]); return tmp.getTotalLength(); });
    tmp.remove();
    prog.style.strokeDasharray = `${L} ${L}`;
    paint(p);
  };
  const paint = (v) => {
    p = v; const len = L * v;
    prog.style.strokeDashoffset = String(L - len);
    const q = prog.getPointAtLength(Math.max(0.001, len));
    van.setAttribute('transform', `translate(${q.x},${q.y})`);
    van.style.opacity = v > 0.002 && v < 0.998 ? '1' : '0';
    items.forEach((li, i) => li.classList.toggle('is-on', len >= at[i] - 2));
  };

  build();
  ST.create({ trigger: track, start: 'top 78%', end: 'bottom 62%', scrub: 0.6, onUpdate: (s) => paint(s.progress) });
  let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(build, 150); });
  d.fonts && d.fonts.ready.then(build);
  g.from(sec.querySelectorAll('.abu__h2, .abu__sub'), { y: 28, opacity: 0, duration: 1, stagger: 0.08, ease: 'expo.out', scrollTrigger: { trigger: sec, start: 'top 80%', once: true } });
})();
