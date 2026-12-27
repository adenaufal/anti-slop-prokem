# anti-slop-prokem

Plugin Claude buat nulis Bahasa Indonesia santai, gaul, dan prokem yang kebaca kayak ketikan orang Indonesia, bukan AI. Bahasa Indonesia doang, campur Inggris atau daerah boleh.

Permintaannya sama, modelnya sama: "komen reddit soal terjemahan komik eropa, tintin versi gramedia bagus tapi asterix versi sinar harapan amburadul. pake gw, 65 kata".

> **Tanpa plugin:** soal terjemahan komik eropa emang beda-beda nasib sih. tintin versi gramedia menurut gw bagus, enak dibaca, ga bikin mikir "ini orang ngomong apaan". giliran asterix versi sinar harapan, amburadul parah. padahal asterix itu lucunya banyak di permainan kata, jadi kalo terjemahannya berantakan ya ambyar semua. gw bacanya sampe bingung sendiri harus ketawa di bagian mana

> **Pakai plugin:** Soal terjemahan komik Eropa gw ngerasa Tintin versi Gramedia itu bagus, enak dibaca dari awal sampe abis. Yang amburadul malah Asterix versi Sinar Harapan. Asterix kan lucunya banyak di permainan kata sama nama2 tokohnya, jadi kalo nerjemahinnya asal ya udah nggak dapet apa2. Gw nggak tau waktu itu dikejar terbit atau gimana (atau mungkin nerjemahinnya juga bukan langsung dari bahasa Prancis).

Dua-duanya keluaran asli dari uji, nggak dipoles. Yang atas nulis buat dilucu-lucuin, yang bawah kayak orang lagi mikir sambil ngetik.

## Isinya

| Skill | Buat apa | Contoh nyuruhnya |
|---|---|---|
| `nulis-kayak-orang-indo` | nulis dari nol: caption, tweet, utas, chat, curhat, ulasan, blog, esai, naskah video, jualan, sampai chat dosen | "bikinin caption ig dong, abis naik gunung prau" |
| `benerin-bau-ai` | nyunting draf yang kaku tanpa ngubah fakta, atau cuma nunjukin kalimat mana yang bau AI | "ini kaku banget kayak chatgpt, benerin" |
| `tiru-gaya-nulis` | ngukur gaya nulismu dari 3-10 contoh, terus nulis ngikutin itu | "tiru gaya gue, ini tulisan2 gue: ..." |
| `kamus-gaul` | arti kata gaul, masih hidup atau udah basi, padanan gaulnya | "menyala abangku masih dipake nggak sih" |

## Pasang

**Claude Code**

```text
/plugin install anti-slop-prokem --marketplace adenaufal/anti-slop-prokem
```

Versi lama Claude Code pakai dua langkah:

```text
/plugin marketplace add adenaufal/anti-slop-prokem
/plugin install anti-slop-prokem@anti-slop-prokem
```

**claude.ai dan aplikasi desktop:** download `anti-slop-prokem.plugin` dari [halaman rilis](https://github.com/adenaufal/anti-slop-prokem/releases/latest), buka [halaman plugin di Claude](https://claude.ai/customize/plugins), pilih **Add**, lalu **Upload plugin**. Kalau cuma butuh satu skill, ambil file `.skill`-nya, cara upload-nya sama.

**Klien lain yang ngerti format skill** (Codex, Gemini CLI, Cursor, dan lain-lain): salin folder di `skills/` yang dibutuhin. Tiap folder bisa jalan sendiri.

Skrip pembantunya butuh Python 3.8 ke atas, tanpa pustaka tambahan. Nggak ada Python pun skill-nya tetap jalan. Plugin ini nggak ngirim apa-apa ke mana-mana.

Permintaan pendek kadang dikerjain Claude langsung tanpa buka skill. Kalau sering kejadian, tempel ini di CLAUDE.md atau instruksi Project:

```text
Kalau nulis Bahasa Indonesia santai, pakai skill nulis-kayak-orang-indo.
```

## Kenapa bukan sekadar daftar kata terlarang

Claude yang sekarang udah lancar "gue", "nggak", "banget". Yang bikin ketahuan bukan katanya. Kami bandingin 168 teks buatan Claude sama jutaan kata tulisan orang Indonesia (r/indonesia, blog sebelum ChatGPT ada, esai Mojok, tweet Desember 2026):

| | Orang | Claude tanpa plugin |
|---|---|---|
| Koma per 100 kata | sekitar 6 | 9 sampai 11 |
| Kalimat 20 kata ke atas | 12 sampai 28% | 2 sampai 7% |
| "dan" yang didahului koma | 11 sampai 22% | 44 sampai 58% |
| Tweet yang berhenti tanpa tanda baca | 51% | hampir nggak ada |

Dia juga kelewat santai. Tiap *untuk* jadi *buat* dan tiap *akan* jadi *bakal*, padahal di blog gue-lo asli *untuk* dipakai 75% dibanding *buat*, dan *tidak* nyampur sama *nggak* di 69% teks.

Dan idenya kembar. Sembilan sesi terpisah disuruh nulis hari pertama abis resign, lima buka dengan "aku tetap bangun jam enam" atau "setengah enam", dan empat dari lima itu bikin kopi terus "meminumnya sampai habis selagi masih panas".

Jadi yang dilatih di sini ritme, keacakan, dan tau kapan berhenti:

- **Kartu gaya.** Tiap tulisan nyontek kebiasaan ngetik satu orang asli dari 1.527 profil (angkanya doang, tanpa teksnya): berapa kalimat, yang terpanjang berapa kata, ejaannya apa, pakai kurung apa nggak. Jadi dua sesi nggak keluar kembar.
- **Pengecek yang dikalibrasi.** `cek.py` nandain koma numpuk, kalimat rata, "bukan X, tapi Y", penutup petuah, sampai fakta yang nyelip padahal nggak ada di teks asal. Batasnya diambil dari tulisan orang, bukan kira-kira.
- **Partikel lewat sikap.** Bukan "taburin sih sama dong", tapi kapan orang beneran pakai *kok* di awal dan *kok* di akhir.
- **Slang ada tanggalnya.** Kata meme cuma nongol di kurang dari 1% teks 2026, jadi jatahnya nol. Kamusnya nyatet mana yang awet dan mana yang udah basi.
- **Fakta dikunci.** Nggak ngarang nama orang, nominal, atau kutipan, soalnya yang diposting atas nama kamu. Kalau ada yang diisi sendiri, disebut di bawah teksnya.

Angka lengkap, sumber, dan bagian yang buktinya masih tipis ada di [docs/riset.md](docs/riset.md) dan [docs/sidik-jari.md](docs/sidik-jari.md).

## Hasil uji

Dua putaran uji buta, 24 permintaan yang belum pernah dipakai, dua model. Juri dapat teks acak dan nggak dikasih tau asalnya.

| Nulis dari nol | |
|---|---|
| Plugin dipilih daripada anti-slop-writing-id v4.3 | 84% (101 dari 120) |
| Plugin dipilih daripada Claude tanpa skill | 90% (108 dari 120) |
| Seyakin apa itu tulisan orang, dibaca sendirian (0-100) | orang 92-94, plugin 52-55, skill lama 38-49, tanpa skill 37-43 |

Jadi lebih bagus jelas, tapi belum nipu. Kalau disandingin sama tulisan orang asli, juri hampir selalu bisa nebak mana yang orang. Buat nyunting draf yang udah ada, bedanya tipis: juri milihnya seimbang (53% lawan Claude tanpa skill), walau hasilnya lebih deket ke tulisan asli orangnya di 17 dari 20 percobaan.

Jurinya juga model AI, bukan orang Indonesia. Rincian, cara ngujinya, dan batasnya ada di [docs/evaluasi.md](docs/evaluasi.md).

## Batasnya

- Ini bukan alat buat ngakalin detektor AI, dan nggak ada janji lolos. Detektor juga sering salah nuduh tulisan orang.
- Tulisan yang diklaim pengalaman pribadi tetap harus pengalaman kamu. Kalau faktanya kurang, skill-nya boleh ngisi satu-dua kejadian kecil dan bakal nyebutin mana yang isian. Ganti sama yang beneran kejadian sebelum diposting.
- Logat daerah di sini cuma bumbu di atas Bahasa Indonesia, dan contohnya belum dibaca penutur tiap daerah. Buat teks bahasa daerah penuh ada [anti-slop-nusantara](https://github.com/adenaufal/anti-slop-nusantara).
- Slang cepet basi. Data di sini dicek 26 Desember 2026.
- Buat teks formal, artikel rapi, atau Bahasa Inggris, pakai [anti-slop-writing](https://github.com/adenaufal/anti-slop-writing).

## Ikut ngembangin

```bash
python3 alat/bangun.py
```

Berkas yang dipakai bareng (`cek.py`, `gaya.py`, `partikel.md`, `tata-bahasa.md`) disunting di `sumber/`, terus perintah di atas nyalinin ke tiap skill, ngecek isinya, dan bikin paketnya.

```bash
python3 alat/tes.py
```

Folder `evals/` isinya kasus uji buat `claude plugin eval`. Nemu kalimat yang kedengeran aneh, partikel yang salah tempat, atau slang yang udah basi? Buka issue, sebutin kamu orang mana dan umur berapa kira-kira. Koreksi penutur lebih berharga dari angka.

## Lisensi

[MIT](LICENSE). Turunan dari [anti-slop-writing](https://github.com/adenaufal/anti-slop-writing). Sumber data ada di [NOTICE](NOTICE).
