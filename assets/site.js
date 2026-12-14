/* Shared behaviour for every Mozloo page: nav, form, reveal, scroll effects and 3D particle shapes. */
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

/* ---------- nav ---------- */
const nav = $('#nav');
if (nav) {
  addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 20), {passive:true});
  const burger = $('#burger'), menu = (o) => { nav.classList.toggle('open', o); burger.setAttribute('aria-expanded', o); burger.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); document.documentElement.style.overflow = o ? 'hidden' : ''; };
  burger.onclick = () => menu(!nav.classList.contains('open'));
  $$('#mmenu a').forEach(a => a.addEventListener('click', () => menu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { menu(false); burger.focus(); } });
  addEventListener('resize', () => { if (innerWidth > 900) menu(false); });
  const here = location.pathname.replace(/index\.html$/, ''), sec = here.match(/\/(services|work)\//); // detail pages light up their section
  $$('#navLinks a, .mm-links a').forEach(a => { const p = a.pathname.replace(/index\.html$/, ''); if (!a.hash && (p === here || (sec && p.endsWith('/' + sec[1] + '.html')))) a.setAttribute('aria-current', 'page'); });
}

/* ---------- contact form (no backend yet: validates and confirms locally) ---------- */
const form = $('#form');
if (form) form.onsubmit = e => {
  e.preventDefault();
  const name = form.name.value.trim(), email = form.email.value.trim();
  if (!name) return $('#err').textContent = 'Please add your name.';
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return $('#err').textContent = 'Please add a valid email.';
  $('#err').textContent = '';
  // shortcut: nothing is sent anywhere yet; connect to an n8n webhook or form service before going live
  form.style.display = 'none'; $('#ok').style.display = 'block';
};
$$('.yr').forEach(e => e.textContent = new Date().getFullYear());

/* ---------- reveal on scroll, staggered inside [data-stagger] ---------- */
$$('[data-stagger]').forEach(p => [...p.children].forEach((c, i) => { c.classList.add('reveal'); c.style.transitionDelay = (i * 80) + 'ms'; }));
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in-view'); io.unobserve(e.target); } }), {threshold:.12});
function observeReveals() { $$('.reveal:not(.in-view)').forEach(el => io.observe(el)); }
observeReveals();

/* ---------- count-up numbers: <span data-count="35" data-suffix="%"> ---------- */
const cio = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  cio.unobserve(e.target);
  const el = e.target, end = +el.dataset.count, dec = +(el.dataset.dec || 0), pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
  const t0 = performance.now(), dur = reduce ? 0 : 1600;
  const step = t => {
    const p = dur ? clamp((t - t0) / dur) : 1, v = end * (1 - Math.pow(1 - p, 3));
    el.textContent = pre + v.toLocaleString('en-US', {minimumFractionDigits:dec, maximumFractionDigits:dec}) + suf;
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}), {threshold:.4});
$$('[data-count]').forEach(el => cio.observe(el));

/* ---------- 3D tilt on hover: [data-tilt] (delegated, works for cards rendered later) ---------- */
if (!reduce && matchMedia('(hover: hover)').matches) {
  let last;
  document.addEventListener('pointermove', e => {
    const el = e.target.closest?.('[data-tilt]');
    if (last && last !== el) last.style.transform = '';
    last = el;
    if (!el) return;
    const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    el.style.transform = `perspective(900px) rotateX(${-y * 8}deg) rotateY(${x * 10}deg) translateZ(6px)`;
    el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px');
  });
}

/* ---------- scroll-driven effects: progress bar, parallax, scroll tilt, pinned horizontal track ---------- */
const bar = document.createElement('div'); bar.id = 'progress'; document.body.prepend(bar);
const para = $$('[data-speed]'), tilts = $$('[data-scroll-tilt]'), hs = $$('.hs');
const wide = matchMedia('(min-width: 901px)');
function sizeHS() {
  hs.forEach(s => {
    const t = s.querySelector('.hs-track');
    s.style.height = wide.matches && !reduce ? (t.scrollWidth - innerWidth + innerHeight) + 'px' : '';
    if (!wide.matches || reduce) t.style.transform = '';
  });
}
function onScroll() {
  const vh = innerHeight, max = document.documentElement.scrollHeight - vh;
  bar.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
  if (reduce) return;
  para.forEach(el => {
    const r = el.getBoundingClientRect(), mid = r.top + r.height / 2 - vh / 2;
    el.style.translate = `0 ${(mid * +el.dataset.speed).toFixed(1)}px`;
  });
  tilts.forEach(el => {
    const p = clamp((vh - el.getBoundingClientRect().top) / (vh * .75));
    el.style.transform = `perspective(1400px) rotateX(${(1 - p) * 22}deg) scale(${.9 + p * .1})`;
    el.style.opacity = .35 + p * .65;
  });
  if (wide.matches) hs.forEach(s => {
    const t = s.querySelector('.hs-track'), r = s.getBoundingClientRect();
    const p = clamp(-r.top / (s.offsetHeight - vh));
    t.style.transform = `translate3d(${-p * (t.scrollWidth - innerWidth)}px,0,0)`;
    const fill = s.querySelector('.hs-fill'); if (fill) fill.style.transform = `scaleX(${p})`;
  });
}
let ticking = false;
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { onScroll(); ticking = false; }); } }, {passive:true});
addEventListener('resize', () => { sizeHS(); onScroll(); });
addEventListener('load', () => { sizeHS(); onScroll(); });
sizeHS(); onScroll();

/* ---------- rotating dotted Earth on <canvas class="globe">, rising from the bottom of the hero ---------- */
// Coarse continent outlines as [lon,lat] pairs: enough for a dot globe, not for a map.
const LAND = [
 [[-168,66],[-162,70],[-156,71],[-140,70],[-128,70],[-115,68],[-95,72],[-82,73],[-75,68],[-64,60],[-56,53],[-60,47],[-66,44],[-70,42],[-74,40],[-76,35],[-81,31],[-80,25],[-82,28],[-84,30],[-90,29],[-97,27],[-97,22],[-92,18],[-87,21],[-88,16],[-83,10],[-79,9],[-83,8],[-86,12],[-92,14],[-100,17],[-106,23],[-110,24],[-112,30],[-115,30],[-117,33],[-121,35],[-124,41],[-124,46],[-123,49],[-130,55],[-137,59],[-147,61],[-153,59],[-158,57],[-164,55],[-158,59],[-165,62]],
 [[-125,72],[-110,77],[-90,81],[-65,82],[-75,76],[-85,73],[-100,70],[-115,70]], [[-80,63],[-62,67],[-70,73],[-85,70]],
 [[-73,78],[-60,82],[-35,83],[-20,80],[-20,72],[-30,68],[-42,60],[-50,62],[-54,67],[-58,75]], [[-24,64],[-22,66],[-15,66.5],[-13,65],[-18,63.5]],
 [[-80,9],[-75,11],[-62,11],[-52,5],[-50,0],[-44,-2],[-35,-5],[-35,-9],[-39,-15],[-41,-22],[-48,-26],[-53,-33],[-58,-38],[-62,-40],[-65,-45],[-68,-50],[-69,-55],[-74,-52],[-73,-45],[-73,-37],[-71,-30],[-70,-18],[-76,-14],[-81,-6],[-80,-2],[-78,2]],
 [[-9,37],[-9,43],[-2,43.5],[-1,46],[-4.5,48],[2,51],[5,53],[8,54],[10,54],[14,54],[20,55],[22,58],[24,60],[30,60],[32,65],[35,66],[40,66],[44,68],[55,68],[60,69],[70,73],[80,73],[90,76],[100,78],[110,76],[120,73],[130,71],[140,72],[150,71],[160,70],[170,70],[180,68],[180,65],[175,62],[165,60],[162,56],[156,51],[156,57],[160,61],[150,59],[142,59],[136,54],[140,48],[135,43],[130,42],[129,35],[126,35],[126,38],[121,39],[122,31],[120,26],[115,22],[109,21],[106,18],[109,12],[105,9],[103,10],[100,13],[100,7],[103,2],[101,3],[98,8],[98,16],[94,17],[92,22],[88,22],[85,20],[80,15],[80,10],[77,8],[73,16],[72,21],[68,23],[66,25],[58,25],[57,27],[50,30],[48,30],[51,25],[56,26],[56,23],[59,22],[55,17],[52,16],[45,13],[43,13],[39,20],[35,28],[34,31],[35,36],[30,36],[27,37],[26,40],[29,41],[23,40],[23,37],[21,39],[19,42],[16,43],[13,45],[12,44],[16,41],[18,40],[16,38],[15,40],[11,42],[9,44],[6,43],[3,43],[0,39],[-2,37],[-5,36]],
 [[5,58],[5,62],[12,66],[16,69],[22,70],[30,70],[28,66],[24,65],[22,63],[18,60],[19,58],[16,56],[12,56],[8,58]],
 [[-5,50],[1,51],[1.5,53],[-2,56],[-3,58.5],[-6,58],[-5,55],[-3,54],[-5,52]], [[-10,52],[-6,52],[-6,55],[-8,55]],
 [[-17,21],[-16,28],[-10,30],[-6,35.8],[3,37],[10,37],[11,33],[20,31],[25,32],[32,31],[34,28],[39,18],[43,12],[51,12],[48,5],[40,-3],[40,-10],[35,-20],[33,-26],[28,-33],[20,-35],[18,-32],[12,-18],[13,-10],[12,-5],[9,0],[9,4],[4,6],[-5,5],[-8,4],[-13,8],[-17,14]],
 [[44,-25],[47,-25],[50,-15],[49,-12],[44,-17]],
 [[130,31],[135,34],[140,35],[142,40],[141,45],[145,44],[140,41],[136,37],[131,34]],
 [[95,5],[98,4],[104,-2],[106,-6],[101,-3]], [[106,-6],[114,-7],[114,-8.5],[106,-7.5]], [[109,2],[113,7],[119,6],[118,1],[116,-4],[110,-3]],
 [[131,-1],[138,-2],[147,-6],[150,-10],[142,-9],[138,-8],[132,-3]],
 [[114,-22],[114,-34],[118,-35],[124,-33],[132,-32],[138,-35],[141,-38],[147,-38],[150,-37],[153,-31],[153,-25],[146,-19],[142,-11],[139,-17],[136,-12],[131,-11],[126,-14],[122,-18]],
 [[172,-34],[175,-37],[178,-38],[175,-41],[171,-44],[167,-46],[170,-46],[174,-41]],
];
const WATER = [[[-95,60],[-88,56],[-80,52],[-78,56],[-77,62],[-85,64],[-94,62]], [[28,41.5],[28,46],[33,46],[38,47],[41,42],[35,42]], [[47,37],[50,37],[54,38],[53,42],[51,45],[48,47],[47,44],[50,41]]];
const inPoly = (x, y, p) => { let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [xi, yi] = p[i], [xj, yj] = p[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
const isLand = (lon, lat) => lat < -72 || (LAND.some(p => inPoly(lon, lat, p)) && !WATER.some(p => inPoly(lon, lat, p)));
// self-check on a few known places
console.assert(isLand(78, 22) && isLand(-100, 40) && isLand(20, 0) && isLand(134, -25) && !isLand(-40, 30) && !isLand(80, -10) && !isLand(-170, 0), 'globe land mask');

function globe(cv) {
  const ctx = cv.getContext('2d'), rad = Math.PI / 180, dots = [];
  // even dots via a Fibonacci sphere, kept only where there is land
  const N = 16000;
  for (let i = 0; i < N; i++) {
    const lat = Math.asin(1 - 2 * (i + .5) / N) / rad, lon = ((i * 137.50776) % 360) - 180;
    if (isLand(lon, lat)) dots.push([lat * rad, lon * rad]);
  }
  const C = { mum:[19,72.8], del:[28.6,77.2], blr:[12.9,77.6], dxb:[25.2,55.3], lon:[51.5,-.1], nyc:[40.7,-74], sfo:[37.8,-122.4], sin:[1.35,103.8],
              syd:[-33.9,151.2], tor:[43.7,-79.4], ber:[52.5,13.4], tyo:[35.7,139.7], sao:[-23.5,-46.6], jnb:[-26.2,28], nbo:[-1.3,36.8] };
  const ARCS = [['mum','lon'],['mum','dxb'],['del','nyc'],['blr','sin'],['mum','sfo'],['lon','nyc'],['dxb','ber'],['sin','syd'],['del','tyo'],['nyc','sao'],['tor','lon'],['mum','jnb'],['blr','nbo'],['sfo','tyo']]
    .map(([a, b], i) => ({ a: C[a], b: C[b], off: i * .37 }));
  let W = 0, H = 0, dpr = 1, rot = -1.4, mx = 0, tmx = 0, run = false, t0 = performance.now();
  const size = () => { dpr = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; };
  new ResizeObserver(size).observe(cv); size();
  addEventListener('pointermove', e => { tmx = e.clientX / innerWidth - .5; }, {passive:true});
  const tilt = -.6, ct = Math.cos(tilt), st = Math.sin(tilt);
  // lat/lon (radians) -> unit vector in view space: spin about the pole, then tip the north pole toward the viewer
  const proj = (la, lo, r) => { const c = Math.cos(la), x = c * Math.sin(lo + r), y = Math.sin(la), z = c * Math.cos(lo + r); return [x, y * ct - z * st, y * st + z * ct]; };
  function draw(now) {
    const t = (now - t0) / 1000;
    mx += (tmx - mx) * .04; if (!reduce) rot += .0011;
    const r = rot + mx * .35;
    // sit the planet's top just under the hero buttons
    const R = Math.max(380, Math.min(W * .5, 760)), cx = W / 2, cta = cv.parentElement.querySelector('.ctas'), cy = (cta ? cta.offsetTop + cta.offsetHeight + 70 : H * .6) + R;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    // atmosphere: wide glow above the limb
    let g = ctx.createRadialGradient(cx, cy, R * .96, cx, cy, R * 1.22);
    g.addColorStop(0, 'rgba(139,92,246,.55)'); g.addColorStop(.25, 'rgba(99,102,241,.22)'); g.addColorStop(1, 'rgba(37,99,235,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 1.22, 0, 7); ctx.fill();
    // planet body, lit from the top
    g = ctx.createRadialGradient(cx, cy - R * .9, R * .1, cx, cy, R);
    g.addColorStop(0, '#1b1236'); g.addColorStop(.55, '#0c0a1c'); g.addColorStop(1, '#07060f');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R, 0, 7); ctx.fill();
    // graticule: faint meridians and parallels
    ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(167,139,250,.09)';
    for (let lo = -180; lo < 180; lo += 20) { ctx.beginPath(); let on = false;
      for (let la = -80; la <= 80; la += 4) { const [x, y, z] = proj(la * rad, lo * rad, r); const X = cx + x * R, Y = cy - y * R;
        if (z > 0) { on ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); on = true; } else on = false; } ctx.stroke(); }
    for (let la = -60; la <= 75; la += 15) { ctx.beginPath(); let on = false;
      for (let lo = -180; lo <= 180; lo += 4) { const [x, y, z] = proj(la * rad, lo * rad, r); const X = cx + x * R, Y = cy - y * R;
        if (z > 0) { on ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); on = true; } else on = false; } ctx.stroke(); }
    // land dots, brighter toward the viewer and near the lit top
    const ds = Math.max(1.3, R / 360);
    for (const [la, lo] of dots) {
      const [x, y, z] = proj(la, lo, r); if (z <= 0) continue;
      const X = cx + x * R, Y = cy - y * R; if (Y > H + 2) continue;
      const a = .3 + z * .4 + Math.max(0, y) * .45;
      ctx.fillStyle = `rgba(${180 - z * 40 | 0},${170 + z * 20 | 0},255,${a.toFixed(2)})`;
      ctx.fillRect(X - ds / 2, Y - ds / 2, ds, ds);
    }
    // limb highlight
    ctx.strokeStyle = 'rgba(216,180,254,.85)'; ctx.lineWidth = 1.5; ctx.shadowColor = 'rgba(168,85,247,.9)'; ctx.shadowBlur = 24;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, 7); ctx.stroke(); ctx.shadowBlur = 0;
    // connection arcs: draw in, hold, fade; a bright pulse runs along each one
    ctx.globalCompositeOperation = 'lighter';
    for (const A of ARCS) {
      const ph = ((reduce ? .6 : t * .16) + A.off) % 1, grow = clamp(ph / .45), fade = 1 - clamp((ph - .75) / .25);
      const p1 = proj(A.a[0] * rad, A.a[1] * rad, r), p2 = proj(A.b[0] * rad, A.b[1] * rad, r);
      const dot = clamp(p1[0] * p2[0] + p1[1] * p2[1] + p1[2] * p2[2], -1, 1), om = Math.acos(dot), so = Math.sin(om) || 1, lift = .025 + om * .05;
      const pts = [];
      for (let i = 0; i <= 40; i++) {
        const s = i / 40, k1 = Math.sin((1 - s) * om) / so, k2 = Math.sin(s * om) / so, h = 1 + lift * Math.sin(Math.PI * s);
        const x = (p1[0] * k1 + p2[0] * k2) * h, y = (p1[1] * k1 + p2[1] * k2) * h, z = (p1[2] * k1 + p2[2] * k2) * h;
        pts.push([cx + x * R, cy - y * R, z > 0]);
      }
      const end = Math.max(1, Math.round(grow * 40));
      ctx.lineWidth = 1.4; ctx.strokeStyle = `rgba(192,132,252,${(.55 * fade).toFixed(2)})`; ctx.beginPath();
      for (let i = 0; i <= end; i++) { const [X, Y, v] = pts[i]; v && i && pts[i - 1][2] ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); } ctx.stroke();
      const [hx, hy, hv] = pts[end];
      if (hv && fade > 0) { ctx.fillStyle = `rgba(147,197,253,${fade.toFixed(2)})`; ctx.beginPath(); ctx.arc(hx, hy, 2.4, 0, 7); ctx.fill();
        ctx.fillStyle = `rgba(99,102,241,${(.25 * fade).toFixed(2)})`; ctx.beginPath(); ctx.arc(hx, hy, 9, 0, 7); ctx.fill(); }
    }
    // city nodes with a soft pulse
    for (const k in C) {
      const [x, y, z] = proj(C[k][0] * rad, C[k][1] * rad, r); if (z <= .05) continue;
      const X = cx + x * R, Y = cy - y * R, p = ((t * .8 + x * 3) % 1 + 1) % 1;
      ctx.fillStyle = 'rgba(233,213,255,.95)'; ctx.beginPath(); ctx.arc(X, Y, 2.2, 0, 7); ctx.fill();
      ctx.strokeStyle = `rgba(192,132,252,${((1 - p) * .6 * z).toFixed(2)})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(X, Y, 3 + p * 12, 0, 7); ctx.stroke();
    }
    ctx.globalCompositeOperation = 'source-over';
    if (run && !reduce) requestAnimationFrame(draw);
  }
  new IntersectionObserver(([e]) => { const was = run; run = e.isIntersecting; if (run && !was) requestAnimationFrame(draw); }).observe(cv);
  draw(performance.now());
}
$$('canvas.globe').forEach(globe);

/* ---------- Mozloo mascot: <div class="bot" data-bot></div> ---------- */
// Mascot traced from the logo (source canvas 1563px), drawn around its own centre (781,780).
const BOT_SVG = `
  <g class="ph"><path d="M528,762 L530,906 C510,903 500,895 496,860 C492,830 494,790 504,775 C510,766 518,763 528,762 Z"/><path d="M1034,762 C1050,769 1060,772 1064,795 C1070,825 1068,875 1060,890 C1054,902 1046,905 1034,909 Z"/></g>
  <path d="M556,655 L558,595 C563,565 567,530 578,528 C595,524 640,565 655,580 L686,613 C630,618 585,622 556,655 Z"/>
  <path d="M1008,656 C1007,610 1005,570 998,545 C993,530 990,528 984,528 C965,528 925,565 912,578 C897,594 890,602 878,612 L890,615 C925,618 960,622 988,637 Z"/>
  <path class="screen" d="M640,672 C700,666 880,664 930,680 C962,690 970,715 975,760 C979,810 975,870 974,915 C971,965 945,982 900,988 C830,996 770,992 720,992 C650,993 600,983 590,935 C583,895 583,830 586,770 C589,710 600,690 625,682 Z"/>
  <path fill-rule="evenodd" d="M640,628 C700,624 880,622 940,637 C1000,652 1014,690 1016,750 C1019,820 1021,880 1016,930 C1008,1010 965,1025 890,1030 C800,1035 700,1037 630,1025 C565,1014 549,975 545,900 C542,840 542,790 545,745 C549,690 562,658 585,648 C600,638 620,630 640,628 Z M640,672 C700,666 880,664 930,680 C962,690 970,715 975,760 C979,810 975,870 974,915 C971,965 945,982 900,988 C830,996 770,992 720,992 C650,993 600,983 590,935 C583,895 583,830 586,770 C589,710 600,690 625,682 Z"/>
  <g class="look"><g class="eyes">
    <path d="M651,758 L745,811 C742,828 720,842 698,842 C665,842 645,810 645,780 C645,768 647,758 651,758 Z"/>
    <path d="M912,758 C920,760 919,780 916,795 C910,825 890,842 866,842 C845,842 828,830 817,815 C823,807 840,798 855,790 Z"/>
  </g>
  <path d="M722,900 C725,890 735,897 755,907 C775,915 800,913 812,906 C825,898 836,890 840,900 C825,920 805,928 781,928 C757,928 735,918 722,900 Z"/></g>`;

function bot(el) {
  const W = 520, H = 460, cx = W / 2, cy = H / 2;
  el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
    <defs><filter id="botGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
      <radialGradient id="botHalo"><stop offset="0" stop-color="#C6F31F" stop-opacity=".2"/><stop offset=".5" stop-color="#7C3AED" stop-opacity=".18"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></radialGradient></defs>
    <circle cx="${cx}" cy="${cy}" r="210" fill="url(#botHalo)"/>
    <g class="mascot"><g transform="translate(${cx},${cy}) scale(.46) translate(-781,-780)" filter="url(#botGlow)">${BOT_SVG}</g></g></svg>`;
  const look = el.querySelector('.look');
  let mx = 0, my = 0, tmx = 0, tmy = 0, run = false;
  addEventListener('pointermove', e => { const r = el.getBoundingClientRect(); tmx = clamp((e.clientX - r.left - r.width / 2) / r.width, -.5, .5); tmy = clamp((e.clientY - r.top - r.height / 2) / r.height, -.5, .5); }, {passive:true});
  // eyes and smile follow the cursor
  function frame() {
    mx += (tmx - mx) * .08; my += (tmy - my) * .08;
    look.setAttribute('transform', `translate(${(mx * 44).toFixed(1)},${(my * 30).toFixed(1)})`);
    if (run && !reduce) requestAnimationFrame(frame);
  }
  new IntersectionObserver(([e]) => { const was = run; run = e.isIntersecting; if (run && !was) requestAnimationFrame(frame); }).observe(el);
  frame();
}
$$('[data-bot]').forEach(bot);

/* ---------- statement lines light up as they pass the middle of the screen ---------- */
const sayLines = $$('.say-l');
if (sayLines.length) {
  const lightSay = () => sayLines.forEach(l => { const r = l.getBoundingClientRect(); l.classList.toggle('lit', reduce || r.top + r.height / 2 < innerHeight * .62); });
  addEventListener('scroll', () => requestAnimationFrame(lightSay), {passive:true}); lightSay();
}

/* ---------- exploded layer stack: hover or pick a layer to see what it does ---------- */
const STACK = [
  {n:'Triggers', s:'Where the work starts', d:'A form fill, a WhatsApp message, an email, a new order or a schedule starts each workflow the moment it happens.', t:['Website forms','WhatsApp','Gmail','Shopify','Webhooks'], u:'services/inbound-sales-engine.html', l:'Inbound sales engine'},
  {n:'AI layer', s:'Reads, sorts and drafts', d:'AI reads messy input (chats, PDFs, photos), pulls out the fields, classifies urgency and drafts replies in your tone.', t:['OpenAI','Claude','OpenAI Vision'], u:'services/whatsapp-ai-assistant.html', l:'WhatsApp AI assistant'},
  {n:'Rules & approvals', s:'A person signs off where it matters', d:'GST, totals, duplicates and your business rules are checked. Anything unclear waits for a one-tap approval in Slack or WhatsApp.', t:['Validation rules','Slack approvals','WhatsApp approvals'], u:'services/invoice-processing.html', l:'Invoice and document processing'},
  {n:'Integrations', s:'Writes to the tools you already use', d:'Clean records land in your CRM, books, store and team chat, with no copy-paste and no new tool for your team to learn.', t:['HubSpot','Zoho','Tally','Shopify','Notion','Slack'], u:'services/crm-automation.html', l:'CRM automation'},
  {n:'Monitoring', s:'Retries, alerts and health checks', d:'Failed steps retry on their own, errors alert a person, and a daily summary shows what ran and what needs attention.', t:['Retries','Error alerts','Daily summary'], u:'services/automated-reporting.html', l:'Reporting and dashboards'},
  {n:'Your data & logs', s:'The shared foundation', d:'Everything runs in your own accounts with your keys. Every step is logged, so any record can be traced back to its source.', t:['Your accounts','Step logs','Source links'], u:'services/automation-audit.html', l:'Start with an audit'},
];
const stackSvg = $('#stackSvg');
if (stackSvg) {
  const cx = 260, hw = 225, hh = 72, th = 14, y0 = 92, gap = 108, P = (x, y) => `${x},${y}`;
  // flat 100x100 "screens" laid onto each slab with an isometric matrix (x runs to the back-left edge, y to the front-left edge)
  const R = (x, y, w, h, c = '') => `<rect class="${c}" x="${x}" y="${y}" width="${w}" height="${h}" rx="2"/>`, T = (x, y, t) => `<text x="${x}" y="${y}">${t}</text>`;
  const UI = [
    R(6, 72, 26, 16) + T(9, 81.5, 'form') + R(36, 72, 26, 16, 'hl') + T(38, 81.5, 'whatsapp') + R(66, 72, 26, 16) + T(69, 81.5, 'email') + T(8, 66, 'new events · 3/min'),
    R(8, 64, 38, 28) + T(11, 71, 'OpenAI') + R(11, 76, 28, 3) + R(11, 83, 20, 3) + R(52, 64, 38, 28, 'hl') + T(55, 71, 'Claude') + R(55, 76, 30, 3) + R(55, 83, 16, 3),
    R(8, 64, 84, 11) + T(11, 71.5, 'gst check') + R(74, 66, 15, 7, 'hl') + T(77, 71, 'pass') + R(8, 79, 84, 11) + T(11, 86.5, 'approval · INV-2207') + R(74, 81, 15, 7) + T(76, 86, 'hold'),
    ['hubspot', 'zoho', 'tally', 'shopify', 'slack'].map((t, i) => R(6 + i * 18, 70, 14, 14, i === 2 ? 'hl' : '') + T(6 + i * 18, 90, t)).join(''),
    R(8, 62, 84, 30) + '<polyline points="12,86 22,80 32,83 42,72 52,76 62,68 72,74 82,66 88,69"/><circle cx="82" cy="66" r="1.6"/>' + T(11, 68, 'runs ok · 99.2%'),
    R(8, 62, 84, 8) + T(11, 67.5, 'records   1,284') + R(8, 73, 60, 8) + T(11, 78.5, 'files       318') + R(8, 84, 72, 8, 'hl') + T(11, 89.5, 'step logs 9,041'),
  ];
  stackSvg.innerHTML = `<defs><linearGradient id="beamG" gradientUnits="userSpaceOnUse" x1="0" y1="${y0}" x2="0" y2="${y0 + 5 * gap}"><stop offset="0" stop-color="#E9D5FF"/><stop offset="1" stop-color="#7C3AED" stop-opacity=".3"/></linearGradient></defs>` + STACK.map((L, i) => {
    const y = y0 + i * gap, l = [cx - hw, y], t = [cx, y - hh], r = [cx + hw, y], b = [cx, y + hh];
    const mtx = `matrix(${hw / 100},${-hh / 100},${hw / 100},${hh / 100},${cx - hw},${y})`;
    return `<g class="slab" data-i="${i}">
      <polygon class="side" points="${P(...l)} ${P(...b)} ${P(b[0], b[1] + th)} ${P(l[0], l[1] + th)}"/>
      <polygon class="side" points="${P(...b)} ${P(...r)} ${P(r[0], r[1] + th)} ${P(b[0], b[1] + th)}"/>
      <polygon class="top" points="${P(...l)} ${P(...t)} ${P(...r)} ${P(...b)}"/>
      <g class="ui" transform="${mtx}">${UI[i]}</g>
      <line class="tick" x1="${r[0] + 8}" y1="${y}" x2="${r[0] + 40}" y2="${y}"/><circle class="dot" cx="${r[0] + 42}" cy="${y}" r="3"/>
      <text x="${r[0] + 54}" y="${y + 6}">${L.n.replace('&', '&amp;')}</text></g>`;
  }).reverse().join('') // draw the bottom slab first so upper slabs sit on top
  + `<line class="beam" x1="${cx}" y1="${y0}" x2="${cx}" y2="${y0 + 5 * gap}"/>` + STACK.map((_, i) => `<circle class="beam-node" cx="${cx}" cy="${y0 + i * gap}" r="5"/>`).join('')
  + `<circle class="beam-pulse" cx="${cx}" r="4"><animate attributeName="cy" from="${y0}" to="${y0 + 5 * gap}" dur="2.6s" repeatCount="indefinite"/></circle>`;
  // phones hide the labels, so crop the view to the slabs alone
  const fitStack = () => stackSvg.setAttribute('viewBox', matchMedia('(max-width:600px)').matches ? '25 0 470 740' : '0 0 720 740');
  addEventListener('resize', fitStack); fitStack();
  $('#stackList').innerHTML = STACK.map((L, i) => `<button role="tab" data-i="${i}" aria-selected="false"><b>${L.n}</b><span>${L.s}</span></button>`).join('');
  let cur = -1, auto = true;
  const pick = i => {
    if (i === cur) return; cur = i;
    $$('#stackSvg .slab').forEach(g => g.classList.toggle('on', +g.dataset.i === i));
    $$('#stackList button').forEach(b => b.setAttribute('aria-selected', +b.dataset.i === i));
    const L = STACK[i];
    $('#stackDetail').innerHTML = `<span class="tag">Layer ${String(i + 1).padStart(2, '0')} · ${L.s}</span><p>${L.d}</p><div class="chips">${L.t.map(x => `<span>${x}</span>`).join('')}</div><a href="${L.u}">Explore: ${L.l} →</a>`;
  };
  const user = i => { auto = false; pick(i); };
  $$('#stackSvg .slab, #stackList button').forEach(el => { el.addEventListener('pointerenter', () => user(+el.dataset.i)); el.addEventListener('click', () => user(+el.dataset.i)); el.addEventListener('focus', () => user(+el.dataset.i)); });
  pick(0);
  // walk through the layers on its own until someone hovers or picks one
  let seen = false; new IntersectionObserver(([e]) => seen = e.isIntersecting).observe(stackSvg);
  if (!reduce) setInterval(() => { if (auto && seen) pick((cur + 1) % STACK.length); }, 3200);
}

/* ---------- Work features: pinned cards stack, the ones underneath shrink and dim ---------- */
const feats = $$('.feat-list .feat');
if (feats.length) {
  feats.forEach((f, i) => f.style.setProperty('--i', i));
  const stackFeats = () => {
    const on = innerWidth > 900;
    feats.forEach((f, i) => {
      const next = feats[i + 1];
      if (!on || !next) { f.style.transform = ''; f.style.filter = ''; return; }
      const r = f.getBoundingClientRect(), p = clamp((r.bottom - next.getBoundingClientRect().top) / r.height);
      f.style.transform = `scale(${(1 - p * .06).toFixed(3)})`; f.style.filter = `brightness(${(1 - p * .4).toFixed(2)})`;
    });
  };
  addEventListener('scroll', () => requestAnimationFrame(stackFeats), {passive:true}); addEventListener('resize', stackFeats); stackFeats();
}

/* ---------- hand-over trio: live run log, walkthrough player, enquiry chat ---------- */
const runLog = $('#runLog');
if (runLog) {
  const EV = [['lead-intake-to-crm','ok','ok'],['invoice-to-tally','err','alerted'],['invoice-to-tally','warn','retry 1/3'],['lead-intake-to-crm','ok','ok'],['invoice-to-tally','ok','dedupe · ok'],['cod-confirm-whatsapp','ok','ok'],['weekly-report','ok','sent']];
  const MINI = '<img src="assets/img/mascot-64.png" alt="Mozloo" width="22" height="22">';
  const CHAT = [['them','Hi, our invoicing is still manual and it eats the week. Can you take a look?'],['us','Yes. Send the current process over and we will map it on a call. Tuesday 10:30?'],['them','Sounds good, let us do it.'],['done','✓ call booked · Tue 10:30']];
  let k = 0, sec = 9 * 3600 + 41 * 60, prog = 0, step = 0, seen = false;
  new IntersectionObserver(([e]) => seen = e.isIntersecting).observe($('#handover'));
  const addLog = () => {
    const [n, c, t] = EV[k++ % EV.length]; sec += 4 + (k * 7) % 9;
    const ts = [sec / 3600 | 0, (sec / 60 | 0) % 60, sec % 60].map(x => String(x).padStart(2, '0')).join(':');
    runLog.insertAdjacentHTML('afterbegin', `<div><time>${ts}</time><span>${n}</span><em class="${c}">${t}</em></div>`);
    while (runLog.children.length > 6) runLog.lastChild.remove();
  };
  for (let i = 0; i < 6; i++) addLog();
  const chs = $$('#plCh li'), cuts = [0, 48, 112, 176, 220];
  const tickPlayer = () => {
    prog = (prog + 2) % 220; $('#plFill').style.width = (prog / 220 * 100) + '%';
    chs.forEach((li, i) => li.classList.toggle('on', prog >= cuts[i] && prog < cuts[i + 1]));
  };
  const chat = $('#chat');
  const tickChat = () => {
    if (step === 0) chat.innerHTML = '';
    if (step < CHAT.length) {
      const [who, txt] = CHAT[step];
      chat.insertAdjacentHTML('beforeend', who === 'done' ? `<span class="booked">${txt}</span>`
        : `<div class="msg ${who === 'us' ? 'us' : ''}"><span class="av ${who === 'us' ? 'me' : ''}">${who === 'us' ? MINI : 'P'}</span><p>${txt}</p></div>`);
    }
    step = (step + 1) % (CHAT.length + 2); // two quiet beats before the conversation restarts
  };
  tickPlayer(); for (let i = 0; i < CHAT.length; i++) tickChat();
  if (!reduce) { setInterval(() => seen && addLog(), 1800); setInterval(() => seen && tickPlayer(), 120); setInterval(() => seen && tickChat(), 1700); }
}

/* ---------- 3D tools catalog: tiles rise in as the section scrolls up, rows drift apart ---------- */
const catStage = $('#catStage');
if (catStage) {
  const G = { chat:'M4 5h16v10H9l-5 4z', mail:'M3 6h18v12H3z M3 7l9 6 9-6', cal:'M4 6h16v14H4z M4 10h16 M9 3v5 M15 3v5', spark:'M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z',
    cart:'M3 4h3l2 11h11l2-8H7 M9 20h.01 M18 20h.01', card:'M3 6h18v12H3z M3 10h18 M7 15h4', sheet:'M4 4h16v16H4z M4 10h16 M4 15h16 M10 4v16', doc:'M6 3h9l4 4v14H6z M14 3v5h5 M9 12h7 M9 16h7',
    db:'M5 6c0-2 14-2 14 0v12c0 2-14 2-14 0z M5 6c0 2 14 2 14 0 M5 12c0 2 14 2 14 0', people:'M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6z M3 20c0-4 3-6 6-6s6 2 6 6 M16 5a3 3 0 0 1 0 6 M21 20c0-3-2-5-4-5.5',
    ledger:'M5 4h14v16H5z M9 8h6 M9 12h6 M9 16h3', phone:'M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2', hook:'M8 12a4 4 0 1 1 4 4h6 M12 8l3 5',
    send:'M21 4L3 11l6 2 2 6 3-4 5 4z', bag:'M5 8h14l-1 12H6z M9 8V6a3 3 0 0 1 6 0v2', cam:'M5 5h14v14H5z M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z M16.5 7.5h.01', folder:'M3 7h7l2 2h9v10H3z',
    head:'M4 14v-2a8 8 0 0 1 16 0v2 M4 14h3v5H4z M17 14h3v5h-3z', chart:'M4 20V10 M10 20V4 M16 20v-8 M22 20H2', link:'M6 9v9 M6 6v.01 M10 18v-5a3 3 0 0 1 6 0v5 M10 9v9', form:'M5 4h14v16H5z M8 8h8 M8 12h8 M8 16h5' };
  Object.assign(G, { code:'M8 7l-5 5 5 5 M16 7l5 5-5 5', hex:'M12 2l9 5v10l-9 5-9-5V7z M12 2L3 17h18z', atom:'M2 12a10 4 0 1 0 20 0a10 4 0 1 0-20 0 M8 12a4 10 0 1 0 8 0a4 10 0 1 0-8 0',
    board:'M4 4h16v16H4z M9 4v16 M15 4v11', check:'M4 12l5 5L20 6', chev:'M4 16l8-7 8 7', globe:'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M3 12h18 M12 3c3 3 3 15 0 18 M12 3c-3 3-3 15 0 18',
    flame:'M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-3 2-4 3-6 1 2 2 3 3 3 0-3-1-5 0-8z', box:'M7 4l5 3-5 3-5-3z M17 4l5 3-5 3-5-3z M7 10l5 3 5-3 M7 14l5 3 5-3',
    git:'M6 3v18 M18 6a3 3 0 1 0 0 .01 M18 9c0 5-12 4-12 9' });
  // back row to front: apps, data, AI, development. [name, Simple Icons slug] or, where no mark exists, [name, colour, glyph]
  const ROWS = [
    [['Gmail','gmail'],['Telegram','telegram'],['WhatsApp','whatsapp'],['Google Calendar','googlecalendar'],['Google Sheets','googlesheets'],['Google Drive','googledrive'],['Dropbox','dropbox'],['Notion','notion'],
     ['Asana','asana'],['Trello','trello'],['ClickUp','clickup'],['Shopify','shopify'],['WooCommerce','woocommerce'],['Stripe','stripe'],['Razorpay','razorpay']],
    [['HubSpot','hubspot'],['Airtable','airtable'],['PostgreSQL','postgresql'],['MySQL','mysql'],['MongoDB','mongodb'],['Supabase','supabase'],['Redis','redis'],['Firebase','firebase'],
     ['SQLite','sqlite'],['Elasticsearch','elasticsearch'],['Snowflake','snowflake'],['BigQuery','googlebigquery']],
    [['OpenAI','#10A37F','spark'],['Anthropic','anthropic'],['Claude','claude'],['Google Gemini','googlegemini'],['Mistral AI','mistralai'],['Perplexity','perplexity'],['Hugging Face','huggingface'],
     ['LangChain','langchain'],['Ollama','ollama'],['Apify','#1B9C5C','globe'],['Firecrawl','#FF6B1A','flame']],
    [['GitHub','github'],['Python','python'],['JavaScript','javascript'],['TypeScript','typescript'],['React','react'],['Node.js','nodedotjs'],['GraphQL','graphql'],['REST API','#6366F1','t:API'],['Webhooks','#4B5563','hook'],['Docker','docker']],
  ];
  const glyph = g => g.startsWith('t:') ? `<text x="12" y="16.5" text-anchor="middle">${g.slice(2)}</text>` : `<path d="${G[g]}"/>`;
  const tile = ([n, k, g], tip) => { const b = (window.BRANDS || {})[k], c = b ? b.c : k; return `<span class="tile" style="--c:${c}" ${tip ? `role="img" aria-label="${n}" tabindex="0"` : 'aria-hidden="true"'}>${b ? `<svg class="b" viewBox="0 0 24 24" style="--g:${b.g}"><path d="${b.p}"/></svg>` : `<svg viewBox="0 0 24 24">${glyph(g)}</svg>`}${tip ? `<span class="tip">${n}</span>` : ''}</span>`; };
  catStage.innerHTML = ROWS.map((r, i) => `<div class="cat-row r${i}">${r.map(t => tile(t, true)).join('')}</div>`).join('')
    + `<div class="cat-row r3 mirror" aria-hidden="true">${ROWS[3].map(t => tile(t, false)).join('')}</div>`;
  const rows = $$('.cat-row', catStage), fit = catStage.parentElement;
  // each tile waits its turn: back rows first, from the centre outwards
  const tiles = rows.map((row, i) => [...row.children].map((el, j, a) => ({ el, d: Math.min(i, 3) * .09 + Math.abs(j - (a.length - 1) / 2) * .022 })));
  const scaleCat = () => fit.style.setProperty('--s', Math.min(1, fit.clientWidth / 1120).toFixed(3));
  const animCat = () => {
    const r = fit.getBoundingClientRect(), p = clamp((innerHeight - r.top) / (innerHeight + r.height)); // 0 entering, 1 leaving
    const rise = reduce ? 1 : clamp(p * 2.4);
    tiles.forEach(list => list.forEach(({ el, d }) => el.style.setProperty('--t', clamp((rise - d) / .45).toFixed(3))));
    rows.forEach((row, i) => { const dir = [1, -1, 1, -1][Math.min(i, 3)]; row.style.translate = reduce ? '' : `${((p - .5) * dir * 70).toFixed(1)}px 0`; });
  };
  addEventListener('resize', () => { scaleCat(); animCat(); }); addEventListener('scroll', () => requestAnimationFrame(animCat), {passive:true});
  scaleCat(); animCat();
}

/* ---------- Work hero: one build running end to end, from trigger to finished outcome ---------- */
const wcase = $('#wcase');
if (wcase) (() => {
  const TOOL = { WhatsApp: '#25D366', Claude: '#D97757', 'Google Calendar': '#4285F4', 'Google Sheets': '#0F9D58', Shopify: '#95BF47', OpenAI: '#10A37F', Gmail: '#EA4335', Rules: '#FBBF24', Tally: '#2563EB' };
  const CASES = [
    { tab: 'Clinic', name: 'clinic-whatsapp-assistant', done: 'Appointment booked', secs: 38, kpi: ['No-shows', '22%', '9%'],
      steps: [['Patient messages', 'WhatsApp', '“Any slot Thursday?”'], ['AI reads the intent', 'Claude', 'booking · new patient'], ['Finds a free slot', 'Google Calendar', 'Thu 11:30 · Dr Mehta'],
        ['Confirms and sets reminder', 'WhatsApp', 'reminder · 24 h before'], ['Logs the patient', 'Google Sheets', 'row 1,482 added']] },
    { tab: 'D2C store', name: 'd2c-cod-confirmation', done: 'COD order confirmed', secs: 52, kpi: ['RTO rate', '28%', '14%'],
      steps: [['New COD order', 'Shopify', '#10241 · ₹2,890'], ['AI risk check', 'OpenAI', 'fake-COD score 0.08'], ['Confirms on WhatsApp', 'WhatsApp', 'customer replied “Yes”'],
        ['Tags and ships', 'Shopify', 'tag: confirmed'], ['Logs the order', 'Google Sheets', 'row 3,210 added']] },
    { tab: 'CA firm', name: 'invoice-to-tally', done: 'Invoice posted', secs: 41, kpi: ['Entry time', '6 min', '0 min'],
      steps: [['Invoice arrives', 'Gmail', 'INV-2207 · Kite Logistics'], ['AI extracts the fields', 'OpenAI', 'GSTIN · 4 line items'], ['GST and PO check', 'Rules', 'PO-118 matched'],
        ['Partner approves', 'WhatsApp', 'one-tap “Approve”'], ['Posted to the books', 'Tally', 'voucher 5521']] },
  ];
  const X = [46, 152, 258, 364, 470];
  wcase.innerHTML = `<div class="mac-bar"><span class="tl" aria-hidden="true"><i></i><i></i><i></i></span><b class="mono" id="wcName"></b><span class="wc-state mono" id="wcState"></span></div>
    <div class="wc-tabs" role="tablist">${CASES.map((c, i) => `<button role="tab" data-i="${i}" aria-selected="${!i}">${c.tab}</button>`).join('')}</div>
    <svg class="wc-pipe" viewBox="0 0 516 96" aria-hidden="true"><path class="oe" d="M46,36 H470"/><g id="wcNodes"></g><circle class="wc-dot" id="wcDot" cx="0" cy="36" r="5"/></svg>
    <div class="wc-steps" id="wcSteps"></div>
    <div class="wc-prog"><div class="wc-bar"><i id="wcBar"></i></div><span class="mono" id="wcProg"></span></div>
    <div class="wc-done" id="wcDone"></div>`;
  let ci = 0, si = -1, auto = true, timer;
  const ini = t => t.split(' ').map(w => w[0]).join('').slice(0, 2);
  const paint = () => {
    const c = CASES[ci];
    $('#wcName').textContent = 'run · ' + c.name;
    const st = si >= c.steps.length ? 'done' : si < 0 ? 'idle' : 'run';
    $('#wcState').className = 'wc-state mono ' + st; $('#wcState').textContent = st === 'done' ? '✓ completed' : st === 'run' ? 'running' : 'queued';
    $('#wcNodes').innerHTML = c.steps.map(([, t], i) => `<g class="wc-n ${i < si ? 'ok' : i === si ? 'on' : ''}"><circle cx="${X[i]}" cy="36" r="20" style="--c:${TOOL[t]}"/>
      <text x="${X[i]}" y="40.5" text-anchor="middle" class="wc-ini">${ini(t)}</text><text x="${X[i]}" y="80" text-anchor="middle" class="wc-tl">${t}</text></g>`).join('');
    $('#wcDot').style.transform = `translateX(${X[Math.max(0, Math.min(si, 4))]}px)`;
    $('#wcSteps').innerHTML = c.steps.map(([n, t, d], i) => `<div class="wc-s ${i < si ? 'ok' : i === si ? 'on' : ''}"><span class="wc-ic"></span>
      <div><b>${n}</b><small class="mono">${i <= si ? d : 'waiting'}</small></div><span class="wc-t mono">${i < si ? (0.4 + ((i * 7 + ci * 3) % 9) / 10).toFixed(1) + ' s' : i === si ? '…' : ''}</span></div>`).join('');
    const n = Math.max(0, Math.min(si, c.steps.length));
    $('#wcBar').style.width = (n / c.steps.length * 100) + '%';
    $('#wcProg').textContent = `${n} of ${c.steps.length} steps`;
    $('#wcDone').className = 'wc-done' + (st === 'done' ? ' show' : '');
    $('#wcDone').innerHTML = `<span class="wc-check">✓</span><div><b>${c.done} in ${c.secs} s</b><small>end to end, no one touched it</small></div>
      <div class="wc-kpi"><small>${c.kpi[0]}</small><b><s>${c.kpi[1]}</s> → ${c.kpi[2]}</b></div>`;
  };
  const pick = i => { ci = i; si = -1; $$('.wc-tabs button').forEach(b => b.setAttribute('aria-selected', +b.dataset.i === i)); paint(); };
  const tick = () => {
    const c = CASES[ci];
    if (si >= c.steps.length) { if (auto) pick((ci + 1) % CASES.length); else { si = -1; paint(); } return; }
    si++; paint();
    if (si >= c.steps.length) { clearInterval(timer); setTimeout(() => { tick(); timer = setInterval(tick, 1100); }, 3200); } // hold on the finished result
  };
  $$('.wc-tabs button').forEach(b => b.onclick = () => { auto = false; pick(+b.dataset.i); });
  pick(0);
  if (reduce) { si = CASES[0].steps.length; paint(); } else timer = setInterval(tick, 1100);
})();

/* ---------- live workflow console (Services): pick a process, watch each step run ---------- */
if ($('#ctabs')) (() => {
const WF = [
  {id:'leads', tab:'Leads', name:'lead-qualification', out:'Response 4 hours → 8 minutes', mins:6, steps:[
    ['↘','New inquiry','Website form · WhatsApp'],['✦','AI scores and enriches','fit 0–100 · company data',1],['#','Routed in Slack','to the right rep'],['◆','CRM updated','HubSpot · Zoho']]},
  {id:'invoices', tab:'Invoices', name:'invoice-processing', out:'Manual entry eliminated', mins:9, steps:[
    ['↘','Invoice arrives','Gmail · upload'],['✦','AI extracts data','vendor · GST · line items',1],['✓','Validated','PO match · approval in Slack'],['₹','Posted to books','QuickBooks · Xero · Tally']]},
  {id:'onboarding', tab:'Onboarding', name:'client-onboarding', out:'Onboarding 3 days → 4 hours', mins:45, steps:[
    ['✍','Contract signed','e-sign webhook'],['✉','Welcome email','personalised'],['#','Slack channel and board','Notion · Asana'],['◷','Kickoff booked','calendar invite']]},
  {id:'collections', tab:'Collections', name:'payment-reminders', out:'Collection rate up 35%', mins:15, steps:[
    ['!','Overdue invoice detected','daily check'],['✦','Personalised email sequence','tone by days overdue',1],['☏','Phone escalation, day 7','WhatsApp · call task'],['◆','Finance alerted','Slack summary']]},
  {id:'reporting', tab:'Reporting', name:'weekly-report', out:'4 hrs/week saved on reporting', mins:240, steps:[
    ['◷','Every Monday, 8 am','scheduled trigger'],['⇣','Stripe, HubSpot, database','pulled automatically'],['✦','Formatted report','AI summary of changes',1],['➚','Sent and archived','email · Notion']]},
  {id:'support', tab:'Support', name:'ticket-triage', out:'First response hours → seconds', mins:12, steps:[
    ['↘','Ticket received','email · WhatsApp · chat'],['✦','AI classifies urgency','P1–P4 · topic',1],['→','Routed to the right person','by skill and load'],['✓','Auto-reply and task','acknowledged instantly']]},
];
let cur = 0, stepI = -1, timer, runs = 1284, rec = 3, hrs = 17.5;
const tabs = $('#ctabs');
WF.forEach((w, i) => {
  const b = document.createElement('button');
  b.className = 'tab'; b.role = 'tab'; b.textContent = w.tab; b.setAttribute('aria-selected', i === 0);
  b.onclick = () => selectWF(i);
  tabs.appendChild(b);
});
function renderFlow() {
  const w = WF[cur];
  $('#wfName').textContent = w.name; $('#wfOut').textContent = w.out;
  $('#flow').innerHTML = w.steps.map(([ic, t, s, ai]) =>
    `<div class="node${ai ? ' ai' : ''}"><span class="ic">${ic}</span><div><div class="t">${t}</div><div class="s">${s}</div></div><span class="st mono">idle</span></div>`).join('');
}
function now() { return new Date().toTimeString().slice(0, 8); }
function log(msg, cls, lab) {
  const el = $('#log'), r = document.createElement('div');
  r.className = 'log-row';
  r.innerHTML = `<span class="time">${now()}</span><span>${msg}</span><span class="badge ${cls}">${lab}</span>`;
  el.prepend(r);
  while (el.children.length > 9) el.lastChild.remove();
}
function tick() {
  const w = WF[cur], nodes = $$('#flow .node');
  if (stepI >= 0 && nodes[stepI]) { nodes[stepI].classList.remove('active'); nodes[stepI].classList.add('done'); nodes[stepI].querySelector('.st').textContent = 'ok'; }
  stepI++;
  if (stepI >= nodes.length) {
    runs++; hrs += w.mins / 60;
    log(`${w.name} · run complete`, 'b-ok', 'ok');
    updStats();
    stepI = -1;
    setTimeout(() => nodes.forEach(n => { n.classList.remove('done'); n.querySelector('.st').textContent = 'idle'; }), 500);
    return;
  }
  const n = nodes[stepI], [, t, , ai] = w.steps[stepI];
  n.classList.add('active'); n.querySelector('.st').textContent = 'running';
  if (Math.random() < 0.08) { rec++; log(`${t.toLowerCase()} · retry 1/3`, 'b-retry', 'retried'); updStats(); }
  else log(t.toLowerCase(), ai ? 'b-ai' : (/approval|validated/i.test(w.steps[stepI][2]) ? 'b-wait' : 'b-ok'), ai ? 'ai' : 'ok');
}
function updStats() {
  $('#sRuns').textContent = runs.toLocaleString(); $('#sErr').textContent = rec; $('#sHrs').textContent = hrs.toFixed(1);
  $('#runCount').textContent = runs.toLocaleString() + ' runs';
}
function selectWF(i) {
  cur = i; stepI = -1;
  $$('#ctabs .tab').forEach((b, j) => b.setAttribute('aria-selected', j === i));
  renderFlow(); log(`switched to ${WF[i].name}`, 'b-ai', 'live');
}
renderFlow(); updStats();
for (let k = 0; k < 4; k++) log(['webhook received', 'ai extract · small model', 'crm upsert', 'notify · slack'][k], k === 1 ? 'b-ai' : 'b-ok', k === 1 ? 'ai' : 'ok');
timer = setInterval(tick, reduce ? 2400 : 1100);
// rotate processes automatically until the user picks one
let auto = setInterval(() => selectWF((cur + 1) % WF.length), 9000);
tabs.addEventListener('click', () => clearInterval(auto), {once:true});

})();

/* ---------- operations dashboard (Home): client portal -> workflow layer -> data and monitoring ---------- */
const ops = $('#ops');
if (ops) (() => {
  const B = window.BRANDS || {};
  // a brand mark as a nested svg; falls back to a lime spark for steps with no brand (AI, router)
  const ic = (k, x, y, s = 18) => { const b = B[k], fill = b ? (b.c === '#2a2a31' ? '#fff' : b.c) : '#C6F31F';
    const d = b ? b.p : k === 'router' ? 'M6 3v6a6 6 0 0 0 6 6h0a6 6 0 0 0 6-6V3 M12 15v6 M3 6l3-3 3 3 M15 6l3-3 3 3' : 'M12 2l2.4 7.2L22 12l-7.6 2.8L12 22l-2.4-7.2L2 12l7.6-2.8z';
    return `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 24 24"><path d="${d}" ${b || k !== 'router' ? `fill="${fill}"` : 'fill="none" stroke="#C6F31F" stroke-width="2" stroke-linecap="round"'}/></svg>`; };
  const SETS = [
    { tab: 'Invoices', title: 'Review queue', unit: '₹', col: 'INVOICE', who: 'VENDOR', ok: 'POSTED', id: n => 'INV-' + n, base: 2041,
      vendors: ['Sharma Traders', 'Kite Logistics', 'Nova Print', 'Apex Steel', 'Blue Leaf'], amt: [8400, 52500, 12900, 31250, 6400],
      nodes: [['gmail', 'Invoice in', 'email · upload'], ['ai', 'AI extract', 'vendor · gst · lines'], ['router', 'Router', '3 routes'], ['airtable', 'Airtable', 'record upsert'], ['googlesheets', 'Ledger', 'books row'], ['whatsapp', 'Approval', 'ping finance']],
      runs: ['invoice-intake', 'record-upsert', 'ledger-post', 'approval-ping'] },
    { tab: 'Leads', title: 'New leads', unit: '', col: 'LEAD', who: 'SOURCE', ok: 'ROUTED', id: n => 'LD-' + n, base: 881,
      vendors: ['WhatsApp', 'Website form', 'Instagram', 'WhatsApp', 'Referral'], amt: [86, 72, 64, 91, 58], score: 1,
      nodes: [['whatsapp', 'New enquiry', 'whatsapp · form'], ['ai', 'AI score', 'fit 0–100'], ['router', 'Router', 'by score'], ['hubspot', 'HubSpot', 'create deal'], ['gmail', 'Reply', 'brochure email'], ['googlecalendar', 'Calendar', 'book call']],
      runs: ['lead-intake', 'ai-score', 'deal-create', 'call-booked'] },
    { tab: 'Orders', title: 'Order queue', unit: '₹', col: 'ORDER', who: 'PAYMENT', ok: 'CONFIRMED', id: n => '#' + n, base: 10241,
      vendors: ['COD', 'Prepaid', 'COD', 'COD', 'Prepaid'], amt: [1499, 2890, 799, 3450, 1199],
      nodes: [['shopify', 'New order', 'shopify webhook'], ['ai', 'AI risk check', 'fake-COD score'], ['router', 'Router', '3 routes'], ['whatsapp', 'WhatsApp', 'COD confirm'], ['googlesheets', 'Order log', 'sheet row'], ['razorpay', 'Razorpay', 'prepaid link']],
      runs: ['order-intake', 'cod-confirm', 'order-log', 'pay-link'] },
    { tab: 'Support', title: 'Ticket queue', unit: '', col: 'TICKET', who: 'CHANNEL', ok: 'ANSWERED', id: n => 'TCK-' + n, base: 311,
      vendors: ['Email', 'WhatsApp', 'Email', 'Chat', 'WhatsApp'], amt: [1, 2, 1, 3, 2], prio: 1,
      nodes: [['gmail', 'Ticket in', 'email · whatsapp'], ['ai', 'AI triage', 'urgency · topic'], ['router', 'Router', 'P1–P4'], ['notion', 'Notion', 'docs answer'], ['whatsapp', 'Reply', 'drafted reply'], ['postgresql', 'Postgres', 'ticket log']],
      runs: ['ticket-intake', 'ai-triage', 'kb-answer', 'reply-sent'] },
  ];
  ops.innerHTML = `<div class="mac-bar"><span class="tl" aria-hidden="true"><i></i><i></i><i></i></span><b class="mono">operations-system</b>
      <div class="ops-tabs" role="tablist">${SETS.map((s, i) => `<button role="tab" aria-selected="${!i}" data-i="${i}">${s.tab}</button>`).join('')}</div>
      <span class="ops-health mono">Production · all healthy</span></div>
    <div class="ops-grid">
      <section class="ops-col"><header class="mono"><span>Custom front end</span><span>client portal</span></header>
        <div class="ops-in"><h4 id="opsTitle"></h4>
          <div class="ops-kpi"><div><small>Queued</small><b class="mono" id="kQ">0</b></div><div><small>Processed</small><b class="mono" id="kP">0</b></div><div><small>Total</small><b class="mono" id="kT">0</b></div></div>
          <div class="ops-th mono"><span id="thA"></span><span id="thB"></span><span>Status</span><span id="thC"></span></div>
          <div class="ops-rows" id="opsRows"></div>
          <p class="ops-foot mono" id="opsCount"></p></div></section>
      <section class="ops-col ops-mid"><header class="mono"><span>Workflow layer</span><span>runs on your server</span></header>
        <svg class="ops-flow" viewBox="0 0 420 400" id="opsFlow" aria-hidden="true"></svg>
        <div class="ops-stack mono"><span>built with</span><b>Python</b><b>OpenAI</b><b>Webhooks</b><b>Postgres</b></div></section>
      <section class="ops-col"><header class="mono"><span>Data and monitoring</span><span>records · runs</span></header>
        <div class="ops-in"><div class="ops-sub mono"><span>records · <span id="recName"></span></span><span id="recN"></span></div>
          <svg class="ops-spark" viewBox="0 0 300 60" preserveAspectRatio="none" aria-hidden="true"><path id="sparkA" class="sa"/><path id="sparkL" class="sl"/><circle id="sparkD" r="4"/></svg>
          <div class="ops-recs" id="opsRecs"></div>
          <div class="ops-sub mono"><span>runs · last 24h</span><span id="runN"></span></div>
          <div class="ops-runs mono" id="opsRuns"></div>
          <p class="ops-foot mono"><span class="otag al">alerted</span> routes to the team <span style="margin-left:auto">auto-retry · 3x</span></p></div></section>
    </div>
`;

  // workflow graph: left column in -> AI -> router, router fans out to three tools on the right
  const N = [[30, 46], [30, 174], [30, 302], [250, 56], [250, 174], [250, 292]], W = 150, H = 54;
  const E = ['M0,73 C16,73 14,73 30,73', 'M105,100 V174', 'M105,228 V302', 'M180,329 C222,329 208,83 250,83', 'M180,329 C222,329 208,201 250,201', 'M180,329 C215,329 215,319 250,319', 'M400,83 H420', 'M400,201 H420'];
  const flow = $('#opsFlow');
  const drawFlow = s => {
    flow.innerHTML = `<defs><pattern id="opsDots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="rgba(255,255,255,.07)"/></pattern></defs><rect width="420" height="400" fill="url(#opsDots)"/>`
      + E.map((d, i) => `<path class="oe" d="${d}"/><circle class="op" r="3.5"><animateMotion dur="${1.6 + i * .15}s" begin="${(i * .23).toFixed(2)}s" repeatCount="indefinite" path="${d}"/></circle>`).join('')
      + s.nodes.map(([k, t, sub], i) => { const [x, y] = N[i]; return `<g class="on" data-n="${i}"><rect x="${x}" y="${y}" width="${W}" height="${H}" rx="11"/>${ic(k, x + 12, y + 10)}
        <text x="${x + 38}" y="${y + 24}" class="ot">${t}</text><text x="${x + 13}" y="${y + 43}" class="os">${sub}</text></g>`; }).join('');
  };

  let cur = 0, seq = 0, processed = 0, total = 0, runs = 13, rows = [], sec = 7 * 60 + 8;
  const fmt = v => SETS[cur].unit === '₹' ? '₹' + v.toLocaleString('en-IN') : SETS[cur].score ? 'score ' + v : SETS[cur].prio ? 'P' + v : String(v);
  const ts = () => { sec += 6; return [0, (sec / 60 | 0) % 60, sec % 60].map(x => String(x).padStart(2, '0')).join(':'); };
  const drawRows = () => {
    const s = SETS[cur];
    $('#opsRows').innerHTML = rows.map(r => `<div class="ops-row ${r.st}"><span class="mono">${r.id}</span><span class="ops-v">${r.v}</span>
      <span class="otag ${r.st === 'done' ? 'ok' : r.st === 'run' ? 'run' : 'q'}">${r.st === 'done' ? s.ok : r.st === 'run' ? 'RUNNING' : 'QUEUED'}</span><span class="mono ops-amt">${fmt(r.a)}</span></div>`).join('');
    $('#kQ').textContent = rows.filter(r => r.st !== 'done').length; $('#kP').textContent = processed;
    $('#kT').textContent = s.unit === '₹' ? '₹' + total.toLocaleString('en-IN') : processed;
    $('#opsCount').textContent = `${rows.length} of ${processed + rows.filter(r => r.st !== 'done').length} ${s.col.toLowerCase()}s`;
    $('#opsRecs').innerHTML = rows.filter(r => r.st === 'done').slice(0, 3).map((r, i) => `<div class="${i ? '' : 'hot'}"><span>${r.id}</span><i style="width:${30 + (r.a * 7) % 50}%"></i><b>${fmt(r.a)}</b></div>`).join('');
    $('#recN').textContent = processed + ' today';
  };
  const addRun = (name, slow) => {
    runs++; const al = slow && Math.random() < .35;
    $('#opsRuns').insertAdjacentHTML('afterbegin', `<div><time>${ts()}</time><span>${name}</span><em class="otag ${al ? 'al' : 'ok'}">${al ? 'alerted' : 'ok'}</em><small>${al ? '8.0' : (0.7 + Math.random()).toFixed(1)}s</small></div>`);
    while ($('#opsRuns').children.length > 5) $('#opsRuns').lastChild.remove();
    $('#runN').textContent = runs + ' runs';
  };
  // sparkline: a gentle random walk that creeps up as runs land
  let pts = Array.from({ length: 24 }, (_, i) => 38 - i * .6 + Math.sin(i * 1.3) * 5);
  const spark = () => { const d = pts.map((y, i) => `${(i / 23 * 300).toFixed(1)},${y.toFixed(1)}`).join(' L');
    $('#sparkL').setAttribute('d', 'M' + d); $('#sparkA').setAttribute('d', `M0,60 L${d} L300,60 Z`); $('#sparkD').setAttribute('cx', 300); $('#sparkD').setAttribute('cy', pts[23]); };
  const pick = i => {
    cur = i; const s = SETS[i]; seq = 0; processed = 0; total = 0; runs = 13;
    $$('.ops-tabs button').forEach(b => b.setAttribute('aria-selected', +b.dataset.i === i));
    $('#opsTitle').textContent = s.title; $('#thA').textContent = s.col; $('#thB').textContent = s.who; $('#thC').textContent = s.unit === '₹' ? 'AMOUNT' : s.score ? 'SCORE' : 'PRIORITY';
    $('#recName').textContent = s.col.toLowerCase() + 's'; 
    rows = s.vendors.map((v, k) => ({ id: s.id(s.base - k), v, a: s.amt[k], st: k ? 'done' : 'q' }));
    rows.slice(1).forEach(r => { processed++; total += r.a; });
    $('#opsRuns').innerHTML = ''; s.runs.forEach((r, k) => addRun(r, k === 2)); runs = 13; $('#runN').textContent = '13 runs';
    drawFlow(s); drawRows(); spark();
  };
  // one run: the queued row starts, each node lights in turn, the row is posted and logged
  const step = () => {
    const s = SETS[cur], q = rows.find(r => r.st === 'q');
    if (q) { q.st = 'run'; drawRows(); }
    const ns = $$('#opsFlow .on'), path = [0, 1, 2, 3 + (seq % 3)];
    path.forEach((n, k) => setTimeout(() => { ns.forEach(g => g.classList.toggle('lit', +g.dataset.n === n)); }, k * 380));
    setTimeout(() => {
      ns.forEach(g => g.classList.remove('lit'));
      if (q) { q.st = 'done'; processed++; total += q.a; }
      const k = rows.length ? s.base + ++seq : 0, nv = s.vendors[seq % s.vendors.length], na = s.amt[(seq * 3) % s.amt.length] + (s.unit === '₹' ? seq * 130 : 0);
      rows.unshift({ id: s.id(k), v: nv, a: s.score ? Math.min(99, na) : s.prio ? na : na, st: 'q' }); rows.length = 5;
      addRun(s.runs[seq % s.runs.length], seq % 4 === 2);
      pts = [...pts.slice(1), Math.max(6, pts[23] - 1.2 + (Math.random() - .5) * 8)]; spark(); drawRows();
    }, 1700);
  };
  pick(0);
  $$('.ops-tabs button').forEach(b => b.onclick = () => { auto = false; pick(+b.dataset.i); });
  let auto = true, seen = false, beats = 0;
  new IntersectionObserver(([e]) => seen = e.isIntersecting).observe(ops);
  if (!reduce) setInterval(() => { if (!seen) return; step(); if (auto && ++beats % 5 === 0) pick((cur + 1) % SETS.length); }, 2400);
})();
