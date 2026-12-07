"""Cek cepat batimetri GEBCO_2026 untuk Teluk Tomini (D8)."""
import xarray as xr
import matplotlib.pyplot as plt

PATH = "data/raw/batimetri/gebco_tomini.nc"   # sesuaikan dengan lokasi berkasmu

ds = xr.open_dataset(PATH)
sub = ds.sel(lon=slice(120, 123.5), lat=slice(-1, 1))   # domain kartu

# GEBCO: elevation negatif di laut -> kedalaman positif
depth = -sub["elevation"]
laut = depth.where(depth > 0)   # darat disembunyikan

print("Kedalaman maks (m):", float(laut.max()))
print("Piksel laut:", int(laut.notnull().sum()), "dari", laut.size)

# label eksplisit: yang diplot kedalaman (positif ke bawah), bukan elevasi
laut.plot(cbar_kwargs={"label": "Kedalaman (m)"})
plt.title("Batimetri Teluk Tomini (GEBCO_2026)")
plt.savefig("batimetri_cek.png", dpi=150)
