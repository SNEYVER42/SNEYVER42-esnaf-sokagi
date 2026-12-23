// EFEKT 0+0:kosu 1+.4:cam 2+.3:pop 2+.6:pop 2+.9:pop 4+0:yuru 5+.4:cam 7+.4:tik 7+1:pop 8+0:yuru 9+.3:pop 10+0:yuru 11+.5:kagit
(() => {
  const MK = { dukkan: 'market' }, HB = { dukkan: 'hayri' };
  bolum({ set: 'sokak', o: HB, son: ['zeynep', 'hayri'], yer: { zeynep: { x: 280, y: 1670, u: 80 }, hayri: { x: 790, y: 1680, u: 82 } }, s: [
    { cam: 'genel', y: ['surprised', 'happy'], zeynep: { yuru: [0, .85, -230, 330], jest: 'panik' }, hayri: { holdR: E.cay, jest: 'tut' } },
    { cam: 'bel:hayri', y: ['happy', 'surprised'], hayri: { holdR: E.cay, jest: 'kaldir' } },
    { o: MK, kim: ['zeynep'], cam: [[0, [540, 960, 1.02]], [1, [470, 900, 1.25]]], y: ['scared'], zeynep: { x: 850, y: 1700, flip: true, jest: 'isaret' } },
    { cam: 'bel:hayri', y: ['determined', 'scared'], hayri: { jest: 'bagli' } },
    { o: MK, kim: ['m1', 'm4', 'm2', 'nermin', 'm3', 'zeynep'], cam: [[0, [520, 1080, 1.1]], [1, [580, 1080, 1.22]]], y: ['surprised'], ...Object.fromEntries(['m3', 'nermin', 'm2', 'm4', 'm1'].map((a, i) => [a, (s, d) => ({ yuru: [0, d + .4, 640 - i * 190, 860 - i * 190, 1.3], adim: .5, y: 1610, u: 70, flip: false, face: 'happy', fon: 1 })])), zeynep: { x: 930, y: 1790, u: 82, flip: true, jest: 'panik' } },
    { cam: 'bel:hayri', y: ['happy', 'surprised'], hayri: s => ({ holdR: E.cay, armR: [70, 60 + 22 * Math.sin(s * 2.6)] }) },
    { cam: 'yakin:zeynep', y: ['neutral', 'happy'], zeynep: { jest: 'dusun' } },
    { set: 'market', kim: ['m2', 'kasiyer'], cam: [[0, [560, 985, 1.12]], [1, [600, 980, 1.3]]], m2: { x: 300, y: 1670, u: 80, flip: false, face: 'happy', jest: 'isaret' }, kasiyer: { x: 850, y: 1610, u: 80, arka: 1, flip: true, face: 'surprised', jest: 'omuz' }, ust: s => { balon('DEFTERE YAZ!', 380, 600, 52, '#F4D05A', pop(s, .7)); balon('NE DEFTERİ?', 800, 510, 46, '#FAF6EC', pop(s, 1.5)); } },
    { o: MK, kim: ['m1', 'm4', 'm2', 'm3', 'zeynep'], cam: [[0, [560, 1080, 1.1]], [1, [500, 1080, 1.22]]], y: ['surprised'], ...Object.fromEntries(['m1', 'm4', 'm2', 'm3'].map((a, i) => [a, (s, d) => ({ yuru: [0, d + .4, 420 + i * 175, 150 + i * 175, 1.3], adim: .55, y: 1610, u: 70, face: 'sad', fon: 1 })])), zeynep: { x: 110, y: 1790, u: 82, flip: false, jest: 'isaret', irkil: .2 } },
    { cam: 'bel:hayri', y: ['laugh', 'surprised'], hayri: { jest: 'omuz' } },
    { kim: ['adam', 'zeynep', 'hayri'], cam: [[0, [520, 1060, 1.12]], [1, [420, 1000, 1.32]]], y: ['surprised', 'happy'], adam: { yuru: [0, 1.7, -240, 130, 1.4], y: 1650, u: 82, fon: 1, flip: false, face: 'shy' }, zeynep: { x: 430, y: 1700, flip: true, jest: 'fisilti' }, hayri: { x: 860 } },
    { kim: ['adam', 'hayri'], cam: [[0, [600, 1030, 1.18]], [1, [680, 1000, 1.42]]], y: ['happy', ''], adam: { x: 400, y: 1670, u: 82, flip: false, face: 'shy', jest: 'ver', look: [.3, .8] }, hayri: (s, d) => ({ x: 830, holdL: E.defter, armL: [70, 40], holdR: E.kalem, armR: [46, 66 + (s > d * .6 ? 9 * Math.sin(s * 20) : 0)], look: s > d * .6 ? [.3, .8] : [.5, 0] }) },
  ] });
})();
