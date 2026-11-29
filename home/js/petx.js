/* AROGYATI — pet physiotherapy (Services and Home).
   Scroll: the three photos start gathered in a tilted stack and fan out to their places as the section arrives, while each
   image drifts inside its frame. Arrival: the heading rises word by word, the text and the ticked list follow (each tick
   draws itself), the timings card slides in and the CTA settles. Pointer: the photo collage tilts in depth under the cursor.
   Nothing moves with reduced motion. */
(() => {
  const sec = document.querySelector('.petx'); if (!sec) return;
  const g = window.gsap, ST = window.ScrollTrigger;
  if (!g || !ST || matchMedia('(prefers-reduced-motion: reduce)').matches) { sec.classList.add('petx--static'); return; }
  const $ = (s) => sec.querySelector(s), $$ = (s) => [...sec.querySelectorAll(s)];
  const media = $('.petx__media'), ph = $$('.petx__ph'), h2 = $('.petx__h2');

  // heading: wrap every word in a mask so it can rise into view (keeps the green <em>)
  const wrap = (node) => {
    [...node.childNodes].forEach((n) => {
      if (n.nodeType === 3) {
        const f = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach((w) => {
          if (!w) return;
          if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(w)); return; }
          const o = document.createElement('span'); o.className = 'petx__w';
          const i = document.createElement('span'); i.textContent = w; o.appendChild(i); f.appendChild(o);
        });
        n.replaceWith(f);
      } else if (n.nodeType === 1) wrap(n);
    });
  };
  wrap(h2);

  // 1 · the collage fans out from a stack as the section scrolls in
  const fromStack = [
    { x: '10%', y: '8%', rotation: -5, scale: 0.9, opacity: 1 },
    { x: '-62%', y: '-46%', rotation: 9, scale: 0.8, opacity: 0 },
    { x: '70%', y: '-120%', rotation: -12, scale: 0.75, opacity: 0 },
  ];
  const fan = g.timeline({ scrollTrigger: { trigger: sec, start: 'top 85%', end: 'top 25%', scrub: 0.8 } });
  ph.forEach((e, i) => fan.fromTo(e, fromStack[i], { x: 0, y: 0, rotation: 0, scale: 1, opacity: 1, ease: 'power2.out', duration: 1 }, i * 0.08));
  ph.forEach((e, i) => g.fromTo(e.querySelector('img'), { yPercent: -5 - i * 2, scale: 1.16 }, { yPercent: 5 + i * 2, scale: 1.08, ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } }));

  // 2 · the copy arrives once
  const tl = g.timeline({ paused: true, defaults: { ease: 'expo.out' } });
  tl.from($$('.petx__w > span'), { yPercent: 115, rotation: 4, duration: 1.15, stagger: 0.08 })
    .from($('.petx__p'), { y: 24, opacity: 0, duration: 1 }, '-=0.85')
    .from($$('.petx__list li'), { y: 18, opacity: 0, duration: 0.8, stagger: 0.07 }, '-=0.7')
    .from($$('.petx__list path'), { strokeDashoffset: 22, duration: 0.6, stagger: 0.07, ease: 'power2.out' }, '<0.15')
    .from($('.petx__time'), { x: 40, opacity: 0, duration: 1 }, '-=0.6')
    .from($$('.petx__cta > *'), { y: 20, opacity: 0, duration: 0.9, stagger: 0.1 }, '-=0.7')
    .from($('.petx__tag'), { y: -12, opacity: 0, duration: 0.8 }, 0.3);
  ST.create({ trigger: sec, start: 'top 68%', once: true, onEnter: () => tl.play() });

  // 3 · pointer: the collage tilts in depth (the front photos move more than the back one)
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const depth = [6, 12, 16];
    const to = (e, p, d) => g.quickTo(e, p, { duration: d, ease: 'power3.out' });
    const q = ph.map((e) => ({ rx: to(e, 'rotationX', 0.8), ry: to(e, 'rotationY', 0.8), tx: to(e, 'xPercent', 0.9), ty: to(e, 'yPercent', 0.9) }));
    g.set(ph, { transformPerspective: 900 });
    media.addEventListener('pointermove', (ev) => {
      const r = media.getBoundingClientRect(), nx = (ev.clientX - r.left) / r.width - 0.5, ny = (ev.clientY - r.top) / r.height - 0.5;
      q.forEach((o, i) => { o.ry(nx * depth[i] * 0.6); o.rx(-ny * depth[i] * 0.6); o.tx(nx * depth[i] * 0.25); o.ty(ny * depth[i] * 0.25); });
    });
    media.addEventListener('pointerleave', () => q.forEach((o) => { o.rx(0); o.ry(0); o.tx(0); o.ty(0); }));
  }
})();
