// Esnaf Sokağı kuklaları: ReelMimic paper-cutout iskeleti (cast.js: puppet, drawFace) üstüne kendi karakterlerimiz.
const TEN = { hayri: '#E8B48C', yusuf: '#E2AD86', adam: '#D9A07A' };
const kagit = (sh, o) => piece(sh, o);

const HAYRI = {
  seed: 3000, hipH: 3.15, crouch: 1.3, ankleH: .32, thigh: 1.5, shin: 1.45, legR: [.52, .46, .42], upper: 1.65, fore: 1.5, armR: [.46, .4, .34], handR: .44,
  brad: .12, topR: 1.85, farTint: .12, limb: '#F4EFE3', sleeve: '#F4EFE3', cuff: '#DCD3BF', hand: TEN.hayri, leg: '#4B4F57', shoe: '#3A2A20', restArm: [[-12, 14], [12, -14]],
  foot: [0, 0, .28, -.02], footShape: u => SH.smooth([[-.6 * u, .16 * u], [-.55 * u, -.24 * u], [.3 * u, -.32 * u], [.85 * u, -.02 * u], [.78 * u, .22 * u], [0, .3 * u]]),
  front: { hips: [[-.75, 0], [.75, 0]], feet: [[-.85, 0], [.85, 0]], shoulders: [[-1.5, -3.7], [1.5, -3.7]], neck: [0, -4.4], head: [0, -6.0] },
  '3q': { hips: [[-.4, -.05], [.6, 0]], feet: [[-.55, 0], [.7, 0]], shoulders: [[-.95, -3.8], [1.0, -3.65]], neck: [.1, -4.4], head: [.2, -6.0] },
  face: { eyes: [[-.62, -.12], [.62, -.12]], eyeR: [.35, .42], pupil: .21, lid: TEN.hayri, brow: [.72, .24, .1], browCol: '#F2EEE6', lineCol: '#3B2418',
    cheeks: [[-1.12, .5], [1.12, .5]], cheekR: .3, cheekCol: '#EFA48A', mouth: [0, 1.2], mouthS: .82, turn: .5, sweat: [1.9, -.6], vein: [1.1, -1.2] },
  back() {},
  body(u, view, o, S) {
    const q3 = view === '3q', V = a => a.map(p => [p[0] * u, p[1] * u, p[2]]);
    const g = SH.smooth(V(q3 ? [[-1.1, -4.45], [.95, -4.45], [1.65, -3.3], [2.6, -1.5], [2.25, .05], [.9, .5], [-1.1, .45], [-1.7, 0], [-1.8, -1.6], [-1.6, -3.3]]
      : [[-1.25, -4.45], [1.25, -4.45], [1.85, -3.2], [2.3, -1.4], [2.05, .1], [1, .55], [-1, .55], [-2.05, .1], [-2.3, -1.4], [-1.85, -3.2]]));
    kagit(g, { col: '#F4EFE3', depth: 1.2, seed: S + 1 });
    kagit(clipHalf(g, 1, 0, (q3 ? .35 : -.55) * u), { col: this.yelek || '#7D8A80', depth: .7, seed: S + 2 });
    kagit(clipHalf(g, -1, 0, (q3 ? -1.75 : -.55) * u), { col: this.yelek || '#7D8A80', depth: .7, seed: S + 3 });
    [-3, -2, -1].forEach((y, i) => kagit(SH.circle(.13 * u), { x: (q3 ? 1.15 : 0) * u, y: y * u, col: '#3B2418', depth: .3, seed: S + 4 + i }));
    kagit(SH.capsule(.7 * u, .42 * u), { x: (q3 ? .15 : 0) * u, y: -4.9 * u, col: mixCol(TEN.hayri, '#8A5A3A', .18), depth: .4, seed: S + 8 });
    [-1, 1].forEach((d, i) => kagit(SH.poly([[0, 0], [d * .85 * u, -.2 * u], [d * .7 * u, .5 * u]]), { x: (q3 ? .4 : 0) * u, y: -4.4 * u, col: '#FFFBF0', depth: .6, seed: S + 9 + i }));
  },
  head(u, view, o, S, e, st) {
    const q3 = view === '3q', F = HAYRI.face, dx = q3 ? .55 : 0, sac = '#F2EEE6';
    if (!q3) kagit(SH.blob(.55 * u, 7, .16, 5), { x: -1.55 * u, y: -.05 * u, col: sac, depth: .8, seed: S + 20 });
    if (!q3) kagit(SH.blob(.55 * u, 7, .16, 6), { x: 1.55 * u, y: -.05 * u, col: sac, depth: .8, seed: S + 21 });
    kagit(SH.smooth([[0, -1.85 * u], [1.35 * u, -1.35 * u], [1.72 * u, 0], [1.45 * u, 1.25 * u], [.5 * u, 1.75 * u], [-.5 * u, 1.75 * u], [-1.45 * u, 1.25 * u], [-1.72 * u, 0], [-1.35 * u, -1.35 * u]]), { col: TEN.hayri, depth: 1.2, seed: S + 22 });
    if (q3) {
      kagit(SH.blob(.62 * u, 8, .16, 7), { x: -1.35 * u, y: .1 * u, col: sac, depth: .8, seed: S + 23 });
      kagit(SH.ellipse(.34 * u, .46 * u), { x: -.92 * u, y: .22 * u, col: mixCol(TEN.hayri, '#C77F55', .25), depth: .5, seed: S + 24 });
    }
    drawFace(F, u, e, { view, blink: st.blink, look: st.look }, S);
    kagit(SH.ellipse(.46 * u, .4 * u), { x: dx * 1.35 * u, y: .42 * u, col: mixCol(TEN.hayri, '#D97B5A', .35), depth: .9, seed: S + 25 });
    [-1, 1].forEach((d, i) => kagit(SH.smooth([[0, -.18 * u], [d * .55 * u, -.2 * u], [d * (q3 && d < 0 ? .85 : 1.05) * u, .22 * u, 1], [d * .5 * u, .24 * u], [0, .16 * u]]), { x: dx * 1.25 * u, y: .84 * u, col: sac, depth: .7, seed: S + 26 + i }));
    G.save(); G.translate((q3 ? -.85 : 1.6) * u, -.35 * u); G.rotate(-62 * D2R);
    kagit(SH.rect(1.5 * u, .2 * u), { col: '#E8B83A', depth: .8, seed: S + 28 }); kagit(SH.poly([[0, -.1 * u], [.3 * u, 0], [0, .1 * u]]), { x: .75 * u, col: '#3B2418', depth: .5, seed: S + 29 }); G.restore();
  },
};

const YUSUF = {
  seed: 4000, hipH: 5.0, crouch: 1.8, ankleH: .32, thigh: 2.4, shin: 2.35, legR: [.42, .36, .32], upper: 1.85, fore: 1.7, armR: [.38, .33, .29], handR: .38,
  brad: .12, topR: 3, farTint: .12, limb: '#D98A3A', sleeve: '#D98A3A', cuff: '#B96F28', hand: TEN.yusuf, leg: '#3E4C5E', shoe: '#2E2A26', restArm: [[-10, 8], [10, -8]],
  foot: [0, 0, .28, -.02], footShape: HAYRI.footShape,
  front: { hips: [[-.5, 0], [.5, 0]], feet: [[-.62, 0], [.62, 0]], shoulders: [[-1.1, -3.9], [1.1, -3.9]], neck: [0, -4.5], head: [0, -6.1] },
  '3q': { hips: [[-.25, -.05], [.45, 0]], feet: [[-.4, 0], [.55, 0]], shoulders: [[-.7, -3.95], [.9, -3.85]], neck: [.1, -4.5], head: [.15, -6.1] },
  face: { eyes: [[-.55, -.05], [.55, -.05]], eyeR: [.34, .43], pupil: .21, lid: TEN.yusuf, brow: [.5, .15, .13], browCol: '#4A2E1C', lineCol: '#3B2418',
    cheeks: [[-.95, .55], [.95, .55]], cheekR: .25, cheekCol: '#EE9F84', mouth: [0, .95], mouthS: .74, turn: .44, sweat: [1.7, -.4], vein: [1, -1.1] },
  back() {},
  body(u, view, o, S) {
    const q3 = view === '3q', c = q3 ? .08 : 0, V = a => a.map(p => [(p[0] + c) * u * (q3 ? .92 : 1), p[1] * u, p[2]]);
    const g = SH.smooth(V([[-.95, -4.45], [.95, -4.45], [1.25, -3.6], [1.12, -1.6], [1.12, .3, 1], [0, .42], [-1.12, .3, 1], [-1.12, -1.6], [-1.25, -3.6]]));
    kagit(g, { col: this.gomlek || '#D98A3A', depth: 1.2, seed: S + 1 });
    if (this.takim) {
      const fx = (q3 ? .45 : 0) * u;
      kagit(SH.poly([[-.42 * u, -.1 * u], [.42 * u, -.1 * u], [0, 2 * u]]), { x: fx, y: -4.4 * u, col: '#F6F1E6', depth: .4, seed: S + 2 });
      kagit(SH.poly([[-.14 * u, 0], [.14 * u, 0], [.2 * u, 1.2 * u], [0, 1.5 * u], [-.2 * u, 1.2 * u]]), { x: fx, y: -4.3 * u, col: '#A8322E', depth: .4, seed: S + 3 });
      [-1, 1].forEach((d, i) => kagit(SH.poly([[d * .1 * u, 2.1 * u], [d * .5 * u, -.1 * u], [d * .85 * u, .5 * u], [d * .65 * u, .8 * u]]), { x: fx, y: -4.4 * u, col: this.yaka || '#2F3A4E', depth: .6, seed: S + 4 + i }));
    } else if (this.onluk === null) { [-3.4, -2.4, -1.4, -.4].forEach((y, i) => kagit(SH.circle(.1 * u), { x: (q3 ? .45 : 0) * u, y: y * u, col: '#F7F4EE', depth: .3, seed: S + 2 + i }));
    } else {
      const fx = (q3 ? .4 : 0) * u, w = q3 ? .8 : .95;
      kagit(SH.smooth([[-.55 * w * u, -3.5 * u, 1], [.55 * w * u, -3.5 * u, 1], [.95 * w * u, -1.8 * u], [1.15 * w * u, 1.4 * u, 1], [0, 1.55 * u], [-1.1 * w * u, 1.4 * u, 1], [-.95 * w * u, -1.8 * u]]), { x: fx, col: this.onluk || '#F7F4EE', depth: .8, seed: S + 2 });
      kagit(SH.round(.95 * u, .6 * u, .1 * u), { x: fx + .05 * u, y: -.6 * u, col: this.cep || '#E9E2D2', depth: .4, seed: S + 3 });
      [-1, 1].forEach((d, i) => kagit(SH.round(.16 * u, 1.1 * u, .05 * u), { x: fx + d * .42 * w * u, y: -3.95 * u, rot: d * 8, col: this.onluk || '#F7F4EE', depth: .4, seed: S + 4 + i }));
    }
    kagit(SH.capsule(.8 * u, .34 * u), { x: (q3 ? .12 : 0) * u, y: -5.0 * u, col: mixCol(this.ten, '#8A5A3A', .18), depth: .4, seed: S + 8 });
  },
  head(u, view, o, S, e, st) {
    o = { ...this.v, ...o }; const q3 = view === '3q', F = this.face, dx = q3 ? .5 : 0, sc = this.sac || '#5A3A24', r = q3 ? -.25 : 0;
    const bukle = (l, s0, d) => l.forEach(([x, y, q], i) => kagit(SH.blob(q * u, 8, .1, i + s0), { x: (x + r) * u, y: y * u, col: i % 2 ? sc : mixCol(sc, '#8A5C3A', .3), depth: d, seed: S + s0 + i }));
    const kirp = l => o.sac === 'kel' ? [] : o.sac === 'sol' ? l.map(([x, y, q]) => x < .1 ? [x, y, q * .55] : [x, y, q]) : o.sac === 'iki' ? l.filter((_, i) => i % 2).map(([x, y, q]) => [x * .9, y * .9, q * .5]) : l;   // b92: Cemil'in eli kaydıkça
    if (!this.takim) bukle(kirp([[-1.35, -.35, .5], [-1.3, -1.0, .52], [1.3, -1.0, .5], [-.8, -1.55, .55], [.8, -1.55, .55], [0, -1.8, .58]]), 40, 1);
    kagit(SH.smooth([[0, -1.6 * u], [1.15 * u, -1.15 * u], [1.45 * u, 0], [1.15 * u, 1.15 * u], [.35 * u, 1.6 * u], [-.35 * u, 1.6 * u], [-1.15 * u, 1.15 * u], [-1.45 * u, 0], [-1.15 * u, -1.15 * u]]), { col: this.ten, depth: 1.2, seed: S + 22 });
    if (q3) kagit(SH.ellipse(.28 * u, .4 * u), { x: -.85 * u, y: .15 * u, col: mixCol(this.ten, '#C77F55', .25), depth: .5, seed: S + 24 });
    drawFace(F, u, e, { view, blink: st.blink, look: st.look }, S);
    kagit(SH.ellipse(.24 * u, .3 * u), { x: dx * 1.35 * u, y: .38 * u, col: mixCol(this.ten, '#D97B5A', .3), depth: .7, seed: S + 25 });
    if (this.takim && !o.sapkasiz) {   // fötr şapka
      kagit(SH.ellipse(2.05 * u, .34 * u), { x: .1 * u, y: -1.0 * u, col: '#39414F', depth: 1.2, seed: S + 30 });
      kagit(SH.smooth([[-1.2 * u, 0, 1], [-1.05 * u, -1.1 * u], [-.3 * u, -1.35 * u], [0, -1.2 * u], [.3 * u, -1.35 * u], [1.05 * u, -1.1 * u], [1.2 * u, 0, 1]]), { x: .1 * u, y: -1.02 * u, col: '#39414F', depth: .9, seed: S + 31 });
      kagit(SH.rect(2.3 * u, .32 * u), { x: .1 * u, y: -1.22 * u, col: '#A8322E', depth: .3, seed: S + 32 });
    } else bukle(kirp([[-.95, -1.05, .46], [-.35, -1.35, .5], [.35, -1.35, .5], [.95, -1.1, .44], [q3 ? -.9 : -1.2, -.6, .4]]), 50, .9);
    if (this.ek) this.ek(u, q3, S);
    if (o.sapka) kasket(u, S, o.sapka);
    if (o.biyik) biyik(dx * 1.25 * u, .68 * u, u, S, o.biyik);
  },
};
YUSUF.ten = TEN.yusuf;
const ADAM = { ...YUSUF, seed: 5000, takim: true, gomlek: '#3B465C', ten: TEN.adam, sleeve: '#3B465C', cuff: '#F6F1E6', hand: TEN.adam, leg: '#2F3848', face: { ...YUSUF.face, lid: TEN.adam, browCol: '#2A211C', cheekCol: '#D98F72', brow: [.55, .17, .1] } };
const hayri = (x, y, u, o) => puppet(HAYRI, x, y, u, o), yusuf = (x, y, u, o) => puppet(YUSUF, x, y, u, o), adam = (x, y, u, o) => puppet(ADAM, x, y, u, o);

// ---------- Türkçe dudak: yazıldığı gibi okunduğu için harf -> ağız kâğıdı ----------
const AGIZ = { a: 'open', e: 'grin', i: 'small', 'ı': 'small', o: 'o', 'ö': 'o', u: 'o', 'ü': 'o', m: 'flat', b: 'flat', p: 'flat' };
function dudak(kim, t) {   // konuşmuyorsa null
  const st = sm(t);
  for (const r of REPLIK) if (r.kim === kim && st >= r.t && st <= r.son) {
    for (const [w, a, z] of r.kel) if (st >= a - .04 && st < z) {
      const h = [...w.toLocaleLowerCase('tr')].filter(c => /[a-zçğıöşü]/.test(c)), k = Math.min(h.length - 1, Math.max(0, Math.floor((st - a) / (z - a) * h.length)));
      for (const j of [k, k - 1, k + 1]) if (AGIZ[h[j]]) return AGIZ[h[j]];
      return 'small';
    }
    return 'flat';
  }
  return null;
}
const yuz = (kim, t) => { const a = dudak(kim, t); return a ? { mouth: a } : null; };
const kelime = t => { for (const r of REPLIK) for (const [i, [w, a]] of r.kel.entries()) { const z = i + 1 < r.kel.length ? r.kel[i + 1][1] : r.kel[i][2] + .2; if (t >= a && t < z) return w.replace(/[.,!?]/g, ''); } return null; };
