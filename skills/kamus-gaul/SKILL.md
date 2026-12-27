---
name: kamus-gaul
description: >-
  Ngecek kata gaul, slang, dan prokem Indonesia sebelum dipakai nulis: artinya apa, cara makainya gimana, kedengeran umur berapa, dan masih hidup atau udah basi per 2026. Bisa juga nyari padanan gaul dari kata biasa, ngecek slang di sebuah draf, dan nambahin kata baru yang belum kecatat. Pakai skill ini kalau user nanya "arti kata X apa", "X masih dipake nggak sih", "bahasa gaulnya X apa", "slang yang lagi rame sekarang", "kata ini cringe nggak", atau waktu lagi nulis teks santai dan ragu sama satu kata. Use when checking whether an Indonesian slang word is current, what it means, or how to use it naturally.
license: MIT
compatibility: Python 3.8+ buat skrip pencari. Cek kata yang terlalu baru butuh akses web.
metadata:
  version: "1.0.0"
---

# Kamus gaul

Kebanyakan tulisan santai orang Indonesia nggak ada kata memenya sama sekali. Dari 23 ribu teks asli tahun 2026, yang ada kurang dari 1%. Jadi kerjaan kamus ini lebih sering bilang "nggak usah dipakai" daripada ngasih kata.

## Cari

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/kamus.py" cari gercep salting
python3 "${CLAUDE_SKILL_DIR}/scripts/kamus.py" padanan minder
python3 "${CLAUDE_SKILL_DIR}/scripts/kamus.py" teks draf.txt
python3 "${CLAUDE_SKILL_DIR}/scripts/kamus.py" daftar --status musiman
```

Nggak bisa jalanin skrip? Cari langsung di `scripts/kamus.jsonl`, satu kata per baris.

| Status | Artinya |
|---|---|
| awet | aman kapan aja |
| aktif | lagi dipakai, cek setahun sekali |
| musiman | dari meme, umurnya hitungan bulan |
| memudar | mulai kedengeran tua |
| terbatas | cuma jalan di kalangan atau daerah tertentu |
| basi | puncaknya udah lewat |

## Jawabnya gimana

User nanya arti atau cara pakai: arti satu kalimat, satu contoh yang wajar, siapa yang biasa ngomong gitu, dan masih aman atau nggak. Nggak usah sejarah panjang kecuali ditanya. Ada jebakannya (artinya kebalik di konteks lain, kasar di daerah tertentu)? Bilang.

User minta slang yang lagi rame: kasih yang awet duluan, baru dua-tiga yang jalan sekarang plus tanggal ceknya. Jangan kasih daftar dua puluh kata.

## Kata yang nggak ada di kamus atau udah lama nggak dicek

Pengetahuan kamu soal slang selalu ketinggalan, jadi jangan nebak arti kata yang nggak kecatat.

1. Cari `arti kata [X] bahasa gaul`, terus `[X] viral [tahun ini]`.
2. Lihat tanggalnya. Puncaknya = bulan yang paling banyak artikelnya. Artikel penjelas biasanya telat, jadi begitu media nulis "apa itu X", hitungan mundurnya udah jalan.
3. Butuh dua sumber yang nggak saling nyalin. Listicle "bahasa gaul terbaru" sering jiplakan: 88 dari 101 isi satu daftar 2025 sama persis dan seurut dengan daftar media lain setahun sebelumnya.
4. Nggak ketemu? Bilang nggak ketemu. Saranin kata awet yang artinya sama.

| Lahirnya | Umur amannya dari puncak |
|---|---|
| satu video, lagu, atau tokoh | 3 bulan |
| pola yang bisa diisi ulang (orang have, ...core) | 6 bulan |
| kata baru yang ngisi arti baru dan bisa diimbuhin (plenger, nyawit) | 12 bulan |
| udah lebih dari 3 tahun dan punya imbuhan sendiri (dighosting) | cek setahun sekali |

## Nambahin kata

Kalau user minta kamusnya dilengkapin, tambah satu baris di `scripts/kamus.jsonl`:

```json
{"bentuk": "plenger", "varian": [], "arti": "ngaco, linglung", "kelas": "adjektiva", "asal": "", "era": "2026", "status": "aktif", "tempat": "medsos", "wilayah": "nasional", "kasar": false, "contoh": "cs nya plenger, nanya paket malah dikirimin link cara daftar", "jebakan": "", "sumber": ["https://..."]}
```

Contohnya bikin sendiri, jangan salin tweet orang. Plugin yang di-update bakal nimpa berkas ini, jadi buat perubahan permanen arahin user ke repo.

## Batasnya

- Kata yang bertanda kasar jangan dipakai atau ditawarin duluan.
- Jangan nyiptain kata prokem baru. Sisipan -ok- (bokap, nyokap) dan kata kebalik (sabi, woles) kosakatanya udah tetap.
- Kata daerah ada di `logat.md` punya skill `nulis-kayak-orang-indo`. Cara nulisnya juga di situ, kamus ini cuma buat kata.
