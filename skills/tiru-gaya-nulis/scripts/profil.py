#!/usr/bin/env python3
"""Ukur gaya nulis seseorang dari contoh tulisannya, lalu cocokin draf baru ke situ.

  python3 profil.py contoh1.txt contoh2.txt --simpan profil-gaya.md
  python3 profil.py semua.txt                         # satu berkas, contoh dipisah baris ---
  python3 profil.py --uji draf.txt --profil profil-gaya.md

Yang disimpan cuma angka dan bentuk kata, bukan isi tulisannya.
"""
import argparse
import json
import os
import re
import statistics as st
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gaya  # noqa: E402

SAMBUNG = "terus trus trs tapi tp jadi soalnya makanya karena krn karna padahal malah cuma cuman abis habis pas kalo kalau klo biar mending lagian apalagi namun sedangkan sehingga".split()
SAPAAN = "kak ka bang bro sis mas mbak mba pak bu cuy bre gan min guys gaes bestie say beb lur rek".split()
UMUM = set(
    "yang yg di ke dari dan itu ini ada aku gue gw gua saya kamu lo lu dia kita mereka mau bisa udah sudah lagi juga aja saja ya nggak gak ga tidak buat untuk "
    "sama dengan kalo kalau tapi jadi terus kayak seperti banget bgt orang hari apa gimana kenapa karena masih baru belum bukan lebih banyak semua satu dua nya sih kan "
    "kok deh dong tuh nih lah gitu gini doang cuma pas abis waktu dulu nanti tadi kemarin besok sekarang atau akan pada oleh para adalah dalam bagi harus punya kata bilang "
    "tau tahu lihat liat dapet dapat kerja pakai pake sampai sampe satu tiga orang2 hal jam setelah sebelum makan rumah".split()
)
PISAH = re.compile(r"^\s*-{3,}\s*$", re.M)


def baca(berkas):
    contoh = []
    for b in berkas:
        teks = sys.stdin.read() if b == "-" else open(b, encoding="utf-8").read()
        contoh += [t.strip() for t in PISAH.split(teks) if gaya.kata(t)]
    return contoh


def ujung(teks):
    t = teks.rstrip()
    if gaya.EMOJI.search(t[-3:]):
        return "emoji"
    if t.endswith("..") or t.endswith("…"):
        return "titik-titik"
    return {".": "titik", "?": "tanya", "!": "seru"}.get(t[-1:], "tanpa tanda baca")


def hitung(contoh):
    semua = "\n".join(contoh)
    w = gaya.kata(semua)
    c = Counter(w)
    n = len(w)
    kal = [k for t in contoh for k in gaya.kalimat(t)]
    pj = [len(gaya.kata(k)) for k in kal]
    ejaan = {}
    for kunci, (baku, santai) in gaya.PASANGAN.items():
        pakai = Counter({x: c[x] for x in baku.split() + santai.split() if c[x]})
        if sum(pakai.values()) >= 2:
            ejaan[kunci] = dict(pakai.most_common(4))
    isi = Counter()
    for t in contoh:
        isi.update({x for x in gaya.kata(t) if len(x) > 3 and x not in UMUM and x not in gaya.PARTIKEL})
    ganda = re.findall(r"\b[a-z]{3,}(?:2|²)\b", semua.lower())
    ulur = re.findall(r"\b\w*?([a-z])\1{2,}\w*\b", semua.lower())
    return {
        "contoh": len(contoh),
        "kata": n,
        "panjang_teks_tengah": int(st.median(len(gaya.kata(t)) for t in contoh)),
        "kata_per_kalimat": round(st.mean(pj), 1),
        "sebaran_kalimat": round(st.pstdev(pj), 1),
        "kalimat_terpanjang": max(pj),
        "koma_per_100": round(100 * len(gaya.KOMA.findall(semua)) / n, 1),
        "seru_per_100": round(100 * semua.count("!") / n, 1),
        "kurung_per_100": round(100 * semua.count("(") / n, 1),
        "partikel_per_1000": round(1000 * sum(x in gaya.PARTIKEL for x in w) / n),
        "partikel_favorit": dict(Counter({x: c[x] for x in gaya.PARTIKEL if c[x]}).most_common(6)),
        "kata_ganti": {k: sum(c[x] for x in v) for k, v in {**gaya.GANTI_1, **gaya.GANTI_2}.items() if sum(c[x] for x in v)},
        "sapaan": dict(Counter({x: c[x] for x in SAPAAN if c[x]}).most_common(4)),
        "ejaan": ejaan,
        "indeks_santai": gaya.ukur(semua)["indeks_santai"],
        "resmi_per_100": round(100 * sum(x in gaya.RESMI for x in w) / n, 1),
        "resmi_favorit": dict(Counter({x: c[x] for x in gaya.RESMI if c[x]}).most_common(6)),
        "singkatan": [x for x, _ in Counter({x: c[x] for x in gaya.SINGKATAN if c[x]}).most_common(10)],
        "singkatan_per_100": round(100 * sum(x in gaya.SINGKATAN for x in w) / n, 1),
        "ulang_pakai_2": len(ganda),
        "huruf_diulur": len(ulur),
        "mulai_huruf_kecil_pct": round(100 * sum(t.lstrip("\"'(").strip()[:1].islower() for t in contoh) / len(contoh)),
        "cara_berhenti": dict(Counter(ujung(t) for t in contoh).most_common()),
        "ketawa": dict(Counter(m.group(0).lower() for m in gaya.TAWA.finditer(semua)).most_common(3)),
        "emoji": dict(Counter(gaya.EMOJI.findall(semua)).most_common(5)),
        "penyambung": dict(Counter({x: c[x] for x in SAMBUNG if c[x]}).most_common(8)),
        "kata_pembuka": [x for x, _ in Counter(gaya.kata(t)[0] for t in contoh).most_common(5)],
        "kata_khas": [x for x, k in isi.most_common(40) if k >= max(2, len(contoh) // 4)][:12],
    }


def baris(p):
    fmt = lambda d: ", ".join(f"{k} {v}" for k, v in d.items()) or "nggak ada"
    out = [
        ("Panjang teks", f"tengahnya {p['panjang_teks_tengah']} kata"),
        ("Kalimat", f"rata-rata {p['kata_per_kalimat']} kata, sebaran {p['sebaran_kalimat']}, terpanjang {p['kalimat_terpanjang']}"),
        ("Koma", f"{p['koma_per_100']} per 100 kata"),
        ("Kata ganti", fmt(p["kata_ganti"])),
        ("Sapaan", fmt(p["sapaan"])),
        ("Partikel", f"{p['partikel_per_1000']} per 1.000 kata: {fmt(p['partikel_favorit'])}"),
        ("Seberapa santai", f"{p['indeks_santai']}% kata yang punya dua versi ditulis versi santainya"),
        ("Kata agak resmi", f"{p.get('resmi_per_100', 0)} per 100 kata: {fmt(p.get('resmi_favorit', {}))}"),
        ("Singkatan", (", ".join(p["singkatan"]) or "nggak ada") + f" ({p['singkatan_per_100']} per 100 kata)"),
        ("Mulai huruf kecil", f"{p['mulai_huruf_kecil_pct']}% contoh"),
        ("Cara berhenti", fmt(p["cara_berhenti"])),
        ("Ketawa", fmt(p["ketawa"])),
        ("Emoji", fmt(p["emoji"])),
        ("Penyambung", fmt(p["penyambung"])),
        ("Kata pembuka", ", ".join(p["kata_pembuka"])),
        ("Kata khas", ", ".join(p["kata_khas"]) or "belum kelihatan"),
    ]
    lain = [n for n, ada in (("ulang pakai angka 2", p["ulang_pakai_2"]), ("huruf diulur", p["huruf_diulur"]), ("tanda kurung", p["kurung_per_100"] >= 0.4), ("tanda seru", p["seru_per_100"] >= 0.5)) if ada]
    out.append(("Kebiasaan lain", ", ".join(lain) or "nggak ada yang menonjol"))
    return out


def tulis(p):
    s = ["# Profil gaya nulis", "", f"Dari {p['contoh']} contoh, {p['kata']} kata.", ""]
    s += [f"- **{a}:** {b}" for a, b in baris(p)]
    s += ["- **Ejaan:**"] + [f"  - {k}: " + ", ".join(f"{a} {b}" for a, b in v.items()) for k, v in p["ejaan"].items()]
    s += ["", "## Catatan", "", "(isi dari baca langsung: cara buka, cara nutup, bahan bercandaan, yang nggak pernah dia lakuin)", "",
          "## Angka mentah", "", "```json", json.dumps(p, ensure_ascii=False), "```", ""]
    return "\n".join(s)


def cocokin(p, teks):
    q = hitung([teks])
    beda = []

    def cek(nama, a, b, batas):
        if abs(a - b) > batas:
            beda.append(f"{nama}: draf {b}, biasanya {a}")

    if q["kata"] >= 40:                                  # di bawah ini satu koma aja udah ngubah angkanya
        cek("koma per 100 kata", p["koma_per_100"], q["koma_per_100"], 3.5)
    if q["kata"] >= 60:
        cek("sebaran panjang kalimat", p["sebaran_kalimat"], q["sebaran_kalimat"], 3.5)
        if "resmi_per_100" in p:
            cek("kata agak resmi per 100", p["resmi_per_100"], q["resmi_per_100"], 3)
        cek("partikel per 1.000 kata", p["partikel_per_1000"], q["partikel_per_1000"], 22)
    if None not in (p["indeks_santai"], q["indeks_santai"]) and sum(sum(v.values()) for v in q["ejaan"].values()) >= 5:
        cek("seberapa santai (%)", p["indeks_santai"], q["indeks_santai"], 25)
    if p["kata_ganti"]:
        asing = [k for k in q["kata_ganti"] if k not in p["kata_ganti"]]
        if asing:
            beda.append("kata ganti yang nggak pernah dia pakai: " + ", ".join(asing))
    for kunci, v in q["ejaan"].items():
        kenal = p["ejaan"].get(kunci)
        asing = [x for x in v if kenal and x not in kenal]
        if asing:
            beda.append(f"ejaan '{kunci}': draf pakai {', '.join(asing)}, dia pakai {', '.join(kenal)}")
    if q["emoji"] and not p["emoji"]:
        beda.append("draf pakai emoji, dia nggak pernah")
    if q["ketawa"] and not p["ketawa"]:
        beda.append("draf pakai ketawa tertulis, dia nggak pernah")
    return beda


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("berkas", nargs="*", help="contoh tulisan (atau - buat stdin)")
    ap.add_argument("--simpan", help="tulis profil ke berkas ini")
    ap.add_argument("--uji", help="draf yang mau dicocokin")
    ap.add_argument("--profil", help="profil yang udah disimpan")
    a = ap.parse_args()
    if a.uji:
        if not a.profil:
            ap.error("--uji butuh --profil")
        isi = re.search(r"```json\n(.*?)\n```", open(a.profil, encoding="utf-8").read(), re.S)
        if not isi:
            sys.exit(f"{a.profil}: nggak ada angka mentahnya, bikin ulang pakai --simpan")
        beda = cocokin(json.loads(isi.group(1)), open(a.uji, encoding="utf-8").read())
        print("\n".join("- " + b for b in beda) if beda else "cocok sama profilnya")
        return
    contoh = baca(a.berkas or ["-"])
    if not contoh:
        sys.exit("nggak ada contoh tulisan yang kebaca")
    p = hitung(contoh)
    if a.simpan:
        with open(a.simpan, "w", encoding="utf-8") as f:
            f.write(tulis(p))
        print(f"kesimpen di {a.simpan}\n")
    if p["contoh"] < 3 or p["kata"] < 150:
        print(f"CATATAN: baru {p['contoh']} contoh, {p['kata']} kata. Minimal 3 contoh dan 150 kata biar angkanya nggak goyang.\n")
    for x, y in baris(p):
        print(f"{x:<18}: {y}")
    print("Ejaan             : " + ("; ".join(f"{k}: " + ", ".join(f"{i} {j}" for i, j in v.items()) for k, v in p["ejaan"].items()) or "contohnya kurang banyak buat dibaca"))


if __name__ == "__main__":
    main()
