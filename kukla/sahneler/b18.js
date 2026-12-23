// EFEKT 0+.3:tik 3+.3:pop 5+.8:pop 7+.2:pop 10+.2:tik 10+.6:tik 12+.4:pop 16+.4:pop 17+.5:zil
(() => {
  BOLUM.kart = { 0: 'YORUM PAZARLIĞI', 3: '5 YILDIZ = 5 KAHVE', 8: '3 YILDIZ = İFLAS', 16: 'SİLMEK AYRI ÜCRET' };
  const yildiz = (n, x, y, s, ar = 100) => { for (let i = 0; i < 5; i++) { const k = i < n ? backOut(pop(s, .2 + i * .12)) : 1; P0(SH.star(46 * Math.max(.01, k), 20 * Math.max(.01, k), 5), { x: x + (i - 2) * ar, y, col: i < n ? '#E7B23A' : '#D9D2C2', depth: 1, seed: 3000 + i }); } };
  const tel = ic => ({ set: 'duz', kim: [], cam: [[0, [540, 960, 1]], [1, [540, 905, 1.12]]], ust: s => buyukTelefon(540, 860, 1, () => { TX('ZEYNEP KAHVE', 0, -440, 54, '#46230F'); yildiz(5, 0, -310, s, 108); ic(s); }) });
  const yaz = (l, s, y0 = -150, a = .3) => l.forEach((m, i) => { if (s > a + i * .35) TX(m, 0, y0 + i * 76, 50, '#2E2630'); });
  const TE = { holdR: E.telefon };
  bolum({ set: 'kahveci', son: ['yusuf', 'cemil'], yer: { nermin: { x: 290, y: 1660, u: 82 }, zeynep: { x: 850, y: 1610, u: 80, arka: 1 } }, o: { pencere: 1 }, s: [
    { cam: 'genel', y: ['happy', 'neutral'], zeynep: { ...TE, jest: 'ver' } },
    { cam: 'yakin:nermin', y: ['determined', 'happy'], nermin: { jest: 'dusun' } },
    { cam: 'bel:zeynep', y: ['happy', 'determined'], zeynep: { holdR: E.fincan, jest: 'ver' } },
    { cam: [[0, [420, 960, 1.2]], [1, [370, 960, 1.42]]], y: ['happy', 'surprised'], nermin: { jest: 'dur' }, ek: s => yildiz(5, 420, 700, s, 84) },
    { cam: 'yakin:zeynep', y: ['surprised', 'determined'], zeynep: { irkil: .2, jest: 'sok' } },
    { cam: [[0, [420, 960, 1.2]], [1, [370, 960, 1.42]]], y: ['determined', 'surprised'], nermin: { jest: 'dur' }, ek: s => yildiz(4, 420, 700, s, 84) },
    { cam: 'bel:zeynep', y: ['shy', 'determined'], zeynep: { jest: 'omuz' } },
    { cam: 'dev:nermin', y: ['determined', 'surprised'], nermin: { jest: 'bagli' } },
    { cam: 'yakin:zeynep', y: ['scared', 'happy'], zeynep: { jest: 'panik', irkil: .2 } },
    { cam: 'bel:nermin', y: ['happy', 'sad'], nermin: { jest: 'ver' }, once: s => { for (let i = 0; i < 5; i++) if (s > .15 + i * .12) fincan(600 + i * 74, 1216, KAV[i], i, .95); } },
    { ...tel(s => yaz(['Kahvesi güzel,', 'kızı tatlı...'], s)), o: { renk: '#9CCFE9' } },
    { cam: 'yakin:zeynep', y: ['happy', 'happy'], zeynep: { jest: 'gogus' } },
    { ...tel(s => { yaz(['Kahvesi güzel,', 'kızı tatlı...'], 9); yaz(['Yandaki NERMİN', "TUHAFİYE'de yumak"], s, 60, .4); if (s > 1.3) etiket('%20 İNDİRİM', 0, 270, 64, { bg: '#F4D05A', rot: -4 }); }), o: { renk: '#D3A045' } },
    { cam: 'dev:zeynep', y: ['angry', 'happy'], zeynep: { ...TE, jest: 'kaldir', irkil: .2 } },
    { cam: 'yakin:nermin', y: ['happy', 'angry'], nermin: { gozluk: 1, jest: 'omuz' } },
    { cam: 'yakin:zeynep', y: ['angry', 'happy'], zeynep: { jest: 'isaret' } },
    { cam: 'bel:nermin', y: ['happy', 'angry'], nermin: { gozluk: 1, holdR: E.telefon, jest: 'kaldir' } },
    { ...tel(s => { yaz(['...yumak yüzde yirmi', 'indirimde.'], 9); etiket(Math.round(10 * easeOut(seg(s, .4, 1.6))) + ' KİŞİ FAYDALI BULDU', 0, 160, 42, { bg: '#B9D99A' }); }), o: { renk: '#8FB08A' } },
    { cam: [[0, [540, 985, 1.1]], [.4, [400, 980, 1.3]], [1, [360, 960, 1.5]]], y: ['laugh', 'sad'], nermin: { gozluk: 1, holdR: E.telefon, jest: 'kaldir' }, zeynep: { jest: 'panik' }, ek: s => yildiz(5, 330, 690, s, 90) },
  ].map(c => c.ek ? { ...c, ust: c.ek } : c) });
})();
