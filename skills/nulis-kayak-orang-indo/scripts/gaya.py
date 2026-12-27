"""Alat ukur gaya buat teks Bahasa Indonesia santai. Cuma pustaka standar (Python 3.8+).

Dipakai bareng oleh cek.py dan profil.py. Berkas induknya sumber/gaya.py;
salinan di tiap skill dibikin oleh alat/bangun.py, jadi suntingnya di sini aja.
"""
import re
import statistics as st

# Kata yang punya versi baku dan versi santai. "Indeks santai" = berapa persen yang
# ditulis versi santainya. Orang beneran nyampur, jadi 100% di teks panjang itu janggal.
PASANGAN = {
    "tidak": ("tidak tdk", "nggak ngga enggak engga gak ga gk kagak kaga ndak"),
    "sudah": ("sudah sdh telah", "udah udh dah uda"),
    "saja": ("saja", "aja aj doang doank"),
    "kalau": ("kalau jika apabila bila", "kalo klo kl klu"),
    "seperti": ("seperti", "kayak kaya kek kyk"),
    "hanya": ("hanya", "cuma cuman cm cmn"),
    "sangat": ("sangat amat", "banget bgt bngt parah"),
    "bagaimana": ("bagaimana", "gimana gmn"),
    "begitu": ("begitu demikian", "gitu gt"),
    "begini": ("begini", "gini"),
    "membuat": ("membuat", "bikin ngebuat"),
    "memang": ("memang", "emang emg"),
    "habis": ("habis setelah", "abis"),
    "teman": ("teman", "temen tmn"),
    "dapat": ("mendapat mendapatkan", "dapet dpt"),
    "sampai": ("sampai hingga", "sampe ampe"),
    "pakai": ("memakai menggunakan pakai", "pake make"),
    "lihat": ("melihat lihat", "liat ngeliat"),
    "rasa": ("merasa merasakan", "ngerasa ngerasain"),
    "ingin": ("ingin", "pengen pingin pgn"),
    "tetapi": ("tetapi namun", "tapi tp"),
    "kemudian": ("kemudian lalu", "terus trus trs"),
    "mengapa": ("mengapa", "kenapa knp ngapain"),
    "tahu": ("tahu mengetahui", "tau"),
    "bilang": ("mengatakan berkata", "bilang blg"),
    "sebentar": ("sebentar", "bentar"),
    "nanti": ("nanti", "ntar entar"),
    "uang": ("uang", "duit"),
}
BAKU = {w: k for k, (b, _) in PASANGAN.items() for w in b.split()}
SANTAI = {w: k for k, (_, s) in PASANGAN.items() for w in s.split()}

# Kata agak resmi yang tetep dipakai orang waktu nulis santai: 5-7 per 100 kata di blog, 1-2 di forum.
# Model yang disuruh santai ngebuang semuanya, dan itu malah yang bikin ketahuan.
RESMI = set(
    "untuk utk dengan dgn dalam dlm adalah adlh tidak tdk tak sudah sdh telah seperti hanya bahwa namun agar oleh tersebut sehingga "
    "merupakan akan pada kepada yaitu terhadap saat ketika jika maka para serta sangat dapat bagi hingga setiap sebuah kemudian lalu "
    "memang membuat ingin tetapi".split()
)
# Kata yang numpuk di tulisan model waktu disuruh santai. Satu-dua macam per tulisan wajar, lebih dari itu orang jarang.
TIK = {v: k for k, vs in {
    "padahal": "padahal pdhl", "malah": "malah malahan", "sambil": "sambil", "soalnya": "soalnya", "doang": "doang doank",
    "kepikiran": "kepikiran", "ternyata": "ternyata trnyata taunya", "setengah": "setengah stgh", "terus": "terus trus trs",
    "tiap": "tiap", "kemarin": "kemarin kemaren kmrn", "akhirnya": "akhirnya akhrnya", "untungnya": "untungnya untung", "duluan": "duluan",
}.items() for v in vs.split()}

PARTIKEL = set("sih dong deh kok kan lho loh nih tuh ya yah nah lah mah doang gitu gini dah toh".split())
SINGKATAN = set(
    "yg dgn krn tdk bgt udh sdh blm jg sm dr utk klo kl tp gk gmn knp org skrg bsk td jd dpt bs pd dl lg emg bkn aj "
    "cm kyk trs tmn dlm jgn hrs km aq sy brp sblm stlh msh lgi tgl smpe smua bnyk pdhl spy dg gt mksd mgkn".split()
)
GANTI_1 = {"gue/gw": "gue gw gua gwe gweh".split(), "aku": "aku aq".split(), "saya": "saya sy".split()}
GANTI_2 = {"lo/lu": "lo lu loe elo elu".split(), "kamu": "kamu".split(), "Anda": ["anda"]}

# Nama lain yang wajar diketik buat --tempat.
ALIAS = {"twitter": "x", "tweet": "x", "utas": "x", "reddit": "forum", "kaskus": "forum", "quora": "forum", "instagram": "ig", "caption": "ig",
         "facebook": "threads", "fb": "threads", "whatsapp": "wa", "chat": "wa", "ulasan": "review", "shopee": "review", "tokopedia": "review",
         "artikel": "blog", "medium": "blog", "mojok": "esai", "video": "naskah", "script": "naskah", "iklan": "jualan", "dosen": "email", "atasan": "email", "klien": "email"}

EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u203C\u2049]")
KATA = re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*")
TAWA = re.compile(r"\b(?:w[kw]{2,}k*\w*|a?w[ko]*wk\w*|h[ae]h[aeh]+|hihi\w*|xixi\w*|ngakak)\b", re.I)
KOMA = re.compile(r",(?!\d)")                     # koma desimal (5,2 juta) nggak dihitung
KUTIP = re.compile(r"[\"“][^\"”\n]{1,300}[\"”]|(?<!\w)['‘][^'’\n]{2,200}['’](?!\w)")


def kata(teks):
    return KATA.findall(teks.lower())


def kalimat(teks):
    """Potong di . ! ? … atau ganti baris. Ganti baris ikut dihitung karena di chat itu jeda."""
    keping = re.split(r"(?<=[.!?…])[\"”')\]]*\s+|\n+", teks.strip())
    return [k.strip() for k in keping if kata(k)]


def ukur(teks):
    """Angka-angka gaya satu teks."""
    w = kata(teks)
    n = len(w) or 1
    kal = kalimat(teks)
    panjang = [len(kata(k)) for k in kal] or [0]
    baku = sum(x in BAKU for x in w)
    santai = sum(x in SANTAI for x in w)
    awal = [a for a in (k.lstrip("\"'“‘(-•* ")[:1] for k in kal) if a.isalpha()]
    return {
        "kata": len(w),
        "kalimat": len(kal),
        "rata_kalimat": round(st.mean(panjang), 1),
        "sebaran_kalimat": round(st.pstdev(panjang), 1),
        "kalimat_terpanjang": max(panjang),
        "pct_kalimat_max4": round(100 * sum(x <= 4 for x in panjang) / len(panjang)),
        "pct_kalimat_min20": round(100 * sum(x >= 20 for x in panjang) / len(panjang)),
        "koma_100": round(100 * len(KOMA.findall(teks)) / n, 1),
        "seru_100": round(100 * teks.count("!") / n, 1),
        "partikel_1000": round(1000 * sum(x in PARTIKEL for x in w) / n),
        "indeks_santai": round(100 * santai / (santai + baku)) if santai + baku else None,
        "n_pasangan": santai + baku,
        "resmi_100": round(100 * sum(x in RESMI for x in w) / n, 1),
        "tik": sorted({TIK[x] for x in w if x in TIK}),
        "singkatan_100": round(100 * sum(x in SINGKATAN for x in w) / n, 1),
        "emoji_100": round(100 * len(EMOJI.findall(teks)) / n, 1),
        "pct_awal_kecil": round(100 * sum(a.islower() for a in awal) / len(awal)) if awal else 0,
        "tawa": len(TAWA.findall(teks)),
    }
