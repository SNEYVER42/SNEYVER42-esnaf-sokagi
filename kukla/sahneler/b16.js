// EFEKT 0+.2:cam 1+.4:pop 4+.2:pop 6+.4:cam 8+.3:pop 10+.6:pop 13+0:yuru 15+.5:kagit
(() => {
  BOLUM.kart = { 0: 'KAHVE BUZ GİBİ', 4: '12 SAAT = 180 TL', 6: 'SOĞUK DEMLEME TÜRK USULÜ', 10: 'BAYAT DEĞİL, OLGUN' };
  const Ka = { set: 'kahveci', o: { pano: [['SOĞUK'], ['DEMLEME'], ['180 TL']] }, kim: ['yusuf', 'zeynep'], yusuf: { x: 290, y: 1660, u: 80 }, zeynep: { x: 850, y: 1610, u: 80, arka: 1 } };
  const O = { kim: ['zeynep', 'yusuf'], zeynep: { x: 290, y: 1660, u: 80 }, yusuf: { x: 850, y: 1610, u: 80, arka: 1 } }, O3 = { ...O, kim: ['zeynep', 'hayri', 'yusuf'], zeynep: { x: 120, y: 1680, u: 80 }, hayri: { x: 400, y: 1680, u: 82, flip: false } };
  const m = (T, c) => { const r = { ...T, ...c }; for (const k of ['yusuf', 'zeynep', 'hayri']) if (T[k] || c[k]) r[k] = (s, d) => ({ ...T[k], ...(typeof c[k] === 'function' ? c[k](s, d) : c[k]) }); return r; };
  const saatler = s => saat(250, 640, 170, 720 * easeOut(seg(s, .3, 2.2)));
  bolum({ set: 'ocak', son: ['hayri', 'cemil'], yer: { yusuf: { x: 290, y: 1660, u: 80 }, zeynep: { x: 850, y: 1610, u: 80 }, hayri: { x: 400, y: 1680, u: 82 } }, s: [
    m(Ka, { cam: 'genel', y: ['surprised', 'happy'], yusuf: { holdR: E.buzlu, jest: 'kaldir', irkil: .4 } }),
    m(Ka, { cam: 'bel:zeynep', y: ['happy', 'surprised'], zeynep: { holdR: E.buzlu, jest: 'kaldir' } }),
    m(Ka, { cam: [[0, [330, 860, 1.3]], [1, [340, 880, 1.5]]], y: ['surprised', 'happy'], yusuf: { x: 420, y: 1720, jest: 'sok' }, arka: saatler }),
    m(Ka, { cam: 'yakin:yusuf', y: ['neutral', 'happy'], yusuf: { jest: 'fisilti', holdL: E.buzlu } }),
    m(Ka, { cam: 'yakin:zeynep', y: ['happy', 'surprised'], zeynep: { jest: 'gogus' } }),
    m(Ka, { cam: 'dev:yusuf', y: ['surprised', 'happy'], yusuf: { jest: 'sok', irkil: .2 } }),
    m(O, { cam: 'genel', y: ['determined', 'surprised'], yusuf: { holdR: E.cay, jest: 'kaldir' } }),
    m(O, { cam: 'yakin:zeynep', y: ['neutral', 'happy'], zeynep: { jest: 'dusun' } }),
    m(O, { cam: 'bel:yusuf', y: ['shy', 'surprised'], yusuf: { holdR: E.cay, jest: 'omuz' }, gec: 'kay' }),
    m(O, { cam: 'dev:zeynep', y: ['surprised', 'happy'], zeynep: { irkil: .2, jest: 'sok' } }),
    m(O, { cam: [[0, [640, 1000, 1.15]], [1, [760, 990, 1.4]]], y: ['happy', 'surprised'], yusuf: { holdR: E.cay, jest: 'kaldir' }, bal: 1 }),
    m(O, { cam: 'yakin:zeynep', y: ['angry', 'happy'], zeynep: { jest: 'bel' } }),
    m(O, { cam: 'bel:yusuf', y: ['laugh', 'angry'], yusuf: { jest: 'omuz' } }),
    m(O3, { cam: [[0, [520, 1000, 1.08]], [1, [500, 1000, 1.25]]], y: ['neutral', 'happy'], hayri: { yuru: [0, 1, -240, 400, 1.8], jest: 'isaret' }, yusuf: { holdR: E.cay } }),
    m(O3, { cam: 'bel:yusuf', y: ['happy', 'neutral'], yusuf: { holdR: E.cay, jest: 'ver' } }),
    m(O3, { cam: [[0, [500, 1000, 1.15]], [.5, [420, 1000, 1.4]], [1, [430, 990, 1.55]]], y: ['happy', 'surprised'], hayri: { holdL: E.defter, armL: [64, 44], holdR: E.cay, jest: 'kaldir' }, zeynep: { face: 'laugh' } }),
  ].map(c => c.bal ? { ...c, ust: s => balon('200 TL', 540, 660, 70, '#F4D05A', pop(s, .8)) } : c) });
})();
