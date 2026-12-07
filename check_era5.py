"""Cek kualitas ERA5 (D7) Teluk Tomini: gap waktu, waktu ganda, rentang nilai."""
import numpy as np
import xarray as xr

# Pola era5_*.nc sengaja tidak mencakup tes_era5.nc (tes 1 hari, tidak dipakai).
ds = xr.open_mfdataset("data/raw/era5/era5_*.nc", combine="by_coords")

t = ds["valid_time"].values   # waktu dalam UTC (WITA = UTC+8)
dt = np.diff(t).astype("timedelta64[h]").astype(int)

print("Selang waktu unik (jam):", np.unique(dt))          # harus [6]
print("Awal / akhir:", t[0], "/", t[-1])
print("Jumlah waktu:", len(t))                            # 14612 untuk 2015-2024
print("Ada waktu ganda?", len(t) != len(np.unique(t)))    # harus False
print("expver unik:", np.unique(ds["expver"].values))     # harus hanya '0001' (ERA5 final)
print("u10 min/maks (m/s):", float(ds.u10.min()), float(ds.u10.max()))
print("v10 min/maks (m/s):", float(ds.v10.min()), float(ds.v10.max()))
print("msl rata-rata (Pa):", float(ds.msl.mean()))
print("Grid:", ds.sizes["latitude"], "x", ds.sizes["longitude"])
