// Hayri Bakkal: dükkân dekoru ve eşyalar. Dünya 1080x1920, zemin çizgisi y=1480.
const TX = (s, x, y, size, col, o = {}) => { G.save(); G.translate(x, y); if (o.rot) G.rotate(o.rot * D2R); G.font = `${o.w || 900} ${size}px "Mont"`; G.textAlign = 'center'; G.textBaseline = 'middle'; G.fillStyle = col; G.fillText(s, 0, 0); G.restore(); };
const P0 = (sh, o) => piece(sh, { jit: 0, ...o });
const KAV = ['#D6402F', '#E7B23A', '#5E9A3E', '#7A4A84', '#3E7EC2', '#E8603C', '#2C9A93'];
function kavanoz(x, y, i, w = 58, h = 92) {
  const c = KAV[i % KAV.length];
  P0(SH.round(w, h, 14), { x, y: y - h / 2, col: c, depth: .9, seed: 600 + i }); P0(SH.round(w * .86, h * .2, 5), { x, y: y - h - 2, col: '#F3E7CF', depth: .5, seed: 640 + i }); P0(SH.rect(w * .72, h * .34), { x, y: y - h * .45, col: '#F6EFDC', depth: .3, seed: 680 + i });
}
function konserve(x, y, ang, s, i = 0) {   // tozlu konserve; (x, y) = tutulan orta nokta
  G.save(); G.translate(x, y); G.rotate(ang * D2R);
  piece(SH.round(1.5 * s, 2 * s, .2 * s), { col: '#B9B4AA', mat: 'card', depth: 1.2, seed: 710 + i }); piece(SH.rect(1.5 * s, 1.15 * s), { col: KAV[(i * 2) % 7], depth: .3, seed: 715 + i }); piece(SH.circle(.36 * s), { col: '#F3E7CF', depth: .3, seed: 720 + i });
  piece(SH.ellipse(.74 * s, .16 * s), { y: -.95 * s, col: '#DAD5CB', mat: 'card', depth: .3, seed: 725 + i }); G.restore();
}
function toz(lt, x, y, s, seed = 1) { for (let i = 0; i < 6; i++) { const p = frac(sm(lt) * .9 + hash(i + seed)); piece(SH.blob((.35 + .5 * p) * s, 7, .2, i + 3), { x: x + (hash(i * 3.1 + seed) - .5) * 3.4 * s, y: y - p * 2.4 * s, col: '#E6DCC6', mat: 'tissue', depth: .4, alpha: (1 - p) * .9, seed: 730 + i, jit: 1.5 }); } }
function defter(x, y, ang, s) { G.save(); G.translate(x, y); G.rotate(ang * D2R); P0(SH.rect(4.4 * s, .62 * s), { col: '#F6EFDC', depth: .8, seed: 740 }); P0(SH.rect(4.7 * s, .24 * s), { y: -.36 * s, col: '#8E2B33', mat: 'card', depth: .8, seed: 741 }); P0(SH.rect(4.7 * s, .24 * s), { y: .36 * s, col: '#8E2B33', mat: 'card', depth: .6, seed: 742 }); G.restore(); }
function not(k = 0) {   // not defteri; k: çevrilen sayfa 0..1
  return (x, y, a, u) => { G.save(); G.translate(x + .5 * u, y - .3 * u); G.rotate(-8 * D2R);
    piece(SH.round(1.9 * u, 2.4 * u, .1 * u), { col: '#22262E', mat: 'card', depth: 1, seed: 750 }); piece(SH.rect(1.65 * u, 2.1 * u), { y: .06 * u, col: '#FBF7EA', depth: .3, seed: 751 });
    for (let i = 0; i < 5; i++) piece(SH.rect((1.2 - .3 * hash(i)) * u, .09 * u), { x: -.1 * u, y: (-.62 + i * .33) * u, col: '#5C6A86', depth: 0, edge: false, seed: 752 + i });
    if (k > 0 && k < 1) { const c = Math.cos(k * Math.PI); piece(SH.rect(1.65 * u, 2.1 * u), { y: (-1 + c) * 1.0 * u + .06 * u, sy: Math.max(.05, Math.abs(c)), sx: 1, col: '#FFFDF4', depth: 2, seed: 760 }); }
    G.restore(); };
}
function tepsi(x, y, a, u) { piece(SH.ellipse(2.3 * u, .36 * u), { x, y: y - .1 * u, col: '#C9A24A', mat: 'card', depth: 1.4, seed: 770 });
  [-1.2, 0, 1.2].forEach((d, i) => { piece(SH.smooth([[-.4 * u, -1.3 * u, 1], [.4 * u, -1.3 * u, 1], [.24 * u, -.75 * u], [.36 * u, -.2 * u, 1], [-.36 * u, -.2 * u, 1], [-.24 * u, -.75 * u]]), { x: x + d * u, y: y - .1 * u, col: '#B8461F', depth: .8, seed: 772 + i }); piece(SH.ellipse(.4 * u, .1 * u), { x: x + d * u, y: y - 1.4 * u, col: '#F6EFDC', depth: .2, seed: 776 + i }); }); }

const CAM_X = 250, CAM_Y = 660, CAM_W = 390, CAM_H = 520;
// dekor(lt, { adam: opts|null, tezgah: false → tezgâhı çizme (önünde/arkasında oyuncu varsa sonra tezgah() çağrılır) })
function dekor(lt, o = {}) {
  backdrop('#E9C98A', { to: 'rgba(120,70,20,.18)' });
  // duvar kâğıdı şeritleri
  for (let i = -3; i < 14; i++) P0(SH.rect(26, 1500), { x: i * 110 + 30, y: 560, col: '#E3BE79', depth: .12, seed: 800 + i, edge: false });
  // pencere dışı: sokak
  G.save(); G.beginPath(); G.rect(CAM_X - CAM_W / 2, CAM_Y - CAM_H / 2, CAM_W, CAM_H); G.clip();
  layer(.8, () => { P0(SH.rect(900, 900), { x: CAM_X, y: CAM_Y, col: '#A9D3E6', depth: 0, seed: 810 }); P0(SH.rect(210, 700), { x: CAM_X - 150, y: CAM_Y + 60, col: '#D98B6A', depth: 1, seed: 811 }); P0(SH.rect(240, 620), { x: CAM_X + 130, y: CAM_Y + 130, col: '#8FB08A', depth: 1.2, seed: 812 });
    [[-190, -120], [-110, -120], [80, -40], [170, -40], [-190, 20], [-110, 20]].forEach(([x, y], i) => P0(SH.rect(46, 66), { x: CAM_X + x, y: CAM_Y + y, col: '#F6E382', depth: .5, seed: 813 + i })); P0(SH.cloud(150, 60, 3), { x: CAM_X + 60, y: CAM_Y - 170, col: '#FAF6EC', depth: 1, seed: 820 }); });
  if (o.adam) adam(CAM_X + (o.adam.dx || 0), 1150, 46, { view: 'front', armL: [-14, 118], armR: [16, -112 + (o.adam.yaz ? 7 * Math.sin(sm(lt) * 26) : 0)], ...o.adam, holdL: not(o.adam.sayfa || 0) });
  G.restore();
  const cc = '#7A4A2E', cw = CAM_W, ch = CAM_H;
  [[0, -ch / 2, cw + 50, 30], [0, ch / 2, cw + 90, 38], [-cw / 2, 0, 28, ch], [cw / 2, 0, 28, ch]].forEach(([x, y, w, h], i) => P0(SH.rect(w, h), { x: CAM_X + x, y: CAM_Y + y, col: cc, depth: 1.3, seed: 830 + i }));
  if (!o.yakin) { P0(SH.rect(12, ch), { x: CAM_X, y: CAM_Y, col: cc, depth: .9, seed: 835 }); P0(SH.rect(cw, 12), { x: CAM_X, y: CAM_Y - 60, col: cc, depth: .9, seed: 836 }); }
  // perde
  [-1, 1].forEach((d, i) => P0(SH.smooth([[-60, 0, 1], [60, 0, 1], [38, 190], [58, 380, 1], [-10, 390], [-58, 370, 1], [-46, 190]]), { x: CAM_X + d * (cw / 2 - 18), y: CAM_Y - ch / 2 - 6, sx: d, rot: d * 2 + sway('perde' + i, .8, .3), col: '#C8553D', mat: 'felt', depth: 1.4, seed: 838 + i }));
  // tabela
  P0(SH.round(620, 124, 16), { x: 640, y: 262, col: '#5A3322', mat: 'card', depth: 1.8, seed: 840 }); P0(SH.round(584, 92, 10), { x: 640, y: 262, col: '#6B4430', depth: .3, seed: 841 }); TX('HAYRİ BAKKAL', 640, 266, 62, '#F4D05A');
  // raflar
  [560, 750, 940].forEach((y, r) => { P0(SH.rect(590, 24), { x: 800, y: y + 12, col: '#7A4A2E', depth: 1.5, seed: 850 + r }); for (let i = 0; i < 7; i++) if (!(o.bos && r === 2 && i > 1 && i < 5)) (r === 2 && i > 1 && i < 5) ? konserve(560 + i * 80, y - 46, 0, 45, i) : kavanoz(560 + i * 80, y, i + r * 3, 58, 84 + 20 * hash(i + r * 9)); });
  // lambri + zemin
  P0(SH.rect(2600, 440), { x: 540, y: 1270, col: '#6E9A62', depth: 1, seed: 860 }); for (let i = -4; i < 15; i++) P0(SH.rect(8, 420), { x: i * 98, y: 1272, col: '#5F8A54', depth: .1, seed: 861, edge: false }); P0(SH.rect(2600, 26), { x: 540, y: 1052, col: '#7A4A2E', depth: 1.2, seed: 862 });
  P0(SH.rect(2600, 700), { x: 540, y: 1820, col: '#B07E50', mat: 'wood', depth: .8, seed: 865 });
  for (let i = 0; i < 4; i++) P0(SH.rect(2600, 5), { x: 540, y: 1530 + i * i * 34 + i * 40, col: '#8A5C38', depth: .1, seed: 866, edge: false });
}
function tezgah() {
  P0(SH.rect(640, 430), { x: 850, y: 1465, col: '#3F7A4C', mat: 'card', depth: 2, seed: 870 }); [640, 850, 1060].forEach((x, i) => P0(SH.round(170, 300, 14), { x, y: 1475, col: '#4F8C5C', depth: .5, seed: 871 + i }));
  P0(SH.rect(690, 46), { x: 850, y: 1240, col: '#8A5636', mat: 'wood', depth: 2, seed: 875 });
  // terazi
  P0(SH.round(120, 26, 8), { x: 975, y: 1204, col: '#8E2B33', depth: 1, seed: 880 }); P0(SH.rect(16, 120), { x: 975, y: 1140, col: '#C9A24A', mat: 'card', depth: .8, seed: 881 }); const a = sway('ter', 4, .4);
  G.save(); G.translate(975, 1082); G.rotate(a * D2R); P0(SH.round(190, 14, 6), { col: '#C9A24A', mat: 'card', depth: 1, seed: 882 }); [-85, 85].forEach((x, i) => { G.save(); G.translate(x, 0); G.rotate(-a * D2R); thread([[0, 0], [-28, 50]]); thread([[0, 0], [28, 50]]); P0(SH.ellipse(40, 10), { y: 54, col: '#D9B45A', mat: 'card', depth: 1, seed: 884 + i }); G.restore(); }); brad(0, 0, 9); G.restore();
}
function onplan() {   // kameraya yakın katman: portakal kasası + sarkan sarımsak
  layer(1.35, () => {
    [[-40, 0], [40, -8], [120, 2], [0, -58], [80, -62], [40, -110]].forEach(([x, y], i) => P0(SH.circle(44), { x: 40 + x, y: 1770 + y, col: i % 2 ? '#EF8733' : '#F5A043', depth: 1.2, seed: 890 + i }));
    P0(SH.rect(330, 130), { x: 70, y: 1850, col: '#C39767', mat: 'kraft', depth: 2.4, seed: 896 }); P0(SH.rect(330, 14), { x: 70, y: 1820, col: '#9C7446', mat: 'kraft', depth: .4, seed: 897 });
    const s = sway('sar', 14, .25); thread([[1000, -40], [1000 + s, 250]], { col: '#8A6A44', w: 6 }); for (let i = 0; i < 6; i++) P0(SH.drop(30), { x: 1000 + s * (.4 + i * .1) + (i % 2 ? 24 : -24), y: 110 + i * 38, rot: i % 2 ? -35 : 35, col: '#F6EFE2', depth: 1.3, seed: 900 + i });
  });
}
