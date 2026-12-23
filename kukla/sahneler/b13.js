// EFEKT 1+.3:pop 3+.4:pop 5+.5:pop 6+.4:kagit 7+.2:pop 9+.2:pop 10+.5:kagit
(() => {
  BOLUM.kart = { 0: 'KARGO 3 GÜNDÜR RAFTA', 4: 'RAF KİRASI: 60 TL', 8: 'KOLİDEN NE ÇIKTI?', 12: 'HEDİYE · 3 TAKSİT' };
  const kl = (ac = 0) => () => koli(470, 1690, 1, ac), H2 = { rol: 'hayri2', ses: 'hayri' };
  bolum({ set: 'bakkal', son: ['zeynep', 'yusuf'], yer: { nermin: { x: 240, y: 1660, u: 82 }, hayri: { x: 850, y: 1610, u: 82, arka: 1 } }, s: [
    { cam: 'genel', y: ['happy', 'neutral'], nermin: { yuru: [0, .9, -230, 220], jest: 'isaret' } },
    { cam: 'bel:hayri', y: ['happy', 'surprised'], hayri: { jest: 'dur' }, bal: ['60 TL', 590, 800, 66] },
    { cam: 'yakin:nermin', y: ['angry', 'neutral'], nermin: { irkil: .2, jest: 'bel' } },
    { cam: 'bel:hayri', y: ['determined', 'angry'], hayri: { holdR: E.kalem, jest: 'kaldir' }, bal: ['3 GÜN x 20 TL', 760, 560, 56] },
    { cam: 'genel', y: ['angry', 'happy'], nermin: { jest: 'panik' } },
    { cam: [[0, [700, 1010, 1.25]], [.5, [540, 1300, 1.45]], [1, [640, 1080, 1.25]]], y: ['sad', 'angry'], hayri: { x: 760, jest: 'gogus' } },
    { cam: [[0, [380, 1100, 1.25]], [1, [400, 1080, 1.45]]], y: ['angry', 'surprised'], nermin: { x: 170, jest: 'ver' }, ac: 1 },
    { cam: 'dev:hayri', y: ['surprised', 'happy'], hayri: { irkil: .15, jest: 'gogus' }, ac: 2 },
    { cam: [[0, [420, 1040, 1.2]], [1, [420, 1030, 1.35]]], y: ['happy', 'surprised'], nermin: { x: 170, jest: 'sok' }, ac: 2 },
    { cam: 'bel:hayri', y: ['shy', 'happy'], hayri: { ...H2, jest: 'gogus', irkil: .2 }, ac: 3 },
    { cam: [[0, [780, 1000, 1.2]], [1, [810, 1000, 1.5]]], y: ['determined', 'surprised'], hayri: { ...H2, holdL: E.defter, armL: [70, 40], holdR: E.kalem, armR: [46, 66] }, ac: 3 },
    { cam: 'dev:nermin', y: ['angry', 'neutral'], nermin: { irkil: .2, jest: 'panik' }, ac: 3 },
    { cam: [[0, [540, 985, 1.08]], [.5, [760, 1000, 1.35]], [1, [790, 1000, 1.45]]], y: ['happy', 'sad'], hayri: { ...H2, jest: 'omuz' }, nermin: { jest: 'dusun' }, ac: 3 },
  ].map(c => ({ ...c, ust: s => { koli(470, 1690, 1, c.ac === 1 ? easeOut(seg(s, .3, .9)) : c.ac === 2 ? 1 : 0); if (c.bal) balon(c.bal[0], c.bal[1], c.bal[2], c.bal[3], '#F4D05A', pop(s, .35)); } })) });
})();
