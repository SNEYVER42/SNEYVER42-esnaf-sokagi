// Yönetmen: her replik bir çekim. bolum({ set, o, yer, s: [12 çekim], gec }) ; konuşma, jest, bakış ve kamera kendiliğinden, çekim üstüne yazar.
const JEST = { bos: [[12, 14], [-10, 12]], anlat: [[38, 78], [8, 40]], isaret: [[92, 2], [-8, 14]], yukari: [[128, 14], [-8, 14]], dur: [[74, 72], [0, 30]], fisilti: [[70, 122], [-6, 20]], sok: [[102, 92], [70, 110]], panik: [[140, 28], [150, -30]], omuz: [[34, 96], [20, 100]], bel: [[-46, 98], [-40, 90]], bagli: [[24, 108], [34, 96]], dusun: [[58, 128], [20, 80]], tut: [[36, 74], [24, 80]], ver: [[72, 14], [10, 60]], kaldir: [[86, 62], [-8, 14]], gogus: [[14, 122], [22, 104]], arka: [[-30, -20], [-34, -16]], salla: [[106, 62], [-8, 14]] };
const L2 = (a, b, k) => a.map((v, i) => lerp(v, b[i], ease(k)));
const YUK = { hayri: 9.15, nermin: 9.8 };   // ayak-baş (u)
const vurgu = (kim, t) => { let v = 0; for (const r of REPLIK) if (r.kim === kim && t >= r.t && t <= r.son + .3) for (const [w, a] of r.kel) if (t >= a && w.length > 2) v = Math.max(v, Math.exp(-(t - a) * 7) * Math.min(1, (t - a) * 14)); return v; };
let KAREDE = {};   // bu karede çizilen oyuncuların eklemleri
function oyuncu(ad, h, s, d, t, i) {
  const r = REPLIK[i], kon = r && r.kim === ad, D = KADRO[h.rol || ad], kim = h.ses || ad, p = JEST[h.jest || 'bos'], q = JEST[h.jest0 || 'bos'], a = h.ta ?? .12, k = seg(s, a, a + .32), v = vurgu(kim, t), T0 = s + keyNum(ad) % 7;
  const R = L2(q[0], p[0], k), Lk = L2(q[1], p[1], k), o = { view: '3q', face: 'neutral', look: [.6, 0], lean: kon ? 4 : 1.5, ...h };
  o.armR = h.armR || [R[0] + 2 * Math.sin(T0 * 1.7) + 7 * v, R[1] + 3 * Math.sin(T0 * 2.1) - 16 * v]; o.armL = h.armL || [Lk[0] + 2 * Math.sin(T0 * 1.4), Lk[1] + 3 * Math.sin(T0 * 1.9) + 8 * v];
  o.tilt = (h.tilt || 0) + 1.8 * Math.sin(T0 * 1.3) + 3 * v * (i % 2 ? 1 : -1); o.sq = (h.sq || 0) + .018 * Math.sin(T0 * 2.4) - .05 * v; o.lean += 1.2 * Math.sin(T0 * .9);
  if (h.irkil != null) { const z = take(s, h.irkil, .8); o.sq += z.sq; o.dy = (o.dy || 0) + z.dy * .35; }
  if (h.yuru) { const [t0, t1, x0, x1, rate = 2] = h.yuru, z = seg(s, t0, t1); o.x = lerp(x0, x1, z); if (z > 0 && z < 1) {   // adım başta ve sonda yumuşar: duruşa sıçramadan geçer
      const c = walkCycle(s, { rate, stride: h.adim || .95, lift: .7 }), g = Math.min(1, z * 7, (1 - z) * 7), kar = (p, q) => p.map((v, j) => lerp(v, q[j], g));
      o.footL = c.footL.map(v => v * g); o.footR = c.footR.map(v => v * g); o.dy = (o.dy || 0) + c.dy * g;
      if (!h.holdR) { o.armR = kar(o.armR, c.armR); o.armL = kar(o.armL, c.armL); }
      o.flip = h.geri ? x1 > x0 : x1 < x0; } }
  const m = yuz(kim, t); if (m && (kon || h.ses)) o.faceMix = m;
  return KAREDE[ad] = puppet(D, o.x, o.y, o.u, o);
}
function kamera(c, i, lt, d, H) {
  if (Array.isArray(c)) return paperCam(lt, c.map(([k, v]) => [k * d, v]));
  const [tip, kim] = String(c || (i % 3 ? 'yakin' : 'genel')).split(':'), g = i % 2, h = H[kim || (REPLIK[i] || {}).kim];
  if (tip === 'genel' || !h) return paperCam(lt, [[0, [540, 985, g ? 1.1 : 1.02]], [d, [540, 985 - 12, g ? 1.03 : 1.1]]]);
  const hx = (h.yuru ? h.yuru[3] : h.x), hy = h.y - (YUK[h.rol || kim || REPLIK[i].kim] || 11.1) * h.u, yon = h.flip ? -1 : 1, z = tip === 'yakin' ? [1.62, 1.8] : tip === 'dev' ? [1.95, 2.25] : [1.28, 1.4], ay = tip === 'bel' ? 230 : 150;
  const A = [hx + yon * 40, hy + ay, z[0]], B = [hx + yon * 26, hy + ay - 12, z[1]]; paperCam(lt, g ? [[0, B], [d, A]] : [[0, A], [d, B]]);
}
function bolum(B) {
  const S = REPLIK.map((r, i) => [i ? r.t - .12 : 0, i]);
  shots(S.map(([t0, i]) => [t0, (t, lt, d) => {
    const c = B.s[i]; if (c.tam) return c.tam(t, lt, d); const s = sm(lt), al = f => typeof f === 'function' ? f(s, d, t) : f || {}, o = { ...B.o, ...al(c.o) }, st = SET[c.set || B.set], H = {}; KAREDE = {};
    const kon = REPLIK[i].kim, sira = c.kim || Object.keys(B.yer), ek = Object.fromEntries(sira.map(ad => [ad, al(c[ad])])), yer = ad => ({ ...(B.yer[ad] || { x: 540, y: 1660, u: 80 }), ...ek[ad] });
    for (const ad of sira) { const y = yer(ad), hx = q => { const z = yer(q); return z.yuru ? z.yuru[3] : z.x; }, dig = ad === kon ? sira.find(q => q !== ad && !yer(q).fon) : kon, b = dig && sira.includes(dig) ? hx(dig) < hx(ad) : !!y.flip; H[ad] = { flip: b, face: (c.y || [])[ad === kon ? 0 : 1] || 'neutral', jest: ad === kon ? ['anlat', 'dur', 'omuz', 'isaret'][i % 4] : 'bos', ...y, ...(ek[ad].flip == null ? { flip: b } : {}) }; }
    kamera(c.cam, i, lt, d, H);
    st.ciz(lt, o); if (c.arka) c.arka(s, d, t, H);
    for (const ad of sira) if (H[ad].arka) oyuncu(ad, H[ad], s, d, t, i);
    if (c.orta) c.orta(s, d, t, H); st.on(lt, o); if (c.once) c.once(s, d, t, H);
    for (const ad of sira) if (!H[ad].arka) oyuncu(ad, H[ad], s, d, t, i);
    if (c.ust) c.ust(s, d, t, H);
    const g = c.gec || (i === 4 ? 'yirt' : i === 8 ? 'kay' : null);
    if (g === 'yirt') trTear(t, seg(s, 0, .5), { seed: 5 + i }); else if (g === 'kay') trSlide(t, seg(s, 0, .4), { dir: i % 3 ? 'left' : 'right' }); else if (g === 'cevir') trFlip(t, seg(s, 0, .5), {});
  }]));
  // kapanış: sokakta iki esnaf + sıradaki bölüm
  const iki = B.son || Object.keys(B.yer).slice(0, 2);
  shots([[BOLUM.son, (t, lt, d) => { paperCam(lt, [[0, [540, 960, 1]], [d, [540, 950, 1.06]]]); sokakCiz(lt, { dukkan: 'hayri' }); const s = sm(lt);
    iki.forEach((ad, j) => puppet(KADRO[ad], j ? 770 : 310, 1690, 82, { view: '3q', flip: !!j, face: 'happy', look: [.2, 0], armR: [104 + 6 * Math.sin(s * 11 + j), 62 + 16 * Math.sin(s * 11 + j)], armL: [-8, 14], tilt: 4 * Math.sin(s * 4 + j), sq: .02 * Math.sin(s * 5 + j) })); trSlide(t, seg(s, 0, .4), { dir: 'left' }); }]]);
  const w = BOLUM.baslik.split(' '), sat = [], M = 9; for (const k of w) { const n = sat.length - 1; if (n >= 0 && (sat[n] + ' ' + k).length <= M) sat[n] += ' ' + k; else sat.push(k); }
  const punto = s => Math.min(128, 1000 / (s.length * .82)), boy = s => Math.min(58, 960 / (s.length * .7 + 1.3)), K = [];
  sat.forEach((s, j) => K.push([j * .13, 1.75, s, { style: 'letters', y: 370 + j * 138, size: punto(s) }]));
  for (const [i, s] of Object.entries(BOLUM.kart)) { const a = +i ? REPLIK[i].t + .1 : 2.0, z = +i ? (REPLIK[+i + 1] || { t: BOLUM.son }).t - .55 : REPLIK[1].son; K.push([a, Math.max(a + 1.1, z), s, { y: 340, size: boy(s) }]); }
  K.push([BOLUM.son + .25, BOLUM.son + 9, BOLUM.siradaki.toLocaleUpperCase('tr'), { y: 400, size: boy(BOLUM.siradaki) }]);
  captionTrack(K);
  const eski = window.overlayHook;
  window.overlayHook = (c, t) => { eski(c, t); const w = t < BOLUM.son && kelime(t); if (!w) return; c.save(); c.font = '800 62px "Mont"'; const gen = c.measureText(w).width + 56; withG(c, () => piece(SH.round(gen, 98, 14), { x: W / 2, y: 1470, col: '#F8EED6', mat: 'card', depth: 1.8, seed: keyNum(w) % 97, jit: 0 })); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#46230F'; c.fillText(w, W / 2, 1474); c.restore(); };
}
