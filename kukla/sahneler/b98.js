// EFEKT 0+0:kosu 0+.9:cam 1+.2:pop 4+.3:cam 4+1:cam 4+1.7:cam 6+.2:pop 7+.4:cam 8+0:yuru 9+.4:pop 9+1:pop 9+1.6:pop 11+.5:cam 11+3:pop
(() => {
  const yig = s => { let n = 0; for (let r = 0; r < 8; r++) for (let i = 0; i < 10 - r; i++) { if (n++ > s * 26) return; cay(540 + (i - (9 - r) / 2) * 98, 1500 - r * 104, 1.28, (i + r * 3) % 9, 0); } };
  bolum({ set: 'ocak', son: ['yusuf', 'hayri'], yer: { yusuf: { x: 290, y: 1670, u: 80 }, hayri: { x: 760, y: 1680, u: 82 } }, s: [
    { cam: 'genel', y: ['angry', 'happy'], yusuf: { yuru: [0, .8, -230, 300], jest: 'panik' }, hayri: { holdR: E.cay, jest: 'tut' }, ust: s => { const p = seg(s, .75, 1.25); if (s > .7) { G.save(); G.translate(lerp(420, 500, p), lerp(1000, 1700, easeIn(p))); G.rotate((p < 1 ? 160 * p : -4) * D2R); piece(SH.ellipse(170, 26), { col: '#C9A24A', mat: 'card', depth: 1.4, seed: 2700 }); G.restore(); } } },
    { cam: 'yakin:hayri', y: ['surprised', 'neutral'], hayri: { irkil: .2, jest: 'gogus' } },
    { cam: 'yakin:yusuf', y: ['shy', 'neutral'], yusuf: { jest: 'omuz' } },
    { cam: 'bel:hayri', y: ['sad', 'sad'], hayri: { jest: 'dur' } },
    { kim: ['yusuf'], cam: [[0, [540, 1120, 1.25]], [1, [540, 985, 1.02]]], y: ['sad'], yusuf: { x: 540, y: 1830, u: 80, flip: false, jest: 'omuz' }, once: s => yig(s) },
    { cam: 'bel:hayri', y: ['happy', 'sad'], hayri: { jest: 'gogus' } },
    { cam: 'dev:yusuf', y: ['surprised', 'happy'], yusuf: { irkil: .2, jest: 'sok' } },
    { cam: [[0, [520, 1010, 1.1]], [1, [600, 1000, 1.35]]], y: ['determined', 'surprised'], hayri: s => ({ x: 700, holdR: s > .4 ? E.tepsi(3) : null, jest: 'kaldir' }), yusuf: s => ({ holdR: s > .4 ? null : E.tepsi(3), jest: 'ver' }) },
    { set: 'sokak', o: { dukkan: 'cay' }, cam: [[0, [480, 1080, 1.15]], [1, [600, 1080, 1.25]]], y: ['surprised', 'scared'], hayri: (s, d) => ({ yuru: [0, d + .3, 560, 760, 1.1], adim: .35, x: 700, flip: false, lean: 14, armR: [60, 34], holdR: E.tepsi(3), geri: 0 }), yusuf: (s, d) => ({ yuru: [0, d + .3, 160, 360, 1.3], adim: .4, flip: false }) },
    { set: 'sokak', o: { dukkan: 'hayri' }, kim: ['m1', 'm4', 'hayri', 'm3'], cam: [[0, [540, 1110, 1.2]], [1, [540, 1080, 1.4]]], y: ['scared', 'happy'], hayri: s => ({ x: 560, y: 1690, holdR: E.tepsi(1), armR: [60, 34], look: [.9 * Math.sin(s * 4), -.2], flip: false }), m1: { x: 130, y: 1660, u: 74, flip: false, face: 'laugh', jest: 'isaret' }, m4: { x: 330, y: 1640, u: 74, flip: false, face: 'happy', jest: 'dur' }, m3: { x: 960, y: 1660, u: 74, flip: true, face: 'laugh', jest: 'salla' }, ust: s => [['ŞEKER VAR MI?', 330, 660], ['ÇAY AÇIK OLSUN', 740, 570], ['NASILSIN?', 770, 730]].forEach(([m, x, y], i) => balon(m, x, y, 36, ['#FAF6EC', '#F4D05A', '#F4A7B6'][i], pop(s, .35 + i * .6))) },
    { set: 'sokak', o: { dukkan: 'cay' }, cam: [[0, [520, 1060, 1.12]], [1, [520, 1040, 1.26]]], y: ['happy', 'sad'], yusuf: { x: 330, holdR: E.cay, jest: 'kaldir', lean: -5 }, hayri: { x: 880, holdR: E.tepsi(1), armR: [50, 20], lean: 18 } },
    { cam: [[0, [540, 1040, 1.15]], [1, [560, 1060, 1.4]]], y: ['sad', 'surprised'], hayri: (s, d) => ({ x: 760, lean: lerp(8, 36, ease(seg(s, d * .72, d * .8))), armL: [-58, 96], armR: [64, 30], holdR: E.tepsi(2), look: [.6, -.4] }), yusuf: (s, d) => ({ face: s > d * .78 ? 'laugh' : 'happy', jest: 'gogus' }) },
  ] });
})();
