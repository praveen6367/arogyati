/* AROGYATI — Services: pet physiotherapy. The three photos unveil from a soft clip as the section arrives and drift at
   different speeds while it scrolls; the copy rises in. Nothing runs with reduced motion. */
(() => {
  const sec = document.querySelector('.petx'); if (!sec) return;
  const g = window.gsap, ST = window.ScrollTrigger;
  if (!g || !ST || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const ph = [...sec.querySelectorAll('.petx__ph')];
  g.from(ph, { clipPath: 'inset(18% 18% 18% 18% round 28px)', opacity: 0, duration: 1.4, stagger: 0.14, ease: 'expo.out', scrollTrigger: { trigger: sec, start: 'top 72%', once: true } });
  g.from(sec.querySelectorAll('.petx__copy > *'), { y: 30, opacity: 0, duration: 1, stagger: 0.07, ease: 'expo.out', scrollTrigger: { trigger: sec, start: 'top 70%', once: true } });
  [[0, -6], [1, 10], [2, 16]].forEach(([i, d]) => {
    if (!ph[i]) return;
    g.fromTo(ph[i], { yPercent: -d / 2 }, { yPercent: d / 2, ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } });
    g.fromTo(ph[i].querySelector('img'), { yPercent: -4 }, { yPercent: 4, ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } });
  });
})();
