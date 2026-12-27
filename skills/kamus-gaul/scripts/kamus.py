#!/usr/bin/env python3
"""Buka kamus gaul: arti, cara pakai, dan masih hidup atau udah basi.

  python3 kamus.py cari gercep mager        # arti, contoh, status
  python3 kamus.py padanan capek            # cari dari artinya
  python3 kamus.py teks draf.txt            # slang apa aja di draf ini, mana yang basi
  python3 kamus.py daftar --status aktif    # daftar per status

Data: kamus.jsonl di folder yang sama. Status dicek Desember 2026.
"""
import argparse
import json
import os
import re
import sys
from datetime import date

BERKAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kamus.jsonl")
DICEK = date(2026, 12, 26)
STATUS = {
    "awet": "aman kapan aja",
    "aktif": "lagi dipakai, cek setahun sekali",
    "musiman": "lahir dari meme, umurnya bulanan. Cek tanggal dulu",
    "memudar": "masih ada yang pakai, mulai kedengeran tua",
    "terbatas": "cuma di kalangan atau daerah tertentu, di luar itu orang bingung",
    "basi": "puncaknya udah lewat. Pakai kalau tokohnya seumur itu, nostalgia, atau ngeledek diri sendiri",
}


def muat():
    with open(BERKAS, encoding="utf-8") as f:
        return [json.loads(b) for b in f if b.strip()]


def bentuk(e):
    return [e["bentuk"].lower()] + [v.lower() for v in e.get("varian", [])]


def tampil(e):
    print(f"{e['bentuk']}" + (f" ({', '.join(e['varian'])})" if e.get("varian") else ""))
    print(f"  arti   : {e['arti']}")
    print(f"  status : {e['status']} ({STATUS[e['status']]})" + (f", {e['era']}" if e.get("era") else ""))
    for k, n in (("asal", "asal"), ("tempat", "tempat"), ("wilayah", "daerah")):
        if e.get(k):
            print(f"  {n:<7}: {e[k]}")
    if e.get("kasar"):
        print("  awas   : kasar, jangan dipakai atas inisiatif sendiri")
    if e.get("contoh"):
        print(f"  contoh : {e['contoh']}")
    if e.get("jebakan"):
        print(f"  jebakan: {e['jebakan']}")
    if e.get("per_juta"):
        print("  muncul di r/indonesia per sejuta kata, semua arti: " + ", ".join(f"{t} {v}" for t, v in e["per_juta"].items()))
    if e.get("sumber"):
        print("  sumber : " + " , ".join(e["sumber"][:2]))
    if e["status"] in ("musiman", "aktif") and (date.today() - DICEK).days > (90 if e["status"] == "musiman" else 365):
        print("  !! statusnya udah lama nggak dicek, cari dulu artikel terbarunya")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    c = sub.add_parser("cari")
    c.add_argument("kata", nargs="+")
    p = sub.add_parser("padanan")
    p.add_argument("kata", nargs="+")
    t = sub.add_parser("teks")
    t.add_argument("berkas")
    d = sub.add_parser("daftar")
    d.add_argument("--status", choices=list(STATUS))
    arg = sys.argv[1:]
    if arg[:1] in (["cari"], ["padanan"]) and "-h" not in arg and "--help" not in arg and "--" not in arg:
        arg.insert(1, "--")                                 # biar "cari -maxxing" nggak dikira opsi
    a = ap.parse_args(arg)
    kamus = muat()

    if a.mode == "cari":
        for q in a.kata:
            cocok = [e for e in kamus if q.lower() in bentuk(e)]
            if not cocok:
                arti = [e for e in kamus if re.search(r"\b" + re.escape(q.lower()) + r"\b", e["arti"].lower())]
                if arti:
                    print(f"{q}: bukan kata gaul yang kecatat. Yang artinya deket: " + ", ".join(f"{e['bentuk']} ({e['status']})" for e in arti[:8]))
                else:
                    mirip = sorted({e["bentuk"] for e in kamus if len(q) > 3 and q.lower()[:4] == e["bentuk"].lower()[:4]})[:6]
                    print(f"{q}: nggak ada di kamus." + (f" Yang mirip: {', '.join(mirip)}." if mirip else "") + " Bisa jadi terlalu baru, coba cari di web.")
            for e in cocok:
                tampil(e)
            print()
    elif a.mode == "padanan":
        pola = [re.compile(r"\b" + re.escape(k.lower())) for k in a.kata]
        hasil = [e for e in kamus if all(x.search(e["arti"].lower()) for x in pola)]
        urut = {"awet": 0, "aktif": 1, "memudar": 2, "terbatas": 3, "musiman": 4, "basi": 5}
        for e in sorted(hasil, key=lambda e: urut[e["status"]])[:15]:
            print(f"{e['bentuk']:<16} {e['status']:<8} {e['arti']}" + (f"  | {e['contoh']}" if e.get("contoh") else ""))
        if not hasil:
            print("nggak ketemu, coba kata lain yang lebih umum")
    elif a.mode == "teks":
        teks = (sys.stdin.read() if a.berkas == "-" else open(a.berkas, encoding="utf-8").read()).lower()
        ada = [e for e in kamus if any(re.search(r"(?<!\w)" + re.escape(b) + r"(?!\w)", teks) for b in bentuk(e))]
        for s in STATUS:
            kata = [e["bentuk"] for e in ada if e["status"] == s]
            if kata:
                print(f"{s:<8}: {', '.join(kata)}")
        rawan = [e for e in ada if e["status"] in ("basi", "musiman")]
        print(f"\n{len(ada)} slang, {len(rawan)} rawan basi." + (" Jatah wajarnya nol sampai satu per tulisan." if len(rawan) > 1 else ""))
    else:
        for e in kamus:
            if not a.status or e["status"] == a.status:
                print(f"{e['bentuk']:<18} {e['status']:<8} {e['arti']}")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:                                 # keluarannya dipotong head, nggak apa-apa
        sys.stderr.close()
