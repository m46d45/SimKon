"""
SimKon v1.0 — Simulasi Operasi Produksi Konstruksi
Fokus: Earthmoving (galian & angkut) saja — untuk pembelajaran.

Entry point Streamlit Community Cloud: app.py (root project)
"""

from __future__ import annotations

# Pastikan root project ada di sys.path (penting di Streamlit Cloud / Linux)
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import streamlit as st

from modules.feedback import render_feedback
from modules.operation_selection import EARTHMOVING_INFO
from modules.parameter_input import build_config_from_sidebar
from modules.simulation_engine import APP_VERSION, OperationType, run_simulation
from modules.visualization import render_results

st.set_page_config(
    page_title=f"SimKon {APP_VERSION} — Earthmoving",
    page_icon="🏗️",
    layout="wide",
)

st.title(f"🏗️ SimKon {APP_VERSION}")
st.markdown(
    "**Simulasi Operasi Produksi Konstruksi — Earthmoving**  \n"
    "Pembelajaran *Discrete Event Simulation* (DES) untuk operasi "
    "**galian & angkut** di lapangan (excavator + dump truck)."
)
st.caption(
    f"Versi {APP_VERSION} · Hanya Earthmoving · "
    "Bukan simulasi proyek keseluruhan (bukan penjadwalan WBS/CPM)."
)

with st.expander("Tentang aplikasi (ruang lingkup v1.0)", expanded=False):
    st.markdown(
        f"""
**SimKon {APP_VERSION}** mensimulasikan **satu jenis operasi produksi**:

### Earthmoving (galian & angkut)
{EARTHMOVING_INFO.description}

Siklus berulang yang dimodelkan:

1. **Load** — excavator memuat dump truck  
2. **Haul** — truck menuju spoil / disposal area  
3. **Dump** — material dibongkar  
4. **Return** — truck kembali ke area galian  
5. **Antri** (jika excavator sibuk) → load lagi  

Metrik utama: **throughput (m³/jam)**, **utilisasi excavator & dump truck**,
**waktu tunggu**, **bottleneck**, **learning curve**, dan **steady state**.

> Operasi lain (concrete pouring, material hauling) **belum** termasuk
> di v1.0 agar fokus pembelajaran tetap sederhana.
"""
    )

# ---------------------------------------------------------------------------
# Modul 1 — Operasi tetap: Earthmoving
# ---------------------------------------------------------------------------
st.header("1. Operasi: Earthmoving")
st.info(
    f"**{EARTHMOVING_INFO.title}**  \n"
    f"{EARTHMOVING_INFO.description}  \n\n"
    f"Resource: **{EARTHMOVING_INFO.loader_label}** + **{EARTHMOVING_INFO.hauler_label}** · "
    f"Satuan volume: **{EARTHMOVING_INFO.unit}**"
)

operation = OperationType.EARTHMOVING

# ---------------------------------------------------------------------------
# Modul 2 — Input Parameter (sidebar)
# ---------------------------------------------------------------------------
config = build_config_from_sidebar(st)

# Ringkasan parameter di main area
with st.expander("Ringkasan parameter aktif", expanded=False):
    st.write(
        {
            "versi": APP_VERSION,
            "operasi": "earthmoving",
            "excavator": config.num_loaders,
            "dump_truck": config.num_haulers,
            "payload_m3": config.payload_per_trip,
            "mode_berhenti": config.stop_mode,
            "target_siklus": config.target_cycles,
            "durasi_max_jam": config.simulation_duration / 60,
            "seed": config.seed,
            "cycle_mean_min": round(config.cycle_time_mean(), 2),
            "distribusi": config.distributions_summary(),
        }
    )

# ---------------------------------------------------------------------------
# Modul 3 — Simulation Engine
# ---------------------------------------------------------------------------
st.header("2. Jalankan Simulasi")
col_run, col_info = st.columns([1, 3])
with col_run:
    run_clicked = st.button(
        "▶️ Jalankan Simulasi", type="primary", use_container_width=True
    )
with col_info:
    st.caption(
        "Mesin: Discrete Event Simulation (event queue + random). "
        "Hasil disimpan di session agar chart tetap tampil."
    )

if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "last_config_sig" not in st.session_state:
    st.session_state.last_config_sig = None

# Signature konfigurasi agar ganti fleet (mis. 1 dump truck) memicu sim baru
config_sig = (
    config.num_loaders,
    config.num_haulers,
    config.stop_mode,
    config.target_cycles,
    round(config.simulation_duration, 4),
    config.seed,
    round(config.payload_per_trip, 4),
    config.distributions_summary(),
)

need_run = (
    run_clicked
    or st.session_state.last_result is None
    or st.session_state.get("force_rerun")
    or st.session_state.last_config_sig != config_sig
)

if need_run:
    with st.spinner(
        f"Menjalankan DES earthmoving "
        f"({config.num_loaders} excavator, {config.num_haulers} dump truck)..."
    ):
        result = run_simulation(config)
    st.session_state.last_result = result
    st.session_state.last_config_sig = config_sig
    st.session_state.force_rerun = False
    st.session_state.auto_initialized = True

result = st.session_state.last_result

if result is not None:
    # -----------------------------------------------------------------------
    # Modul 4 — Visualisasi
    # -----------------------------------------------------------------------
    st.header("3. Hasil & Visualisasi")
    render_results(st, result)

    # -----------------------------------------------------------------------
    # Modul 5 — Feedback & What-if
    # -----------------------------------------------------------------------
    st.header("4. Feedback & What-if")
    want_rerun = render_feedback(st, result)
    if want_rerun:
        st.session_state.force_rerun = True
        st.rerun()
else:
    st.warning("Belum ada hasil. Tekan **Jalankan Simulasi**.")

st.markdown("---")
st.caption(
    f"SimKon {APP_VERSION} · Earthmoving only · "
    "Python + Streamlit · Discrete Event Simulation · Pembelajaran"
)
