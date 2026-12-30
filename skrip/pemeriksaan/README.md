# Pemeriksaan terpisah

Skrip ini menghitung ulang beberapa angka **tanpa memakai kode notebook**. Jalankan notebook lebih dulu, karena skrip membaca `Dataset/NHANES/` dan `data/processed/`.

Skrip melatih LightGBM tanpa pipeline notebook (tanpa imputasi dan *one-hot*), jadi angkanya **tidak akan persis sama** dengan tabel hasil. Yang dibandingkan adalah arah dan besar kasarnya. Contohnya, E/O pada uji temporal 1,09 di `mandiri.py` dan 1,11 di notebook.

Jalankan dari folder utama repositori:

```bash
python skrip/pemeriksaan/mandiri.py . data/processed                # label dari berkas mentah, LightGBM dilatih ulang
python skrip/pemeriksaan/mandiri2.py data/processed tables          # rancangan berpasangan, LOCO, tanpa biokimia
python skrip/pemeriksaan/mandiri_ablation.py data/processed tables  # ablation semua kelompok fitur
python skrip/pemeriksaan/mandiri_shap.py data/processed             # urutan SHAP, 10 kelompok acak
python skrip/pemeriksaan/mandiri_shap20.py data/processed shap20.joblib   # urutan SHAP, 20 kelompok acak
python skrip/pemeriksaan/rho_k.py shap20.joblib                     # kestabilan urutan untuk berbagai jumlah variabel
```
