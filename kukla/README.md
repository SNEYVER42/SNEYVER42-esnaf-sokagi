# Kukla motoru (Esnaf Sokağı, bölüm 91'den itibaren)
- `sahneler/bNN.js`: bölümün 12 çekimi (her replik bir çekim). `src/yonet.js` konuşma, jest, bakış, kamera, altyazı ve kapanışı kendisi yapar.
- `src/esnaf.js` + `src/kadro.js`: karakterler. `src/dukkan.js` + `src/setler.js`: mekânlar ve eşyalar (`E.*` elde tutulan, `SET.*` mekân).
- Üretmek için: `bolumler/bNN_*/bolum.json` + `ses/*.mp3` hazır olsun, `uret.txt` içine bölüm numaralarını yaz, main'e push et. Çıktı `final/`.
- Ön izleme: `npm i && ./onizle.sh 92` → `out/s92.jpg`. Titreme (jit/flicker) bilerek kapalı, açma.
