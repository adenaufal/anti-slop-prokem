---
name: tiru-gaya-nulis
description: >-
  Ngukur gaya nulis seseorang dari 3 sampai 10 contoh tulisan Bahasa Indonesianya sendiri (chat, caption, tweet, blog) jadi profil yang bisa dipakai ulang, terus nulis atau nyunting ngikutin profil itu. Pakai skill ini kalau user bilang "tiru gaya gue", "biar kayak gue yang nulis", "pakai gaya tulisanku", "pelajarin cara nulisku", "simpan gaya nulis gue", atau nempel beberapa tulisannya sendiri sebelum minta dibikinin teks. Use when the user shares their own Indonesian writing samples and wants new text in their voice. Cuma buat tulisan milik user sendiri atau yang orangnya udah ngasih izin.
license: MIT
compatibility: Python 3.8+ buat skrip pengukur (opsional, bisa diisi manual).
metadata:
  version: "1.0.0"
---

# Tiru gaya nulis

Contoh tulisan orangnya menang atas semua aturan umum. Kalau dia pakai koma banyak, ya pakai koma banyak. Kalau dia nulis "bestie" padahal katanya basi, ya itu dia.

## 1. Kumpulin contoh

Minta 3-10 tulisan yang dia ketik sendiri, kalau bisa dari tempat yang sama dengan yang mau ditulis. Caption beda sama chat, beda lagi sama blog. Minimal 150 kata total.

- Jangan pakai teks yang dibantu AI, nanti yang ketiru malah AI-nya. Curiga? Jalanin `cek.py` dari skill `benerin-bau-ai`, terus tanya baik-baik.
- Punya orang lain cuma boleh kalau orangnya ngizinin. Jangan niru gaya orang buat pura-pura jadi dia.
- Sisain satu contoh, jangan ikut diukur. Kepake di langkah 4.
- Contohnya cuma dikit tapi user udah langsung minta teksnya? Kerjain aja sekarang: ringkasan gayanya 3-5 baris, teksnya, terus bilang ini masih perkiraan. Langkah 4 lewatin.

## 2. Ukur

Taruh contohnya di satu berkas, pisahin pakai baris `---`:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/profil.py" contoh.txt --simpan profil-gaya.md
```

Keluarnya angka: kata ganti, ejaan per kata (nggak 5, ga 3, tidak 2), panjang dan sebaran kalimat, koma, partikel favorit, singkatan, cara berhenti, ketawa, emoji, kata khas. Yang disimpan angka, bukan isi tulisannya. Kalau skrip nggak bisa jalan, isi daftar yang sama dengan baca manual.

## 3. Lengkapin yang nggak kehitung

Baca contohnya sekali lagi, isi bagian Catatan di `profil-gaya.md` pakai kalimat pendek:

- Mulainya gimana? Langsung kejadian, ngeluh, atau nyapa?
- Berhentinya gimana? Gantung, nanya, "gitu aja"?
- Bercandanya jenis apa, atau memang nggak bercanda?
- Kalau kesel jadi pendek atau malah panjang?
- Yang nggak pernah dia lakuin (emoji, tanda seru, kata Inggris, curhat).

Tunjukin ringkasannya ke user, 3-5 baris, tanya ada yang meleset nggak. Orang sering kaget sama kebiasaannya sendiri, dan koreksinya lebih penting dari angkanya.

## 4. Uji sebelum dipakai

Ambil contoh yang tadi disisain. Catat faktanya doang, tulis ulang dari nol pakai profil, terus bandingin sama aslinya. Yang beda jauh, itu yang kurang di Catatan. Sekali aja, nggak usah diulang-ulang.

## 5. Nulis pakai profil

- Ikutin alur di `nulis-kayak-orang-indo` (kunci fakta, buang tebakan pertama, tulis sekali jalan), tapi kartu gayanya diganti profil ini.
- Angka itu rentang, bukan target. Dia yang rata-rata 12 kata per kalimat tetap kadang nulis tiga kata.
- Kebiasaan yang jarang jangan dijadiin sering. Dia pakai "wkwk" sekali di sepuluh contoh, jangan muncul di tiap teks.
- Jangan masukin kejadian, nama, atau pendapat dari contoh ke tulisan baru.

Cocokin hasilnya:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/profil.py" --uji draf.txt --profil profil-gaya.md
```

## 6. Simpan dan segerin

Simpan `profil-gaya.md` di tempat yang user mau (folder proyek, atau tempel ke instruksi Project). Beda tempat beda profil: `profil-gaya-x.md`, `profil-gaya-blog.md`. Gaya orang geser, jadi ukur ulang kalau contohnya udah lewat setahun atau hasilnya mulai kerasa bukan dia.

Jangan janji "persis kayak kamu". Model paling susah niru tulisan santai, blog dan forum terutama. Yang bisa dijanjiin: lebih deket daripada tanpa contoh.
