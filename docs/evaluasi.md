# Hasil uji

Diuji 26 Desember 2026. Ringkasnya: buat nulis dari nol, plugin ini jauh lebih sering dipilih daripada skill lama dan daripada Claude tanpa skill. Tapi begitu disandingin sama tulisan orang asli, juri tetap bisa nebak mana yang orang. Buat nyunting draf bedanya tipis: juri nggak bisa milih, cuma hitungan mesin yang bilang hasilnya sedikit lebih deket ke tulisan asli orangnya.

## Cara ngujinya

- Permintaannya dibikin dari tulisan orang asli (X, r/indonesia, blog sebelum ChatGPT ada) yang belum pernah dipakai buat nyetel plugin. Isinya diringkas jadi permintaan biasa, misalnya "komen reddit nyaranin orang beli hp bekas aja, pake gua, 55 kata".
- Dua model Claude nulis jawabannya dengan tiga cara: tanpa skill, pakai anti-slop-writing-id v4.3, dan pakai plugin ini. Masing-masing sesi terpisah.
- Juri dapat empat teks yang diacak: tiga itu plus teks asli orangnya. Jurinya nggak dikasih tau mana yang mana, disuruh nebak yang orang lalu ngurutin.
- Pembaca lain dapat satu teks tanpa pembanding, terus ngasih angka 0 sampai 100 seyakin apa itu tulisan orang.

Dua putaran, tiap putaran 12 permintaan baru. Putaran kedua dijalanin sesudah aturan "kelewat santai" masuk (lihat [riset.md](riset.md)).

## Nulis dari nol, disandingin

| | Putaran 1 | Putaran 2 | Gabungan |
|---|---|---|---|
| Plugin dipilih daripada skill lama | 83% (60 dari 72) | 85% (41 dari 48) | 84% (rentang 76-92) |
| Plugin dipilih daripada tanpa skill | 89% (64 dari 72) | 92% (44 dari 48) | 90% (rentang 84-96) |
| Skill lama dipilih daripada tanpa skill | 65% | 67% | 66% |
| Peringkat rata-rata: orang, plugin, lama, tanpa | 1,3 / 2,1 / 3,1 / 3,5 | 1,0 / 2,2 / 3,2 / 3,6 | |
| Plugin ditebak sebagai tulisan orang | 9 dari 72 | 0 dari 48 | |

Rentangnya dihitung per teks, bukan per penilaian, soalnya satu teks dinilai lebih dari satu juri.

## Nulis dari nol, dibaca sendirian

| Rata-rata 0-100 | Putaran 1 | Putaran 2 |
|---|---|---|
| Tulisan orang | 94 | 92 |
| Plugin | 55 | 52 |
| Skill lama | 49 | 38 |
| Tanpa skill | 43 | 37 |

Dibaca sendirian, sepertiga sampai separuh teks plugin lolos di atas 50. Teks yang faktanya lengkap dari user nilainya lebih tinggi daripada yang cuma dikasih satu kalimat. Curhat yang permintaannya pendek paling gampang ketahuan, karena yang bikin orang percaya itu detail yang cuma orangnya yang tau.

## Yang kehitung mesin (putaran 2)

| | Orang | Plugin | Skill lama | Tanpa skill |
|---|---|---|---|---|
| Koma per 100 kata | 6,5 | 5,7 | 8,3 | 8,6 |
| Kalimat 20 kata ke atas | 23% | 14% | 6% | 1% |
| Kata agak resmi per 100 kata | 5,4 | 2,1 | 0,3 | 0,3 |
| Teks yang nol kata agak resmi | 17% | 46% | 83% | 79% |

Ide yang kembar antar sesi juga turun: enam sesi terpisah ngerjain permintaan yang sama, potongan tiga kata yang sama tinggal 1,8%, tanpa skill 7,0% (diukur di versi putaran 1).

## Nyunting draf

Tiga set draf, juri ngurutin tiga hasil suntingan tanpa teks orang sebagai patokan.

| | Set 1 (5 draf) | Set 2 (5 draf) | Set 3 (12 draf) | Gabungan |
|---|---|---|---|---|
| Dipilih daripada skill lama | 60% | 55% | 38% | 48% (rentang 36-60) |
| Dipilih daripada tanpa skill | 70% | 55% | 42% | 53% (rentang 42-64) |
| Fakta berubah tanpa bilang: plugin, lama, tanpa | 0 / 1 / 3 | 3 / 0 / 2 | 0 / 0 / 4 | 3 / 1 / 9 dari 98 |

Artinya kalau drafnya udah ada, di mata juri hasil ketiganya mirip. Yang keliatan beda cuma faktanya lebih kejaga dibanding tanpa skill. Set 3 diuji sesudah perbaikan dari set 2 dan hasilnya malah nggak naik, jadi angka itu ditulis apa adanya.

### Dicocokin ke tulisan aslinya

Set 4 caranya beda. Sepuluh tulisan orang (lima komentar Reddit, lima potongan blog) dirapihin dulu sama AI sampai kaku, terus tiap cara disuruh balikin biar kayak orangnya lagi. Teks aslinya ada, jadi kedekatannya bisa dihitung tanpa juri. Ukurannya chrF, seberapa banyak potongan huruf yang sama, dari 0 sampai 100.

| | Kedekatan ke teks asli | Plugin lebih deket di |
|---|---|---|
| Draf kakunya | 58,0 | |
| Tanpa skill | 64,9 | 17 dari 20 |
| Skill lama | 65,6 | 13 dari 20 |
| Plugin | 66,5 | |

Selisihnya +1,6 dari tanpa skill (rentang 0,9-2,2) dan +0,9 dari skill lama (0,3-1,6). Konsisten, tapi kecil. Singkatan, typo, dan selipan Inggris orangnya memang nggak bisa ditebak dari draf yang udah dirapihin. Kalau maunya beneran kayak kamu, kasih tiga contoh tulisanmu dan pakai `tiru-gaya-nulis`.

Nempelin kartu gaya ke skill nyunting juga dicoba di sini. Hasilnya 65,5, nggak lebih bagus, jadi nggak dimasukin.

## Yang masih bikin ketahuan

Kata juri, dari yang paling sering:

1. Penutupnya kerapian, entah punchline atau pemakluman ("ribet memang, tapi namanya juga sendirian di rumah").
2. Ceritanya lurus dan semua kalimat ada gunanya. Orang nyeletuk keluar jalur: "(tapi kan dingin…)", "(halah, ribet!)".
3. Ejaan santainya terlalu konsisten dari awal sampai akhir.
4. Nggak ada detail yang beneran spesifik, kayak tipe HP sama harga belinya. Ini nggak bisa ditambal skill tanpa ngarang, jadi sekarang skill-nya nyebut detail apa yang perlu kamu tambahin sendiri.

## Batasnya

- Jurinya model Claude, bukan orang Indonesia. Mereka mungkin lebih gampang ngenalin tulisan sesama Claude, mungkin juga luput soal rasa bahasa yang langsung kerasa sama penutur.
- Sampelnya kecil: 24 teks per cara per putaran.
- Teks pembandingnya tweet, komentar Reddit, dan blog. Caption IG, WA, TikTok, dan logat daerah belum pernah diuji begini.
- Sesudah putaran 2 masih ada perubahan kecil di skill nulis (aturan soal penutup tambahan, label ejaan campur di kartu gaya) yang belum diuji ulang. Di skill nyunting, aturan istilah yang tetap Inggris ("pengaturan" balik jadi "setting") ditambah sesudah set 4, jadi belum kehitung juga.
- Teks orang aslinya nggak ditaruh di repo ini.
