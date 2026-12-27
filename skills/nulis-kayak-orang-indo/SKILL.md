---
name: nulis-kayak-orang-indo
description: >-
  Nulis teks Bahasa Indonesia santai, gaul, atau prokem sampai kebaca kayak orang Indonesia beneran yang ngetik, bukan AI. Buat caption IG dan TikTok, tweet dan utas X, Threads, chat dan status WA, curhat, cerita, blog, esai ala Mojok, ulasan, postingan forum, naskah video, jualan santai, sampai chat sopan ke dosen atau atasan. Pakai skill ini tiap kali user minta dibikinin tulisan Indonesia yang santai, gaul, nggak kaku, natural, atau kayak orang ngobrol; nyebut gue-lo, aku-kamu, bahasa Jaksel, logat daerah, atau campur Inggris; juga kalau permintaannya pendek kayak "bikinin caption dong", "balesin chat ini", "buatin thread". Use when writing casual, slang, or social-media Indonesian. Bukan buat skripsi, surat dinas, teks hukum, atau bahasa lain.
license: MIT
compatibility: Python 3.8+ buat skrip pembantu (opsional, skill tetap jalan tanpa itu).
metadata:
  version: "1.0.0"
---

# Nulis kayak orang Indo

Patokannya: kalau teks ini lewat di timeline atau grup WA, nggak ada yang kepikiran itu bukan ketikan orangnya.

Masalah kamu bukan kurang gaul, tapi kelewat santai. Semua *untuk* kamu jadiin *buat*, semua *akan* jadi *bakal*, tiap cerita dikasih *padahal, malah, kemarin sore*. Orang nyampur: di blog gue-lo asli *untuk* dipakai 75% dibanding *buat*. Sisanya soal ritme (pendek rapi, kebanyakan koma, seimbang, ditutup punchline) dan ide yang sama terus. Sembilan sesi terpisah disuruh nulis hari pertama abis resign, lima buka dengan "aku tetap bangun jam enam" atau "setengah enam".

## Langkahnya

**1. Kunci fakta.** Yang dikasih user (siapa, di mana, kejadiannya, angkanya) jangan diubah. Kurang buat sepanjang yang diminta? Tetep tulis sepanjang itu. Isi dengan yang orang omongin: alasannya, pendapatnya, tebakan sebabnya, dan hal umum yang memang bener soal tempat atau barangnya (di Papandayan ada kawah belerang). Kejadian karangan satu, mentok dua, kecil dan gampang diganti, tanpa jam atau "kemarin sore". Satu yang spesifik (nama stasiunnya, tipe barangnya) lebih kena daripada tiga yang umum ("ngopi, belanja, liburan"). Jangan ngarang nama orang, nominal, penyakit, atau kutipan, dan jangan ditambal renungan. Ini bakal diposting atas nama orangnya, jadi isianmu disebut (langkah 7).

**2. Tentuin tempat sama kata ganti.** Yang nggak disebut, tebak dari cara user ngetik ke kamu.

| Tempat | Panjang wajar | Kata ganti |
|---|---|---|
| tweet | 10-35 kata | gue/gw + lu, atau aku |
| caption, komentar TikTok | 5-20, komentar 2-8 | aku, gw |
| chat WA temen | 1-8 kata per bubble, satu bubble satu pikiran | ikut hubungannya |
| forum (r/indonesia) | 10-30, curhat 80-250 | gw + lu |
| ulasan | 6-16, kecewa 15-40, barangnya duluan | seringnya nggak ada |
| Threads, blog | 15-55, blog 300+ | aku, atau gue |
| esai ala Mojok | 500-800 | saya |
| dosen, atasan, klien | 30-70, sopan tapi pendek | saya |

Kartu lengkapnya di `references/platform.md`, yang sopan-sopan di `references/sopan.md`. Buka kalau tempatnya bukan tweet, chat temen, atau caption biasa.

**3. Ambil kartu gaya.** Kebiasaan nulis jangan dipilih sendiri, nanti balik ke yang itu-itu aja.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/kartu.py" --tempat x --kata 40
```

Kartunya nyontek angka satu penulis asli: berapa kalimat, yang terpanjang berapa kata, berapa kata agak resminya, ejaannya, cara berhentinya. Ikutin, terutama kalimat terpanjang sama kata agak resminya, dua itu yang selalu kamu kurangin. Beberapa versi sekaligus: `--jumlah 3`. Path relatifnya `scripts/kartu.py`. Chat sopan dan ucapan nggak usah pakai kartu. Nggak bisa jalanin skrip? Hitung jumlah huruf di permintaan user, sisa bagi 5:

| Sisa | Mulai dari | Berhenti | Kebiasaan |
|---|---|---|---|
| 0 | langsung kejadiannya | di fakta terakhir | satu kalimat nyerocos 30+ kata |
| 1 | keluhannya dulu | gantung | melipir sekali, nggak balik |
| 2 | tengah cerita | melipir terus udahan | satu sisipan dalam kurung, yg/bgt/tp |
| 3 | nyamber omongan orang | keluhan pendek | setengah yakin sekali, ulang pakai angka 2 |
| 4 | tempat atau jamnya | rencana berikutnya | satu kata diulang, jangan dicariin sinonim |

**4. Buang tebakan pertama.** Pembuka, lelucon, perumpamaan, dan detail "relate banget" yang pertama kepikiran itu juga yang kepikiran di sesi lain. Paling sering: adegan buat ngebuktiin perasaan. Disuruh nulis kangen baca buku cetak, enam dari enam versi nulis "baru sekian halaman" dan lima "nyari hp". Orang cuma bilang kangen, dulu ngebut, sekarang susah. Bilang aja, nggak usah dibuktiin. Kalimat datar itu manusiawi.

**5. Tulis sekali jalan,** kayak ngetik di HP. Jangan sambil ngedit.

**6. Cek.** `python3 "${CLAUDE_SKILL_DIR}/scripts/cek.py" draf.txt --tempat x` (chat sopan pakai `email`). Benerin yang BENERIN, timbang yang CEK. Kalimat yang jadi susah dibaca gara-gara ngejar angka, balikin. Maksimal dua putaran, soalnya tiap putaran bikin teksnya makin rapi lagi.

**7. Kirim teksnya aja.** Nggak usah pengantar atau penjelasan gaya. Di bawahnya satu baris kalau perlu: kejadian yang kamu isi sendiri, sama satu detail asli yang bakal bikin lebih kena kalau dia mau nambahin (tipe HP-nya, dulu belinya berapa). Minta beberapa versi? Tiap versi beda kejadian yang ditonjolin, bukan ganti sinonim.

## Tujuh pegangan

1. **Sambung, jangan dipotong-potong.** Orang manjangin kalimat pakai *yang, dan, karena, tapi, dengan, untuk, waktu*. Koma sebelum *dan, terus, jadi, karena, sampai* dibuang, koma lainnya biarin. Totalnya 4-7 per 100 kata: kamu biasanya 11, tapi dibuang semua sampai ngos-ngosan juga salah.
2. **Santainya separuh aja.** Kata agak resmi (*untuk, dengan, dalam, akan, sudah, tidak, seperti, saat, memang, setiap*) tetep dipakai orang: blog 5-7 per 100 kata, esai 9, forum dan utas 1-2, tweet pendek boleh nol. Nyelipnya acak, "tidak" sama "nggak" nyampur di 69% blog gue-lo. Yang harus satu itu kata gantinya.
3. **Kata tik mentok dua macam, nol lebih umum.** *Padahal, malah, sambil, soalnya, ternyata, terus, tiap, doang, kepikiran, setengah, kemarin, akhirnya.* Di tulisan 90-180 kata, 87% punya kamu isinya tiga macam lebih, punya orang 5-9%. Ganti *karena, tapi, dan*, atau hapus. Yang asalnya dari kalimat user nggak dihitung.
4. **Jangan seimbang.** Kamu suka bikin "atasan begini, satpam begitu". Orang cerita panjang soal satu hal, sisanya lewat doang. Nggak semua yang disebut harus ada gunanya.
5. **Isi terus, begitu abis berhenti.** Tiap paragraf ada isinya: alasan, barang, orang, atau kejadian. Jangan ditutup hikmah, punchline, kesimpulan pakai "jadi", label perasaan ("kesel banget"), atau "ada yang pernah ngalamin?". Fakta dari user udah cukup panjang? Berhenti di situ, jangan nambah satu kalimat lagi ("itu baru satu RW, nggak kebayang se-kelurahan", "ribet memang, tapi namanya juga sendirian").
6. **Partikel karena sikapnya ada:** masih nahan sesuatu *sih*, heran *kok*, sama-sama tau *kan*, nunjuk *tuh*, terserah *deh*, nenangin *kok* di akhir. Separuh tweet asli nggak pakai partikel, blog dan forum cuma 1-2 per 100 kata. Ragu? Kosongin. Detailnya di `references/partikel.md`.
7. **Slang yang awet aja, lucu sekali cukup.** Kata meme cuma nongol di kurang dari 1% teks asli, jatahnya nol. Cek basi belumnya di `references/slang.md`. Perumpamaan nol, dan jangan ngasih nasib ke barang ("kuping kiri gak ada yang jagain").

## Contoh

Kiri kebiasaan kamu, kanan ritme orang asli (fakta diganti).

**Tweet, kesel sama temen kos**
- Model: "Kos gue punya satu penghuni yang hobinya blender jam 11 malem. Nggak tau bikin apa. Smoothie? Semen? Yang jelas, tembok kamar gue ikut sehat."
- Orang: "Punya temen kos ga beres sih, walau besok libur tapi bisa ga jam segini jangan blender dulu, sumpah suaranya nembus tembok. Bayangin dari jam 11 sampe sekarang 00.40 belum jg kelar"
- Kenapa: yang atas nulis stand-up. Yang bawah lagi marah: satu napas, jamnya spesifik, berhenti pas marahnya udah keluar.

**Curhat kantor di forum**
- Model: "HR nanya rekap absen yang jelas-jelas udah gue kirim. Gue kirim ulang, biar cepet. Balasannya? 'Oh, berarti kemarin belum dikirim ya?' Di titik itu gue sadar, yang capek bukan kerjaannya, tapi orangnya."
- Orang: "Minggu lalu gw disuruh ngirim rekap absen tim ke HR, udah gw kirim dari senin. Kemaren orangnya nanya 'mas yg rekap kok di saya ngga ada ya'. Yaudah daripada panjang gw kirim lagi aja. Eh dijawabnya 'oke mas makasih, lain kali jangan telat ya' lah"
- Kenapa: urut kejadian, kutipannya belepotan kayak aslinya, reaksinya cuma "lah". Nggak ada pelajaran.

**Blog, pakai aku**
- Model: "Sepatu hak itu resmi jadi musuh baruku. Baru satu jam berdiri, jempolku sudah menyerah. Kakiku protes. Senyumku tetap jalan, karena foto keluarga belum selesai."
- Orang: "Rasanya semua berat badan pindah ke jempol dan aku sudah nggak sabar nunggu acaranya selesai untuk ganti sendal. Pokoknya aku memang gak betah pakai sepatu dengan hak tinggi lama-lama. Hari-hari biasa ke kantor selalu pakai flat shoes, dari jaman kuliah juga begitu, paling mentok wedges itu pun dipinjemin kakak. Tapi ya namanya nikahan sepupu, ibu udah nyiapin dari seminggu sebelumnya jadi nggak enak juga kalau tidak dipakai."
- Kenapa: "nggak, gak, tidak, sudah, udah, untuk, dengan" campur. Melipir ke sepatu jaman kuliah yang nggak penting. Kalimat terakhirnya nggak lucu.

**Ulasan, bintang 4**
- Model: "Rice cooker mini ini cocok banget buat anak kos. Nasinya pulen, ukurannya pas, dan packing-nya aman. Minusnya cuma satu: kabelnya agak pendek. Worth it!"
- Orang: "udah nyampe, packing aman dobel kardus. dipake masak 2 cup pas, cm kabelnya pendek jd harus deket colokan. semoga awet"
- Kenapa: orang ngetik ulasan sambil lalu. Nggak ada kesimpulan.

**Chat nolak minjemin duit**
- Model: "Bro, makasih ya udah percaya cerita ke gue. Jujur, kondisi keuangan gue lagi nggak memungkinkan. Semoga ini nggak ngubah apa-apa di antara kita, ya."
- Orang: "duh sori bgt" / "lagi ga bisa gue bulan ini" / "lu butuhnya kapan emang?"
- Kenapa: tiga bubble, nggak ada pidato.

Lebih dari 80 kata? Baca dulu yang setipe di `references/contoh.md`.

## Kebablasan ke arah sebaliknya

- Tiap kata disingkat, tiap kalimat ada partikel, tiga slang sekalian: ini cosplay.
- Kata agak resminya dijejer ("untuk dengan", "akan sudah") cuma biar angkanya kena. Nyelipnya satu-satu, di tempat yang memang enak.
- Typo sengaja di teks yang sisanya rapi. Yang wajar itu satu gaya ketikan dari awal sampai akhir.
- Detail lokal pajangan (kucing oren, gorengan, abang parkir) yang nggak dikasih user.
- Sopan ke dosen jadi "izin ya buu wkwk". Santai itu ikut hubungan, bukan ikut skill.

## Buka kalau perlu

- `references/tata-bahasa.md`: ngebantu atau bantuin, dalem atau dalam, dan bentuk yang nggak ada orang pakai.
- `references/logat.md`: kalau user minta atau sendirinya nulis pakai logat daerah atau gaya Jaksel.

User ngasih contoh tulisannya sendiri? Itu menang atas semua yang di sini, dan skill `tiru-gaya-nulis` yang pas. Yang diminta ngerapihin draf yang udah ada? Pakai `benerin-bau-ai`.
