/* AROGYATI — lead doctors: each portrait unveils from a soft clip as it arrives, the name lifts in, and the milestones follow
   one by one. Nothing moves with reduced motion. */
(() => {
  const cards = [...document.querySelectorAll('.fdr-card')]; if (!cards.length) return;
  const g = window.gsap, ST = window.ScrollTrigger;
  if (!g || !ST || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  cards.forEach((c, k) => {
    const tl = g.timeline({ paused: true, defaults: { ease: 'expo.out' }, delay: k * 0.12 });
    tl.from(c.querySelector('.fdr-card__ph'), { clipPath: 'inset(14% 10% 14% 10% round 30px)', duration: 1.5 })
      .from(c.querySelector('.fdr-card__ph img'), { scale: 1.25, duration: 1.8 }, 0)
      .from(c.querySelectorAll('.fdr-card__cap > *, .fdr-card__chip'), { y: 22, opacity: 0, duration: 1, stagger: 0.08 }, 0.35)
      .from(c.querySelectorAll('.fdr-card__tl li'), { y: 18, opacity: 0, duration: 0.9, stagger: 0.08 }, 0.55);
    ST.create({ trigger: c, start: 'top 80%', once: true, onEnter: () => tl.play() });
  });
})();
