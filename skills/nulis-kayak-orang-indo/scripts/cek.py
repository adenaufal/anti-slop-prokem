#!/usr/bin/env python3
"""Cek draf Bahasa Indonesia santai: bagian mana yang masih kebaca buatan mesin.

  python3 cek.py draf.txt --tempat x
  python3 cek.py draf.txt --tempat blog --sumber asli.txt    # sekalian cari fakta baru yang nyelip
  cat draf.txt | python3 cek.py - --tempat wa --json

Tempat: x, tiktok, ig, threads, wa, forum, review, blog, esai, naskah, jualan, linkedin, email.
Chat ke dosen, atasan, klien, dan CS pakai email.

BENERIN = hampir selalu perlu diubah. CEK = lihat konteksnya, boleh dibiarin.
Batas angkanya dikalibrasi ke tulisan orang Indonesia asli (lihat docs/riset.md di repo).
Ini bukan detektor AI: hasil bersih nggak berarti "lolos", hasil kotor nggak berarti buatan mesin.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gaya  # noqa: E402

TEMPAT = "x tiktok ig threads wa forum review blog esai naskah jualan linkedin email".split()
NGETIK = {"x", "tiktok", "ig", "wa", "forum"}          # tempat orang ngetik di HP, serba pendek
RAPI = {"esai", "linkedin", "email"}                    # tempat bentuk baku memang wajar
SAMBUNG = re.compile(r"\S*[^\W\d_][\"'”)]?, (?:dan|terus|trus|jadi|karena|lalu|pas|sampai|sampe|makanya) \S+", re.I)

# (id, tingkat, pola, pesan). Tingkat 2 = BENERIN, 1 = CEK.
POLA = [
    ("kontras", 2, r"\bbukan(?:nya)? (?:cuma|hanya|sekadar|sekedar|soal|tentang|karena)\b[^.!?\n]{2,70}?(?:,|\.|;) ?(?:tapi|tetapi|melainkan|ini soal|itu soal|ini tentang)\b",
     "kontras palsu 'bukan X, tapi Y'. Kalau nggak ada yang bilang X, tulis Y-nya aja"),
    ("kontras", 2, r"\b(?:nggak|gak|ga|tidak|tak) (?:cuma|hanya|sekadar)\b[^.!?\n]{2,70}\b(?:tapi|tetapi|melainkan)(?: juga)?\b",
     "'nggak cuma X tapi juga Y'. Sebut dua-duanya langsung, atau pilih satu"),
    ("kontras", 2, r"\bbukan (?:\w+ ){0,2}\w+nya,? (?:tapi|melainkan) (?:\w+ ){0,2}\w+nya\b",
     "kontras palsu 'bukan X-nya, tapi Y-nya'. Kalau nggak ada yang bilang X, tulis Y-nya aja"),
    ("kontras", 2, r"\b(?:nggak|ngga|gak|ga|tidak|tak) selalu (?:soal|tentang|harus)\b[^.!?\n]{2,70}\b(?:tapi|tetapi|melainkan)\b",
     "'nggak selalu soal X, tapi soal Y'. Bilang Y-nya aja, sebagai yang dirasain orangnya"),
    ("petuah", 2, r"\b(?:aku|gue|gw|gua|saya|kami|kita) (?:jadi |pun |juga |akhirnya )?belajar (?:kalau|kalo|bahwa|satu hal)\b"
     r"|\b(?:dari|lewat) (?:\w+ ){1,4}?(?:aku|gue|gw|gua|saya|kami|kita) (?:jadi |pun |juga |akhirnya )?belajar\b",
     "petuah 'aku belajar bahwa ...'. Sebut yang bikin seneng atau kesel, nggak usah jadi pelajaran"),
    ("adegan", 2, r"\b(?:di ?situ|di titik itu|saat itu|detik itu)(?: juga)?,? (?:gue|gw|gua|aku|saya) (?:cuma |langsung |baru )?(?:di[ae]m|bengong|terdiam|sadar|tertegun)\b",
     "adegan hening sebelum hikmah. Ceritain kejadian berikutnya aja"),
    ("tanya-jawab", 2, r"(?:^|[.!?\n]\s*)(?:Hasilnya|Jawabannya|Masalahnya|Solusinya|Alasannya|Minusnya|Plusnya|Kuncinya|Rahasianya|Kenapa|Dan jujur|Jujur|Worth it)\? (?=[A-Z])",
     "nanya sendiri dijawab sendiri. Jadiin satu kalimat biasa"),
    ("tanya-jawab", 2, r"(?:^|[.!?\n]\s*)(?:[\w-]+ ){0,2}[\w-]{3,}nya\? [A-Z][\w'-]*(?: [\w',-]+){0,7}[.!]",
     "nanya sendiri dijawab sendiri. Jadiin satu kalimat biasa"),
    ("tempelan", 2, r"\b(?:plot twist|spoiler(?: alert)?|fun fact|hot take|pro tip)\s*:",
     "label tempelan. Orang bilangnya 'eh ternyata', 'taunya'"),
    ("petuah", 2, r"\b(?:pada akhirnya|di penghujung hari|yang (?:terpenting|paling penting) (?:adalah|itu)|karena pada akhirnya|pelajaran(?:nya)? (?:hari ini|dari (?:hari|cerita|semua) ?(?:itu|ini)?)|yang (?:aku|gue|saya) pelajari dari)\b",
     "petuah. Berhenti di kejadian terakhir"),
    ("pembuka", 2, r"\b(?:di era (?:digital|modern|serba)|seiring (?:perkembangan|berjalannya) (?:zaman|waktu)|tahukah (?:kamu|anda)|pernah(?:kah)? (?:nggak|gak|ga|kamu|anda)(?: sih)?(?: kamu)? (?:merasa|ngerasa|kepikiran)|tak (?:dapat|bisa) dipungkiri|di tengah (?:gempuran|hiruk))\b",
     "pembuka yang cocok buat semua topik. Mulai dari kejadiannya"),
    ("admin", 2, r"\b(?:yuk,? simak|simak (?:ulasan|penjelasan)|halo,? (?:sobat|guys|gaes|semuanya)|hai,? (?:sobat|guys)|sobat \w+|stay tuned|kece badai|dijamin (?:bikin|nggak|gak|ga)|jangan sampai (?:ketinggalan|kelewatan)|tunggu apa lagi|siapa nih yang)\b",
     "suara admin brand, bukan orang"),
    ("iklan", 2, r"\b(?:lumer di mulut|berkualitas tinggi|bahan(?:-bahan)? pilihan|menghadirkan (?:sensasi|cita ?rasa|kelezatan|pengalaman)|setiap gigitan|segera pesan|(?:sebelum|keburu) kehabisan|memanjakan (?:lidah|mata|anda)|dibuat dengan (?:penuh )?cinta)\b",
     "klaim brosur. Ganti yang bisa dicek: ukuran, harga, isinya, kapan bisa diambil"),
    ("kalke", 1, r"\b(?:pada akhir hari|(?:itu|ini) adalah (?:momen|saat|waktu) (?:ketika|di mana)|adalah tentang|membuat perbedaan|di luar sana|ke level (?:berikutnya|selanjutnya)|berhenti sejenak dan)\b",
     "terjemahan harfiah dari Inggris, padanannya ada di kalke.md skill benerin-bau-ai"),
    ("kontras", 1, r"\bbukan (?:cuma|hanya|sekadar) soal\b", "'bukan cuma soal X'. Langsung sebut hal yang satunya"),
    ("ajakan", 1, r"\b(?:komen(?:tar)? (?:di bawah|ya|dong)|tulis di (?:kolom )?komen\w*|(?:kamu|kalian|lo|lu) tim (?:mana|\w+ apa)|setuju (?:nggak|gak|ga)\?|gimana menurut (?:kamu|kalian|lo)|share ke temen|follow buat)\b",
     "ajakan komen. Pakai cuma kalau memang diminta"),
    ("sejagat", 1, r"\b(?:kita semua|semua orang) (?:pasti|pernah|tahu|tau|butuh)\b|\bsiapa sih yang (?:nggak|gak|ga|tidak)\b",
     "ngomong atas nama semua orang. Ganti satu orang yang jelas, atau 'gue'"),
    ("urutan", 2, r"\b(?:Satu|Pertama),? [\s\S]{10,600}?[.!?\n]\s*(?:Dua|Kedua),? [\s\S]{10,600}?[.!?\n]\s*(?:Tiga|Ketiga|Tapi yang paling)\b",
     "teori satu-dua-tiga. Ambil satu yang paling kena, buang sisanya"),
    ("asisten", 2, r"\b(?:berikut (?:adalah|ini) |semoga (?:membantu|bermanfaat)|jangan ragu untuk|tentu(?: saja)?! |\[nama|sebagai AI)\b",
     "sisa omongan asisten"),
    ("pengumuman", 1, r"\bresmi (?:jadi|masuk|menjadi)\b", "lelucon 'resmi jadi ...' keluar terus dari model. Bilang kejadiannya aja kalau bukan pengumuman beneran"),
    ("hening", 1, r"\b(?:entah kenapa rasanya|ada (?:rasa|sesuatu) yang (?:hilang|kosong|beda)|lega,? tapi (?:juga )?(?:ada |agak )?(?:kosong|sepi|aneh)\w*)\b",
     "rasa campur aduk versi pabrik. Bilang yang kejadian"),
]

# Detail yang keluar berulang dari model di sesi yang terpisah (diukur, lihat docs/sidik-jari.md).
PASARAN = [
    r"(?:kayak|seperti|berasa) (?:di)?isi (?:galon|batu)\w*", r"pegangan (?:tembok|tangga|pager|dinding)", r"selagi masih (?:panas|anget)",
    r"badan(?:ku|nya| gue)? rupanya belum", r"belum (?:dikabari|dikasih tahu)", r"biar (?:keliatan|kelihatan) niat",
    r"resmi masuk kategori", r"jam sebelas malem", r"(?:nyuci|cuci) panci", r"kucing oren", r"abang parkir",
    r"nggak bisa dikondisikan", r"ngitung ulang (?:karena|soalnya|saking)", r"masih jauh (?:nggak|gak|ga)", r"menit lebih awal",
    r"dompet (?:lagi )?(?:nangis|menjerit|diet)", r"saksi bisu", r"tau-tau udah jam", r"(?:gorengan|es teh) (?:dingin|anget)",
    r"ujung-ujungnya (?:gue|aku) (?:yang )?(?:ketawa|kalah)", r"jadwal(?:nya)? (?:cuma|tinggal) wacana", r"setengah meleleh",
    r"penghinaan pribadi", r"(?:kaki|lutut|punggung|pinggang|jempol|perut)(?:ku|nya)?(?: gue| gw| saya)? (?:\w+ )?(?:protes|menyerah|demo|menjerit)", r"level dewa", r"bel istirahat bunyi",
]

# Bentuk yang nggak dipakai orang (nyaris nol di 44 juta kata forum Indonesia).
NGAWUR = {
    "mbuat": "bikin", "mbantu": "bantuin / ngebantu", "mbeli": "beli", "mbaca": "baca", "mbayar": "bayar", "nyukain": "suka",
    "sukain": "suka", "nyual": "jual", "njual": "jual", "nyawab": "jawab", "njawab": "jawab", "ndapet": "dapet",
    "ndengerin": "dengerin", "ngebeli": "beli", "ngeambil": "ngambil", "ngetulis": "nulis", "sante": "santai", "maken": "makan",
    "jalen": "jalan", "bulen": "bulan", "oreng": "orang", "puleng": "pulang", "sekareng": "sekarang", "bilengin": "bilangin",
    "membantuin": "bantuin", "mencariin": "nyariin", "menungguin": "nungguin", "membeliin": "beliin", "membuatin": "bikinin",
    "mendengerin": "dengerin", "menemenin": "nemenin", "meliatin": "ngeliatin", "merasain": "ngerasain", "ngemain": "main",
    "keserah": "terserah", "menyarii": "nyari",
}
# Padanan baku yang di tulisan santai kalah telak dari istilah Inggrisnya (tabelnya di kalke.md skill benerin-bau-ai).
TETAP_INGGRIS = {
    "surel": "email", "gim": "game", "tautan": "link", "pranala": "link", "mengunduh": "download", "diunduh": "didownload",
    "mengunggah": "upload / posting", "diunggah": "diupload / diposting", "daring": "online", "luring": "offline", "gawai": "HP",
    "swafoto": "selfie", "tenggat": "deadline", "galat": "error", "peladen": "server", "kata sandi": "password",
    "tangkapan layar": "screenshot", "pengisi daya": "charger", "suasana hati": "mood", "umpan balik": "feedback",
    "memberdayakan": "empowering",
}
KONEKTIF = ("oleh karena itu", "oleh sebab itu", "dengan demikian", "selain itu", "meskipun demikian", "namun demikian",
            "lebih lanjut", "di sisi lain", "sebagai kesimpulan", "secara keseluruhan", "hal ini", "hal tersebut")
WAKTU = re.compile(r"\b(?:pagi|siang|sore|malam|malem|subuh|magrib|maghrib|kemarin|kemaren|kmrn|tadi|jam|pukul|setengah|semalam|semalem)\b", re.I)
SAMBUNGAN = {"soalnya", "terus", "trus", "trs", "padahal", "pdhl", "jadi", "jd", "makanya"}
KOMBO_MUSTAHIL = re.compile(r"\b(sih dong|dong sih|sih deh|deh sih|deh dong|dong deh|deh kok|kok dong|lho sih|kan dong|kan deh)\b", re.I)

# Slang yang puncaknya udah lewat. Boleh kalau tokohnya memang seumur itu, nostalgia, atau ngeledek diri sendiri.
BASI = {
    "ciyus": "2012", "miapah": "2012", "kamseupay": "2012", "cemungudh": "2012", "ashiap": "2019", "mantul": "2019", "santuy": "2019",
    "kuy": "2019", "skuy": "2019", "ngab": "2020", "jujurly": "2021", "membagongkan": "2021", "ngohkey": "2021", "mengcapek": "2021",
    "slebew": "2021", "meninggoy": "2021", "sefruit": "2021", "ygy": "2022", "mlyt": "2022", "bestie": "2022", "pargoy": "2022",
    "gwenchana": "2023", "gemoy": "2024", "skibidi": "2024", "sigma": "2024", "rizz": "2024", "stecu": "2025", "kece": "1980-an",
    "sob": "2000-an", "genks": "2010-an", "zaman now": "2017", "menyala abangku": "2024", "no debat": "2023",
    "cekidot": "2010-an", "jijay": "2010-an", "ababil": "2010-an", "ogut": "1990-an", "telmi": "2000-an", "masbuloh": "2012", "mengsedih": "2021",
    "akhlakless": "2021", "misqueen": "2020", "mleyot": "2022", "meleyot": "2022", "very demure": "2024",
}


def cuplik(teks, awal, akhir, lebar=22):
    a, b = max(0, awal - lebar), min(len(teks), akhir + lebar)
    return ("..." if a else "") + re.sub(r"\s+", " ", teks[a:b]).strip() + ("..." if b < len(teks) else "")


HURUF = {k: i for i, k in enumerate("nol satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas".split())}
HURUF.update(seratus=100, seribu=1000, sejuta=10**6)
PENGALI = {"puluh": 10, "ratus": 100, "ribu": 1000, "juta": 10**6}


def angka_huruf(teks):
    """Nilai angka yang ditulis pakai huruf: "tiga puluh lima ribu" jadi 35000, "empat atau lima" jadi 4 dan 5."""
    out, utuh, kecil = set(), 0, None
    for w in re.findall(r"[^\W\d_]+|[^\w\s]", teks.lower()) + ["."]:
        if w in HURUF and (kecil is None or kecil % 10 == 0 and kecil > HURUF[w] < 100):
            kecil = (kecil or 0) + HURUF[w]
        elif w == "belas" and kecil is not None:
            kecil += 10
        elif w in ("puluh", "ratus") and kecil is not None:
            kecil = kecil - kecil % 10 + kecil % 10 * PENGALI[w]
        elif w in ("ribu", "juta") and (kecil is not None or utuh):
            utuh, kecil = utuh + (kecil or 1) * PENGALI[w], None
        else:
            if kecil is not None or utuh:
                out.add(float(utuh + (kecil or 0)))
            utuh, kecil = 0, HURUF.get(w)
    return out


KALI = {"rb": 1e3, "ribu": 1e3, "k": 1e3, "jt": 1e6, "juta": 1e6, "m": 1e9, "miliar": 1e9}


def baca_angka(teks):
    """[(tulisan aslinya, nilainya)]. 85.000, 85rb, dan 85 ribu dianggap sama; 07.00 sama dengan jam 7."""
    out = []
    for m in re.finditer(r"(\d+(?:[.,:]\d+)*)(?:\s?(rb|ribu|k|jt|juta|m|miliar)\b)?", teks.lower()):
        s, kali = m.group(1), KALI.get(m.group(2), 1)
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", s):
            nilai = float(s.replace(".", ""))
        elif re.fullmatch(r"\d{1,2}[.:]00", s):
            nilai = float(s[:-3])
        else:
            nilai = s.replace(",", ".")
            nilai = float(nilai) if re.fullmatch(r"\d+(?:\.\d+)?", nilai) else nilai
        out.append((m.group(0).strip(), nilai * kali if isinstance(nilai, float) else nilai))
    return out


def periksa(teks, tempat="blog", sumber=None):
    """Kembalikan (temuan, angka). temuan = daftar dict: tingkat, id, pesan, bukti."""
    u = gaya.ukur(teks)
    n = u["kata"]
    kal = gaya.kalimat(teks)
    pj = [len(gaya.kata(k)) for k in kal]
    out = []

    def lapor(tingkat, id_, pesan, bukti=""):
        out.append({"tingkat": "BENERIN" if tingkat == 2 else "CEK", "id": id_, "pesan": pesan, "bukti": bukti})

    # --- ritme ---
    batas_koma = 12.5 if n < 60 else 10.5            # persentil 90 tulisan manusia per panjang teks
    sambung = SAMBUNG.findall(teks)
    if tempat != "email" and n >= 25 and u["koma_100"] > batas_koma:
        lapor(2, "koma", f"koma {u['koma_100']} per 100 kata, orang biasanya 4-7. Buang yang sebelum kata sambung, sisanya biarin kalau memang misahin hal",
              " | ".join(sambung[:4]))
    elif tempat not in ("wa", "tiktok", "naskah", "jualan", "email") and n >= 80 and u["koma_100"] < 1.5:
        lapor(1, "koma-kurang", f"koma cuma {u['koma_100']} per 100 kata, orang 4-7. Kalimatnya jadi ngos-ngosan, balikin beberapa yang misahin hal")
    elif tempat not in RAPI and n >= 40 and len(sambung) >= 3 and 100 * len(sambung) / n > 2.2:
        lapor(1, "koma-sambung", f"{len(sambung)} koma nempel sebelum dan/terus/jadi/karena. Orang cuma ngasih koma di situ 1 dari 6 kali", " | ".join(sambung[:4]))
    if len(kal) >= 6 and u["sebaran_kalimat"] < (3.5 if n < 110 else 4.2) and tempat not in ("jualan", "naskah", "email"):
        lapor(1 if tempat in ("x", "threads", "ig", "tiktok", "wa") else 2, "rata",
              f"panjang kalimat rata semua (sebaran {u['sebaran_kalimat']}, orang sekitar 6). Gabung 2-3 kalimat yang udah ada jadi satu, pakai yang/dan/karena/tapi")
    if n >= 60 and u["kalimat_terpanjang"] < (17 if n < 110 else 18 if n < 180 else 20) and tempat not in ("jualan", "naskah", "wa", "email"):
        lapor(2, "pendek-pendek", f"kalimat terpanjang cuma {u['kalimat_terpanjang']} kata, orang cerita biasanya ada yang nyerocos sampai 25-30. Gabung yang udah ada, jangan nambah isi")
    if len(kal) >= 8 and u["pct_kalimat_max4"] > 38 and tempat not in ("wa", "jualan", "naskah"):
        lapor(1, "patah", f"{u['pct_kalimat_max4']}% kalimat cuma 1-4 kata. Kebanyakan jeda dramatis")
    baris = [b for b in re.split(r"\n\s*\n", teks) if gaya.kata(b)]
    solo = [b for b in baris if len(gaya.kata(b)) <= 6 and not re.match(r"[\s#*\d\[(-]", b)]
    if tempat in ("blog", "esai", "forum", "linkedin") and len(solo) >= 2 and len(baris) >= 5:
        lapor(2, "baris-dramatis", "kalimat pendek dijadiin paragraf sendiri biar dramatis. Tempelin ke paragraf sebelahnya", " | ".join(s.strip() for s in solo[:3]))

    # --- ketikan ---
    w = gaya.kata(teks)
    himpun = set(w)
    if tempat in NGETIK and "nggak" in himpun and not himpun & {"ga", "gak", "gk", "ngga", "tidak", "enggak", "kaga", "kagak"}:
        lapor(1, "nggak", "'nggak' cuma dipilih 7% penulis tweet 2026. Yang diketik orang: ga (38%), gak (30%)")
    if tempat in ("x", "tiktok", "wa") and len(kal) >= 3 and all(k.rstrip()[-1:] == "." for k in kal):
        lapor(1, "titik", "semua kalimat ditutup titik. Di tweet asli cuma 13% teks yang berakhir titik")
    if tempat in ("blog", "esai", "linkedin") and n >= 45 and u["resmi_100"] < (1 if n < 90 else 2):
        lapor(2 if n >= 90 and u["resmi_100"] < 1 else 1, "kelewat-santai",
              f"kata agak resmi {u['resmi_100']} per 100 kata, blog santai orang asli 5-7. Balikin sebagian: buat jadi untuk, sama jadi dengan, bakal jadi akan, emang jadi memang, udah jadi sudah")
    macam, batas_tik = len(u["tik"]), (3 if n < 180 else 5 if n < 450 else n // 90)
    if tempat != "email" and macam >= batas_tik:
        lapor(2 if macam > batas_tik else 1, "tik-numpuk",
              f"{macam} macam kata tik: {', '.join(u['tik'])}. Di teks orang sepanjang ini biasanya nol sampai dua. Hapus, atau pakai karena/dan/tapi")
    cap = {m.group(0).lower() for m in WAKTU.finditer(teks)} - {m.group(0).lower() for m in WAKTU.finditer(sumber or "")}
    if tempat not in RAPI | {"jualan", "wa", "naskah"} and n < 180 and len(cap) >= (2 if n < 90 else 3):
        lapor(1, "cap-waktu", f"penanda waktu numpuk ({', '.join(sorted(cap))}). Yang bukan dari user hapus aja, orang jarang nyebut sampai dua")
    if n >= 60 and u["n_pasangan"] >= 5 and (u["indeks_santai"] or 0) < 15 and tempat not in RAPI:
        lapor(2, "kaku", f"cuma {u['indeks_santai']}% kata yang versi santai. Kebaca surat edaran")
    for salah, benar in NGAWUR.items():
        if salah in himpun:
            lapor(2, "bentuk-ngawur", f"'{salah}' nggak dipakai orang, pakai: {benar}")
    if tempat not in RAPI:
        baku = [b for b in TETAP_INGGRIS if re.search(rf"\b{b}(?:nya|ku|mu)?\b", teks.lower())]
        if baku:
            lapor(1, "istilah", "istilah yang di omongan tetap Inggris: " + ", ".join(f"{b} -> {TETAP_INGGRIS[b]}" for b in baku))
    m = re.search(r"\b(?:men|mem|meng|meny)[a-z]{3,}in\b", teks.lower())
    if m and m.group(0) not in ("mencerminkan", "meyakin", "memimpin", "mengizin", "menjamin", "mendingin", "mengawin", "memungkin", "membatin", "mendingin"):
        if not re.search(r"(?:mungkin|yakin|pimpin|izin|jamin|dingin|kawin|batin|cermin|lilin|disiplin|angin)$", m.group(0)):
            lapor(2, "bentuk-ngawur", f"'{m.group(0)}': awalan baku ketemu akhiran -in. Pilih nyari-/nge-/tanpa awalan + in, atau baku penuh")
    if "—" in teks and tempat not in RAPI:
        lapor(1, "dash", "em dash di tulisan santai. Ganti koma, kurung, atau titik")

    # --- kata ganti ---
    luar = gaya.KUTIP.sub(" ", teks)
    wl = gaya.kata(luar)
    for nama, grup in (("diri sendiri", gaya.GANTI_1), ("lawan bicara", gaya.GANTI_2)):
        ada = {g: sum(x in v for x in wl) for g, v in grup.items()}
        ada = {g: c for g, c in ada.items() if c}
        if len(ada) > 1:
            lapor(2 if min(ada.values()) >= 2 else 1, "kata-ganti", f"kata ganti {nama} nyampur: " + ", ".join(f"{g} {c}x" for g, c in ada.items())
                  + ". Ejaan boleh belang, kata ganti jangan")
    if any(x in wl for x in ("gue", "gw", "gua")) and any(x in wl for x in ("kamu", "anda")) and "lo" not in wl and "lu" not in wl:
        lapor(1, "kata-ganti", "gue ketemu kamu/Anda. Pasangan gue itu lo/lu")

    # --- pola retorika ---
    for id_, tingkat, pola, pesan in POLA:
        if id_ == "urutan" and tempat in RAPI | {"jualan"}:
            continue
        if id_ == "ajakan" and tempat == "jualan":
            continue
        for m in list(re.finditer(pola, teks, re.I if id_ not in ("tanya-jawab", "urutan") else 0))[:2]:
            if id_ == "tanya-jawab" and any(t["id"] == id_ and m.group(0).strip(" .!?\n")[:12] in t["bukti"] for t in out):
                continue
            lapor(tingkat, id_, pesan, cuplik(teks, m.start(), min(m.end(), m.start() + 90)))
    mirip = [m for m in re.finditer(r"\b(?:kayak|kaya|kek|seperti|ibarat|bak|laksana|berasa) (?!gini|gitu|begini|begitu|biasa|nya|apa|yang|di|ga|gak|nggak|udah|lagi|ini|itu)\w+", teks, re.I)]
    if len(mirip) > max(1, n / 130):
        lapor(2, "perumpamaan", f"{len(mirip)} perumpamaan di {n} kata. Sisain satu, sisanya bilang apa adanya",
              " | ".join(cuplik(teks, m.start(), m.end(), 12) for m in mirip[:3]))
    trio = re.findall(r"[^\W\d_]+(?: [^\W\d_]+){0,3}, (?:[^\W\d_]+ ){1,4}?(?:dan|sama|atau|plus) [^\W\d_]+", teks)
    if len(trio) > max(1, n / 110):
        lapor(1, "trio", f"{len(trio)} daftar 'a, b, dan c'. Pilih satu-dua barang aja", " | ".join(trio[:2]))
    for b in baris:
        q = gaya.KUTIP.findall(b)
        if len(q) >= 3 and max(len(gaya.kata(x)) for x in q) <= 9:
            lapor(2, "dialog-beruntun", "tiga kutipan pendek dijejer. Sisain satu, atau ceritain aja intinya", " ".join(q[:3]))
            break
    for p in PASARAN:
        m = re.search(p, teks, re.I)
        if m:
            lapor(2, "pasaran", "detail pasaran: ini keluar terus dari model walau sesinya beda. Ganti detail dari orangnya, atau hapus", cuplik(teks, m.start(), m.end()))
    if tempat not in RAPI:
        kf = [k for k in KONEKTIF if re.search(r"\b" + k + r"\b", teks, re.I)]
        if kf:
            lapor(2, "konektif", "penghubung makalah: " + ", ".join(kf) + ". Hapus, atau tapi/makanya/udah gitu")

    # --- suara admin & slang ---
    lnn = {x: w.count(x) for x in ("nah", "lho", "nih", "yuk")}
    if n and sum(lnn.values()) * 1000 / n > 18 and sum(lnn.values()) >= 3:
        lapor(1, "admin", "nah/lho/nih/yuk kebanyakan, ini ciri media remaja sama admin. Yang dipakai orang: sih, kan, tuh, gitu",
              ", ".join(f"{k} {v}x" for k, v in lnn.items() if v))
    if u["seru_100"] > 2.5 and teks.count("!") >= 3:
        lapor(2, "seru", f"{teks.count('!')} tanda seru di {n} kata")
    ujung = [b for b in teks.splitlines() if b.strip()]
    if len(ujung) >= 3 and sum(bool(gaya.EMOJI.search(b.strip()[-4:])) for b in ujung) >= 0.6 * len(ujung):
        lapor(2, "emoji", "emoji di ujung hampir tiap baris")
    if len(re.findall(r"#\w+", teks)) > 4:
        lapor(1, "tagar", "tagar kebanyakan")
    basi = [f"{k} ({v})" for k, v in BASI.items() if re.search(r"\b" + re.escape(k) + r"\b", teks, re.I)]
    if basi:
        lapor(2 if len(basi) > 1 else 1, "slang-basi", "slang yang puncaknya udah lewat: " + ", ".join(basi))
    m = KOMBO_MUSTAHIL.search(teks)
    if m:
        lapor(2, "partikel", f"'{m.group(0)}' nggak pernah dipasangin orang")
    n_partikel = sum(x in gaya.PARTIKEL for x in w)
    if n_partikel >= 5 and u["partikel_1000"] > (110 if tempat in ("naskah", "wa", "tiktok") else 75):
        lapor(1, "partikel", f"partikel {u['partikel_1000']} per 1.000 kata, orang paling cerewet pun sekitar 45")
    for kata, macam in (("soalnya", {"soalnya"}), ("padahal", {"padahal", "pdhl"})):
        c = sum(x in macam for x in w)
        if c >= 2 and c * 180 > n:
            lapor(2, "tik", f"'{kata}' {c} kali. Di tulisan orang sepanjang ini hampir selalu nol atau sekali. Ganti karena, atau sambung biasa")
    sambungan = sum(x in SAMBUNGAN for x in w)
    if sambungan >= 4 and 100 * sambungan / max(n, 1) > 3.9:
        lapor(1, "sambungan", f"terus/soalnya/jadi/padahal/makanya {sambungan} kali di {n} kata, orang paling banyak 3-4 per 100. Ganti yang, dan, karena, waktu, atau pisah")
    nudah = sum(x in {"udah", "udh", "dah", "sudah"} for x in w)
    if nudah >= 4 and 100 * nudah / max(n, 1) > 3:
        lapor(1, "udah", f"'udah' {nudah} kali di {n} kata. Hapus yang nggak ngubah arti")
    if w.count("banget") + w.count("bgt") > max(2, n / 60):
        lapor(1, "banget", "'banget' kebanyakan. Ganti kejadiannya, atau hapus")

    # --- fakta baru (mode nyunting) ---
    if sumber is not None:
        asal = sumber.lower()
        ada = {n for _, n in baca_angka(sumber)} | angka_huruf(sumber)
        angka = sorted({a for a, n in baca_angka(teks) if n not in ada})
        nama = set()
        for k in kal:
            for m in re.finditer(r"(?<=[a-z,] )[A-Z][a-z]{2,}\b", k):
                if m.group(0).lower() not in asal:
                    nama.add(m.group(0))
        if angka or nama:
            lapor(2, "fakta-baru", "nggak ada di teks asal: " + ", ".join(angka + sorted(nama)) + ". Hapus kecuali memang dikasih orangnya")

    out.sort(key=lambda t: t["tingkat"] != "BENERIN")
    return out, u


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("berkas", help="berkas teks, atau - buat stdin")
    ap.add_argument("--tempat", type=lambda t: gaya.ALIAS.get(t.lower(), t.lower()), choices=TEMPAT, default="blog")
    ap.add_argument("--sumber", help="teks asal, buat nyari angka/nama baru yang nyelip")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    teks = sys.stdin.read() if a.berkas == "-" else open(a.berkas, encoding="utf-8").read()
    if not gaya.kata(teks):
        sys.exit("teksnya kosong")
    temuan, angka = periksa(teks, a.tempat, open(a.sumber, encoding="utf-8").read() if a.sumber else None)
    if a.json:
        json.dump({"tempat": a.tempat, "temuan": temuan, "angka": angka}, sys.stdout, ensure_ascii=False, indent=1)
        print()
        return
    if not temuan:
        print("bersih. Baca sekali lagi pakai kuping, terus kirim.")
    for t in temuan[:12]:
        print(f"{t['tingkat']:<8}[{t['id']}] {t['pesan']}" + (f"\n         -> {t['bukti']}" if t["bukti"] else ""))
    if len(temuan) > 12:
        print(f"(+{len(temuan) - 12} lagi)")
    print(f"\n{angka['kata']} kata, {angka['kalimat']} kalimat (rata-rata {angka['rata_kalimat']}, terpanjang {angka['kalimat_terpanjang']}), "
          f"koma {angka['koma_100']}/100 kata, partikel {angka['partikel_1000']}/1.000" + (f", santai {angka['indeks_santai']}%" if angka["indeks_santai"] is not None else ""))


if __name__ == "__main__":
    main()
