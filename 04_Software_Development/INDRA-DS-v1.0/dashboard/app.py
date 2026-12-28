"""
I.N.D.R.A. — 3D DIGITAL TWIN TACTICAL COMMAND DASHBOARD
Subsystem 4: Data Science & UI (Lead: Abhinav)
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time, sys, os, math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_pipeline.dsp_filter import OpticalSignalFilter, DynamicSchmittTrigger
from data_pipeline.hamming_decoder import TelemetryFrameDecoder
from data_pipeline.signal_generator import SyntheticOpticalChannel
from data_pipeline.serial_bridge import SerialHardwareBridge

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE CONFIG
# ═══════════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="I.N.D.R.A. — Tactical Command",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════════════════════════
# GLOBAL CSS — Tactical dark-ops HUD
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
/* ── Import the font used on real MFDs ── */
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600;700&display=swap');

/* ── Root palette ── */
:root {
    --bg-primary:   #060a0f;
    --bg-card:      #0b1018;
    --bg-card-alt:  #0d1520;
    --border:       #16283c;
    --border-glow:  #1d3a56;
    --text-dim:     #5a6f85;
    --text-mid:     #8b9ab0;
    --text-bright:  #c9d6e3;
    --accent-green: #00ff88;
    --accent-cyan:  #00d4ff;
    --accent-amber: #ffb020;
    --accent-red:   #ff2244;
    --glow-green:   rgba(0,255,136,0.35);
    --glow-cyan:    rgba(0,212,255,0.25);
    --glow-red:     rgba(255,34,68,0.30);
}

/* ── App frame ── */
.stApp {
    background: var(--bg-primary) !important;
    color: var(--text-bright);
    font-family: 'Rajdhani', 'Segoe UI', sans-serif;
}
header[data-testid="stHeader"] { background: transparent !important; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #080e16 0%, #0a1220 100%) !important;
    border-right: 1px solid var(--border) !important;
}
section[data-testid="stSidebar"] .stMarkdown h3,
section[data-testid="stSidebar"] .stMarkdown h4 {
    font-family: 'Share Tech Mono', monospace !important;
    color: var(--accent-cyan) !important;
    letter-spacing: 1.5px;
    font-size: 0.85rem !important;
    text-transform: uppercase;
}
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stMarkdown p {
    color: var(--text-mid) !important;
    font-size: 0.82rem;
}

/* ── HUD metric card ── */
.metric-card {
    background: linear-gradient(135deg, var(--bg-card) 0%, var(--bg-card-alt) 100%);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 18px;
    position: relative;
    overflow: hidden;
    min-height: 88px;
}
.metric-card::before {                 /* top accent line */
    content: '';
    position: absolute; top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--bar-color, var(--accent-cyan));
    box-shadow: 0 0 8px var(--bar-color, var(--glow-cyan));
}
.metric-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--text-dim);
    margin-bottom: 4px;
}
.metric-value {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.35rem;
    font-weight: 700;
    line-height: 1.2;
}
.metric-sub {
    font-size: 0.68rem;
    color: var(--text-dim);
    margin-top: 2px;
    letter-spacing: 0.5px;
}
.val-green  { color: var(--accent-green); text-shadow: 0 0 10px var(--glow-green); }
.val-cyan   { color: var(--accent-cyan);  text-shadow: 0 0 10px var(--glow-cyan); }
.val-amber  { color: var(--accent-amber); text-shadow: 0 0 8px rgba(255,176,32,0.4); }
.val-red    { color: var(--accent-red);   text-shadow: 0 0 10px var(--glow-red); }

/* ── Section headers ── */
.section-hdr {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--accent-cyan);
    border-bottom: 1px solid var(--border);
    padding-bottom: 6px;
    margin-bottom: 10px;
}
.section-hdr span { color: var(--text-dim); font-size: 0.65rem; margin-left: 10px; }

/* ── Terminal console ── */
.terminal {
    background: #030508;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 14px 16px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    line-height: 1.65;
    color: var(--accent-green);
    height: 240px;
    overflow-y: auto;
    box-shadow: inset 0 0 30px rgba(0,255,136,0.03);
    scrollbar-width: thin;
    scrollbar-color: var(--border) transparent;
}
.terminal .ts  { color: var(--text-dim); }
.terminal .tag { color: var(--accent-cyan); }
.terminal .err { color: var(--accent-red); }

/* ── FEC proof card ── */
.fec-card {
    background: linear-gradient(135deg, var(--bg-card) 0%, #0e1828 100%);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 18px 20px;
    height: 240px;
    position: relative;
    overflow: hidden;
}
.fec-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--accent-cyan);
    box-shadow: 0 0 8px var(--glow-cyan);
}
.fec-title {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--accent-cyan);
    margin-bottom: 12px;
}
.fec-row {
    display: flex;
    justify-content: space-between;
    padding: 5px 0;
    border-bottom: 1px solid rgba(22,40,60,0.5);
    font-size: 0.75rem;
}
.fec-row .lbl { color: var(--text-dim); }
.fec-row .val { color: var(--text-bright); font-family: 'Share Tech Mono', monospace; }

/* ── EW JAMMING BANNER ── */
.ew-banner {
    background: linear-gradient(90deg, rgba(255,0,30,0.12) 0%, rgba(255,0,30,0.06) 50%, rgba(255,0,30,0.12) 100%);
    border: 1px solid var(--accent-red);
    border-radius: 6px;
    padding: 12px 20px;
    text-align: center;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 2px;
    color: var(--accent-red);
    text-shadow: 0 0 12px var(--glow-red);
    animation: pulse-border 2s ease-in-out infinite;
    position: relative;
    overflow: hidden;
}
.ew-banner::after {
    content: '';
    position: absolute;
    top: 0; left: -100%;
    width: 100%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,34,68,0.08), transparent);
    animation: sweep 3s linear infinite;
}
@keyframes pulse-border {
    0%, 100% { border-color: var(--accent-red); box-shadow: 0 0 15px var(--glow-red); }
    50%      { border-color: rgba(255,34,68,0.4); box-shadow: 0 0 5px rgba(255,34,68,0.1); }
}
@keyframes sweep {
    0%   { left: -100%; }
    100% { left: 100%; }
}

/* ── Status badge pill ── */
.badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.badge-ok  { background: rgba(0,255,136,0.12); color: var(--accent-green); border: 1px solid rgba(0,255,136,0.3); }
.badge-err { background: rgba(255,34,68,0.12);  color: var(--accent-red);   border: 1px solid rgba(255,34,68,0.3); }

/* ── Plotly container overrides ── */
.stPlotlyChart { border: 1px solid var(--border); border-radius: 8px; overflow: hidden; }

/* ── Button restyling ── */
.stButton > button {
    background: linear-gradient(135deg, #0d1a28 0%, #11202f 100%) !important;
    border: 1px solid var(--border) !important;
    color: var(--accent-cyan) !important;
    font-family: 'Share Tech Mono', monospace !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    font-size: 0.75rem !important;
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    border-color: var(--accent-cyan) !important;
    box-shadow: 0 0 12px var(--glow-cyan) !important;
}

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }
div[data-testid="stDecoration"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SESSION STATE
# ═══════════════════════════════════════════════════════════════════════════════
for key, default in [("time_step", 0), ("telemetry_logs", []),
                      ("manual_pan", 90), ("manual_tilt", 75)]:
    if key not in st.session_state:
        st.session_state[key] = default

# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR — MISSION CONTROLS
# ═══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("### ◈ MISSION CONTROL")
    st.caption(f"SESSION {time.strftime('%Y%m%d')} // OPS LEAD: ABHINAV")

    st.markdown("---")
    st.markdown("#### ⚡ Electronic Warfare")
    ew_jamming = st.toggle("🚨  SIMULATE RF JAMMING", value=False,
                           help="Activates hostile wide-band RF jamming (2.4-5.8 GHz). Observe autonomous failover to Li-Fi optical relay.")

    st.markdown("---")
    st.markdown("#### 🌪️ Interference Controls")
    noise_level = st.slider("Noise Intensity", 0.05, 0.70, 0.20, 0.05,
                            format="%.2f")
    hand_block = st.checkbox("LOS Blockage (Hand / Smoke)", value=False)
    bit_error_sim = st.checkbox("Inject Turbulence Bit-Flip", value=True)

    st.markdown("---")
    st.markdown("#### 🔌 Data Source")
    avail_ports = SerialHardwareBridge.get_available_ports()
    source_mode = st.radio("Ingest Mode",
                           ["🧪 Simulation", "🔌 Arduino Hardware"],
                           index=0, label_visibility="collapsed")
    selected_port = None
    if "Hardware" in source_mode and avail_ports:
        selected_port = st.selectbox("COM Port", avail_ports)

    st.markdown("---")
    st.markdown("#### 🕹️ Manual Override")
    manual_override_active = st.checkbox("Enable Gimbal Override", value=False)
    if manual_override_active:
        c1, c2, c3 = st.columns(3)
        with c2:
            if st.button("▲ W"):
                st.session_state.manual_tilt = min(150, st.session_state.manual_tilt + 5)
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("◀ A"):
                st.session_state.manual_pan = max(0, st.session_state.manual_pan - 5)
        with c2:
            if st.button("▼ S"):
                st.session_state.manual_tilt = max(30, st.session_state.manual_tilt - 5)
        with c3:
            if st.button("D ▶"):
                st.session_state.manual_pan = min(180, st.session_state.manual_pan + 5)
        st.caption(f"PAN {st.session_state.manual_pan}°  ·  TILT {st.session_state.manual_tilt}°")

# ═══════════════════════════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div style="display:flex; align-items:center; gap:16px; margin-bottom:2px;">
    <div style="font-family:'Share Tech Mono',monospace; font-size:1.6rem; font-weight:700;
                letter-spacing:4px; color:var(--accent-cyan);
                text-shadow:0 0 20px var(--glow-cyan);">
        I.N.D.R.A.
    </div>
    <div style="font-size:0.72rem; color:var(--text-dim); letter-spacing:2px;
                text-transform:uppercase; padding-top:4px;">
        Integrated Network for Denied-Environment Relay Avionics
    </div>
    <div style="margin-left:auto; font-family:'Share Tech Mono',monospace;
                font-size:0.7rem; color:var(--text-dim);">
        {time.strftime('%H:%M:%S')} UTC+5:30 &nbsp;·&nbsp; FRAME {st.session_state.time_step}
    </div>
</div>
<div style="height:1px; background:linear-gradient(90deg, var(--accent-cyan), transparent 70%);
            margin-bottom:14px; box-shadow:0 0 6px var(--glow-cyan);"></div>
""", unsafe_allow_html=True)

# EW jamming banner
if ew_jamming:
    st.markdown("""
    <div class="ew-banner">
        ⚠ &nbsp; HOSTILE RF JAMMING DETECTED &nbsp;·&nbsp; WIDE-BAND 2.4 – 5.8 GHz
        &nbsp;·&nbsp; RF DATALINK SEVERED &nbsp;·&nbsp; AUTONOMOUS Li-Fi FAILOVER ENGAGED &nbsp; ⚠
    </div>
    """, unsafe_allow_html=True)
    st.markdown("")

# ═══════════════════════════════════════════════════════════════════════════════
# SIMULATION & DSP PIPELINE
# ═══════════════════════════════════════════════════════════════════════════════
st.session_state.time_step += 1
t_step = st.session_state.time_step

# Drone positions
d1_pos = np.array([0.0, 0.0, 10.0])
radius = 45.0
omega = 0.08
x2 = radius * np.cos(omega * t_step)
y2 = radius * np.sin(omega * t_step) * 0.75
z2 = 30.0 + 8.0 * np.sin(0.12 * t_step)
d2_pos = np.array([x2, y2, z2])

rel_vec = d2_pos - d1_pos
distance = np.linalg.norm(rel_vec)
azimuth_deg = np.degrees(np.arctan2(rel_vec[1], rel_vec[0])) % 180
elevation_deg = np.degrees(np.arccos(rel_vec[2] / max(distance, 1e-4)))

if manual_override_active:
    gimbal_pan, gimbal_tilt = st.session_state.manual_pan, st.session_state.manual_tilt
else:
    gimbal_pan, gimbal_tilt = azimuth_deg, elevation_deg

tracking_error = np.sqrt((gimbal_pan - azimuth_deg)**2 + (gimbal_tilt - elevation_deg)**2)

current_alt = int(1200 + 10 * z2)
current_yaw = int(np.degrees(omega * t_step) % 360)

channel = SyntheticOpticalChannel(sample_rate=1000.0, carrier_freq=120.0, samples_per_bit=50)
raw_analog, _, bitstream, telem_str, flipped_idx = channel.generate_frame(
    altitude=current_alt, yaw=current_yaw,
    noise_level=noise_level, simulate_hand_block=hand_block,
    flip_random_bit=bit_error_sim
)

dsp = OpticalSignalFilter(sample_rate=1000.0, carrier_freq=120.0)
clean_carrier = dsp.apply_fft_filter(raw_analog)
envelope = dsp.extract_envelope(clean_carrier)

schmitt = DynamicSchmittTrigger(hysteresis_fraction=0.15)
digitized = schmitt.digitize_stream(envelope)

decoder = TelemetryFrameDecoder()
spb = 50
recovered_bits = [
    int(np.mean(digitized[k*spb+10:(k+1)*spb-10]) > 0.5)
    for k in range(len(bitstream))
]
decoded_pkts = decoder.parse_bitstream(recovered_bits)

noise_est = raw_analog - clean_carrier
snr_db = decoder.calculate_snr(clean_carrier, noise_est)
if hand_block:
    snr_db = max(2.1, snr_db * 0.15)

link_locked = (tracking_error <= 15.0) and (not hand_block) and (snr_db > 8.0)
link_color = "#00ff88" if link_locked else "#ff2244"
errors_fixed = sum(p["errors_repaired"] for p in decoded_pkts)

fec_html = '<span style="color:#00ff88">OK</span>' if errors_fixed == 0 else f'<span style="color:#ffb020">REPAIRED({flipped_idx})</span>'
link_html = '<span style="color:#00ff88">LOCKED</span>' if link_locked else '<span class="err">DROPPED</span>'
log_entry = (
    f'<span class="ts">[{time.strftime("%H:%M:%S")}]</span> '
    f'<span class="tag">[RX]</span> '
    f'ALT:{current_alt}m · YAW:{current_yaw:03d}° · SNR:{snr_db:.1f}dB · '
    f'FEC:{fec_html} · LINK:{link_html}'
)
st.session_state.telemetry_logs.insert(0, log_entry)
st.session_state.telemetry_logs = st.session_state.telemetry_logs[:40]

# ═══════════════════════════════════════════════════════════════════════════════
# TOP ROW — HUD METRIC CARDS
# ═══════════════════════════════════════════════════════════════════════════════
c1, c2, c3, c4, c5, c6 = st.columns(6)

with c1:
    rf_class = "val-red" if ew_jamming else "val-green"
    rf_text  = "JAMMED" if ew_jamming else "NOMINAL"
    rf_sub   = "0% THROUGHPUT" if ew_jamming else "99.7% UPTIME"
    badge    = "badge-err" if ew_jamming else "badge-ok"
    bar_c    = "var(--accent-red)" if ew_jamming else "var(--accent-green)"
    st.markdown(f"""<div class="metric-card" style="--bar-color:{bar_c}">
        <div class="metric-label">RF Datalink</div>
        <div class="metric-value {rf_class}">{rf_text}</div>
        <div class="metric-sub">{rf_sub} <span class="badge {badge}">{'ALERT' if ew_jamming else 'OK'}</span></div>
    </div>""", unsafe_allow_html=True)

with c2:
    lf_class = "val-green" if link_locked else "val-red"
    lf_text  = "LOCKED" if link_locked else "BROKEN"
    lf_badge = "badge-ok" if link_locked else "badge-err"
    bar_c2   = "var(--accent-green)" if link_locked else "var(--accent-red)"
    st.markdown(f"""<div class="metric-card" style="--bar-color:{bar_c2}">
        <div class="metric-label">Li-Fi Optical</div>
        <div class="metric-value {lf_class}">{lf_text}</div>
        <div class="metric-sub">Directional Beam <span class="badge {lf_badge}">{lf_text}</span></div>
    </div>""", unsafe_allow_html=True)

with c3:
    snr_class = "val-green" if snr_db > 12 else ("val-amber" if snr_db > 8 else "val-red")
    st.markdown(f"""<div class="metric-card" style="--bar-color:var(--accent-cyan)">
        <div class="metric-label">Signal / Noise</div>
        <div class="metric-value {snr_class}">{snr_db:.1f} dB</div>
        <div class="metric-sub">{'Strong' if snr_db > 12 else ('Marginal' if snr_db > 8 else 'Degraded')} · 120 Hz Carrier</div>
    </div>""", unsafe_allow_html=True)

with c4:
    fec_class = "val-amber" if errors_fixed > 0 else "val-green"
    fec_text  = f"REPAIRED ×{errors_fixed}" if errors_fixed > 0 else "CLEAN"
    st.markdown(f"""<div class="metric-card" style="--bar-color:var(--accent-cyan)">
        <div class="metric-label">Hamming FEC</div>
        <div class="metric-value {fec_class}">{fec_text}</div>
        <div class="metric-sub">Syndrome (7,4) · 100% Recovery</div>
    </div>""", unsafe_allow_html=True)

with c5:
    st.markdown(f"""<div class="metric-card" style="--bar-color:var(--accent-cyan)">
        <div class="metric-label">Gimbal Angles</div>
        <div class="metric-value val-cyan">{gimbal_pan:.0f}° / {gimbal_tilt:.0f}°</div>
        <div class="metric-sub">Pan · Tilt {'(MANUAL)' if manual_override_active else '(AI)'}</div>
    </div>""", unsafe_allow_html=True)

with c6:
    st.markdown(f"""<div class="metric-card" style="--bar-color:var(--accent-amber)">
        <div class="metric-label">Wingman Range</div>
        <div class="metric-value val-amber">{distance:.0f} m</div>
        <div class="metric-sub">ALT {current_alt}m · YAW {current_yaw:03d}°</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div style="height:12px;"></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# ROW 2 — 3D BATTLESPACE + SIGINT SCOPE
# ═══════════════════════════════════════════════════════════════════════════════
col_3d, col_scope = st.columns([1.15, 0.85])

# ── 3D BATTLESPACE ──────────────────────────────────────────────────────────
with col_3d:
    st.markdown('<div class="section-hdr">◈ 3D Battlespace <span>Digital Twin · Real-time Kinematics</span></div>',
                unsafe_allow_html=True)

    fig_3d = go.Figure()

    # Orbital path ring
    theta_orbit = np.linspace(0, 2*np.pi, 80)
    fig_3d.add_trace(go.Scatter3d(
        x=radius*np.cos(theta_orbit),
        y=radius*np.sin(theta_orbit)*0.75,
        z=np.full(80, 30.0),
        mode='lines',
        line=dict(color='rgba(0,212,255,0.18)', width=2, dash='dot'),
        name='Orbit Pattern', showlegend=True, hoverinfo='skip'
    ))

    # Trail of last positions for Wingman
    trail_len = 12
    for i in range(trail_len, 0, -1):
        t_prev = t_step - i
        tx = radius * np.cos(omega * t_prev)
        ty = radius * np.sin(omega * t_prev) * 0.75
        tz = 30.0 + 8.0 * np.sin(0.12 * t_prev)
        alpha = 0.06 + 0.06 * (trail_len - i) / trail_len
        fig_3d.add_trace(go.Scatter3d(
            x=[tx], y=[ty], z=[tz], mode='markers',
            marker=dict(size=3, color=f'rgba(255,176,32,{alpha})'),
            showlegend=False, hoverinfo='skip'
        ))

    # UAV-1 Relay
    fig_3d.add_trace(go.Scatter3d(
        x=[d1_pos[0]], y=[d1_pos[1]], z=[d1_pos[2]],
        mode='markers+text',
        marker=dict(size=8, color='#00ff88', symbol='diamond',
                    line=dict(color='#00ff88', width=1)),
        text=["UAV-1 · RELAY"], textfont=dict(size=9, color='#00ff88'),
        textposition="top center", name="UAV-1 Relay (Gimbal)"
    ))

    # UAV-2 Wingman
    fig_3d.add_trace(go.Scatter3d(
        x=[d2_pos[0]], y=[d2_pos[1]], z=[d2_pos[2]],
        mode='markers+text',
        marker=dict(size=8, color='#ffb020', symbol='circle',
                    line=dict(color='#ffb020', width=1)),
        text=["UAV-2 · WINGMAN"], textfont=dict(size=9, color='#ffb020'),
        textposition="top center", name="UAV-2 Wingman"
    ))

    # Li-Fi beam with glow effect (triple line)
    for w, a in [(12, 0.08), (6, 0.25), (2, 0.9)]:
        c = link_color.lstrip('#')
        r, g, b = int(c[:2],16), int(c[2:4],16), int(c[4:],16)
        fig_3d.add_trace(go.Scatter3d(
            x=[d1_pos[0], d2_pos[0]], y=[d1_pos[1], d2_pos[1]], z=[d1_pos[2], d2_pos[2]],
            mode='lines',
            line=dict(color=f'rgba({r},{g},{b},{a})', width=w,
                      dash='solid' if link_locked else 'dash'),
            showlegend=(w == 2),
            name='Li-Fi Beam (LOCKED)' if link_locked else 'Li-Fi Beam (BROKEN)',
            hoverinfo='skip'
        ))

    # Ground grid plane
    grid_vals = np.linspace(-60, 60, 5)
    for gv in grid_vals:
        fig_3d.add_trace(go.Scatter3d(
            x=[gv, gv], y=[-60, 60], z=[0, 0], mode='lines',
            line=dict(color='rgba(22,40,60,0.4)', width=1),
            showlegend=False, hoverinfo='skip'
        ))
        fig_3d.add_trace(go.Scatter3d(
            x=[-60, 60], y=[gv, gv], z=[0, 0], mode='lines',
            line=dict(color='rgba(22,40,60,0.4)', width=1),
            showlegend=False, hoverinfo='skip'
        ))

    fig_3d.update_layout(
        scene=dict(
            xaxis=dict(title='X (m)', range=[-65,65], backgroundcolor='#060a0f',
                       gridcolor='#0f1a28', zerolinecolor='#16283c',
                       tickfont=dict(size=9, color='#5a6f85')),
            yaxis=dict(title='Y (m)', range=[-65,65], backgroundcolor='#060a0f',
                       gridcolor='#0f1a28', zerolinecolor='#16283c',
                       tickfont=dict(size=9, color='#5a6f85')),
            zaxis=dict(title='Z (m)', range=[0,55], backgroundcolor='#060a0f',
                       gridcolor='#0f1a28', zerolinecolor='#16283c',
                       tickfont=dict(size=9, color='#5a6f85')),
            camera=dict(eye=dict(x=1.6, y=-1.4, z=1.0)),
            aspectmode='cube'
        ),
        paper_bgcolor='#060a0f', plot_bgcolor='#060a0f',
        margin=dict(l=0, r=0, b=0, t=0),
        legend=dict(font=dict(color='#5a6f85', size=10, family='Share Tech Mono'),
                    bgcolor='rgba(0,0,0,0)', x=0.01, y=0.99),
        height=480,
    )
    st.plotly_chart(fig_3d, use_container_width=True, key="battlespace")

# ── SIGINT DUAL-TRACE OSCILLOSCOPE ──────────────────────────────────────────
with col_scope:
    st.markdown('<div class="section-hdr">◈ SIGINT Scope <span>Dual-Trace · Raw vs FFT Digitized</span></div>',
                unsafe_allow_html=True)

    fig_scope = make_subplots(
        rows=2, cols=1,
        row_heights=[0.55, 0.45],
        vertical_spacing=0.08,
        subplot_titles=("RAW LDR ANALOG (Contaminated)", "FFT FILTERED + SCHMITT DIGITIZED")
    )

    time_ms = np.arange(len(raw_analog)) / 1000.0 * 1000  # ms

    # Top trace — raw noisy
    fig_scope.add_trace(go.Scatter(
        x=time_ms, y=raw_analog, mode='lines',
        line=dict(color='#ffb020', width=1),
        name='Raw LDR', showlegend=False
    ), row=1, col=1)

    # Bottom trace — clean digitized
    fig_scope.add_trace(go.Scatter(
        x=time_ms, y=envelope, mode='lines',
        line=dict(color='rgba(0,212,255,0.4)', width=1),
        name='Envelope', showlegend=False
    ), row=2, col=1)

    scaled_dig = digitized.astype(float) * float(np.max(envelope)) * 0.9
    fig_scope.add_trace(go.Scatter(
        x=time_ms, y=scaled_dig, mode='lines',
        line=dict(color='#00ff88', width=1.5),
        name='Digitized', showlegend=False
    ), row=2, col=1)

    for row_i in [1, 2]:
        fig_scope.update_xaxes(
            gridcolor='#0f1a28', zerolinecolor='#16283c',
            tickfont=dict(size=9, color='#5a6f85'),
            title_font=dict(size=9, color='#5a6f85'),
            row=row_i, col=1
        )
        fig_scope.update_yaxes(
            gridcolor='#0f1a28', zerolinecolor='#16283c',
            tickfont=dict(size=9, color='#5a6f85'),
            title_font=dict(size=9, color='#5a6f85'),
            row=row_i, col=1
        )
    fig_scope.update_xaxes(title_text="Time (ms)", row=2, col=1)
    fig_scope.update_yaxes(title_text="ADC (0-1023)", row=1, col=1)
    fig_scope.update_yaxes(title_text="Amplitude", row=2, col=1)

    fig_scope.update_layout(
        paper_bgcolor='#060a0f', plot_bgcolor='#060a0f',
        margin=dict(l=45, r=10, b=35, t=30),
        height=480,
        font=dict(family='Share Tech Mono', color='#5a6f85', size=10),
    )
    # Style subplot titles
    for ann in fig_scope.layout.annotations:
        ann.font = dict(size=10, color='#5a6f85', family='Share Tech Mono')

    st.plotly_chart(fig_scope, use_container_width=True, key="scope")

st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# ROW 3 — TELEMETRY TERMINAL + FEC PROOF + LINK GAUGE
# ═══════════════════════════════════════════════════════════════════════════════
col_term, col_fec, col_gauge = st.columns([1.3, 0.5, 0.5])

with col_term:
    st.markdown('<div class="section-hdr">◈ Telemetry Stream <span>Decoded Frames · Hamming FEC</span></div>',
                unsafe_allow_html=True)
    lines_html = "".join(f"<div>{line}</div>" for line in st.session_state.telemetry_logs)
    st.markdown(f'<div class="terminal">{lines_html}</div>', unsafe_allow_html=True)

with col_fec:
    st.markdown('<div class="section-hdr">◈ FEC Mathematics</div>', unsafe_allow_html=True)

    syndrome_val = 0 if not bit_error_sim else (flipped_idx if flipped_idx > 0 else 0)
    s1 = syndrome_val & 1
    s2 = (syndrome_val >> 1) & 1
    s3 = (syndrome_val >> 2) & 1

    st.markdown(f"""
    <div class="fec-card">
        <div class="fec-title">Hamming (7,4) Syndrome Matrix</div>
        <div class="fec-row"><span class="lbl">Codeword</span><span class="val">[p₁ p₂ d₁ p₃ d₂ d₃ d₄]</span></div>
        <div class="fec-row"><span class="lbl">Syndrome</span><span class="val">s = [{s1}, {s2}, {s3}]</span></div>
        <div class="fec-row"><span class="lbl">Error Index</span><span class="val">{'Bit ' + str(syndrome_val) if syndrome_val > 0 else '— (clean)'}</span></div>
        <div class="fec-row"><span class="lbl">Correction</span><span class="val val-green">{'Bit flipped back ✓' if syndrome_val > 0 else 'No error ✓'}</span></div>
        <div class="fec-row"><span class="lbl">Recovery</span><span class="val val-green">100%</span></div>
        <div class="fec-row"><span class="lbl">RF Immunity</span><span class="val val-cyan">Unjammable</span></div>
    </div>
    """, unsafe_allow_html=True)

with col_gauge:
    st.markdown('<div class="section-hdr">◈ Link Quality</div>', unsafe_allow_html=True)

    # Radial gauge for SNR
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=snr_db,
        number=dict(suffix=" dB", font=dict(size=28, color='#c9d6e3', family='Share Tech Mono')),
        gauge=dict(
            axis=dict(range=[0, 30], tickcolor='#5a6f85',
                      tickfont=dict(size=9, color='#5a6f85')),
            bar=dict(color='#00ff88' if snr_db > 12 else ('#ffb020' if snr_db > 8 else '#ff2244'),
                     thickness=0.3),
            bgcolor='#0b1018',
            borderwidth=1, bordercolor='#16283c',
            steps=[
                dict(range=[0, 8],  color='rgba(255,34,68,0.08)'),
                dict(range=[8, 15], color='rgba(255,176,32,0.06)'),
                dict(range=[15,30], color='rgba(0,255,136,0.06)'),
            ],
            threshold=dict(line=dict(color='#ff2244', width=2), thickness=0.75, value=8)
        ),
        title=dict(text="SNR", font=dict(size=12, color='#5a6f85', family='Share Tech Mono'))
    ))
    fig_gauge.update_layout(
        paper_bgcolor='#060a0f', plot_bgcolor='#060a0f',
        margin=dict(l=20, r=20, t=50, b=20), height=240,
        font=dict(family='Share Tech Mono')
    )
    st.plotly_chart(fig_gauge, use_container_width=True, key="gauge")

# ═══════════════════════════════════════════════════════════════════════════════
# REFRESH BUTTON
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
time.sleep(0.05)
st.button("◈  REFRESH SWEEP  ◈", use_container_width=True, key="refresh_btn")
