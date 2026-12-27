# Riset di balik plugin ini

Dikerjain 26 Desember 2026. Isinya data yang dihitung, yang dipelajari dari situ, dan bagian mana yang buktinya masih tipis.

## Data

| Sumber | Isi | Dipakai buat |
|---|---|---|
| [r/indonesia 2020-2023](https://huggingface.co/datasets/w11wo/reddit_indonesia_sarcastic) (Apache-2.0) | 2,62 juta komentar, 43,9 juta kata | bentuk kata, partikel, ejaan |
| [FineWeb-2, ind_Latn](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) (ODC-By), cuma halaman sebelum 30 November 2022 | 1.834 blog pakai gue, 2.759 blog pakai aku, 755 esai Mojok, 3.196 halaman Kaskus, media remaja, 20.000 berita | ritme, campuran baku dan santai. Dipotong sebelum ChatGPT rilis supaya pasti tulisan orang |
| Tweet dan komentar TikTok publik, Desember 2026 | 1.185 tweet, 558 komentar | kebiasaan ngetik sekarang. Dianonimkan. Yang dipakai cuma angkanya (jumlah kata, koma, ejaan), teksnya nggak ada di repo ini |
| Keluaran tiga model Claude terbaru (kecil, tengah, besar) tanpa skill | 168 teks, 22 permintaan | kebiasaan model yang sekarang |

## Beda orang dan model

Dihitung pakai `sumber/gaya.py`. Teks 70 sampai 300 kata, tweet apa adanya.

| | Blog gue | Blog aku | Mojok | r/indonesia | Tweet 2026 | Model kecil | Model tengah | Model besar |
|---|---|---|---|---|---|---|---|---|
| Koma per 100 kata | 6,1 | 5,9 | 6,8 | 6,0 | 5,7 | 8,5 | 11,1 | 9,6 |
| Kalimat 20 kata ke atas | 16% | 13% | 17% | 28% | 12% | 7% | 2% | 3% |
| Sebaran panjang kalimat (tengah) | 6,4 | 6,1 | 5,7 | 6,5 | 4,2 | 4,7 | 3,9 | 4,2 |
| "dan" yang didahului koma | 17% | 11% | 16% | 16% | 22% | 58% | 50% | 44% |
| Teks berakhir tanpa tanda baca | 12% | 15% | 5% | 17% | 51% | 0% | 3% | 6% |
| Partikel per 1.000 kata | 15 | 15 | 9 | 19 | 20 | 13 | 13 | 12 |

Komanya beda, sama panjang kalimatnya. Itu kenapa skill nulisnya lebih banyak ngomongin ritme daripada daftar kata.

Yang lain:

- **Nyampur itu normal.** Di blog gue-lo, 69% teks memuat *tidak* dan *nggak* sekaligus, dan 41% pakai lebih dari satu ejaan *nggak*. Kata gantinya yang konsisten: 98% komentar forum panjang pakai satu macam.
- **Negasi di tweet 2026:** ga 38%, gak 30%, tidak 12%, nggak 7% (ejaan yang paling sering dipakai tiap penulis). Model hampir selalu milih "nggak".
- **Koma sebelum "tapi" itu normal,** 50 sampai 72% orang pakai. Yang janggal koma sebelum *dan, terus, jadi, karena*: orang 11 sampai 25%, model 33 sampai 58%.
- **lu 6 kali lebih sering dari lo** di tweet 2026. Di blog 2010-an kebalik, lo 5 kali lu.
- **loh 4 kali lho.** *Lho*, *nah*, dan *nih* paling rame di media remaja dan akun brand.
- **Karena tetap menang.** Di forum, *karena* dan ejaannya 69%, *soalnya* 16%.
- **Kata meme cuma ada di 0 sampai 0,7% teks 2026** (23.051 teks dari TikTok, X, Threads, YouTube, Play Store). Kata gaul biasa juga jarang: 86% komentar r/indonesia yang 20 kata ke atas nggak punya satu pun.
- **Skill yang nyuruh "sambung kalimatnya" bikin tik baru.** Versi awal plugin ini nulis *soalnya, padahal, terus* 4 sampai 7 kali lebih sering dari orang. Orang manjangin kalimat pakai *yang, dan, karena, waktu*. Udah dibenerin dan dijaga di `cek.py`.

## Ketahuannya karena kelewat santai

Ini temuan yang paling telat ketemu dan paling ngubah skill-nya. Dugaan awalnya AI ketahuan karena kaku. Buat permintaan santai, yang kejadian kebalikannya: model ngebuang semua kata yang agak resmi, padahal orang tetep makai. Persen bentuk agak resmi dari tiap pasangan kata:

| Pasangan | Blog gue | Blog aku | r/indonesia | Tweet dan TikTok 2026 |
|---|---|---|---|---|
| untuk (bukan buat) | 75% | 81% | 34% | 24% |
| akan (bukan bakal) | 81% | 87% | 28% | 43% |
| dengan (bukan sama) | 65% | 71% | 21% | 27% |
| memang (bukan emang) | 63% | 78% | 20% | 21% |
| seperti (bukan kayak) | 62% | 73% | 8% | 13% |
| hanya (bukan cuma) | 53% | 61% | 5% | 7% |
| sudah (bukan udah) | 46% | 65% | 5% | 14% |
| tidak (bukan nggak) | 33% | 46% | 2% | 7% |

Dihitung dari 1.630 blog gue, 2.403 blog aku, 32.680 komentar forum, dan 755 teks X dan TikTok. "Sama" ikut kehitung waktu artinya *dan*, jadi porsi "dengan" yang asli lebih gede lagi.

Per 100 kata, kata agak resmi muncul 5,6 kali di blog gue, 6,1 di blog aku, sekitar 9 di esai Mojok, 1,2 di forum, 1,6 di X. Model yang disuruh nulis santai: di bawah 0,5, dan 75% teksnya yang 45 sampai 90 kata nggak punya satu pun.

Dua kebiasaan lain nempel di situ:

| Teks 90 sampai 180 kata | Orang (4 sumber) | Model tanpa skill | Pakai skill lama |
|---|---|---|---|
| tiga macam atau lebih kata tik (*padahal, malah, sambil, soalnya, terus, tiap, kemarin, setengah*, dst) | 1 sampai 9% | 37% | 82% |
| dua penanda waktu atau lebih (jam, pagi, kemarin sore) | 3 sampai 10% | 39% | 36% |

Versi awal plugin ini malah lebih parah dari model polos di dua hal itu (87% dan 44%). Biangnya aturannya sendiri: "tiap kata sambung sekali per tulisan" kebaca sebagai jatah yang harus dihabisin, dan tabel tata bahasanya nyuruh *untuk* diganti *buat*. Dua-duanya udah dibuang.

Yang terakhir nggak bisa dihitung mesin: **adegan pembuktian**. Disuruh nulis kangen baca buku cetak, enam dari enam versi model bikin adegan "baru sekian halaman" dan lima "nyari hp". Orang aslinya cuma bilang kangen.

## Bentuk kata yang salah di panduan lama

Panduan sebelumnya nyaranin beberapa bentuk yang ternyata hampir nggak ditulis orang. Hitungan di 43,9 juta kata r/indonesia:

| Disaranin dulu | Muncul | Yang dipakai orang | Muncul |
|---|---|---|---|
| mbuat | 70 | bikin | 78.687 |
| mbantu | 40 | bantuin, ngebantu | 2.222 dan 1.716 |
| nyukain | 2 | suka | |
| nyual | 0 | jual | |

## Ide yang kembar

Ada di [sidik-jari.md](sidik-jari.md).

## Kenapa bentuk skill-nya begini

| Keputusan | Dasarnya |
|---|---|
| Contoh plus alasan, bukan deskripsi gaya | Contoh gaya nurunin akurasi pendeteksi 2-10%, deskripsi persona nyaris nggak ngefek ([PNAS 2026](https://doi.org/10.1073/pnas.2531748123)). Tanpa penjelasan "kenapa salah", angka menangnya turun dari 54,5 ke 46,0 ([TICL](https://arxiv.org/abs/2502.08972)) |
| Contoh "versi model" diambil dari Claude sendiri | Kegagalan model lain malah bikin turun (TICL) |
| Profil suara berupa angka | Tiruan gerak 39% ke arah target kalau dikasih angka, 3% kalau cuma dikasih nama gaya ([arXiv 2612.40636](https://arxiv.org/abs/2612.40636), preprint). Yang ditiru di situ gaya model AI lain, bukan orang |
| Partikel dijelasin lewat sikap pembicara | Akurasi milih partikel di Melayu santai naik dari 43% ke 69% kalau dikasih fungsi plus sikapnya, fungsi doang 53% ([MalayPrag](https://arxiv.org/abs/2605.28782)) |
| Daftar klise ditaruh di linter, bukan di skill nulis | Larangan kata bisa bikin kata itu malah keluar atau jawabannya kependekan ([2601.08070](https://arxiv.org/abs/2601.08070), [2604.13006](https://arxiv.org/abs/2604.13006)) |
| Pegangannya cuma tujuh, SKILL.md di bawah 11 KB | Model terkuat pun mulai goyah di atas 5-6 syarat ([2608.12426](https://arxiv.org/abs/2608.12426)); skill detail kalah dari yang ringkas ([SkillsBench](https://arxiv.org/abs/2602.12670)) |
| Cek maksimal dua putaran | Diulang terus, teksnya balik ke bentuk yang disukai model ([2607.22653](https://arxiv.org/abs/2607.22653)) |
| Penilaian berpasangan dan buta | Juri absolut cuma lihat beda 3,5%, juri berpasangan 23% (2604.13006) |

Hampir semua riset itu berbahasa Inggris. Arahnya bisa dipakai, angkanya belum tentu sama buat bahasa gaul Indonesia.

## Kalibrasi pengecek

`cek.py` dites ke 2.200 teks orang dan 132 teks model. Rata-rata jumlah BENERIN per teks:

| Tulisan orang | | Tulisan model tanpa skill | |
|---|---|---|---|
| tweet 2026 | 0,11 | model kecil | 0,93 |
| r/indonesia | 0,33 | model besar | 1,50 |
| Mojok | 0,51 | model tengah | 1,70 |
| blog gue / blog aku | 0,73 / 0,96 | | |

Jadi pengecek ini juga nyolek tulisan orang, terutama blog lama. Makanya dia bukan detektor dan nggak ngasih skor "AI sekian persen".

Tiga aturan yang paling misahin (persen teks yang kena, orang lawan model, model di sini campuran yang pakai dan nggak pakai skill): kata tik numpuk 0,8% lawan 26,5%, kelewat santai 1,1% lawan 11,6%, penanda waktu numpuk 3,1% lawan 19,0%.

Aturan istilah ("surel", "tautan", "pengaturan" dan sejenisnya di teks santai) hampir nggak pernah nyolek orang: 0,09% dari 1,1 juta komentar r/indonesia dan 1,8% dari 4.593 blog. Perbandingan tiap istilah sama padanan Inggrisnya ada di `skills/benerin-bau-ai/references/kalke.md`.

## Kebahasaan

Partikel, imbuhan, dan susunan kalimat dicek ke Sneddon, *[Colloquial Jakartan Indonesian](https://openresearch-repository.anu.edu.au/items/87a2e806-d4d4-4861-a505-7ad605103a9a/full)* (2006); Djenar, Ewing & Manns, *[Style and Intersubjectivity in Youth Interaction](https://library.oapen.org/bitstream/20.500.12657/30042/1/650054.pdf)* (2018); Karàj, *[Indonesian discourse particles](https://scholarhub.ui.ac.id/wacana/vol22/iss2/3)* (2021); [IndoCollex](https://aclanthology.org/2021.findings-acl.280) (2021); KBBI VI Daring; dan Wiktionary buat etimologi. Kosakata daerah dicek ke [NusaX](https://github.com/IndoNLP/nusax) dan [NusaWrites](https://github.com/IndoNLP/nusa-writes).

## Alat

| Buat apa | Alat | Catatan |
|---|---|---|
| Nguji plugin | `claude plugin eval`, [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | kasusnya udah ada di `evals/` |
| Nyegerin slang | [Firecrawl](https://www.firecrawl.dev/) atau pencarian web biasa, [YouTube Data API](https://developers.google.com/youtube/v3/getting-started) | simpan hitungan kata sama tanggalnya, jangan komentar mentah |
| Ngecek bentuk baku | [KBBI VI Daring](https://kbbi.kemendikdasmen.go.id/) | manual, satu-satu, jangan disedot |
| Pola kata gaul | [IndoCollex](https://github.com/haryoa/indo-collex), [STIF-Indonesia](https://github.com/haryoa/stif-indonesia) | pasangan formal dan informal |
| Ngitung frekuensi | [DuckDB](https://duckdb.org/) langsung ke berkas Parquet di Hugging Face, [PySastrawi](https://github.com/har07/PySastrawi), [nlp-id](https://github.com/kumparan/nlp-id) | cuma buat riset, nggak ikut plugin |
| Linter di repo Markdown | [Vale](https://vale.sh/) | aturan pola jalan buat Bahasa Indonesia, model kalimatnya belum ada |

Yang dicoret: LanguageTool (nggak dukung Bahasa Indonesia), paket `kbbi` dan `Sastrawi` di PyPI (udah lama nggak diurus), Hunspell `id` (semua kata gaul dianggap salah ketik).

## Yang buktinya masih tipis

- Contoh kalimat logat daerah belum dibaca penutur asli tiap daerah.
- Data tweet 2026 diambil di satu hari, sekitar 1.200 teks, dan condong ke yang lagi rame hari itu.
- Rasa beberapa partikel (*dong* pamer, *lah* di awal) belum ketemu sumber akademiknya.
- Status slang gampang basi. Tanggal ceknya 26 Desember 2026.
- Threads, Instagram, dan WA nggak punya dataset terbuka yang layak, jadi kartunya lebih banyak dari contoh yang dibaca langsung.
