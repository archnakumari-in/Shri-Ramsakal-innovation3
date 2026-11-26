(() => {
  const $ = s => document.querySelector(s);
  const header = $('.site-header'), progress = $('#scrollProgress'), toggle = $('#menuToggle'), nav = $('#nav');
  const onScroll = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    progress.style.width = (max > 0 ? scrollY / max * 100 : 0) + '%';
    header.classList.toggle('scrolled', scrollY > 24);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); } }), { threshold: .1 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
  const y = $('#year'); if (y) y.textContent = new Date().getFullYear();

  // Star field: layered glowing stars, parallax, constellations, shooting stars
  const c = $('#stars');
  if (c) {
    const x = c.getContext('2d'), reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const COL = ['255,255,255', '150,222,255', '200,168,255', '255,222,140'];
    const sprites = COL.map(col => { const s = document.createElement('canvas'); s.width = s.height = 64; const g = s.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      r.addColorStop(0, `rgba(${col},1)`); r.addColorStop(.12, `rgba(${col},.85)`); r.addColorStop(.35, `rgba(${col},.2)`); r.addColorStop(1, `rgba(${col},0)`); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return s; });
    let w, h, d = 1, stars = [], shots = [], mx = 0, my = 0, tx = 0, ty = 0, lastMove = -1e9, t0 = performance.now();
    const init = () => {
      d = Math.min(devicePixelRatio || 1, 2); w = c.width = innerWidth * d; h = c.height = innerHeight * d;
      const n = Math.round(innerWidth * innerHeight / 4200);
      stars = Array.from({ length: n }, () => { const z = [.35, .65, 1][Math.random() * 3 | 0]; return { x: Math.random() * w, y: Math.random() * h, z, r: (Math.random() * 1.1 + .7) * z * 1.9 * d, c: Math.random() < .55 ? 0 : 1 + (Math.random() * 3 | 0), p: Math.random() * 6.28, s: Math.random() * .035 + .008, big: z === 1 && Math.random() < .22 }; });
    };
    addEventListener('pointermove', e => { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; lastMove = performance.now(); mpx = e.clientX * d; mpy = e.clientY * d; }, { passive: true });
    let mpx = -999, mpy = -999;
    const spawn = (big) => { const a = .35 + Math.random() * .3; const sp = (14 + Math.random() * 10) * d; shots.push({ x: Math.random() * w * .9, y: Math.random() * h * .45, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, l: 0, max: big ? 90 : 65, len: big ? 14 : 10, k: Math.random() < .5 ? 1 : 2 }); };
    const frame = now => {
      const t = now - t0;
      if (now - lastMove > 3000) { tx = Math.sin(t / 5000) * .5; ty = Math.cos(t / 7000) * .3; }
      mx += (tx - mx) * .04; my += (ty - my) * .04;
      x.clearRect(0, 0, w, h);
      const near = [], sy = scrollY * .06 * d;
      for (const s of stars) {
        s.p += s.s; s.y += s.z * .12 * d;
        if (s.y > h + 20) s.y = -20;
        const px = ((s.x - mx * 70 * s.z * d) % w + w) % w, py = ((s.y - my * 50 * s.z * d - sy * s.z) % h + h) % h;
        let a = .45 + .55 * Math.abs(Math.sin(s.p));
        const dm = Math.hypot(px - mpx, py - mpy); if (dm < 140 * d) a = Math.min(1, a + (1 - dm / (140 * d)) * .8);
        x.globalAlpha = a; const sz = s.r * (s.big ? 7 : 5) * (dm < 140 * d ? 1.35 : 1);
        x.drawImage(sprites[s.c], px - sz, py - sz, sz * 2, sz * 2);
        if (s.big) { // sparkle flare
          const L = s.r * 11 * (.6 + .4 * Math.sin(s.p * 1.3)); x.globalAlpha = a * .8; x.strokeStyle = `rgba(${COL[s.c]},.9)`; x.lineWidth = d;
          x.beginPath(); x.moveTo(px - L, py); x.lineTo(px + L, py); x.moveTo(px, py - L); x.lineTo(px, py + L); x.stroke();
        }
        if (s.z === 1) near.push([px, py]);
      }
      // constellation lines
      const D = 150 * d; x.lineWidth = d * .8;
      for (let i = 0; i < near.length; i++) {
        for (let j = i + 1; j < near.length; j++) {
          const dist = Math.hypot(near[i][0] - near[j][0], near[i][1] - near[j][1]);
          if (dist < D) { x.globalAlpha = (1 - dist / D) * .28; x.strokeStyle = '#8fd8ff'; x.beginPath(); x.moveTo(near[i][0], near[i][1]); x.lineTo(near[j][0], near[j][1]); x.stroke(); }
        }
        const dm = Math.hypot(near[i][0] - mpx, near[i][1] - mpy);
        if (dm < 190 * d) { x.globalAlpha = (1 - dm / (190 * d)) * .55; x.strokeStyle = '#c9a8ff'; x.beginPath(); x.moveTo(near[i][0], near[i][1]); x.lineTo(mpx, mpy); x.stroke(); }
      }
      // shooting stars
      if (!reduce && Math.random() < .018) { spawn(Math.random() < .3); if (Math.random() < .12) { spawn(); spawn(); } }
      shots = shots.filter(s => s.l < s.max);
      for (const s of shots) {
        s.x += s.vx; s.y += s.vy; s.l++;
        const f = 1 - s.l / s.max, tx2 = s.x - s.vx * s.len, ty2 = s.y - s.vy * s.len;
        const g = x.createLinearGradient(s.x, s.y, tx2, ty2); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.3, 'rgba(120,215,255,.55)'); g.addColorStop(1, 'rgba(160,120,255,0)');
        x.globalAlpha = f; x.strokeStyle = g; x.lineWidth = 2.6 * d; x.lineCap = 'round'; x.beginPath(); x.moveTo(s.x, s.y); x.lineTo(tx2, ty2); x.stroke();
        x.drawImage(sprites[s.k], s.x - 14 * d, s.y - 14 * d, 28 * d, 28 * d);
      }
      x.globalAlpha = 1;
      if (!reduce) requestAnimationFrame(frame);
    };
    init(); requestAnimationFrame(frame); if (!reduce) setTimeout(() => spawn(true), 500);
    addEventListener('resize', () => { init(); if (reduce) frame(performance.now()); });
  }

  // Enquiry form -> WhatsApp
  const f = $('#enquiryForm');
  if (f) f.addEventListener('submit', e => {
    e.preventDefault(); if (!f.reportValidity()) return;
    const d = new FormData(f), t = k => String(d.get(k) ?? '').trim();
    const msg = ['Hello Shri Ramsakal Innovation! I would like to discuss a project.', '', `Name: ${t('name')}`, `Phone / WhatsApp: ${t('phone')}`, `Email: ${t('email') || 'Not provided'}`, `Service: ${t('service')}`, `Budget: ${t('budget') || 'Not decided'}`, '', `Project details: ${t('message')}`].join('\n');
    $('#formStatus').textContent = 'Your enquiry is ready. WhatsApp will open now. Please press Send there.';
    location.assign('https://wa.me/917571054064?text=' + encodeURIComponent(msg));
  });
})();
