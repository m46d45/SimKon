# SimKon v1.0 — Simulasi Operasi Produksi Konstruksi

Aplikasi web pembelajaran berbasis **Python + Streamlit** untuk mensimulasikan **operasi produksi earthmoving** (galian & angkut: excavator + dump truck) di lapangan konstruksi.

Bukan simulasi proyek keseluruhan (bukan penjadwalan WBS/CPM), melainkan **Discrete Event Simulation (DES)** siklus produksi:

**load → haul → dump → return → antri load**

## Fitur utama

- Parameter fleet (excavator, dump truck) dan cycle time
- Distribusi durasi: konstan, normal, log-normal, gamma, beta
- Metrik: throughput (m³/jam), utilisasi resource, antrian, bottleneck
- Learning curve produktivitas & deteksi steady state (CV)
- Little’s Law & Kingman (tinjauan sistem)
- Visualisasi Plotly (kurva, utilisasi, Gantt, dll.)

## Cara menjalankan secara lokal

### Prasyarat

- Python 3.10+ (direkomendasikan)
- `pip` tersedia di PATH

### Langkah

```bash
# 1. Masuk ke folder proyek
cd SimKon

# 2. (Opsional) buat virtual environment
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
# source .venv/bin/activate

# 3. Install dependensi
pip install -r requirements.txt

# 4. Jalankan aplikasi
streamlit run app.py
```

Browser biasanya terbuka di **http://localhost:8501**.

### Uji cepat engine (opsional)

```bash
python -m tests.test_simulation_engine
```

## Deploy ke Streamlit Community Cloud

1. Push **seluruh** isi folder proyek ke GitHub (termasuk folder `modules/`).
2. Buka [share.streamlit.io](https://share.streamlit.io) dan login.
3. **New app** → pilih repo & branch.
4. **Main file path:** `app.py` (file di root repo, sejajar dengan folder `modules/`).
5. Pastikan di GitHub terlihat struktur seperti di bawah (huruf kecil: `modules`, bukan `Modules`).
6. Deploy / **Reboot app** setelah push terbaru.

Jika muncul `ModuleNotFoundError: modules...`, biasanya folder `modules` belum ter-push ke GitHub. Cek di web GitHub bahwa `modules/feedback.py` ada.

## Struktur proyek

```
SimKon/                      ← root repo (yang di-push ke GitHub)
├── app.py                   # Entry point Streamlit (WAJIB di root)
├── requirements.txt
├── README.md
├── .gitignore
├── modules/                 # paket Python (huruf kecil)
│   ├── __init__.py          # wajib agar `import modules.*` jalan
│   ├── feedback.py
│   ├── operation_selection.py
│   ├── parameter_input.py
│   ├── plot_style.py
│   ├── queueing_theory.py
│   ├── queueing_viz.py
│   ├── simulation_engine.py
│   └── visualization.py
└── tests/
    └── test_simulation_engine.py
```

## Lisensi & tujuan

Ditujukan untuk **pembelajaran** teknik sipil / manajemen konstruksi (operasi produksi lapangan).
