// EFEKT 0+0:kosu 0+1.1:cam 1+.15:pop 2+0:kagit 3+.25:cam 3+.8:cam 4+1.7:kagit 5+.08:pop 5+1.75:gum 6+.4:pop 6+.9:pop 6+1.4:pop 8+.2:yuru 10+.5:kagit 11+.3:pop
(() => {
  const HX = 850, HY = 1610, HU = 82, YU = 80, YY = 1660, R = REPLIK;
  const say = (kim, t, taban) => ({ face: taban, faceMix: yuz(kim, t) });
  const el = (t, a, b, f = 2.2) => { const s = sm(t); return a + b * Math.sin(s * f * TAU) * .5 + b * .5 * Math.sin(s * f * 1.7 * TAU + 1); };
  const kur = (lt, o) => { dekor(lt, o); };

  const adamDis = f => (X, Y) => adam(X, 1150, 46, { view: 'front', armL: [-14, 118], armR: [16, -112 + 7 * Math.sin(sm(T) * 26)], face: 'determined', look: [-.1, .9], holdL: not(0), ...f });
  bolum({ set: 'bakkal', son: ['hayri', 'yusuf'], yer: { yusuf: { x: 270, y: 1660, u: 80 }, hayri: { x: 850, y: 1610, u: 82, arka: 1 } }, s: [
    // A: Yusuf tepsiyle koşarak girer, fısıldar; pencerede adam belirir
    {tam: (t, lt) => {
      paperCam(lt, [[0, [540, 960, 1]], [1.2, [540, 960, 1.02]], [4.4, [545, 985, 1.13]]]);
      const adx = lerp(-330, -100, ease(seg(sm(lt), 1.3, 2.4)));
      kur(lt, { adam: lt > 1.2 ? { dx: adx, yaz: lt > 2.4, face: 'determined', look: [.2, .5], jit: .6 } : null });
      const hm = moods(lt, [[0, 'neutral'], [1.0, 'happy'], [2.9, 'surprised']]);
      hayri(HX, HY, HU, { ...hm, view: '3q', flip: true, look: lt < .8 ? [0, .8] : [.5, 0], armR: lt < .9 ? [46 + 5 * Math.sin(sm(lt) * 20), 40] : lerpA([46, 40], [30, 60], seg(sm(lt), .9, 1.3)), armL: [20, 60], lean: 3 });
      tezgah(); defter(700, 1196, 0, 38);
      const k = seg(lt, 0, 1.15), x = lerp(-260, 270, k), wk = k < 1 ? walkCycle(lt, { rate: 2.2, stride: 1.1, lift: .9, lean: 12 }) : {};
      const st = seg(sm(lt), 1.15, 1.5), isr = seg(sm(lt), 2.1, 2.5) * (1 - seg(sm(lt), 3.4, 3.7));
      yusuf(x, YY, YU, { view: '3q', ...wk, ...say('yusuf', t, 'scared'), lean: k < 1 ? 12 : lerp(12, 7, st), armR: [38, 42 + (k < 1 ? 4 * Math.sin(sm(lt) * 18) : 0)], holdR: tepsi, armL: k < 1 ? [-30, 20] : lerpA(lerpA([-30, 20], [70, 95], st), [-105, -20], isr), look: isr > .5 ? [-.8, -.3] : [.6, 0] });
      if (lt > 1.15 && lt < 1.7) toz(lt, 270, 1660, 40, 2);
      onplan();
    }},
    // B: Hayri yakın plan, irkilir
    {tam: (t, lt, d) => {
      paperCam(lt, [[0, [800, 1010, 1.5]], [.35, [790, 990, 1.75]], [d, [795, 985, 1.85]]]);
      kur(lt, { adam: { yaz: true, face: 'determined', look: [.2, .5], jit: .6 } });
      const tk = take(sm(lt), .15, 1), g = seg(sm(lt), 1.15, 1.45);
      hayri(HX, HY, HU, { view: '3q', flip: true, ...say('hayri', t, g > .5 ? 'scared' : 'surprised'), sq: tk.sq, dy: tk.dy * .3, armR: lerpA([95, 70], [118, 28 + el(t, 0, 10)], g), armL: lerpA([80, 80], [60, 100], g), look: [.7, 0], tilt: 4 * Math.sin(sm(lt) * 5) });
      tezgah(); defter(700, 1196, 0, 38);
      emote('!', 610, 800, 60, lt - .15); emote('!', 660, 760, 42, lt - .3);
    }},
    // C: pencereye yakın plan: adam yazıyor ve bize bakıyor
    {tam: (t, lt, d) => {
      paperCam(lt, [[0, [270, 760, 1.75]], [d, [255, 730, 2.05]]]);
      const bak = sm(lt) > 1.55;
      kur(lt, { yakin: 1, adam: { yaz: !bak, face: bak ? 'determined' : 'neutral', look: bak ? [.35, .25] : [-.1, .9], jit: .6, tilt: bak ? 5 : 0 } });
      const gir = backOut(seg(sm(lt), .1, .5));
      yusuf(lerp(620, 440, gir), 1995, YU, { view: '3q', flip: true, ...say('yusuf', t, 'scared'), lean: 10, armR: [20, 10], armL: [10, 5], look: bak ? [-.9, 0] : [.8, -.5] });
      trTear(t, seg(sm(lt), 0, .5), { seed: 5 });
    }},
    // D: konserveleri saklama telaşı
    {tam: (t, lt, d) => {
      paperCam(lt, [[0, [560, 1020, 1.08]], [d, [575, 1040, 1.17]]]);
      kur(lt, { bos: 1, adam: { dx: -105, yaz: true, face: 'determined', look: [.2, .5], jit: .6 } });
      const s = sm(lt), git = Math.sin(s * 5.2), kx = HX - 20 + 60 * git, yon = Math.cos(s * 5.2) > 0;
      hayri(kx, HY, HU, { view: '3q', flip: !yon, ...say('hayri', t, 'scared'), ...pick(walkCycle(lt, { rate: 2.6, stride: .6, lift: .5 }), ['footL', 'footR', 'dy']), lean: 8, armR: [34, 92 + 10 * git], armL: [20, 100 - 10 * git], holdR: (x, y, a, u) => { konserve(x, y - .9 * u, 8 * git, .92 * u, 2); konserve(x + .1 * u, y - 2.7 * u, -10 * git, .92 * u, 3); konserve(x - .1 * u, y - 4.5 * u, 14 * git, .92 * u, 4); }, look: [.5, 0] });
      toz(lt, kx - 40, 980, 60, 4); tezgah(); toz(lt + .4, 640, 1190, 46, 9);
      yusuf(215, YY, YU, { view: '3q', ...say('yusuf', t, 'surprised'), armR: [40, 125], armL: [30, 130], lean: 4, sq: .1 * Math.abs(git), look: [git * .8, 0] });
      onplan();
    }},
    // E: Yusuf pencereyi gösterir, adam sayfa çevirir
    {tam: (t, lt, d) => {
      paperCam(lt, [[0, [350, 930, 1.45]], [1.5, [350, 900, 1.5]], [2.1, [325, 830, 1.72]], [d, [325, 825, 1.76]]]);
      const p = seg(sm(lt), 1.7, 2.3);
      kur(lt, { bos: 1, yakin: 1, adam: { yaz: p === 0 || p === 1, sayfa: p, face: 'determined', look: [.2, .6], jit: .6, armR: p > 0 && p < 1 ? [30, -150] : undefined } });
      const g = seg(sm(lt), .3, .6);
      yusuf(600, YY + 40, YU, { view: '3q', flip: true, ...say('yusuf', t, 'surprised'), armR: lerpA([20, 20], [108, 14 + el(t, 0, 8, 1.6)], g), armL: [30, 80], lean: 6, look: [.8, -.6] });
      trSlide(t, seg(sm(lt), 0, .42), { dir: 'right' });
    }},
    // F: Hayri tezgâhın arkasından yalnız gözleriyle bakar; adamın gölgesi düşer
    {tam: (t, lt, d) => {
      paperCam(lt, [[0, [780, 1090, 1.45]], [d, [780, 1080, 1.75]]]);
      kur(lt, { bos: 1, adam: null });
      const cik = backOut(seg(sm(lt), .05, .4)), son = seg(sm(lt), 1.75, 2.2), hy = lerp(2250, 1870, cik) + son * 130;
      G.save(); G.beginPath(); G.rect(-500, -500, 2200, 1780); G.clip();
      const j = hayri(HX - 60, hy, HU, { view: '3q', flip: true, ...say('hayri', t, 'scared'), armR: [6, 6], armL: [6, 6], look: [.8 * Math.sin(sm(lt) * 4), -.1], seed: 1 });
      konserve(j.top[0], j.top[1] - 50, 6 * Math.sin(sm(lt) * 7), 62, 2); G.restore();
      tezgah();
      if (son > 0) {   // tek parça gölge: şapka + baş + gövde
        const x = lerp(250, 700, easeOut(son)), p = new Path2D(); p.ellipse(x, 800, 225, 32, 0, 0, TAU); p.closePath(); p.roundRect(x - 125, 660, 250, 140, 44); p.ellipse(x, 910, 128, 145, 0, 0, TAU); p.closePath(); p.roundRect(x - 260, 1030, 520, 900, 110);
        G.save(); G.globalAlpha = .42 * son; G.fillStyle = '#1B120C'; G.fill(p); G.restore();
      }
    }},

    { kim: ['yusuf'], cam: [[0, [300, 800, 1.45]], [1, [275, 760, 1.62]]], o: { disari: adamDis() }, y: ['scared'], yusuf: { x: 560, y: 1880, flip: true, jest: 'fisilti', look: [.7, -.4] }, ust: s => ['7', '12', '450', '38'].forEach((n, i) => balon(n, 150 + (i % 2) * 190, 470 + i * 70 - 14 * s, 50, i % 2 ? '#F4D05A' : '#FAF6EC', pop(s, .4 + i * .4))) },
    { kim: ['hayri'], cam: 'yakin:hayri', y: ['scared'], hayri: { jest: 'panik', look: [.2, .6] }, ust: (s, d, t, H) => emote('!', 610, 800, 60, s - .3) },
    { kim: ['yusuf', 'hayri', 'adam'], cam: 'genel', y: ['scared', 'surprised'], hayri: { x: 900 }, yusuf: { x: 520, jest: 'fisilti', flip: false }, adam: s => ({ x: 130, y: 1690, u: 82, fon: 1, flip: false, face: 'determined', yuru: [0, 1.5, -260, 130, 1.4] }) },
    { kim: ['hayri', 'adam'], cam: 'bel:hayri', o: { disari: null }, y: ['happy', 'determined'], hayri: { jest: 'ver' }, adam: { x: 250, y: 1690, u: 82, jest: 'bos' }, ust: () => emote('!', 1010, 780, 44, 1) },
    { kim: ['yusuf', 'hayri', 'adam'], cam: [[0, [470, 1000, 1.15]], [.4, [450, 1010, 1.3]], [1, [440, 1010, 1.5]]], y: ['surprised', 'surprised'], hayri: { irkil: .9, jest: 'sok' }, yusuf: { x: 90, y: 1700, flip: false, jest: 'sok' }, adam: s => ({ x: 380, y: 1690, u: 82, fon: 1, flip: false, face: 'happy', jest: 'ver', holdR: E.zarf(s > .7) }) },
    { kim: ['hayri', 'yusuf', 'adam'], cam: 'bel:hayri', y: ['determined', 'surprised'], hayri: { jest: 'kaldir', holdR: E.zarf(1), look: [.8, .1] }, yusuf: { x: 150, y: 1700 }, adam: { x: 400, y: 1690, u: 82, fon: 1, flip: false, face: 'shy', jest: 'bos' } },
  ] });
  function lerpA(a, b, k) { return a.map((v, i) => lerp(v, b[i], ease(k))); }
  function pick(o, ks) { return Object.fromEntries(ks.map(k => [k, o[k]])); }
})();
