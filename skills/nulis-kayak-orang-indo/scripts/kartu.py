#!/usr/bin/env python3
"""Ambil "kartu gaya": kebiasaan ngetik satu penulis Indonesia asli, angkanya doang.

  python3 kartu.py --tempat x --kata 40
  python3 kartu.py --tempat blog --kata 300 --jumlah 3     # tiga versi yang beneran beda
  python3 kartu.py --tempat wa --biji 7                    # hasil yang bisa diulang

Kenapa: model disuruh nulis hal yang sama di sesi terpisah keluar dengan pembuka, ejaan, dan
penutup yang sama. kebiasaan.json isinya profil 1.527 teks asli (tweet dan komentar TikTok 2026,
r/indonesia, blog sebelum ChatGPT, esai), cuma hitungan dan ejaan, tanpa teksnya. Satu kartu =
satu orang, jadi kebiasaannya nyambung satu sama lain. Permintaan pengguna selalu menang.
"""
import argparse
import json
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gaya  # noqa: E402

TEMPAT = "x tiktok ig threads wa forum review blog esai naskah jualan".split()
# Tempat yang nggak punya data sendiri minjem yang paling mirip.
SUMBER = {"x": ["x"], "tiktok": ["tiktok"], "ig": ["x", "tiktok"], "threads": ["x"], "wa": ["tiktok", "x"], "forum": ["forum"],
          "review": ["tiktok", "x"], "blog": ["blog"], "esai": ["esai"], "jualan": ["x", "tiktok"], "naskah": ["blog"]}
# Kolom di kebiasaan.json
N, KAL, MAKS, KOMA, EJAAN, KECIL, UJUNG, KURUNG, ULANG2, SINGKAT, PARTIKEL, EMOJI, TAWA, ELIPSIS, INGGRIS, YAKIN, TANYA, SERU, PARAGRAF, LEM, RESMI, TIK = range(22)

MULAI = {
    "langsung kejadiannya, tanpa latar": 34,
    "penilaian atau keluhan dulu, alasannya nyusul": 16,
    "dari tengah cerita, biarin pembaca nyusul sendiri": 14,
    "kayak nyamber omongan orang": 9,
    "'jadi', 'btw', atau 'eh', terus isi": 9,
    "tempat atau jamnya dulu": 8,
    "ngaku sesuatu": 7,
    "nanya beneran ke yang baca": 3,
}
BERHENTI = {
    "di fakta terakhir, nggak usah ditutup": 42,
    "gantung, urusannya emang belum kelar": 18,
    "melipir ke hal lain, terus udahan": 13,
    "keluhan pendek": 11,
    "pertanyaan sempit yang beneran butuh jawaban": 3,
    "rencana berikutnya, apa adanya": 6,
    "'gitu doang sih' / 'ya gitu deh'": 4,
}
LUCU = {"nggak usah ngelucu": 72, "satu aja, sambil lalu, bukan di ujung": 28}
ISI = {
    "nggak seimbang: satu hal diceritain panjang, sisanya lewat doang": 30,
    "ada satu detail yang nggak penting tapi tetep kesebut": 25,
    "ada kalimat yang datar banget, cuma ngabarin": 20,
    "satu kata dipakai dua-tiga kali, jangan dicariin sinonim": 15,
    "sekali melipir ke hal lain, nggak usah balik": 10,
}


def undi(acak, bobot, kecuali=()):
    pilihan = [k for k in bobot if k not in kecuali]
    return acak.choices(pilihan, [bobot[k] for k in pilihan])[0]


def calon(data, tempat, kata):
    """Profil yang panjang teksnya mirip. Kurang dari 25? Ambil 40 yang paling dekat."""
    semua = [r for s in SUMBER[tempat] for r in data[s]]
    dekat = [r for r in semua if 0.7 * kata <= r[N] <= 1.4 * kata]
    return dekat if len(dekat) >= 25 else sorted(semua, key=lambda r: abs(math.log(r[N] / kata)))[:40]


def kartu(acak, data, tempat, kata):
    out = []
    if tempat != "naskah":                                  # naskah diucapin, tanda baca dan ejaannya nggak penting
        kolam = calon(data, tempat, kata)
        r = acak.choice(kolam)
        skala = kata / r[N]
        kalimat = max(1, round(r[KAL] * skala))
        resmi = max(round(r[RESMI][0] * skala), round(0.025 * kata) if tempat in ("blog", "esai") else min(1, r[RESMI][0]))
        ejaan = [e.replace("/", " campur ") for e in r[EJAAN] if e]
        if not r[EJAAN][0]:                                 # orangnya nggak pakai kata negasi, pinjam dari yang seumuran gayanya
            cadangan = [q[EJAAN][0] for q in kolam if q[EJAAN][0] and q[KECIL] == r[KECIL] and bool(q[SINGKAT]) == bool(r[SINGKAT])]
            if cadangan:
                ejaan.insert(0, acak.choice(cadangan).replace("/", " campur "))
        out += [
            ("kalimat", f"sekitar {kalimat}, yang terpanjang {min(r[MAKS], kata)} kata"),
            ("koma", str(round(r[KOMA] * skala))),
            ("ejaan", ", ".join(ejaan) + ". Kata lain bebas"),
            ("nyambungnya", ", ".join(r[LEM]) or "nggak pakai apa-apa"),
            ("agak resmi", f"{resmi} kata, orangnya pakai {', '.join(r[RESMI][1:]) or 'untuk, dengan, memang'}" if resmi else "nggak ada"),
            ("kata tik", (f"paling banyak {min(2, len(r[TIK]))} macam" if r[TIK] else "nol") + " (padahal, malah, sambil, terus, kemarin, setengah, dst)"),
            ("singkatan", ", ".join(r[SINGKAT]) or "nggak ada"),
            ("huruf", "kecil di awal kalimat" if r[KECIL] else "kapital di awal kalimat"),
            ("ujung teks", r[UJUNG]),
            ("partikel", f"{len(r[PARTIKEL])} macam, orangnya pakai {', '.join(r[PARTIKEL])}" if r[PARTIKEL] else "nggak ada"),
        ]
        lain = [f"{r[k]} {n}" for k, n in ((KURUNG, "sisipan dalam kurung"), (ULANG2, "kata ulang pakai angka 2"), (EMOJI, "emoji sejenis"),
                                           (TANYA, "tanda tanya"), (SERU, "tanda seru"), (INGGRIS, "kata Inggris yang lazim")) if r[k]]
        lain += [n for k, n in ((ELIPSIS, "titik-titik (..)"), (YAKIN, "sekali setengah yakin (kayaknya, kalo ga salah)")) if r[k]]
        if r[TAWA]:
            lain.append(f"'{r[TAWA]}' sekali")
        out.append(("lain-lain", ", ".join(lain) or "polos"))
        if r[PARAGRAF] > 1 and tempat not in ("blog", "review"):
            out.append(("paragraf", str(max(1, round(r[PARAGRAF] * skala)))))
    if tempat != "jualan":                                  # jualan: barang duluan, cara pesan belakangan
        out += [("mulai dari", undi(acak, MULAI)), ("berhenti", undi(acak, BERHENTI))]
        pilih = []
        for _ in range(1 if kata < 60 else 2):
            pilih.append(undi(acak, ISI, pilih))
        out += [("isi", p) for p in pilih]
    out.append(("lucu", undi(acak, LUCU)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tempat", type=lambda t: gaya.ALIAS.get(t.lower(), t.lower()), choices=TEMPAT, default="x")
    ap.add_argument("--kata", type=int, default=60, help="kira-kira panjang tulisannya")
    ap.add_argument("--jumlah", type=int, default=1, help="berapa kartu (buat beberapa versi)")
    ap.add_argument("--biji", type=int, help="biji acak, biar hasilnya bisa diulang")
    a = ap.parse_args()
    if a.kata < 1:
        ap.error("--kata minimal 1")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kebiasaan.json"), encoding="utf-8") as f:
        data = json.load(f)
    acak = random.Random(a.biji)
    for i in range(max(1, a.jumlah)):
        if a.jumlah > 1:
            print(f"--- versi {i + 1}")
        for nama, isi in kartu(acak, data, a.tempat, a.kata):
            print(f"{nama:<11}: {isi}")
    print("\nPermintaan pengguna menang atas kartu. Baris yang nggak nyambung sama isinya, lewatin.\n"
          "Buat chat sopan (dosen, atasan, klien, CS) dan ucapan resmi, kartu ini nggak dipakai.")


if __name__ == "__main__":
    main()
