// EFEKT 0+0:kosu 0+.9:pop 2+.3:kagit 2+.9:kagit 5+.4:kagit 5+1.6:kagit 7+.3:kagit 9+.2:cam 11+.3:cam
(() => {
  const K = ['m1', 'm4', 'm2', 'm3'], kuy = (X, Y) => kalabalik(K, X + 10, 1170, 46, sm(T), { ara: 2.6 });
  const y1 = [['SÜTLÜ KAHVE'], ['SULU KAHVE'], ['AZ KAHVE']], teb = { holdR: E.kalem, x: 520, y: 1730, arka: 0, flip: true };
  bolum({ set: 'kahveci', son: ['zeynep', 'hayri'], yer: { zeynep: { x: 280, y: 1660, u: 80 }, hayri: { x: 850, y: 1610, u: 82, arka: 1 } }, o: { pano: [] }, s: [
    { cam: 'genel', o: { pano: [['LATTE', 1, 1], ['AMERİKANO', 1, 1], ['ESPRESSO', 1, 1]] }, y: ['surprised', 'happy'], zeynep: { yuru: [0, .85, -230, 330], jest: 'sok' }, hayri: { holdR: E.fincan, jest: 'tut' } },
    { cam: 'yakin:hayri', y: ['happy', 'surprised'], hayri: { jest: 'gogus' } },
    { cam: [[0, [330, 780, 1.3]], [.35, [285, 700, 1.75]], [1, [280, 690, 1.85]]], kim: ['zeynep'], o: s => ({ pano: [['LATTE', 1, easeOut(seg(s, .3, .7))], ['AMERİKANO', 1, easeOut(seg(s, .7, 1.1))], ['ESPRESSO', 1, easeOut(seg(s, 1.1, 1.5))]] }), y: ['sad'], zeynep: { x: 430, y: 1870, flip: true, jest: 'sok' } },
    { cam: 'bel:hayri', y: ['neutral', 'surprised'], hayri: { jest: 'omuz' } },
    { cam: 'genel', o: { pano: [['LATTE', 1, 1]] }, y: ['surprised', 'happy'], zeynep: { jest: 'dur' }, hayri: { holdR: E.kalem, jest: 'kaldir' } },
    { cam: [[0, [330, 790, 1.3]], [1, [315, 760, 1.5]]], kim: ['hayri'], o: (s, d) => ({ pano: [['SÜTLÜ KAHVE', seg(s, .2, 1)], ['SULU KAHVE', seg(s, d * .5, d * .8)]] }), y: ['happy'], hayri: s => ({ ...teb, armR: [104 + 6 * Math.sin(s * 9), 30 + 10 * Math.sin(s * 13)] }) },
    { cam: 'yakin:zeynep', y: ['scared', 'happy'], o: { pano: y1.slice(0, 2) }, zeynep: { jest: 'dusun' } },
    { cam: [[0, [330, 790, 1.35]], [1, [300, 780, 1.6]]], kim: ['hayri'], o: s => ({ pano: [...y1.slice(0, 2), ['AZ KAHVE', seg(s, .2, .9)], ['AZ PARA', seg(s, 1.3, 2)]] }), y: ['happy'], hayri: s => ({ ...teb, armR: [92 + 6 * Math.sin(s * 9), 30 + 10 * Math.sin(s * 13)] }) },
    { cam: [[0, [470, 950, 1.12]], [1, [350, 830, 1.45]]], kim: ['zeynep'], o: { disari: kuy }, y: ['surprised'], zeynep: { x: 560, y: 1700, flip: true, jest: 'fisilti', irkil: .3 } },
    { cam: 'bel:hayri', o: { disari: kuy }, y: ['happy', 'surprised'], hayri: { holdR: E.fincan, holdL: E.fincan, jest: 'kaldir', armL: [40, 80] } },
    { cam: 'yakin:zeynep', o: { disari: kuy }, y: ['sad', 'happy'], zeynep: { jest: 'sok' } },
    { cam: [[0, [560, 1000, 1.1]], [.35, [800, 1010, 1.4]], [1, [835, 1000, 1.65]]], o: { disari: kuy }, y: ['sad', 'laugh'], hayri: { holdR: E.cay, jest: 'tut', look: [.3, .7] } },
  ] });
})();
