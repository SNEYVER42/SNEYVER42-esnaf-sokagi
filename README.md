# Esnaf Sokağı

Kâğıt-kesim animasyon dizisi (dikey 1440x2560). Render GitHub Actions'ta çalışır.

- `scripts/` — karakter, set ve render motoru
- `bolumler/<bolum>/bolum.json` — sahneler; `sesler.json` — ElevenLabs ses bağlantıları
- `final/` — çıkan videolar

Bir bölümün `bolum.json` ya da `sesler.json` dosyası push edilince render otomatik başlar. Elle: Actions > render > Run workflow.
