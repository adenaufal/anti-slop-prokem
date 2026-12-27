#!/usr/bin/env python3
"""Tes skrip-skrip di plugin. Jalanin: python3 alat/tes.py"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AKAR / "sumber"))
import cek  # noqa: E402
import gaya  # noqa: E402

SKILL = AKAR / "skills"


def jalan(skrip, *arg, masukan=None):
    r = subprocess.run([sys.executable, str(SKILL / skrip), *map(str, arg)], input=masukan, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise AssertionError(r.stderr)
    return r.stdout


def id_temuan(teks, tempat="blog", tingkat=None, **kw):
    return {t["id"] for t in cek.periksa(teks, tempat, **kw)[0] if tingkat in (None, t["tingkat"])}


# Ditulis dengan ritme orang (isi karangan sendiri), harus lolos tanpa BENERIN.
ORANG = {
    "x": "Punya temen kos ga beres sih, walau besok libur tapi bisa ga jam segini jangan blender dulu, sumpah suaranya nembus tembok. Bayangin dari jam 11 sampe sekarang 00.40 belum jg kelar",
    "forum": "Jadi gw udah 4 bulan di kantor yg sekarang dan sebulan terakhir ini disuruh pegang kerjaan orang yg resign, well bisa dibilang kerjaan dia semuanya ke gw. Awalnya gw mikir yaudah lah paling sebulan doang sampe dapet orang baru, toh gw juga masih belajar. Tapi ternyata sampe sekarang lokernya aja belum dibuka. Gaji ga berubah, lembur ga diitung karena katanya gw masih probation.",
    "review": "udah nyampe, packing aman dobel kardus. dipake masak 2 cup pas, cm kabelnya pendek jd harus deket colokan. semoga awet",
}


class Cek(unittest.TestCase):
    def test_tulisan_orang_lolos(self):
        for tempat, teks in ORANG.items():
            self.assertEqual(id_temuan(teks, tempat, "BENERIN"), set(), tempat)

    def test_pola_model_ketangkep(self):
        for teks, harap in {
            "Ini bukan soal kopinya, tapi soal temen ngobrolnya.": "kontras",
            "Gue baca chat itu dua kali. Di situ gue diem.": "adegan",
            "Gue coba bangun jam lima selama seminggu. Hasilnya? Ngantuk jam sembilan.": "tanya-jawab",
            "Plot twist: dompetnya ada di kulkas.": "tempelan",
            "Halo sobat hemat! Yuk simak tips berikut.": "admin",
            "Oleh karena itu, penting buat lo ngatur waktu.": "konektif",
            "Dia mbantu gue mbuat kue.": "bentuk-ngawur",
            "Kemarin dia mencariin kunci motor gue.": "bentuk-ngawur",
            "Yang capek bukan kerjaannya, tapi orangnya.": "kontras",
            "Gue lembur lagi. Deadline-nya? Besok pagi.": "tanya-jawab",
            "Bahagia itu nggak selalu soal tujuan, tapi soal kebersamaan.": "kontras",
            "Dari perjalanan ini aku belajar kalau rencana bisa berubah.": "petuah",
            "Dari situ aku belajar, sabar itu ada hasilnya.": "petuah",
            "Brownies lumer di mulut, segera pesan ya": "iklan",
            "Gue telat soalnya macet padahal udah berangkat pagi, padahal biasanya lancar, soalnya ada galian.": "tik",
        }.items():
            self.assertIn(harap, id_temuan(teks, "x"), teks)

    def test_kutipan_nggak_ngubah_kata_ganti(self):
        self.assertNotIn("kata-ganti", id_temuan('Gue ditanya bos, "saya tunggu laporannya, saya butuh besok", ya udah gue lembur.', "x"))
        self.assertIn("kata-ganti", id_temuan("Gue udah bilang ke dia, saya nggak ikut. Gue males, saya capek.", "x"))

    def test_koma_desimal_nggak_dihitung(self):
        self.assertEqual(gaya.ukur("gaji 5,2 juta, kos 1,5 juta")["koma_100"], gaya.ukur("gaji 5.2 juta, kos 1.5 juta")["koma_100"])

    def test_angka_yang_sama_beda_tulisan(self):
        asal = "Harga Rp85.000, kumpul pukul 07.00, turun 12% dalam 3 bulan"
        self.assertNotIn("fakta-baru", id_temuan("85rb, jam 7, turun 12% dalam 3 bulan", sumber=asal))
        self.assertIn("fakta-baru", id_temuan("5rb aja, tahan 2 hari", sumber=asal))

    def test_koma_kebanyakan_dan_kedikitan(self):
        kata = "gue tadi ke pasar beli tempe sama tahu buat makan malem di rumah "
        self.assertIn("koma", id_temuan(", ".join(["gue ke pasar", "beli tempe", "beli tahu"] * 5), "blog"))
        self.assertIn("koma-kurang", id_temuan((kata * 8).strip() + ".", "blog"))

    def test_kelewat_santai_sama_kata_tik(self):
        santai = ("Gue beli rak buku buat kamar karena yang lama udah reyot, warnanya item biar cocok sama meja. Masangnya gampang banget, bautnya cuma delapan "
                  "dan kuncinya udah dikasih dari sana. Sekarang buku gue bisa berdiri semua, yang gede di bawah, yang kecil di atas, terus sisanya gue kasih ke adek.")
        campur = santai.replace("buat kamar", "untuk kamar").replace("sama meja", "dengan meja").replace("udah dikasih", "sudah dikasih")
        self.assertIn("kelewat-santai", id_temuan(santai, "blog"))
        self.assertNotIn("kelewat-santai", id_temuan(santai, "x"))
        self.assertNotIn("kelewat-santai", id_temuan(campur, "blog"))
        tik = "Gue padahal udah bangun pagi, malah ketinggalan kereta, terus nunggu sambil ngopi doang."
        self.assertIn("tik-numpuk", id_temuan(tik, "x"))
        self.assertNotIn("tik-numpuk", id_temuan("Gue udah bangun pagi tapi ketinggalan kereta juga, ya udah nunggu yang berikutnya.", "x"))

    def test_cap_waktu_dari_user_nggak_dituduh(self):
        draf = "kemarin sore gue ke bengkel, setengah jam baru dilayanin karena rame"
        self.assertIn("cap-waktu", id_temuan(draf, "x"))
        self.assertNotIn("cap-waktu", id_temuan(draf, "x", sumber="gue ke bengkel kemarin sore, setengah jam nunggu"))

    def test_fakta_baru(self):
        asal = "acaranya mulai jam 9 di balai desa"
        self.assertIn("fakta-baru", id_temuan("acaranya jam 9 di balai desa bareng Pak Budi, ada 40 orang", sumber=asal))
        self.assertNotIn("fakta-baru", id_temuan("jam 9 udah mulai acaranya di balai desa", sumber=asal))
        self.assertNotIn("fakta-baru", id_temuan("ambil 3 jadi 35rb, 4 tahun lalu", sumber="tiga helai tiga puluh lima ribu, empat tahun lalu"))
        self.assertIn("fakta-baru", id_temuan("ambil 5 jadi 35rb", sumber="tiga helai tiga puluh lima ribu"))

    def test_istilah_yang_tetap_inggris(self):
        t = "Tautannya udah gue kirim lewat surel ya, tinggal diunduh aja"
        self.assertIn("istilah", id_temuan(t, "x"))
        self.assertNotIn("istilah", id_temuan(t, "email"))
        self.assertNotIn("istilah", id_temuan("Linknya udah gue kirim lewat email ya, tinggal didownload aja", "x"))

    def test_angka_huruf(self):
        for teks, harap in {"tiga puluh lima ribu": {35000}, "empat atau lima": {4, 5}, "seratus dua puluh": {120}, "dua belas orang": {12},
                            "satu juta dua ratus ribu": {1200000}, "tiga hingga lima tahun": {3, 5}, "sebelas, dua": {11, 2}, "dua ratus lima puluh ribu": {250000},
                            "nggak ada angkanya": set(), "dua ribu dua puluh enam": {2026}, "tiga empat orang": {3, 4}}.items():
            self.assertEqual(cek.angka_huruf(teks), harap, teks)

    def test_semua_tempat_dan_json(self):
        for tempat in cek.TEMPAT:
            d = json.loads(jalan("nulis-kayak-orang-indo/scripts/cek.py", "-", "--tempat", tempat, "--json", masukan="ya udah gapapa"))
            self.assertEqual(d["tempat"], tempat)


class Kartu(unittest.TestCase):
    def test_bisa_diulang_dan_beda(self):
        k = "nulis-kayak-orang-indo/scripts/kartu.py"
        self.assertEqual(jalan(k, "--biji", 3), jalan(k, "--biji", 3))
        self.assertGreater(len({jalan(k, "--biji", i) for i in range(12)}), 8)

    def test_nama_lain_tempat(self):
        for skrip in ("kartu.py", "cek.py"):
            for tempat in ("reddit", "Twitter", "instagram", "whatsapp"):
                arg = ["--biji", 1] if skrip == "kartu.py" else ["-"]
                self.assertTrue(jalan(f"nulis-kayak-orang-indo/scripts/{skrip}", *arg, "--tempat", tempat, masukan="ya udah gapapa"))

    def test_blog_nggak_nyuruh_nol_kata_resmi(self):
        for i in range(25):
            baris = [b for b in jalan("nulis-kayak-orang-indo/scripts/kartu.py", "--tempat", "blog", "--kata", 100, "--biji", i).splitlines() if b.startswith("agak resmi")]
            self.assertGreaterEqual(int(baris[0].split(":")[1].split()[0]), 2)

    def test_semua_tempat(self):
        for tempat in set(cek.TEMPAT) - {"linkedin", "email", "jualan"}:
            for kata in (20, 80, 500):
                self.assertIn("mulai dari", jalan("nulis-kayak-orang-indo/scripts/kartu.py", "--tempat", tempat, "--kata", kata, "--jumlah", 2))


    def test_profil_cuma_angka(self):
        data = json.loads((SKILL / "nulis-kayak-orang-indo/scripts/kebiasaan.json").read_text(encoding="utf-8"))
        for sumber, baris in data.items():
            for r in baris:
                self.assertEqual(len(r), 22, sumber)
                # daftar kata di kartu cuma dari kosakata tertutup, jadi isi tulisan orangnya nggak kebawa
                for kolom in (9, 10, 19):
                    self.assertTrue(all(len(k) <= 12 and " " not in k for k in r[kolom]), (sumber, r[kolom]))
                self.assertTrue(set(r[20][1:]) <= gaya.RESMI and set(r[21]) <= set(gaya.TIK.values()), (sumber, r[20:]))


class Profil(unittest.TestCase):
    def test_simpan_lalu_uji(self):
        contoh = "\n---\n".join(ORANG.values()) + "\n---\n" + "gw kemaren jg gitu sih, taunya kabelnya doang yg copot. " * 4
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "c.txt").write_text(contoh, encoding="utf-8")
            jalan("tiru-gaya-nulis/scripts/profil.py", d / "c.txt", "--simpan", d / "p.md")
            isi = (d / "p.md").read_text(encoding="utf-8")
            self.assertNotIn("kabelnya doang", isi)
            (d / "d.txt").write_text("Saya sudah bilang, kalau hujan, rapatnya dipindah, ya.", encoding="utf-8")
            self.assertIn("kata ganti", jalan("tiru-gaya-nulis/scripts/profil.py", "--uji", d / "d.txt", "--profil", d / "p.md"))


class Kamus(unittest.TestCase):
    def test_cari_padanan_teks(self):
        k = "kamus-gaul/scripts/kamus.py"
        self.assertIn("gerak cepat", jalan(k, "cari", "gercep"))
        self.assertIn("nggak ada di kamus", jalan(k, "cari", "qwertyzz"))
        self.assertIn("capek", jalan(k, "padanan", "lelah"))
        self.assertIn("basi", jalan(k, "teks", "-", masukan="stecu dulu lah, gue mager"))
        self.assertIn("ngegas pol", jalan(k, "cari", "-maxxing"))
        self.assertIn("salting", jalan(k, "cari", "malu"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
