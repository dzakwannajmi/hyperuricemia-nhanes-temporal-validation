# Validasi Temporal Model Prediksi Hiperurisemia pada NHANES

Kode, tabel, dan gambar untuk penelitian *Temporal Validation of Hyperuricemia Prediction Models Across NHANES Cycles with Laboratory Harmonization*.

Model prediksi biasanya diuji pada pembagian data acak. Penelitian ini memeriksa apakah hasil itu masih berlaku pada periode baru. Delapan model dilatih pada siklus NHANES 2007–2016 dan diuji pada 2017–2018, lalu dibandingkan dengan rata-rata 20 pembagian acak. Alat laboratorium NHANES berganti pada 2017–2018, jadi nilainya disetarakan dulu dengan persamaan resmi CDC.

> **Status:** artikelnya belum terbit.

## Hasil utama

Angka berikut untuk model *stacking*. Kurung siku berisi interval kepercayaan 95%.

| Ukuran | Uji temporal (2017–2018) | Uji acak (rata-rata 20 pembagian) | Selisih |
| --- | --- | --- | --- |
| AUC | 0,810 | 0,808 | +0,001 [−0,015; +0,017] |
| Skor Brier | 0,106 | 0,120 | −0,014 [−0,019; −0,008] |
| Rasio kasus prediksi/teramati (E/O) | 1,26 | 1,02 | +0,238 [+0,171; +0,317] |
| Manfaat bersih, ambang 0,20 | 0,062 | 0,081 | −0,020 [−0,030; −0,010] |

- **Kemampuan membedakan risiko tidak terbukti turun**, tetapi risikonya diprediksi terlalu tinggi pada periode baru.
- **Kesimpulan tentang kalibrasi bergantung pada penyetaraan alat.** Dengan nilai mentah, E/O hanya 1,06.
- **Pembaruan intersep dengan 461 peserta** dari periode baru mengembalikan E/O ke rata-rata 1,00.

Tabel lengkap ada di [`tables_en/ALL_TABLES.md`](tables_en/ALL_TABLES.md).

![Selisih uji temporal dan uji acak](figures_en/figure_3_temporal_minus_random.png)

## Menjalankan

Butuh Python 3.11 dan koneksi internet. Di Mac, pasang juga `libomp`, misalnya dengan `brew install libomp`.

```bash
python3.11 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name venv-hiperurisemia
```

Buka `notebooks/01_eksperimen_hiperurisemia.ipynb`, pilih kernel `venv-hiperurisemia`, lalu jalankan semua sel. Data CDC diunduh otomatis. Rincian waktu, pengaturan, dan masalah yang mungkin muncul ada di [`REPRODUKSI.md`](REPRODUKSI.md).

## Isi repositori

| Lokasi | Isi |
| --- | --- |
| `notebooks/` | Seluruh analisis beserta keluarannya |
| `tables_en/` | 10 tabel utama dan 10 tabel tambahan (S1–S10), berbahasa Inggris |
| `figures_en/` | 6 gambar naskah, berbahasa Inggris |
| `tables/`, `figures/` | Hasil lengkap untuk memeriksa angka |
| `data/referensi/` | Arti kolom dan kode khusus, diringkas dari buku kode CDC |
| `skrip/pemeriksaan/` | Hitungan ulang terpisah yang tidak memakai kode notebook |
| [`DATA.md`](DATA.md) | Sumber data, kriteria peserta, dan persamaan penyetaraan |
| [`REPRODUKSI.md`](REPRODUKSI.md) | Cara menjalankan ulang dan mencocokkan hasil |

## Keterbatasan

- Hanya ada satu periode baru, jadi pergeserannya belum tentu berulang pada periode lain.
- Besar pergeseran kalibrasi peka terhadap ketepatan persamaan penyetaraan.
- Model belum diuji di luar NHANES dan **tidak ditujukan untuk diagnosis atau keputusan klinis**.

## Pemakaian AI

Claude (Anthropic) dipakai untuk menulis dan menjalankan kode analisis versi ini, serta membuat tabel, gambar, dan dokumentasi ini.

## Data dan sitasi

Data berasal dari [NHANES](https://wwwn.cdc.gov/nchs/nhanes/), National Center for Health Statistics, Centers for Disease Control and Prevention. Cara menyitasi artikel akan ditambahkan setelah terbit.
