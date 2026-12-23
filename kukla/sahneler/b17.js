// EFEKT 0+0:kosu 2+.2:pop 4+.3:pop 6+.3:pop 8+.5:kagit 11+.3:pop 12+.3:pop 13+.3:zil 15+1.6:makas
(() => {
  BOLUM.kart = { 0: 'DAMAT GELDİ', 4: 'YAŞ: 62', 6: 'GELİN: NERMİN\'İN TEYZESİ', 11: 'TOPLAM SAÇ: 2 TEL', 13: 'DAMAT TARİFESİ: 500 TL' };
  const OT = { x: 330, y: 1650, u: 82, footL: [1.5, -.75], footR: [1.8, -.75], flip: false, jest: 'bos' }, ar = () => koltuk(330, 1660, 0);
  const kalp = (s, n = 6) => { for (let i = 0; i < n; i++) { const p = frac(s * .35 + i / n); P0(SH.heart(46 + 20 * hash(i)), { x: 200 + i * 60 + 24 * Math.sin(s * 2 + i), y: 900 - p * 480, rot: 14 * Math.sin(s * 3 + i), col: i % 2 ? '#E26D8A' : '#D6402F', depth: 1, alpha: Math.sin(p * Math.PI), seed: 2970 + i }); } };
  const teller = (s, k = 1, bag = 0) => { const j = KAREDE.hayri; if (!j || k <= 0) return; const [x, y] = j.top; [-1, 1].forEach(d => thread([[x + d * 10, y + 22], [x + d * 16 + 4 * Math.sin(s * 4), y - 34], [x + d * 40 + 7 * Math.sin(s * 4), y - 74]], { col: '#8A8078', w: 6 })); if (bag) { [-1, 1].forEach((d, i) => P0(SH.poly([[0, 0], [d * 40, -22], [d * 40, 22]]), { x, y: y - 6, col: '#A32C3C', depth: 1, seed: 2980 + i })); P0(SH.circle(10), { x, y: y - 6, col: '#7E1D2B', depth: .5, seed: 2982 }); } };
  bolum({ set: 'berber', son: ['zeynep', 'nermin'], yer: { hayri: OT, cemil: { x: 780, y: 1680, u: 80 } }, s: [
    { cam: 'genel', y: ['happy', 'surprised'], hayri: { y: 1680, footL: 0, footR: 0, yuru: [0, .9, -240, 360], jest: 'salla' }, ayak: 1 },
    { cam: 'bel:cemil', y: ['surprised', 'happy'], cemil: { jest: 'dur', holdR: E.tarak } },
    { cam: 'yakin:hayri', y: ['shy', 'surprised'], ek: s => kalp(s, 4) },
    { cam: 'dev:cemil', y: ['surprised', 'happy'], cemil: { irkil: .15, jest: 'sok' } },
    { cam: 'yakin:hayri', y: ['love', 'surprised'], ek: s => kalp(s, 7) },
    { cam: 'bel:cemil', y: ['neutral', 'happy'], cemil: { jest: 'dusun' } },
    { set: 'duz', o: { renk: '#E99AAE' }, kim: ['hayri', 'm4'], cam: [[0, [540, 1000, 1.05]], [1, [540, 990, 1.2]]], tam2: 1, y: ['happy', 'happy'], hayri: { x: 300, y: 1680, u: 82, footL: 0, footR: 0, flip: false, jest: 'gogus', holdR: E.defter }, m4: { x: 770, y: 1680, u: 80, flip: true, face: 'love', jest: 'fisilti' }, ek: s => { const j = KAREDE.m4; P0(SH.smooth([[-60, -30, 1], [60, -30, 1], [150, 260], [170, 520, 1], [80, 500], [60, 120]]), { x: j.top[0] + 30, y: j.top[1] + 20, col: '#FFFFFF', mat: 'tissue', depth: .6, alpha: .8, seed: 2985 }); [-50, 0, 50].forEach((x, i) => P0(SH.blob(26, 8, .12, i), { x: j.top[0] + x, y: j.top[1] + 10, col: ['#E26D8A', '#FAF6EC', '#E26D8A'][i], depth: .8, seed: 2986 + i })); kalp(s, 8); } },
    { cam: 'dev:cemil', y: ['scared', 'happy'], cemil: { irkil: .2, jest: 'panik' } },
    { cam: 'yakin:hayri', y: ['happy', 'surprised'], hayri: {}, ek: s => balon('İMZA', 520, 690, 60, '#F4D05A', pop(s, .5)) },
    { cam: 'bel:cemil', y: ['neutral', 'happy'], cemil: s => ({ jest: 'kaldir', holdR: E.makas(s) }) },
    { cam: 'yakin:hayri', y: ['determined', 'neutral'], hayri: { look: [.8, -.2] } },
    { cam: [[0, [420, 900, 1.5]], [.5, [345, 800, 2.5]], [1, [345, 800, 2.7]]], y: ['neutral', 'surprised'], cemil: { x: 690, holdR: E.tarak, jest: 'dusun', look: [.7, -.6] } },
    { cam: 'yakin:hayri', y: ['happy', 'happy'], bag: 1 },
    { cam: 'bel:cemil', y: ['happy', 'happy'], cemil: { jest: 'ver', holdR: E.hesap(.5) }, bag: 1 },
    { cam: 'yakin:hayri', y: ['happy', 'sad'], bag: 1 },
    { cam: [[0, [540, 960, 1.12]], [.6, [440, 900, 1.45]], [1, [400, 880, 1.7]]], y: ['determined', 'scared'], cemil: s => ({ yuru: [0, .5, 780, 660], armR: [128, 2 + 6 * Math.sin(s * 14)], holdR: E.makas(s) }), hayri: { look: [.3, -.9] }, kes: 1 },
  ].map(c => c.tam2 ? { ...c, ust: c.ek } : { arka: ar, ...c, ust: (s, d) => { if (!c.ayak) { onluk(340, 1022, 80); koltuk(330, 1660, 1); } const kes = c.kes && s > d * .72; teller(s, kes ? 0 : 1, c.bag); if (kes) { const p = s - d * .72, [x, y] = KAREDE.hayri.top; [-1, 1].forEach(q => thread([[x + q * (10 + p * 90), y - 40 + p * p * 260 - p * 120], [x + q * (40 + p * 90), y - 90 + p * p * 260 - p * 120]], { col: '#8A8078', w: 6 })); } if (c.ek) c.ek(s, d); } }) });
})();
