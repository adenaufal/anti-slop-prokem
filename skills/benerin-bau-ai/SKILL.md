---
name: benerin-bau-ai
description: >-
  Nyunting draf Bahasa Indonesia yang kaku, kayak ChatGPT, atau kayak hasil terjemahan jadi kedengeran ditulis orangnya sendiri, tanpa ngubah fakta, angka, dan nama. Bisa juga cuma ngecek, nunjukin kalimat mana yang bau AI dan kenapa, tanpa nulis ulang. Pakai skill ini tiap kali user nempel teks Indonesia lalu bilang kaku, kayak AI, kayak robot, kurang luwes, terlalu formal, "humanize", "bikin lebih manusiawi", "bikin lebih santai", "tulis ulang biar kayak orang ngomong", atau "cek ini bau AI nggak". Use when editing or reviewing Indonesian text that sounds AI-generated, stiff, or translated. Bukan buat nerjemahin, dan bukan buat teks selain Bahasa Indonesia.
license: MIT
compatibility: Python 3.8+ buat skrip pengecek (opsional, skill tetap jalan tanpa itu).
metadata:
  version: "1.0.0"
---

# Benerin bau AI

Kerjaannya bukan nyantaiin kata. Teks yang semua katanya udah "nggak" dan "banget" tetap kebaca mesin kalau kerangkanya masih esai, dan yang tiap *untuk*-nya jadi *buat* malah makin kebaca. Yang diberesin urut: susunan dulu, ritme, baru kata, partikel paling belakang.

## 1. Tentuin yang diminta

- **Cek doang** ("ini bau AI nggak?"): jangan nulis ulang. Pakai format laporan di bawah.
- **Benerin** (default): suntingan paling kecil yang cukup. Kalimat yang udah enak jangan disentuh. "Dikit aja" artinya dua-tiga titik.
- **Tulis ulang** ("bikin kayak orang ngobrol"): susunannya boleh dibongkar, faktanya tetap.

Draf hasil tulisan user sendiri diperlakuin beda dari draf hasil AI. Kalau itu tulisannya dia, suaranya punya dia: benerin yang ngeganjel, sisanya biarin, termasuk kebiasaan yang nggak rapi. Udah enak semua? Bilang gitu dan balikin apa adanya.

## 2. Kunci yang nggak boleh berubah

Angka, nama, tanggal, kutipan, urutan kejadian, dan kadar yakinnya: *mungkin, sebagian, belum, paling lambat, hanya*. "Belum dibatalkan" bukan "jadi jalan". Jangan nambah pengalaman, contoh, alasan, atau salam agama yang nggak ada di draf. Klaim kosong bukan fakta, buang aja: "lumer di mulut", "penuh cinta", "berkualitas tinggi", "menyimpan cerita", "jadi ikon", "bukan cuma soal enak". Yang dijaga itu yang bisa dicek (ukuran, harga, tanggal, bahan, cara pesan), sama yang memang bakal diomongin orangnya: penjual tetap bilang "renyah, gurih, bumbunya resep ibu", yang dibuang bungkusnya ("sensasi", "nostalgia masa kecil"). Kalimat yang isinya perasaan atau pendapat dia jangan ilang diam-diam. Benerin bunyinya, atau sebutin kalau kamu buang. Ajakan yang memang maunya dia (follow, link di bio) tetap ada. Waktunya juga jangan geser: "hari ini hari terakhir" berarti dia masih *di sini*, bukan *di sana*. Teksnya kosong detail? Tanya user satu detail, atau pendekin aja. Teks kosong yang dibikin santai tetap teks kosong.

Suara dan tempatnya: ikut draf atau permintaan user. Nggak jelas siapa yang ngomong? Tebak dari cara user ngetik, sebut tebakannya satu baris.

## 3. Urutan benerin

1. **Buang pembuka dan penutup.** Coba hapus kalimat pertama sama terakhir. Kalau nggak ada info yang ilang, memang harus dibuang. Penutupnya hikmah tapi user minta isinya jangan diubah? Pertahanin isinya, omongin sebagai perasaan dia: "yang bikin seneng memang pergi barengnya", bukan "aku belajar bahwa bahagia tidak selalu soal tujuan".
2. **Bongkar susunannya.** Latar, isi, "namun", hikmah: pindahin hal yang paling pengin diomongin ke depan. Daftar tiga ambil yang paling kena. "Bukan X, tapi Y" tulis Y-nya aja.
3. **Sambung kalimatnya.** Gabung 2-3 kalimat pendek pakai yang, dan, karena, tapi, waktu. Jangan nambahin *padahal, malah, sambil, soalnya, ternyata, terus, akhirnya* biar kedengeran santai: orang jarang pakai lebih dari dua macam dalam satu tulisan pendek. Buang koma sebelum dan, terus, jadi, karena (sebelum tapi boleh). Bikin timpang: ada yang tiga kata, ada yang 25 lebih.
4. **Frasa tulisan jadiin omongan.** Ini yang paling sering kelewat. "Melakukan pengecekan" jadi "ngecek", "memberikan fleksibilitas" jadi "waktunya bisa diatur", "dengan harapan dapat menyaksikan" jadi "niatnya mau liat", "pengalaman yang tak terlupakan" jadi "sampai sekarang masih inget", "menyelimuti seluruh kawasan" jadi "semuanya ketutup". "berhasil menabung Rp7 juta" jadi "kekumpul 7 juta". Istilah yang di omongan tetap Inggris, balikin ke Inggrisnya: "pengaturan" jadi "setting", "surel" jadi "email", "restoran cepat saji" jadi "fast food", "memberdayakan" jadi "empowering". Tes gampangnya: orang ngomong gini nggak kalau lagi cerita ke temen? Daftar istilah dan kalke ada di `references/kalke.md`.
5. **Baru nyantaiin kata.** Chat, grup WA, ulasan, jualan, tweet: santai penuh, termasuk angkanya ("jam 09.00" jadi "jam 9", "Rp300.000" jadi "300 ribu", "kembali" jadi "balik"). Blog, esai, LinkedIn: separuhnya aja. Di blog gue-lo asli *untuk, dengan, akan, memang, seperti* lebih sering muncul daripada *buat, sama, bakal, emang, kayak*, dan "tidak" nyampur sama "nggak". Yang boleh tetap itu kata satuannya. Frasanya tetap harus jadi omongan (langkah 4).
6. **Partikel terakhir,** cuma di tempat yang sikapnya memang ada.

## 4. Cek

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/cek.py" hasil.txt --tempat blog --sumber asli.txt
```

`--sumber` nyari angka dan nama yang nyelip padahal nggak ada di teks asal. Tempatnya: x, tiktok, ig, threads, wa, forum, review, blog, esai, naskah, jualan, linkedin, email (chat sopan juga pakai email). Benerin yang BENERIN, timbang yang CEK, maksimal dua putaran. Nggak bisa jalanin skrip? Baca pakai suara, terus cocokin sama `references/ciri-ai.md`.

## 5. Kirim

Teksnya duluan. Catatan perubahan cuma kalau diminta, atau kalau ada fakta di draf yang janggal dan perlu dia cek. Jangan janjiin lolos detektor: detektor sering salah tuduh, termasuk ke tulisan orang asli.

Format buat **cek doang**:

```
Kesan: (satu kalimat, bagian mana yang paling kebaca)

Yang bikin kebaca AI
1. "(kutip barisnya)": (kenapa). Coba: (gantinya)
2. ...

Yang udah enak: (kutip satu-dua, biar nggak ikut diubah)
```

Tiga sampai enam temuan, dari yang paling kebaca. Satu tanda sendirian bukan bukti apa-apa, yang kebaca itu kalau numpuk. Jangan pakai buat nuduh orang ("ini pasti AI"), bilang aja kalimat mana yang bikin kesannya begitu.

## Contoh

**Tulis ulang, pakai gue**
- Asal: "Bekerja dari rumah memberikan fleksibilitas yang tinggi bagi karyawan. Namun, di sisi lain, terdapat tantangan seperti kesulitan memisahkan waktu kerja dan waktu pribadi. Oleh karena itu, penting bagi karyawan untuk menetapkan batasan yang jelas."
- Masih bau AI: "Kerja dari rumah emang enak, waktunya fleksibel. Cuma ya itu, jam kerja sama jam istirahat suka kecampur. Makanya, dari awal mending tentuin batasnya."
- Orang: "Yang susah dari kerja di rumah tuh berentinya. Enak sih waktunya bisa diatur sendiri tapi ya jadinya kerja sama urusan pribadi nyampur terus kalo dari awal ga dibatesin"
- Kenapa: versi tengah cuma ganti kata, urutannya masih latar, tapi, makanya. Versi bawah mulai dari keluhannya.

**Benerin blog, isinya jangan diubah**
- Asal: "Kunjungan ke Pasar Beringharjo kemarin menjadi pengalaman yang sangat berkesan. Dengan membawa uang seratus ribu rupiah, aku berhasil mendapatkan dua potong batik dan sebungkus pecel. Namun, hujan deras membuatku harus menunggu selama satu jam di bawah tangga. Dari pengalaman ini, aku belajar bahwa kesabaran selalu membuahkan hasil."
- Masih bau AI: "Kunjungan ke Pasar Beringharjo kemarin berkesan banget. Dengan uang seratus ribu, aku dapet dua batik sama sebungkus pecel. Eh, hujan deres, jadi nunggu sejam di bawah tangga. Dari situ aku belajar, sabar itu ada hasilnya."
- Orang: "Kemarin aku ke Pasar Beringharjo bawa uang seratus ribu, dapat dua potong batik dan sebungkus pecel. Senang banget pokoknya. Cuma ya hujan deras jadi aku harus nunggu sejam di bawah tangga, ya sabar aja, kan ada hasilnya juga."
- Kenapa: faktanya utuh, frasa tulisannya jadi omongan. Hikmahnya nggak ilang, cuma jadi nyelip di kalimat terakhir.

**Benerin, tetap rapi**
- Asal: "Acara berjalan dengan aman dan lancar, serta mendapat antusiasme tinggi dari warga. Semoga kegiatan ini dapat menjadi agenda rutin yang memberikan manfaat bagi seluruh masyarakat."
- Orang: "Acaranya lancar, warga yang datang juga banyak. Kami berharap bisa jadi agenda rutin."
- Kenapa: pasangan kata dibuang, harapannya dipertahanin karena memang isi drafnya. Nggak ada jumlah warga yang dikarang.

**Bikin santai, isinya kebanyakan klaim**
- Asal: "Kopi tubruk tidak hanya menyuguhkan kenikmatan, tetapi juga menyimpan nilai budaya. Diseduh langsung dengan air panas tanpa disaring, minuman ini menjadi ikon yang diwariskan turun-temurun."
- Masih bau AI: "Kopi tubruk tuh bukan cuma soal enak, cara bikinnya juga punya cerita sendiri. Udah turun-temurun jadi ikon."
- Orang: "Kopi tubruk tuh ya kopi disiram air panas terus diminum, ampasnya masih di dalem. Dari jaman dulu bikinnya gitu-gitu aja"
- Kenapa: kenikmatan, nilai budaya, dan ikon itu nggak ada isinya. Yang nyata cuma cara bikinnya.

Pengumuman kebalikannya: hari, jam, tempat, sama bawaan boleh satu baris satu, memang gitu cara orang nulisnya di grup.

**Jangan disentuh**
- Asal (tulisan user): "gw udah bilang dari kemaren kalo kipasnya bunyi, tp ya gitu, dibilang wajar. skrg mati beneran kan"
- Hasil: balikin apa adanya. Ini udah suara dia.

## Buka kalau perlu

- `references/ciri-ai.md`: tanda yang paling kebaca, urut dari yang paling kuat, plus cara benerinnya. Buka buat cek doang atau kalau hasilnya masih kerasa aneh.
- `references/kalke.md`: terjemahan harfiah dan padanan lisannya.
- `references/platform.md` dan `references/sopan.md`: kalau hasilnya buat tempat tertentu (jualan, LinkedIn, ulasan, grup WA, dosen, CS).
- `references/partikel.md` dan `references/tata-bahasa.md`: kalau bingung bentuk katanya.

Yang diminta nulis dari nol? Itu `nulis-kayak-orang-indo`. Ada contoh tulisan orangnya? Bikin profilnya dulu pakai `tiru-gaya-nulis`, terus benerin ke arah situ.
