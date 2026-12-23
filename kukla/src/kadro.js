// Cemil, Nermin, Zeynep, Paşa ve yan karakterler. İskelet: YUSUF (esnaf.js).
function kasket(u, S, col) { kagit(SH.smooth([[-1.5 * u, 0, 1], [-1.4 * u, -.8 * u], [-.4 * u, -1.35 * u], [.8 * u, -1.15 * u], [1.45 * u, -.3 * u], [1.5 * u, 0, 1]]), { y: -.75 * u, col, mat: 'felt', depth: 1.1, seed: S + 60 }); kagit(SH.smooth([[-.2 * u, -.1 * u], [1.6 * u, -.14 * u], [2.2 * u, .14 * u], [1.2 * u, .22 * u], [-.2 * u, .14 * u]]), { x: .15 * u, y: -.72 * u, col: mixCol(col, '#2A1A10', .3), mat: 'felt', depth: .9, seed: S + 61 }); }
// biyik({ col, k: genişlik katsayısı, tip: 'ince' | 'pala' | 'firca', rot })
function biyik(x, y, u, S, b) {
  const k = b.k || 1, c = b.col || '#1E1916'; G.save(); G.translate(x, y); G.rotate((b.rot || 0) * D2R); G.scale(k, k);
  if (b.tip === 'firca') kagit(SH.round(.9 * u, .42 * u, .12 * u), { col: c, mat: 'felt', depth: .8, seed: S + 65 });
  else [-1, 1].forEach((d, i) => kagit(b.tip === 'pala' ? SH.smooth([[0, -.2 * u], [d * .7 * u, -.24 * u], [d * 1.25 * u, -.35 * u, 1], [d * 1.05 * u, .2 * u], [d * .5 * u, .3 * u], [0, .18 * u]]) : SH.smooth([[0, -.12 * u], [d * .45 * u, -.12 * u], [d * .85 * u, .08 * u, 1], [d * .4 * u, .14 * u], [0, .1 * u]]), { col: c, mat: b.tip ? 'felt' : 'paper', depth: .7, seed: S + 65 + i }));
  G.restore();
}
const oval = u => SH.smooth([[0, -1.6 * u], [1.15 * u, -1.15 * u], [1.45 * u, 0], [1.15 * u, 1.15 * u], [.35 * u, 1.6 * u], [-.35 * u, 1.6 * u], [-1.15 * u, 1.15 * u], [-1.45 * u, 0], [-1.15 * u, -1.15 * u]]);

const CEMIL = { ...YUSUF, seed: 6000, ten: '#CF9470', hand: '#CF9470', gomlek: '#EFEAE0', sleeve: '#EFEAE0', cuff: '#D8D0C0', onluk: '#8E2733', cep: '#6E1A26', leg: '#2C2A2E', shoe: '#1B191B',
  face: { ...YUSUF.face, lid: '#CF9470', browCol: '#1E1916', cheekCol: '#D98C6E', brow: [.55, .17, .13], mouth: [0, 1.08] },
  head(u, view, o, S, e, st) { o = { ...this.v, ...o };
    const q3 = view === '3q', dx = q3 ? .5 : 0, sc = '#231D1B';
    if (!q3) [-1, 1].forEach((d, i) => kagit(SH.ellipse(.3 * u, .42 * u), { x: d * 1.45 * u, y: .1 * u, col: mixCol(this.ten, '#A8603E', .2), depth: .6, seed: S + 20 + i }));
    kagit(oval(u), { col: this.ten, depth: 1.2, seed: S + 22 });
    drawFace(this.face, u, e, { view, blink: st.blink, look: st.look }, S);
    kagit(SH.ellipse(.27 * u, .33 * u), { x: dx * 1.35 * u, y: .36 * u, col: mixCol(this.ten, '#C06A48', .3), depth: .7, seed: S + 25 });
    if (q3) { kagit(SH.smooth([[-1.5 * u, -1.1 * u], [-.65 * u, -1.2 * u, 1], [-.75 * u, -.1 * u], [-1.05 * u, .55 * u, 1], [-1.5 * u, .3 * u]]), { col: sc, depth: .7, seed: S + 23 }); kagit(SH.ellipse(.28 * u, .4 * u), { x: -.82 * u, y: .2 * u, col: mixCol(this.ten, '#A8603E', .25), depth: .5, seed: S + 24 }); }
    if (!o.sapka) kagit(SH.smooth(q3 ? [[-1.5 * u, -.75 * u, 1], [-1.45 * u, -1.6 * u], [-.5 * u, -2.2 * u], [.9 * u, -2.35 * u], [1.75 * u, -1.75 * u, 1], [1.1 * u, -1.25 * u], [-.2 * u, -1.0 * u], [-.75 * u, -.7 * u, 1]] : [[-1.5 * u, -.2 * u, 1], [-1.5 * u, -1.4 * u], [-.7 * u, -2.1 * u], [.9 * u, -2.3 * u], [1.55 * u, -1.5 * u], [1.45 * u, -.2 * u, 1], [1.1 * u, -.95 * u], [-1.1 * u, -.95 * u]]), { col: sc, depth: 1.1, seed: S + 30 });
    if (!o.sapka) kagit(SH.smooth([[-.6 * u, 0], [.2 * u, -.35 * u], [.9 * u, -.3 * u], [.2 * u, -.12 * u]]), { x: .1 * u, y: -1.6 * u, col: '#4A3F3B', depth: .3, seed: S + 31 });
    if (o.sapka) kasket(u, S, o.sapka);
    if (o.biyik !== null) biyik(dx * 1.25 * u, .72 * u, u, S, o.biyik || {});
  } };

const ZEYNEP = { ...YUSUF, seed: 7000, ten: '#EDBE97', hand: '#EDBE97', gomlek: '#5F8BBB', sleeve: '#5F8BBB', cuff: '#4A719B', onluk: '#E9DCC0', cep: '#D6C6A3', leg: '#3B4668', shoe: '#EDE8DE',
  face: { ...YUSUF.face, lid: '#EDBE97', browCol: '#4A2E22', cheekCol: '#F09C8C', brow: [.46, .12, .14], eyeR: [.36, .45] },
  head(u, view, o, S, e, st) { o = { ...this.v, ...o };
    const q3 = view === '3q', dx = q3 ? .5 : 0, sc = '#5A3426';
    kagit(SH.smooth(q3 ? [[-.2 * u, -1.8 * u], [1.0 * u, -1.4 * u], [.9 * u, 1 * u], [.3 * u, 1.9 * u], [-1.2 * u, 2.05 * u], [-1.85 * u, 1.5 * u], [-1.8 * u, -.6 * u], [-1.2 * u, -1.6 * u]] : [[0, -1.85 * u], [1.4 * u, -1.3 * u], [1.8 * u, .2 * u], [1.75 * u, 1.75 * u], [1 * u, 2.05 * u], [-1 * u, 2.05 * u], [-1.75 * u, 1.75 * u], [-1.8 * u, .2 * u], [-1.4 * u, -1.3 * u]]), { col: sc, depth: .9, seed: S + 20 });
    kagit(oval(u), { col: this.ten, depth: 1.1, seed: S + 22 });
    drawFace(this.face, u, e, { view, blink: st.blink, look: st.look }, S);
    kagit(SH.ellipse(.2 * u, .24 * u), { x: dx * 1.35 * u, y: .38 * u, col: mixCol(this.ten, '#D97B5A', .3), depth: .6, seed: S + 25 });
    if (q3) kagit(SH.smooth([[-1.55 * u, -1.0 * u], [.3 * u, -1.45 * u], [1.2 * u, -.95 * u, 1], [.1 * u, -.8 * u], [-.62 * u, -.1 * u], [-.7 * u, 1.3 * u, 1], [-1.5 * u, 1.5 * u], [-1.75 * u, .2 * u]]), { col: mixCol(sc, '#8A5C3A', .15), depth: .8, seed: S + 26 });
    else [-1, 1].forEach((d, i) => kagit(SH.smooth([[0, -1.45 * u, 1], [d * 1.2 * u, -1.2 * u], [d * 1.62 * u, 0], [d * 1.5 * u, 1.3 * u, 1], [d * 1.15 * u, .1 * u], [d * .7 * u, -.75 * u]]), { col: mixCol(sc, '#8A5C3A', .15), depth: .8, seed: S + 26 + i }));
    G.save(); G.translate((q3 ? -.25 : 0) * u, -1.45 * u); G.rotate(-8 * D2R); kagit(SH.smooth([[-1.6 * u, .1 * u], [-1.35 * u, -.55 * u], [0, -.85 * u], [1.35 * u, -.5 * u], [1.6 * u, .1 * u], [0, .3 * u]]), { col: '#A32C3C', mat: 'felt', depth: 1.3, seed: S + 28 }); kagit(SH.circle(.17 * u), { y: -.88 * u, col: '#7E1D2B', mat: 'felt', depth: .6, seed: S + 29 }); G.restore();
  } };

const NERMIN = { ...YUSUF, seed: 8000, hipH: 4.0, thigh: 1.95, shin: 1.85, crouch: 1.4, topR: 2.1, ten: '#E3AB85', hand: '#E3AB85', limb: '#6E7F48', sleeve: '#6E7F48', cuff: '#586838', leg: '#4C392C', shoe: '#33241B',
  front: { hips: [[-.45, 0], [.45, 0]], feet: [[-.6, 0], [.6, 0]], shoulders: [[-1.3, -3.7], [1.3, -3.7]], neck: [0, -4.4], head: [0, -5.8] },
  '3q': { hips: [[-.25, -.05], [.4, 0]], feet: [[-.4, 0], [.5, 0]], shoulders: [[-.85, -3.75], [1.0, -3.65]], neck: [.1, -4.4], head: [.15, -5.8] },
  face: { ...YUSUF.face, lid: '#E3AB85', browCol: '#5A3A28', cheekCol: '#EE957F', brow: [.5, .14, .13] },
  body(u, view, o, S) {
    const q3 = view === '3q', c = q3 ? .12 : 0, V = a => a.map(p => [(p[0] + c) * u, p[1] * u, p[2]]);
    kagit(SH.smooth(V([[-1.35, .2, 1], [1.35, .2, 1], [1.65, 3.2, 1], [0, 3.35], [-1.65, 3.2, 1]])), { col: '#5A4334', mat: 'felt', depth: 1, seed: S + 1 });
    const g = SH.smooth(V([[-1.05, -4.35], [1.05, -4.35], [1.45, -3.4], [1.5, -1.2], [1.85, 2.3, 1], [0, 2.45], [-1.85, 2.3, 1], [-1.5, -1.2], [-1.45, -3.4]]));
    kagit(g, { col: '#6E7F48', depth: 1, seed: S + 2 });
    kagit(clipHalf(g, 1, 0, (q3 ? .05 : -.5) * u), { col: this.yelek || '#D3A045', mat: 'felt', depth: .8, seed: S + 3 }); kagit(clipHalf(g, -1, 0, (q3 ? -1.3 : -.5) * u), { col: this.yelek || '#D3A045', mat: 'felt', depth: .8, seed: S + 4 });
    const gx = (q3 ? .65 : 0) * u; thread([[gx - .5 * u, -4.2 * u], [gx - .3 * u, -2.3 * u]], { col: '#4A3626', w: 2.5 }); thread([[gx + .5 * u, -4.2 * u], [gx + .3 * u, -2.3 * u]], { col: '#4A3626', w: 2.5 });
    if (!o.gozluk) [-1, 1].forEach((d, i) => { kagit(SH.circle(.3 * u), { x: gx + d * .33 * u, y: -2.2 * u, col: '#33302E', depth: .5, seed: S + 5 + i }); kagit(SH.circle(.21 * u), { x: gx + d * .33 * u, y: -2.2 * u, col: '#CFE6EA', depth: .1, seed: S + 7 + i }); });
  },
  head(u, view, o, S, e, st) { o = { ...this.v, ...o };
    const q3 = view === '3q', dx = q3 ? .5 : 0, sc = this.ort || '#7C3548', s2 = this.ort2 || '#93495C';
    kagit(SH.smooth(q3 ? [[-.1 * u, -1.95 * u], [1.15 * u, -1.5 * u], [1.3 * u, .6 * u], [1.2 * u, 1.9 * u], [-.4 * u, 2.5 * u], [-1.9 * u, 2.6 * u, 1], [-1.95 * u, .2 * u], [-1.35 * u, -1.45 * u]] : [[0, -1.95 * u], [1.45 * u, -1.35 * u], [1.8 * u, .2 * u], [1.85 * u, 2.1 * u, 1], [0, 2.7 * u], [-1.85 * u, 2.1 * u, 1], [-1.8 * u, .2 * u], [-1.45 * u, -1.35 * u]]), { col: sc, mat: 'felt', depth: 1.2, seed: S + 20 });
    G.save(); G.translate(dx * .55 * u, .08 * u); G.scale(.9, .92); kagit(oval(u), { col: this.ten, depth: .5, seed: S + 22 }); G.restore();
    drawFace(this.face, u * .94, e, { view, blink: st.blink, look: st.look }, S);
    kagit(SH.ellipse(.25 * u, .29 * u), { x: dx * 1.35 * u, y: .38 * u, col: mixCol(this.ten, '#D97B5A', .3), depth: .7, seed: S + 25 });
    // alın ve çene örtüsü: saç görünmez
    kagit(SH.smooth(q3 ? [[-1.6 * u, -.2 * u, 1], [-1.3 * u, -1.35 * u], [0, -1.95 * u], [1.1 * u, -1.55 * u], [1.62 * u, -.75 * u, 1], [.6 * u, -1.12 * u], [-.35 * u, -.95 * u], [-.85 * u, .1 * u], [-.62 * u, 1.2 * u], [-.2 * u, 1.6 * u, 1], [-1.5 * u, 1.6 * u]] : [[-1.62 * u, .1 * u, 1], [-1.35 * u, -1.3 * u], [0, -1.98 * u], [1.35 * u, -1.3 * u], [1.62 * u, .1 * u, 1], [1.15 * u, -.7 * u], [0, -1.12 * u], [-1.15 * u, -.7 * u]]), { col: s2, mat: 'felt', depth: .8, seed: S + 26 });
    kagit(SH.smooth([[-1.45 * u, 1.05 * u, 1], [0, 1.75 * u], [1.35 * u, 1.05 * u, 1], [1.5 * u, 2.1 * u], [0, 2.75 * u], [-1.6 * u, 2.2 * u]]), { x: (q3 ? .1 : 0) * u, col: s2, mat: 'felt', depth: .9, seed: S + 27 });
    if (o.gozluk) this.face.eyes.forEach(([x], i) => { const gx = (q3 ? x * .8 + this.face.turn : x) * .94 * u, r = (q3 && !i ? .8 : 1); kagit(SH.band(.5 * u * r, .09 * u, 0, 359), { x: gx, y: -.05 * u, col: '#33302E', depth: .7, seed: S + 40 + i }); });
  } };

// yan karakterler
const kisi = (seed, ten, gomlek, sac, ek = {}) => ({ ...YUSUF, seed, ten, hand: ten, gomlek, sleeve: gomlek, cuff: mixCol(gomlek, '#2A1A10', .25), onluk: null, sac, face: { ...YUSUF.face, lid: ten, browCol: mixCol(sac, '#1E1916', .3) }, ...ek });
const M1 = kisi(9000, '#D9A07A', '#8A5A83', '#33281F', { leg: '#4B4F57', v: { sapka: '#5C6A86' } }), M2 = kisi(9200, '#E8B892', '#4F8C7A', '#8A8078', { leg: '#6B5138', v: { sac: 'kel', biyik: { tip: 'firca', col: '#8A8078' } } });
const M3 = { ...CEMIL, seed: 9400, ten: '#E2AD86', hand: '#E2AD86', gomlek: '#C8553D', sleeve: '#C8553D', cuff: '#A34430', onluk: null, leg: '#3E4C5E', face: { ...CEMIL.face, lid: '#E2AD86' }, v: { biyik: null } }, M4 = { ...NERMIN, seed: 9600, ort: '#3E7A78', ort2: '#4F918E', yelek: '#B0637A' };
const KASIYER = kisi(9800, '#E8B892', '#C6402F', '#3A2A20', { onluk: '#F2C230', cep: '#D9A31E', v: { sapka: '#C6402F' } });
const TURIST = kisi(9900, '#F2C3A0', '#3FA7A0', '#D9A24A', { leg: '#D8C79A', shoe: '#7A5A3A', ek(u, q3, S) {
  kagit(SH.ellipse(2.1 * u, .34 * u), { x: .05 * u, y: -.95 * u, col: '#EAD9A8', mat: 'kraft', depth: 1.2, seed: S + 30 }); kagit(SH.smooth([[-1.25 * u, 0, 1], [-1 * u, -1.2 * u], [0, -1.4 * u], [1 * u, -1.2 * u], [1.25 * u, 0, 1]]), { y: -.95 * u, col: '#EAD9A8', mat: 'kraft', depth: .8, seed: S + 31 }); kagit(SH.rect(2.4 * u, .28 * u), { y: -1.12 * u, col: '#C8553D', depth: .3, seed: S + 32 }); },
  body(u, view, o, S) { YUSUF.body.call(this, u, view, o, S); const q3 = view === '3q';
    [[-.7, -3.3], [.75, -2.9], [-.5, -1.7], [.7, -1.1], [-.75, -.4]].forEach(([x, y], i) => kagit(SH.star(.36 * u, .18 * u, 5), { x: x * u, y: y * u, col: i % 2 ? '#F4D05A' : '#F4A7B6', depth: .2, seed: S + 50 + i }));
    const cx = (q3 ? .5 : 0) * u; thread([[cx - .8 * u, -4.3 * u], [cx - .4 * u, -2.6 * u]], { col: '#33302E', w: 4 }); thread([[cx + .8 * u, -4.3 * u], [cx + .4 * u, -2.6 * u]], { col: '#33302E', w: 4 });
    kagit(SH.round(1.5 * u, .95 * u, .15 * u), { x: cx, y: -2.2 * u, col: '#33363C', mat: 'card', depth: 1, seed: S + 56 }); kagit(SH.circle(.34 * u), { x: cx, y: -2.2 * u, col: '#8FB6C6', depth: .5, seed: S + 57 }); } });
const KADRO = { hayri: HAYRI, hayri2: { ...HAYRI, yelek: '#B8432F' }, yusuf: YUSUF, cemil: CEMIL, nermin: NERMIN, zeynep: ZEYNEP, adam: ADAM, m1: M1, m2: M2, m3: M3, m4: M4, kasiyer: KASIYER, turist: TURIST };

// Paşa: turuncu tekir. (x, y) = oturduğu yer. o: { flip, poz: 'otur' | 'yuru', bak: [x, y], kuyruk, papyon, tac, uyku }
function pasa(x, y, u, o = {}) {
  const c = '#E08A34', k = '#B4611C', b = '#F6E3C2', S = 9990, st = sm(T), kr = o.uyku || (st * .37) % 1 < .045 ? 1 : 0, bak = o.bak || [0, 0], P = (sh, q) => piece(sh, q), w = 14 * Math.sin(st * 2.4), yr = o.poz === 'yuru', a = yr ? Math.sin(st * 9) : 0;
  G.save(); G.translate(x, y); if (o.flip) G.scale(-1, 1);
  G.save(); G.translate((yr ? -1.7 : -1.0) * u, (yr ? -1.9 : -.35) * u); G.rotate((yr ? 150 : 115) * D2R + w * D2R); P(SH.capsule(1.5 * u, .27 * u, .24 * u), { col: c, depth: .8, seed: S }); G.translate(0, 1.5 * u); G.rotate((35 + w) * D2R); P(SH.capsule(1.0 * u, .24 * u, .16 * u), { col: k, depth: .8, seed: S + 1 }); G.restore();
  let hx = .25 * u, hy = -3.5 * u;
  if (yr) { [[-1.3, a], [-.9, -a], [.9, -a], [1.3, a]].forEach(([q, z], i) => P(SH.capsule(1.3 * u, .27 * u, .24 * u), { x: q * u, y: -1.45 * u, rot: -z * 22, col: i % 2 ? c : k, depth: .7, seed: S + 2 + i })); P(SH.smooth([[-1.8 * u, -1.7 * u], [-1 * u, -2.45 * u], [1 * u, -2.4 * u], [1.8 * u, -1.8 * u], [1.1 * u, -1.05 * u], [-1.2 * u, -1.05 * u]]), { col: c, depth: 1.1, seed: S + 8 }); [-.8, -.2, .4].forEach((q, i) => P(SH.poly([[-.13 * u, 0], [.13 * u, 0], [0, .65 * u]]), { x: q * u, y: -2.42 * u, col: k, depth: .2, seed: S + 9 + i })); hx = 1.9 * u; hy = -2.7 * u; }
  else { P(SH.smooth([[0, -2.9 * u], [.85 * u, -2.2 * u], [1.25 * u, -.8 * u], [1.05 * u, 0, 1], [-1.05 * u, 0, 1], [-1.35 * u, -.8 * u], [-.8 * u, -2.2 * u]]), { col: c, depth: 1.1, seed: S + 8 }); P(SH.ellipse(.55 * u, .85 * u), { x: .2 * u, y: -1.25 * u, col: b, depth: .3, seed: S + 9 }); [-1.9, -1.4, -.9].forEach((q, i) => P(SH.poly([[0, -.13 * u], [0, .13 * u], [.55 * u, 0]]), { x: -1.08 * u, y: q * u, col: k, depth: .2, seed: S + 10 + i })); [-.35, .55].forEach((q, i) => P(SH.ellipse(.36 * u, .24 * u), { x: q * u, y: -.12 * u, col: b, depth: .5, seed: S + 14 + i })); }
  G.save(); G.translate(hx, hy); G.rotate((o.tilt || 0) * D2R);
  [-1, 1].forEach((d, i) => { P(SH.poly([[d * .25 * u, -.8 * u], [d * 1.0 * u, -1.5 * u], [d * 1.08 * u, -.35 * u]]), { col: c, depth: .8, seed: S + 18 + i }); P(SH.poly([[d * .48 * u, -.8 * u], [d * .88 * u, -1.2 * u], [d * .92 * u, -.6 * u]]), { col: '#F0A9A0', depth: .2, seed: S + 20 + i }); });
  P(SH.smooth([[0, -1 * u], [.95 * u, -.65 * u], [1.2 * u, .15 * u], [.75 * u, .85 * u], [0, 1 * u], [-.75 * u, .85 * u], [-1.2 * u, .15 * u], [-.95 * u, -.65 * u]]), { col: c, depth: 1, seed: S + 22 });
  [-.3, 0, .3].forEach((q, i) => P(SH.poly([[-.1 * u, 0], [.1 * u, 0], [0, (q ? .38 : .5) * u]]), { x: q * u, y: -.96 * u, col: k, depth: .2, seed: S + 23 + i }));
  [-1, 1].forEach((d, i) => { if (kr) P(SH.band(.26 * u, .09 * u, 20, 160), { x: d * .46 * u, y: -.12 * u, col: '#3B2418', depth: .3, seed: S + 26 + i }); else { P(SH.ellipse(.29 * u, .32 * u), { x: d * .46 * u, y: -.05 * u, col: '#E7D45A', depth: .4, seed: S + 26 + i }); P(SH.ellipse(.1 * u, .23 * u), { x: d * .46 * u + bak[0] * .14 * u, y: -.05 * u + bak[1] * .08 * u, col: '#2A211C', depth: .2, seed: S + 28 + i }); } P(SH.ellipse(.36 * u, .27 * u), { x: d * .24 * u, y: .48 * u, col: b, depth: .3, seed: S + 30 + i }); });
  P(SH.poly([[-.14 * u, -.08 * u], [.14 * u, -.08 * u], [0, .11 * u]]), { y: .3 * u, col: '#D9706A', depth: .4, seed: S + 32 });
  [-1, 1].forEach(d => [.36, .52].forEach((q, i) => thread([[d * .55 * u, q * u], [d * 1.45 * u, (q + (i ? .14 : -.12)) * u]], { col: '#FBF3E2', w: .06 * u, depth: .2 })));
  if (o.papyon) { const c2 = o.papyon; [-1, 1].forEach((d, i) => P(SH.poly([[0, 0], [d * .62 * u, -.32 * u], [d * .62 * u, .32 * u]]), { y: 1.05 * u, col: c2, depth: .8, seed: S + 35 + i })); P(SH.circle(.15 * u), { y: 1.05 * u, col: mixCol(c2, '#2A1A10', .3), depth: .4, seed: S + 37 }); }
  if (o.tac) P(SH.poly([[-.7 * u, 0], [-.8 * u, -.85 * u], [-.35 * u, -.45 * u], [0, -1.0 * u], [.35 * u, -.45 * u], [.8 * u, -.85 * u], [.7 * u, 0]]), { y: -.82 * u, col: '#F2C230', mat: 'card', depth: 1.1, seed: S + 38 });
  G.restore(); G.restore();
}
