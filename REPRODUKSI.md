# Menjalankan ulang

Pasang lingkungannya menurut [`README.md`](README.md), lalu jalankan semua sel notebook.

## Pengaturan

| Pengaturan | Letak | Arti |
| --- | --- | --- |
| `PAKSA = True` | sel kode pertama | Menghitung semuanya dari nol. Butuh sekitar 39 menit di Mac dengan 15 inti, di luar waktu mengunduh data |
| `PAKSA = False` | sel kode pertama | Memakai simpanan di `data/cache/`. Baru berguna setelah notebook dijalankan sekali |
| `ARAH_ALAT = "lama"` | sel kode pertama | Analisis utama. Pilihan lain: `"baru"` dan `"mentah"` |

**Isi `tables/`, `tables_en/`, `figures/`, dan `figures_en/` ditimpa setiap kali notebook dijalankan.** Setelah selesai, `git diff --stat` menunjukkan berkas mana yang berubah. Gambar PDF selalu tercatat berubah karena menyimpan tanggal pembuatannya.

## Mencocokkan hasil

1. Bagian 24 notebook menjalankan 26 pemeriksaan otomatis. Semuanya harus `LULUS`. Hasil terakhirnya ada di [`tables/pemeriksaan_otomatis.csv`](tables/pemeriksaan_otomatis.csv).
2. Random forest dan *stacking* bisa berbeda tipis antar sistem operasi. Angka di repositori ini berasal dari macOS (arm64) dengan Python 3.11.9.
3. Skrip di [`skrip/pemeriksaan/`](skrip/pemeriksaan/README.md) menghitung ulang beberapa angka tanpa memakai kode notebook.

## Masalah yang mungkin muncul

| Gejala | Yang dilakukan |
| --- | --- |
| `Library not loaded: libomp.dylib` di Mac | `brew install libomp` |
| Baris `GAGAL` pada daftar unduhan | Hapus berkas yang gagal di `Dataset/NHANES/`, lalu jalankan lagi sel unduhan. Berkasnya juga bisa diunduh sendiri dari alamat di [`DATA.md`](DATA.md) |
| `No such file or directory: .../bin/python` saat memilih kernel | Kernel lama menunjuk lingkungan yang sudah dihapus. Ulangi perintah `ipykernel install` di `README.md`, lalu pilih `venv-hiperurisemia` |
| Sel pertama tidak mencetak `pandas : 3.1.2` | Kernelnya salah. Pilih `venv-hiperurisemia` |
| `Folder proyek tidak ditemukan` | Buka notebook dari dalam folder repositori ini |
