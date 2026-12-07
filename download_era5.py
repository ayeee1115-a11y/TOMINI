"""
Unduh ERA5 hourly data on single levels (D7) untuk Teluk Tomini.

Produk   : reanalysis-era5-single-levels (Copernicus CDS)
Variabel : u10, v10, msl
Domain   : 119-124.5 BT, 2 LS - 2 LU   (area CDS = [utara, barat, selatan, timur])
Periode  : 2015-2024, interval 6 jam (00, 06, 12, 18 UTC)
Diunduh  : 6-7 Desember 2026

Permintaan dipecah menjadi empat karena batas biaya per permintaan CDS
(2020-2024 sekaligus ditolak dengan 'cost limits exceeded') dan antrean server.
Kirim berurutan (satu permintaan selesai, baru berikutnya): CDS membatasi
jumlah permintaan antre per pengguna.

Token CDS TIDAK disimpan di sini. Taruh di ~/.cdsapirc:
    url: https://cds.climate.copernicus.eu/api
    key: <token dari halaman profil CDS>
Dan setujui lisensi dataset ERA5 di situs CDS sebelum menjalankan skrip ini.
"""
import os

import cdsapi

FOLDER = "data/raw/era5"
VARIABEL = [
    "10m_u_component_of_wind",
    "10m_v_component_of_wind",
    "mean_sea_level_pressure",
]
AREA = [2, 119, -2, 124.5]

# (nama berkas, daftar tahun). Nama harus diawali "era5_" agar terbaca
# oleh pola era5_*.nc di check_era5.py.
PERMINTAAN = [
    ("era5_2015.nc",      [2015]),
    ("era5_2016_2019.nc", [2016, 2017, 2018, 2019]),
    ("era5_2020_2022.nc", [2020, 2021, 2022]),
    ("era5_2023_2024.nc", [2023, 2024]),
]

os.makedirs(FOLDER, exist_ok=True)
c = cdsapi.Client()

for nama, tahun in PERMINTAAN:
    target = os.path.join(FOLDER, nama)
    if os.path.exists(target):
        print("sudah ada:", target)
        continue
    print("mengunduh", nama, "...")
    c.retrieve(
        "reanalysis-era5-single-levels",
        {
            "product_type": "reanalysis",
            "variable": VARIABEL,
            "year": [str(y) for y in tahun],
            "month": [f"{m:02d}" for m in range(1, 13)],
            "day": [f"{d:02d}" for d in range(1, 32)],
            "time": ["00:00", "06:00", "12:00", "18:00"],
            "area": AREA,
            "data_format": "netcdf",
            "download_format": "unarchived",
        },
        target,
    )
print("Selesai")
