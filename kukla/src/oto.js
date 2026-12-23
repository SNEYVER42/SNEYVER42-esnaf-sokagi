// Otomatik yönetmen: BOLUM.sahne (set, oyuncular, ifade, metin) → 12+ çekim. oto(gag): { o, dukkan, hava, son, otur, 3: {çekim üstüne yazılanlar} }
function oto(g = {}) {
  const S = BOLUM.sahne, SAHIP = { bakkal: 'hayri', tuhafiye: 'nermin', kahveci: 'zeynep', ocak: 'yusuf' }, KISI = ['hayri', 'yusuf', 'cemil', 'nermin', 'zeynep'], N = S.length;
  const oturus = { hayri: { x: 330, y: 1650, u: 82, footL: [1.5, -.75], footR: [1.8, -.75] }, nermin: { x: 330, y: 1703, u: 82, footL: [1.3, -.5], footR: [1.6, -.5] } }, OT = { x: 330, y: 1775, u: 80, footL: [1.5, -1.44], footR: [1.75, -1.44] };
  const yuzler = { mutlu: ['happy', 'happy', 'laugh'], saskin: ['surprised', 'scared', 'surprised'], normal: ['neutral', 'determined', 'happy'], kizgin: ['angry'], uzgun: ['sad'] };
  const cekim = (x, i) => {
    const set = x.set.startsWith('sokak') ? 'sokak' : x.set === 'cay_ocagi' ? 'ocak' : x.set, kim = KISI.filter(k => x.ids.includes(k)), sahip = SAHIP[set], kon = REPLIK[i].kim, m = x.m, r = q => hash(BOLUM.no * 3.1 + i * 7.3 + q), son = i === N - 1, yeni = !i || S[i - 1].set !== x.set;
    const c = { set, kim: x.ids.filter(k => kim.includes(k)), o: { ...(x.set === 'sokak_aksam' ? { aksam: 1 } : {}), dukkan: g.dukkan, ...g.o } }, on = c.kim.filter(k => k !== sahip), n = on.length;
    const soru = m.endsWith('?'), un = m.includes('!'), v = KISI.includes(kon) ? yuzler[x.y[kon]] || yuzler.normal : yuzler.normal;
    c.y = [un ? (x.y[kon] === 'saskin' ? 'surprised' : r(1) < .75 ? 'happy' : 'surprised') : soru ? (r(1) < .6 ? 'surprised' : 'neutral') : son ? 'happy' : v[Math.floor(r(2) * v.length)], son || un ? 'surprised' : ['neutral', 'happy', 'surprised', 'neutral'][Math.floor(r(3) * 4)]];
    c.kim.forEach(k => { const j = on.indexOf(k), h = c[k] = { u: k === 'hayri' || k === 'nermin' ? 82 : 80 };
      if (k === sahip) Object.assign(h, { x: 850, y: 1610, arka: 1 });
      else if (set === 'berber' && k === 'cemil') Object.assign(h, { x: 790, y: 1680 });
      else if (n > 3) Object.assign(h, { x: 110 + j * 860 / (n - 1), y: 1660 + (j % 2) * 50, u: h.u * .84 });
      else if (sahip && c.kim.includes(sahip)) Object.assign(h, { x: n > 1 ? 120 + j * 340 : 285, y: 1660 + j * 20 });
      else if (set === 'berber') Object.assign(h, { x: 330 - j * 230, y: 1680 });
      else Object.assign(h, { x: n === 1 ? 480 : n === 2 ? 290 + j * 490 : 190 + j * 340, y: 1670 + (j % 2) * 15 });
      if (g.otur && g.otur[0] === k && i >= g.otur[1] && i <= (g.otur[2] ?? 99) && set === 'berber') Object.assign(h, oturus[k] || OT, { flip: false, jest: 'bos', otur: 1 }); });
    const h = c[kon]; if (h && !h.otur) {   // jest: söze göre
      h.jest = un ? ['panik', 'sok', 'isaret', 'dur'][Math.floor(r(4) * 4)] : soru ? ['dusun', 'dur', 'omuz'][Math.floor(r(4) * 3)] : ['anlat', 'gogus', 'dur', 'omuz', 'kaldir'][Math.floor(r(4) * 5)];
      if (un && r(5) < .5) h.irkil = .15;
      if (/defter|borc|veresiye/i.test(m) && kon === 'hayri') { h.holdR = E.defter; h.jest = 'kaldir'; } else if (/makas|kes|tıraş/i.test(m) && kon === 'cemil') { h.holdR = E.makas(0); h.jest = 'kaldir'; } else if (/(^|\s)çay/i.test(m) && kon === 'yusuf') { h.holdR = E.tepsi(2); h.jest = 'tut'; } else if (/kahve|latte/i.test(m) && kon === 'zeynep' && !soru) { h.holdR = E.fincan; h.jest = 'kaldir'; } else if (/(^|\s)(uygulama|telefon|yorum|video)/i.test(m)) { h.holdR = E.telefon; h.jest = 'kaldir'; } else if (/(^|\s)(lira|para)(\s|[.,!]|$)/i.test(m) && !soru && r(6) < .5) { h.holdR = E.para; h.jest = 'kaldir'; }
      if (!i && kon !== sahip && !(set === 'berber' && kon === 'cemil')) h.yuru = [0, .85, h.x < 540 ? -240 : 1320, h.x]; }
    const w = m.split(' ').length; c.cam = !i || yeni ? 'genel' : son ? [[0, [540, 985, 1.1]], [.4, [lerp(540, h ? h.x : 540, .6), 985, 1.28]], [1, [lerp(540, h ? h.x : 540, .8), 975, 1.45]]] : n > 3 ? (i % 2 ? 'yakin' : 'genel') : i in BOLUM.kart ? 'genel' : un && w < 6 ? 'dev' : i % 4 === 0 ? 'genel' : i % 2 ? 'yakin' : 'bel';
    if (x.ids.includes('pasa') && !((g[i] && g[i].kedisiz) || (g.hep || {}).kedisiz)) c.kedi = set === 'sokak' ? [540, 1760, 58] : set === 'berber' ? [340, 1398, 58] : [610, 1220, 54];
    return c;
  };
  const al2 = (f, ...p) => typeof f === 'function' ? f(...p) : f;
  const bir = (c, q, i) => { const r = { ...c }; for (const [k, v] of Object.entries(q)) r[k] = KISI.includes(k) && c[k] ? (typeof v === 'function' || typeof c[k] === 'function' ? (s, d, t) => ({ ...al2(c[k], s, d, t), ...al2(v, s, d, t) }) : { ...c[k], ...v }) : k === 'o' && typeof v === 'object' ? { ...c.o, ...v } : v; if (r.set === 'duz') for (const k of ['kedi', 'arka', 'once', 'orta']) if (!q[k]) delete r[k]; if (q.kim) q.kim.forEach(k => { if (!r[k]) r[k] = { x: 480, y: 1670, u: 80 }; }); return r; };
  const s = S.map((x, i) => { const c = bir(bir(cekim(x, i), g.hep || {}, i), g[i] || {}, i), oturan = c.kim.find(k => { const h = typeof c[k] === 'function' ? c[k](0, 1, 0) : c[k]; return h && h.otur; });
    const berber = c.set === 'berber', a = c.arka, u = c.ust; return { ...c, arka: (...p) => { if (berber && !c.koltuksuz) koltuk(330, 1660, 0); if (a) a(...p); if (g.arka && c.set !== 'duz') g.arka(...p, i); },
      ust: (...p) => { if (berber && oturan) { if (!c.onluksuz && !g.onluksuz) onluk(340, oturan === 'hayri' ? 1022 : 1008, 80); koltuk(330, 1660, 1); } if (c.kedi) pasa(...c.kedi, typeof c.kediO === 'function' ? c.kediO(...p) : c.kediO || {}); if (u) u(...p); if (g.ust && c.set !== 'duz') g.ust(...p, i); if (g.hava && c.set === 'sokak') EY[g.hava](); } }; });
  const ilk = S[0].ids.filter(k => KISI.includes(k)); Object.assign(BOLUM.kart, g.kart || {});
  bolum({ set: 'sokak', yer: Object.fromEntries(KISI.map(k => [k, { x: 480, y: 1670, u: 80 }])), son: g.son || ilk.slice(0, 2), s });
}
