"""Membuat dua berkas acuan dari buku kode resmi NHANES (CDC):

  data/referensi/kode_khusus_cdc.csv    kode yang berarti "tidak ada jawaban/ukuran", per kolom dan per siklus
  data/referensi/kamus_variabel_cdc.csv arti setiap kolom menurut CDC

Kedua berkas sudah disertakan, jadi skrip ini hanya perlu dijalankan bila ingin membuatnya ulang:

    python buat_referensi_cdc.py <folder_penyimpan_html> <folder_keluaran>

Halaman yang belum ada di folder penyimpan diunduh dari situs CDC.
"""
import csv, html, os, re, sys, urllib.request

SIKLUS = {"E": "2007", "F": "2009", "G": "2011", "H": "2013", "I": "2015", "J": "2017"}
KOMPONEN = ["ALQ", "BIOPRO", "BMX", "BPQ", "BPX", "DEMO", "DIQ", "HDL", "KIQ_U", "MCQ", "PAQ", "SMQ"]
URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{tahun}/DataFiles/{nama}.htm"

# Hanya keterangan ini yang berarti "tidak menjawab". Keterangan seperti
# "Skin (don't know what kind)" adalah jawaban sah, jadi dicocokkan secara utuh.
TIDAK_MENJAWAB = {"refused", "don't know", "don't know/not sure"}
# Di berkas tekanan darah (BPX), "Could not obtain" adalah kode angka 8 atau 888 di kolom ukur.
# Di berkas antropometri (BMX), keterangan yang sama adalah isi kolom komentar, jadi tidak ikut dibersihkan.
TIDAK_TERUKUR = {"BPX": {"could not obtain"}}


def bersih(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def ambil(nama, tahun, folder):
    jalur = os.path.join(folder, nama + ".htm")
    if not os.path.exists(jalur):
        minta = urllib.request.Request(URL.format(tahun=tahun, nama=nama), headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(minta, timeout=120) as r, open(jalur, "wb") as f:
            f.write(r.read())
    with open(jalur, encoding="utf-8", errors="replace") as f:
        return f.read()


def uraikan(teks):
    """Hasilkan (nama kolom, keterangan, baris kode) untuk setiap variabel di satu buku kode."""
    tanda = [m.start() for m in re.finditer(r'<h3 class="vartitle"', teks)] + [len(teks)]
    for a, b in zip(tanda, tanda[1:]):
        s = teks[a:b]
        ket = {bersih(k).rstrip(": "): bersih(v)
               for k, v in re.findall(r"<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>", s, re.S)}
        baris = [[bersih(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
                 for r in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S)]
        yield ket.get("Variable Name", "").upper(), ket, [r for r in baris if len(r) >= 3]


def main(folder_html, folder_keluar):
    os.makedirs(folder_html, exist_ok=True)
    os.makedirs(folder_keluar, exist_ok=True)
    kode, kamus = [], {}
    for komponen in KOMPONEN:
        for siklus, tahun in SIKLUS.items():
            nama = f"{komponen}_{siklus}"
            sumber = URL.format(tahun=tahun, nama=nama)
            jumlah = 0
            for kolom, ket, baris in uraikan(ambil(nama, tahun, folder_html)):
                if not kolom or kolom == "SEQN":
                    continue
                jumlah += 1
                lama = kamus.get(kolom, {"siklus": ""})
                kamus[kolom] = {"kolom": kolom, "label_cdc": ket.get("SAS Label", ""), "komponen": komponen,
                                "siklus": lama["siklus"] + siklus, "sumber": sumber}
                buang = TIDAK_MENJAWAB | TIDAK_TERUKUR.get(komponen, set())
                for r in baris:
                    if r[1].lower().replace("\u2019", "'") in buang:
                        kode.append({"kolom": kolom, "siklus": siklus, "kode": r[0], "arti": r[1],
                                     "jumlah_di_buku_kode": r[2], "sumber": sumber})
            if jumlah == 0:
                raise SystemExit(f"Tidak ada variabel yang terbaca dari {nama}. Periksa halaman: {sumber}")
    for berkas, isi in (("kode_khusus_cdc.csv", sorted(kode, key=lambda r: (r["kolom"], r["siklus"], float(r["kode"])))),
                        ("kamus_variabel_cdc.csv", [kamus[k] for k in sorted(kamus)])):
        with open(os.path.join(folder_keluar, berkas), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(isi[0]))
            w.writeheader()
            w.writerows(isi)
        print(f"{berkas}: {len(isi)} baris")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
