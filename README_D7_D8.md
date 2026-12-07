# Data D7 (ERA5) dan D8 (GEBCO), Kelompok 15, Teluk Tomini

Pengunduh: [isi nama]
Domain kartu: 120-123,5° BT; 1° LS-1° LU. Unduhan memakai margin 1° (119-124,5° BT; 2° LS-2° LU) agar curl angin dan arus di tepi domain bisa dihitung.

## Ringkasan metadata

| | D8 Batimetri | D7 Angin dan tekanan |
|---|---|---|
| Produk | GEBCO_2026 Grid | ERA5 hourly data on single levels (`reanalysis-era5-single-levels`), Copernicus CDS |
| ID / DOI | [isi dari `ds.attrs["references"]`, di notebook tampil terpotong] | - |
| Variabel | `elevation` (m, negatif di laut) | `u10`, `v10` (m/s), `msl` (Pa) |
| Domain unduhan | 119-124,5° BT; 2° LS-2° LU | sama |
| Periode | - | 1 Jan 2015 00:00 sampai 31 Des 2024 18:00, tiap 6 jam (00, 06, 12, 18 UTC) |
| Resolusi | 15 detik busur (sekitar 450 m), grid 960 x 1320 | 0,25° (sekitar 28 km), grid 17 x 23, 14.612 waktu |
| Format | netCDF | NetCDF4 (eksperimental) dari CDS, dikonversi dari GRIB (cfgrib) |
| Tanggal unduh | 6 Des 2026 | 7 Des 2026 (permintaan dikirim 6-7 Des 2026) |
| Pengunduh | [isi nama] | [isi nama] |

## Cara data diperoleh (apa adanya)

**GEBCO.** Diunduh manual lewat GEBCO Grid Download (gebco.net) dengan batas utara 2, selatan -2, barat 119, timur 124,5, format netCDF. Berkas disimpan sebagai `batimetri/gebco_tomini.nc`. Karena prosesnya manual lewat situs, tidak ada skrip unduh. Pengecekan ada di `scripts/check_bathymetry.py`.

**ERA5.** Permintaan dikirim lewat Python (`cdsapi`, dari Google Colab). Hasilnya diunduh manual dari halaman "Your requests" CDS, lalu berkasnya diberi nama sesuai tabel di bawah. Permintaan dipecah menjadi empat karena batas biaya per permintaan CDS (2020-2024 sekaligus ditolak dengan pesan `cost limits exceeded`) dan karena antrean server penuh (ribuan permintaan antre; batas antrean per pengguna). Semua permintaan memakai parameter yang sama (variabel, area, jam, format), hanya tahunnya berbeda. `scripts/download_era5.py` memuat parameter itu sebagai resep untuk mengulang.

## Request ID ERA5

| Berkas | Tahun | Request ID |
|---|---|---|
| `era5_2015.nc` | 2015 | `d082cace-e660-4f22-a82b-ec1e90e2640d` |
| `era5_2016_2019.nc` | 2016-2019 | `5081245c-7bf6-42c6-bb31-a97821064469` |
| `era5_2020_2022.nc` | 2020-2022 | `2ab41ce9-7af8-410e-8303-08fc92d140fa` |
| `era5_2023_2024.nc` | 2023-2024 | `7c817cb3-a8a3-42b4-b9f8-be1bf7f0c8d8` |

Permintaan lain yang tidak dipakai:
- `10303e3a-0ff8-48ef-918e-87e834a16736`: tes 1 hari (1 Jan 2015) untuk memastikan akun dan lisensi; hasilnya `tes_era5.nc`, tidak dipakai.
- `5683a21e-d00b-4926-98f8-8f972edc08dd`: duplikat 2016-2019.
- `1345575d-a6b9-4e60-9b88-319071f2d184` (2020-2022) dan `7a19bd26-300c-4105-a281-db5c78849924` (2023-2024): pengiriman pertama, diganti pengiriman ulang di atas.
- `5379a624-9b04-4382-a3a5-2e4f74896bf3`: 2020-2022, ditolak karena batas antrean per pengguna.

## Hasil cek kualitas

ERA5: selang waktu seragam 6 jam, tidak ada waktu ganda antarberkas, 14.612 waktu. `u10` -10,2 sampai 12,8 m/s, `v10` -11,0 sampai 11,6 m/s, `msl` rata-rata 101.032 Pa.
GEBCO: kedalaman maksimum 3722 m pada subset domain kartu; bentuk teluk dan gugusan Togean tampak wajar.

## Keterbatasan

- Variabel fluks panas ERA5 belum diunduh (hanya angin 10 m dan tekanan).
- ERA5 beresolusi 0,25°, hanya beberapa titik grid melintasi teluk. Curl tegangan angin dan w_E kasar di dekat pantai dan di sekitar Togean. Titik grid darat harus di-mask (pakai batimetri) sebelum menghitung Ekman dan w_E.
- Waktu ERA5 dalam UTC (WITA = UTC+8). Interval 6 jam tidak menangkap siklus harian secara penuh, misalnya angin darat-laut.
- GEBCO di perairan dangkal dekat pantai dan di sekitar terumbu banyak berasal dari interpolasi, dan GEBCO menyertakan peringatan bahwa grid tidak untuk navigasi.

## Mengulang

1. Simpan token CDS di `~/.cdsapirc` (jangan pernah di-commit).
2. Jalankan `python scripts/download_era5.py` (berkas keluar di `data/raw/era5/`). Antrean CDS bisa lama; kirim berurutan.
3. Unduh GEBCO manual sesuai langkah di atas, simpan di `data/raw/batimetri/gebco_tomini.nc`.
4. Jalankan `scripts/check_era5.py` dan `scripts/check_bathymetry.py`.
