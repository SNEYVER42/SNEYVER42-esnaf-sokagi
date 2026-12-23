// EFEKT 0+.3:makas 2+.3:makas 4+.4:makas 6+.3:makas 6+1.2:makas 7+.3:pop 8+1.2:pop 10+.55:kirik 11+.4:kagit
(() => {
  const OT = { x: 330, y: 1775, u: 80, footL: [1.5, -1.44], footR: [1.75, -1.44], flip: false, jest: 'bos' };
  const kol = (s, sac, n = 0) => { onluk(340, 1008, 80); koltuk(330, 1660, 1); if (n) sacDus(s, 350, 860, 60, '#5A3A24', n); };
  const ar = () => koltuk(330, 1660, 0), KAS = '#5C6A86';
  bolum({ set: 'berber', son: ['yusuf', 'cemil'], yer: { yusuf: { ...OT, sac: 'sol' }, cemil: { x: 780, y: 1680, u: 80 } }, o: { ayna: 'bez' }, s: [
    { cam: 'genel', y: ['scared', 'surprised'], cemil: { jest: 'dur', irkil: .3, holdL: E.makas(0) }, arka: ar, ust: s => kol(s, 0, 6) },
    { cam: 'yakin:yusuf', y: ['surprised', 'shy'], yusuf: { look: [.8, -.2] }, arka: ar, ust: s => kol(s) },
    { cam: 'bel:cemil', y: ['shy', 'scared'], cemil: s => ({ jest: 'omuz', holdR: E.makas(s < 1 ? s : 0) }), arka: ar, ust: s => kol(s) },
    { cam: 'yakin:yusuf', y: ['scared', 'neutral'], yusuf: { look: [.2, -.8] }, arka: ar, ust: s => kol(s, 0, 4) },
    { cam: [[0, [540, 980, 1.05]], [1, [430, 960, 1.45]]], y: ['determined', 'scared'], cemil: s => ({ yuru: [0, .5, 780, 655], jest: 'isaret', armR: [126, 2 + 8 * Math.sin(s * 14)], holdR: E.makas(s) }), yusuf: (s, d) => ({ sac: s > d * .6 ? 'iki' : 'sol', look: [.6, -.7] }), arka: ar, ust: s => kol(s, 0, 9) },
    { cam: 'yakin:yusuf', y: ['happy', 'shy'], yusuf: { sac: 'iki', look: [.9, 0] }, arka: ar, ust: s => kol(s) },
    { cam: [[0, [520, 950, 1.35]], [1, [420, 930, 1.6]]], y: ['scared', 'surprised'], cemil: s => ({ x: 655, armR: [128, 2 + 8 * Math.sin(s * 14)], holdR: E.makas(s) }), yusuf: (s, d) => ({ sac: s > d * .6 ? 'kel' : 'iki' }), arka: ar, ust: s => kol(s, 0, 9) },
    { cam: [[0, [350, 1010, 2.1]], [.25, [350, 960, 1.7]], [1, [360, 960, 1.45]]], y: ['sad', 'shy'], yusuf: { sac: 'kel', irkil: .3, look: [0, -.9] }, arka: ar, ust: s => { kol(s); for (let i = 0; i < 9; i++) { const p = frac(s * .28 + hash(i)); P0(SH.star(20, 7, 6), { x: 140 + i * 58 + 20 * Math.sin(s * 2 + i), y: 600 + p * 620, rot: s * 40 + i * 20, col: '#EAF6FB', depth: .8, alpha: Math.sin(p * Math.PI), seed: 2200 + i }); } } },
    { cam: 'genel', y: ['happy', 'surprised'], cemil: s => ({ x: 700, jest: 'salla', armR: s < .8 ? [120, 10] : L2([120, 10], [40, 40], seg(s, .8, 1.2)) }), yusuf: s => ({ sac: 'kel', sapka: s > 1.2 ? KAS : 0, irkil: 1.25, look: [.2, -.9] }), arka: ar, ust: s => { kol(s); if (s <= 1.2) { const [x, y] = arcPt([500, 800], [342, 890], 230, easeIn(seg(s, .5, 1.2))); G.save(); G.translate(x, y); G.rotate(-360 * seg(s, .5, 1.2) * D2R); kasket(80, 1, KAS); G.restore(); } } },
    { cam: 'bel:yusuf', y: ['determined', 'scared'], yusuf: { x: 330, y: 1680, footL: 0, footR: 0, sac: 'kel', sapka: KAS, jest: 'isaret' }, cemil: { x: 800, holdR: E.ayna, jest: 'kaldir' } },
    { cam: [[0, [640, 1000, 1.2]], [.3, [640, 1150, 1.15]], [1, [700, 1010, 1.4]]], y: ['shy', 'surprised'], yusuf: { x: 270, y: 1680, footL: 0, footR: 0, sac: 'kel', sapka: KAS, irkil: .7, jest: 'sok' }, cemil: { jest: 'omuz', look: [-.6, -.5] }, ust: s => { const k = easeIn(seg(s, .1, .62)), X = 560; if (k < 1) { G.save(); G.translate(X, lerp(1050, 1640, k)); G.rotate(300 * k * D2R); E.ayna(0, 60, 0, 70); G.restore(); } else for (let i = 0; i < 11; i++) { const a = i / 11 * TAU, q = easeOut(seg(s, .62, 1.05)); P0(SH.poly([[-26, 14], [4, -30], [28, 18]]), { x: X + Math.cos(a) * 190 * q, y: 1670 + Math.sin(a) * 46 * q - 90 * Math.sin(q * Math.PI) * hash(i), rot: i * 70 + 160 * q, col: i % 4 ? '#CFE6EA' : '#7A4A2E', mat: 'card', depth: .8, seed: 2220 + i }); } } },
    { cam: 'bel:yusuf', y: ['determined', 'surprised'], yusuf: s => ({ x: 340, y: 1680, footL: 0, footR: 0, sac: 'kel', sapka: KAS, jest: 'kaldir', holdR: E.hesap(easeOut(seg(s, .4, 1.6))) }), cemil: { x: 800, jest: 'sok', irkil: 1.2 } },
  ] });
})();
