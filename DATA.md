# Data

## Sumber

Data diambil dari [NHANES](https://wwwn.cdc.gov/nchs/nhanes/), survei kesehatan Amerika Serikat yang terbuka untuk umum. Data mentah tidak disimpan di repositori ini. Notebook mengunduhnya ke `Dataset/NHANES/` (72 berkas `.xpt`, sekitar 157 MB).

| Kode | Siklus | Dipakai untuk |
| --- | --- | --- |
| E, F, G, H, I | 2007–2008 sampai 2015–2016 | data latih |
| J | 2017–2018 | uji temporal |

Setiap siklus memakai 12 komponen: `DEMO`, `BIOPRO`, `HDL`, `BMX`, `BPX`, `ALQ`, `BPQ`, `DIQ`, `KIQ_U`, `MCQ`, `PAQ`, dan `SMQ`.

Alamat unduhannya berpola `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<tahun awal>/DataFiles/<KOMPONEN>_<KODE>.xpt`.

## Peserta

| Tahap | Jumlah |
| --- | --- |
| Semua peserta 2007–2018 | 59.842 |
| Berusia 20 tahun ke atas | 34.770 |
| Memiliki nilai asam urat serum | 31.269 |
| Dikeluarkan karena riwayat gout | 1.481 |
| **Sampel akhir** | **29.788** |
| Hiperurisemia | 5.554 (18,65%) |

Rincian per siklus ada di [`tables/alur_peserta.csv`](tables/alur_peserta.csv).

## Label

Hiperurisemia berarti asam urat serum ≥ 7 mg/dL pada pria atau ≥ 6 mg/dL pada wanita. Definisi dengan tanda `>` diuji dalam analisis sensitivitas.

## Penyetaraan alat laboratorium

Laboratorium biokimia NHANES berpindah dari Beckman DxC 660i ke Roche Cobas 6000 pada siklus J. Nilai siklus J dikembalikan ke skala alat lama dengan persamaan dari [dokumentasi BIOPRO_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.htm). `x` adalah nilai yang dilaporkan pada siklus J.

| Analit | Kolom | Persamaan |
| --- | --- | --- |
| Asam urat (label) | `LBXSUA` | 0.9323x + 0.2326 |
| Albumin | `LBXSAL` | 1.044x + 0.01128 |
| Fosfatase alkali (ALP) | `LBXSAPSI` | 10^(1.001 log10(x) − 0.04294) |
| AST | `LBXSASSI` | 1.018x + 3.762 |
| ALT | `LBXSATSI` | 1.013x + 2.688 |
| Nitrogen urea darah | `LBXSBU` | 1.001x + 0.4488 |
| Kolesterol total | `LBXSCH` | 1.046x − 2.203 |
| Kreatinin | `LBXSCR` | 1.051x − 0.06945 |
| GGT | `LBXSGTSI` | 0.8042x + 2.363 |
| Besi | `LBXSIR` | 0.9776x − 4.494 |
| LDH | `LBXSLDSI` | 0.8568x + 2.062 |
| Trigliserida | `LBXSTR` | 0.9655x − 7.020 |

- Asam urat hasil penyetaraan dibulatkan ke satu desimal.
- Globulin dihitung ulang sebagai protein total dikurangi albumin.
- Analit yang menurut CDC tidak perlu disesuaikan dibiarkan apa adanya.
- Hasil dengan nilai mentah dan dengan arah penyetaraan sebaliknya ada di [`tables_en/table_S3_sensitivity.csv`](tables_en/table_S3_sensitivity.csv).
