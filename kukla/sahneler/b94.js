// EFEKT 0+0:kosu 0+.8:tik 2+.2:tik 2+.9:pop 4+.3:tik 7+.8:pop 8+.7:kagit 9+.9:pop 10+.3:tik 10+.6:tik 10+.9:tik 11+.4:pop
(() => {
  const yorum = s => buyukTelefon(540, 860, 1, () => { TX('NERMİN TUHAFİYE', 0, -440, 48, '#46230F'); for (let i = 0; i < 5; i++) P0(SH.star(48, 21, 5), { x: -220 + i * 110, y: -310, rot: i ? 0 : 8 * Math.sin(s * 6), col: i ? '#D9D2C2' : '#E7B23A', depth: .8, seed: 2300 + i }); [['"Düğme yerinde', 0], ['durmadı."', 1]].forEach(([m, i]) => { if (s > .5 + i * .3) TX(m, 0, -130 + i * 84, 62, '#2E2630'); }); P0(SH.circle(62), { y: 170, col: '#CFCBC3', depth: .8, seed: 2306 }); TX('?', 0, 176, 84, '#FFFFFF'); TX('İSİMSİZ MÜŞTERİ', 0, 290, 42, '#8A8078'); });
  const foto = (s, k, c) => buyukTelefon(540, 860, 1, () => { TX('FOTOĞRAF', 0, -450, 48, '#46230F'); P0(SH.rect(560, 860), { y: 60, col: '#CBB489', mat: 'wood', depth: .4, seed: 2310 }); G.save(); G.translate(-10, 60); G.scale(.86, .86); ceket(k, c); G.restore(); });
  bolum({ set: 'tuhafiye', son: ['zeynep', 'nermin'], yer: { zeynep: { x: 280, y: 1660, u: 80 }, nermin: { x: 850, y: 1610, u: 82, arka: 1 } }, s: [
    { cam: 'genel', y: ['surprised', 'neutral'], zeynep: { yuru: [0, .85, -230, 330], jest: 'kaldir', holdR: E.telefon }, nermin: { holdR: E.igne, jest: 'tut' } },
    { cam: 'yakin:nermin', y: ['angry', 'surprised'], nermin: { jest: 'bel', irkil: .25 } },
    { set: 'duz', o: { renk: '#D98B6A' }, kim: [], cam: [[0, [540, 960, 1]], [1, [540, 900, 1.14]]], ust: yorum },
    { cam: 'bel:nermin', y: ['determined', 'surprised'], nermin: { jest: 'bagli' }, zeynep: { holdR: E.telefon, jest: 'tut' } },
    { set: 'duz', o: { renk: '#8FB08A' }, kim: [], cam: [[0, [540, 960, 1]], [1, [540, 900, 1.12]]], ust: s => foto(s, 0, 0) },
    { cam: 'dev:nermin', y: ['determined', 'surprised'], nermin: { gozluk: 1, jest: 'dusun', holdR: E.buyutec, look: [.6, .3] } },
    { cam: 'genel', y: ['surprised', 'determined'], zeynep: { jest: 'dur', holdL: E.telefon }, nermin: { gozluk: 1, jest: 'bagli' } },
    { set: 'duz', o: { renk: '#8FB08A' }, kim: [], cam: [[0, [540, 900, 1.12]], [.5, [650, 1100, 1.9]], [1, [655, 1105, 2.1]]], ust: s => foto(s, .55 + .45 * Math.sin(s * 5), 0) },
    { set: 'duz', o: { renk: '#E7B23A' }, kim: ['zeynep'], cam: [[0, [540, 960, 1.15]], [1, [560, 940, 1.05]]], y: ['surprised'], zeynep: { x: 190, y: 1790, flip: false, jest: 'fisilti' }, arka: s => { G.save(); G.translate(620, 860); ceket(1 - seg(s, .5, 1), backOut(seg(s, .5, 1.1))); G.restore(); } },
    { set: 'bakkal', o: { deftersiz: 1 }, kim: ['hayri'], cam: [[0, [820, 1010, 1.25]], [1, [830, 1000, 1.5]]], y: ['', 'happy'], hayri: s => ({ x: 850, y: 1610, u: 82, arka: 1, flip: true, face: s > .95 ? 'surprised' : 'happy', holdR: E.defter, jest: 'gogus', irkil: .95 }), ust: s => { if (s < .9) return; const p = s - .9; P0(SH.circle(26), { x: 700 - p * 330, y: 1080 - 620 * p + 900 * p * p, rot: p * 400, col: '#3B2418', mat: 'card', depth: 1.4, seed: 2320 }); } },
    { cam: 'yakin:zeynep', y: ['happy', 'neutral'], zeynep: { holdR: E.telefon, jest: 'dusun', look: [.7, .5] } },
    { cam: 'bel:nermin', y: ['happy', 'laugh'], nermin: { holdR: E.dugme, jest: 'kaldir', gozluk: 1 }, zeynep: { holdR: E.telefon, jest: 'tut' } },
  ] });
})();
