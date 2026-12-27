#!/usr/bin/env python3
"""Salin berkas bersama ke tiap skill, cek isinya, lalu bungkus.

  python3 alat/bangun.py            # salin + cek + bungkus ke dist/
  python3 alat/bangun.py --cek      # cek doang, nggak nulis apa-apa (buat CI)

Berkas bersama disalin, bukan di-symlink, supaya tiap skill tetap jalan kalau dipasang satuan.
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
SKILL = AKAR / "skills"
NULIS, BENERIN, TIRU = "nulis-kayak-orang-indo", "benerin-bau-ai", "tiru-gaya-nulis"
BERSAMA = {
    "gaya.py": [f"{NULIS}/scripts", f"{BENERIN}/scripts", f"{TIRU}/scripts"],
    "cek.py": [f"{NULIS}/scripts", f"{BENERIN}/scripts"],
    "partikel.md": [f"{NULIS}/references", f"{BENERIN}/references"],
    "tata-bahasa.md": [f"{NULIS}/references", f"{BENERIN}/references"],
    "platform.md": [f"{NULIS}/references", f"{BENERIN}/references"],
    "sopan.md": [f"{NULIS}/references", f"{BENERIN}/references"],
}
# Field yang diterima claude.ai. Lebih dari ini, unggahan skill satuan ditolak.
FIELD = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
STATUS = {"awet", "aktif", "musiman", "memudar", "terbatas", "basi"}


def salin(cek):
    galat = []
    for nama, tujuan in BERSAMA.items():
        isi = (AKAR / "sumber" / nama).read_bytes()
        for t in tujuan:
            f = SKILL / t / nama
            if cek:
                if not f.is_file() or f.read_bytes() != isi:
                    galat.append(f"{f.relative_to(AKAR)} beda dari sumber/{nama}, jalanin alat/bangun.py")
            else:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(isi)
    return galat


def depan(teks):
    """Baca frontmatter seperlunya: kunci tingkat atas dan blok '>-'."""
    m = re.match(r"---\n(.*?)\n---\n", teks, re.S)
    if not m:
        return None
    d, kunci = {}, None
    for b in m.group(1).splitlines():
        k = re.match(r"([a-z-]+):\s*(.*)$", b)
        if k:
            kunci, d[k.group(1)] = k.group(1), k.group(2)
        elif kunci:
            d[kunci] = (d[kunci] + " " + b.strip()).strip()
    return {k: re.sub(r"^>-\s*", "", v) for k, v in d.items()}


def periksa():
    galat = []
    manifes = json.loads((AKAR / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    pasar = json.loads((AKAR / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    if pasar["plugins"][0]["name"] != manifes["name"]:
        galat.append("nama plugin di marketplace.json beda dari plugin.json")
    for d in sorted(p for p in SKILL.iterdir() if p.is_dir()):
        f = d / "SKILL.md"
        teks = f.read_text(encoding="utf-8")
        m = depan(teks)
        nama = f.relative_to(AKAR)
        if not m:
            galat.append(f"{nama}: frontmatter nggak kebaca")
            continue
        if set(m) - FIELD:
            galat.append(f"{nama}: field frontmatter nggak dikenal claude.ai: {sorted(set(m) - FIELD)}")
        if m.get("name") != d.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.name) or len(d.name) > 64:
            galat.append(f"{nama}: name harus sama dengan nama folder dan kebab-case")
        if not 1 <= len(m.get("description", "")) <= 1024 or re.search(r"[<>]", m.get("description", "")) or " #" in m.get("description", ""):
            galat.append(f"{nama}: description {len(m.get('description', ''))} karakter, atau ada tanda < > atau ' #'")
        if f'version: "{manifes["version"]}"' not in teks:
            galat.append(f"{nama}: metadata.version nggak sama dengan plugin.json ({manifes['version']})")
        if len(teks.encode()) > 11000:
            galat.append(f"{nama}: {len(teks.encode())} byte, kegedean (maksimal 11.000)")
        if re.search(r"\$[0-9]", teks) or re.search(r"(^|\s)!`", teks):
            galat.append(f"{nama}: ada $angka atau !`perintah` yang bakal diproses Claude Code")
        for md in [f, *sorted(d.glob("references/*.md"))]:
            isi = md.read_text(encoding="utf-8")
            if md != f and len(isi.encode()) > 12000:
                galat.append(f"{md.relative_to(AKAR)}: {len(isi.encode())} byte, pecah aja")
            for r in re.findall(r"`((?:references|scripts)/[\w.-]+)`", isi):
                if not (d / r).exists():
                    galat.append(f"{md.relative_to(AKAR)}: rujukan mati {r}")
    for md in AKAR.rglob("*.md"):
        if ".git" in md.parts or "dist" in md.parts:
            continue
        for link in re.findall(r"\]\((?!https?://|#|mailto:)([^)\s#]+)", md.read_text(encoding="utf-8")):
            if not (md.parent / link).exists():
                galat.append(f"{md.relative_to(AKAR)}: link mati {link}")
    lihat = set()
    for i, b in enumerate((SKILL / "kamus-gaul/scripts/kamus.jsonl").read_text(encoding="utf-8").splitlines(), 1):
        try:
            e = json.loads(b)
        except ValueError as x:
            galat.append(f"kamus.jsonl:{i}: {x}")
            continue
        if not e.get("bentuk") or not e.get("arti") or e.get("status") not in STATUS:
            galat.append(f"kamus.jsonl:{i}: bentuk/arti/status bermasalah")
        kunci = (e.get("bentuk", "").lower(), e.get("arti", ""))
        if kunci in lihat:
            galat.append(f"kamus.jsonl:{i}: dobel {e['bentuk']}")
        lihat.add(kunci)
    return galat


def bungkus():
    dist = AKAR / "dist"
    dist.mkdir(exist_ok=True)
    abaikan = lambda p: "__pycache__" in p.parts or p.suffix == ".pyc"
    for d in sorted(p for p in SKILL.iterdir() if p.is_dir()):
        with zipfile.ZipFile(dist / f"{d.name}.skill", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(x for x in d.rglob("*") if x.is_file() and not abaikan(x)):
                z.write(f, f.relative_to(SKILL))
    nama = json.loads((AKAR / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["name"]
    with zipfile.ZipFile(dist / f"{nama}.plugin", "w", zipfile.ZIP_DEFLATED) as z:
        for bagian in (".claude-plugin", "skills"):
            for f in sorted(x for x in (AKAR / bagian).rglob("*") if x.is_file() and not abaikan(x)):
                z.write(f, f.relative_to(AKAR))
        for f in ("README.md", "LICENSE", "NOTICE"):
            z.write(AKAR / f, f)
    return sorted(dist.iterdir())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cek", action="store_true", help="cek doang")
    a = ap.parse_args()
    galat = salin(a.cek) + periksa()
    if galat:
        print("\n".join(galat))
        sys.exit(1)
    print("isi aman")
    if not a.cek:
        for f in bungkus():
            print(f"{f.relative_to(AKAR)}  {f.stat().st_size:,} byte")


if __name__ == "__main__":
    main()
