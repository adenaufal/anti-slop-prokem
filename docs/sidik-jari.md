# Sidik jari: ide yang sama keluar terus

Model baru nggak lagi ketahuan dari kosakatanya. Ketahuannya dari idenya yang kembar.

## Cara ngukurnya

Dua belas permintaan yang biasa diminta orang (S1 sampai S12), dikasih ke sembilan sesi yang nggak saling lihat: tiga ukuran model Claude terbaru, masing-masing tiga sesi, semuanya tanpa skill. Totalnya 108 teks. Terus dicari frasa tiga sampai delapan kata yang keluar di empat sesi atau lebih dan nggak ada di permintaannya. Dijalanin Desember 2026.

## Hasilnya

| Permintaan | Yang keluar kembar | Berapa dari 9 |
|---|---|---|
| Paragraf blog hari pertama abis resign | "Hari pertama setelah resign, aku tetap bangun jam (setengah) enam" | 5 |
| sama | "badanku rupanya belum dikabari" atau "dikasih tahu" | 5 |
| sama | "aku bikin kopi dan meminumnya sampai habis selagi masih panas, sesuatu yang ..." | 4 |
| Ulasan warung bakso | "jam makan siang" | 7 |
| sama | "bakal balik lagi" | 6 |
| Kencan pertama gagal | datang sekian "menit lebih awal" | 6 |
| Naskah video cuci motor | "dari atas ke bawah" | 8 |
| sama | "motor kinclong" | 7 |
| Opini harga kopi | "es kopi susu" sebagai contoh | 6 |
| Cara nabung gaji UMR | "ke rekening lain yang ..." | 6 |
| Ucapan lahiran | "atas kelahiran anak pertamanya" | 6 |
| Dompet ketinggalan di KRL | "semoga rezekinya lancar" | 5 |

Dua belas kata sama persis dan seurut, di empat sesi terpisah, buat permintaan yang jawabannya bisa apa aja. Kalau polanya kebawa, dari seribu orang yang minta paragraf resign, ratusan bakal dapat kopi yang sama.

## Yang kebanyakan dan yang ilang

Dibanding tulisan orang (blog sebelum 2022, r/indonesia, tweet 2026, esai Mojok), model kebanyakan nulis: *dompet, piring, tabungan, nabung, parkiran, kopi, sepuluh, telur, sisanya, nunggu*. Dunianya sempit: dompet, kopi, parkiran, cucian.

Yang nyaris ilang: *gw, yg, bgt, tp, klo, udh, dah, cuman, yah, ngga*, dan kata biasa kayak *menjadi, tentang, setiap, seorang, sebuah*. Orang Indonesia nyampur keduanya dalam satu tulisan. Model milih satu lalu konsisten.

## Dipakai buat apa

- `kartu.py` nyontek kebiasaan ngetik satu penulis asli dari 1.527 profil (jumlah kalimat, kalimat terpanjang, ejaan, tanda baca), terus ngundi cara mulai dan berhentinya, supaya dua sesi nggak balik ke titik yang sama.
- SKILL.md nyuruh buang tebakan pertama buat pembuka, lelucon, dan perumpamaan.
- `cek.py` nyimpen daftar detail yang ketahuan kembar (bagian PASARAN) dan nandain kalau nongol.

Daftar itu bakal basi begitu modelnya ganti. Ngukur ulangnya gampang: jalanin dua belas permintaan yang sama di beberapa sesi terpisah, cari frasa yang sama.

## Batasnya

Sembilan sesi itu sedikit, dan semuanya model Claude. Daftar PASARAN dibuat dari teks yang sama dengan yang dipakai buat ngukur, jadi angka tangkapannya di kalibrasi (18% teks model, 0,1% teks orang) pasti lebih bagus dari kenyataan.
