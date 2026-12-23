// EFEKT 0+0:kosu 3+.5:makas 5+.3:makas 7+.4:makas 10+.2:pop 12+0:yuru 14+.5:pop
(() => {
  BOLUM.kart = { 0: 'SADECE UÇLARINDAN...', 4: 'KULAK NİYE ÜŞÜDÜ?', 8: 'AYNA NEREDE?', 10: 'SONUÇ: IŞIL IŞIL' };
  const OT = { x: 330, y: 1775, u: 80, footL: [1.5, -1.44], footR: [1.75, -1.44], flip: false, jest: 'bos' }, B = { ayna: 'bez' };
  const ar = () => koltuk(330, 1660, 0), kol = (s, n = 0) => { onluk(340, 1008, 80); koltuk(330, 1660, 1); if (n) sacDus(s, 350, 860, 60, '#5A3A24', n); };
  const kes = (s, x = 655) => ({ x, armR: [126, 2 + 8 * Math.sin(s * 14)], holdR: E.makas(s) }), K = { set: 'kahveci', o: { pano: [['AÇILIŞ'], ['BUGÜN!']], panoBas: 'KAFE' }, kim: ['yusuf', 'zeynep'] };
  bolum({ set: 'berber', son: ['nermin', 'hayri'], yer: { yusuf: OT, cemil: { x: 790, y: 1680, u: 80 }, zeynep: { x: 850, y: 1610, u: 80, arka: 1 } }, s: [
    { cam: 'genel', y: ['scared', 'happy'], yusuf: { y: 1680, footL: 0, footR: 0, yuru: [0, .9, -230, 360], jest: 'panik' }, cemil: { jest: 'gogus' }, kim: ['yusuf', 'cemil'], arka: ar },
    { cam: 'bel:cemil', y: ['happy', 'neutral'], cemil: { jest: 'isaret' } }, { cam: 'yakin:yusuf', y: ['shy', 'happy'], yusuf: { look: [.8, -.3] } },
    { cam: [[0, [540, 980, 1.08]], [1, [450, 950, 1.45]]], o: B, y: ['determined', 'sleepy'], cemil: s => ({ ...kes(s), yuru: [0, .4, 790, 655] }), n: 5 },
    { cam: 'yakin:yusuf', o: B, y: ['surprised', 'shy'], yusuf: { sac: 'sol', look: [-.9, 0] }, n: 5 },
    { cam: 'bel:cemil', o: B, y: ['shy', 'scared'], cemil: s => ({ jest: 'omuz', holdR: E.makas(s) }), yusuf: { sac: 'sol' } },
    { cam: [[0, [360, 1000, 1.6]], [.45, [400, 1240, 1.6]], [1, [380, 1020, 1.5]]], o: B, y: ['surprised', 'shy'], yusuf: { sac: 'iki', look: [.6, .9] }, n: 9, y2: 1 },
    { cam: 'bel:cemil', o: B, y: ['happy', 'sad'], cemil: s => kes(s, 680), yusuf: { sac: 'iki' }, n: 6 },
    { cam: [[0, [330, 780, 1.35]], [1, [345, 900, 1.6]]], o: B, y: ['determined', 'scared'], yusuf: { sac: 'iki', look: [-.9, -.6] } },
    { cam: 'genel', o: (s, d) => ({ ayna: s > d * .55 ? null : 'bez' }), y: ['happy', 'scared'], cemil: { x: 720, jest: 'salla' }, yusuf: { sac: 'kel' }, bez: 1 },
    { cam: [[0, [345, 900, 2.2]], [.3, [350, 930, 1.7]], [1, [360, 940, 1.55]]], y: ['surprised', 'happy'], yusuf: { sac: 'kel', irkil: .3, look: [-.6, -.8] }, isil: 1 },
    { cam: 'bel:cemil', y: ['happy', 'sad'], cemil: { jest: 'omuz', holdR: E.tarak }, yusuf: { sac: 'kel' } },
    { ...K, cam: 'genel', y: ['surprised', 'sad'], yusuf: { y: 1660, footL: 0, footR: 0, sac: 'kel', yuru: [0, .9, -230, 300] }, zeynep: { irkil: 1.1 } },
    { ...K, cam: 'yakin:yusuf', y: ['sad', 'surprised'], yusuf: { x: 300, y: 1660, footL: 0, footR: 0, sac: 'kel', jest: 'fisilti' } },
    { ...K, cam: [[0, [520, 980, 1.12]], [1, [440, 960, 1.35]]], y: ['happy', 'happy'], zeynep: { jest: 'ver' }, yusuf: s => ({ x: 330, y: 1660, footL: 0, footR: 0, sac: 'kel', sapka: s > .5 ? '#A32C3C' : 0, irkil: .55 }) },
  ].map((c, i) => i > 11 ? c : { kim: ['yusuf', 'cemil'], arka: ar, ...c, ust: i ? (s, d) => { kol(s, c.n || 0); if (c.y2) [0, 1, 2, 3].forEach(j => P0(SH.blob(34, 8, .12, j), { x: 520 + j * 44, y: 1660 - (j % 2) * 24, col: j % 2 ? '#5A3A24' : '#6E4C30', depth: 1, seed: 2950 + j }));
    if (c.bez && s > d * .55) { const p = s - d * .55; P0(SH.smooth([[-215, -290, 1], [215, -285, 1], [225, 120], [205, 250, 1], [-30, 262], [-220, 255, 1]]), { x: 250 - p * 200, y: 650 + p * p * 2600, rot: -p * 60, col: '#D8A24A', mat: 'felt', depth: 2, seed: 1603 }); }
    if (c.isil) [[-90, -60], [70, -110], [130, 0], [-20, -150]].forEach(([x, y], j) => P0(SH.star(46 * Math.abs(Math.sin(s * 3 + j)), 10, 4), { x: 345 + x, y: 850 + y, rot: s * 30, col: '#FFF1B8', depth: .8, seed: 2960 + j })); } : undefined }) });
})();
