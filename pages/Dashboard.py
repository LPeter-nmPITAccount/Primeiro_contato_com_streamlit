import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
from datetime import datetime

st.set_page_config(
    page_title="AniStats · Dashboard",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=IBM+Plex+Mono:wght@300;400;600&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #080c14 !important;
    color: #c8d8f0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
}
[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed; inset: 0;
    background: repeating-linear-gradient(
        0deg, transparent, transparent 2px,
        rgba(0,212,255,0.012) 2px, rgba(0,212,255,0.012) 4px
    );
    pointer-events: none; z-index: 0;
}

#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stSidebarNav"],
[data-testid="stSidebar"] { display: none !important; visibility: hidden !important; }

/* ── NAVBAR ── */
.navbar {
    background: #0e1520;
    display: flex; align-items: center;
    padding: 0.85rem 2rem;
    margin: -1rem -1rem 0 -1rem;
    position: relative; overflow: hidden;
}
.navbar::after {
    content: "";
    position: absolute; bottom: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, #00d4ff, #ff2d78, #00d4ff);
}
.navbar-brand {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.25rem; font-weight: 900;
    background: linear-gradient(90deg, #00d4ff, #ff2d78);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    letter-spacing: 0.06em;
}
.navbar-sub {
    font-size: 0.6rem; color: #4a6080;
    letter-spacing: 0.2em; text-transform: uppercase; margin-left: 1rem;
}
.live-ind {
    margin-left: auto;
    display: inline-flex; align-items: center; gap: 6px;
    color: #00ff9f; font-size: 0.65rem; letter-spacing: 0.1em;
}
.live-dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: #00ff9f; animation: blink 1.4s infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.2} }

/* ── BUTTONS ── */
.stButton button {
    border-radius: 0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    padding: 8px 22px !important;
    transition: all 0.18s !important;
}
.nav-back button {
    background: transparent !important;
    border: 2px solid #555 !important;
    color: #aaa !important;
}
.nav-current button {
    background: #00d4ff !important;
    border: 2px solid #00d4ff !important;
    color: #080c14 !important;
    font-weight: 700 !important;
    cursor: default !important;
}
.btn-goto button {
    background: transparent !important;
    border: 2px solid #ff2d78 !important;
    color: #ff2d78 !important;
    font-size: 0.85rem !important;
    padding: 12px 36px !important;
}


/* ── KPI GRID ── */
.kpi-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 1rem; margin-bottom: 2rem; }
.kpi {
    background: #0e1520; border: 1px solid #1a2640;
    border-left: 3px solid #00d4ff;
    padding: 1.2rem 1.3rem; position: relative; overflow: hidden;
}
.kpi::before {
    content: ""; position: absolute; top:0; right:0; width:70px; height:70px;
    background: radial-gradient(circle at top right, rgba(0,212,255,0.08), transparent 70%);
}
.kpi.pink   { border-left-color: #ff2d78; }
.kpi.yellow { border-left-color: #f5c518; }
.kpi.green  { border-left-color: #00ff9f; }
.kpi .label {
    font-size: 0.6rem; color: #4a6080;
    letter-spacing: 0.22em; text-transform: uppercase; margin-bottom: 0.5rem;
}
.kpi .val {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.8rem; font-weight: 700; color: #fff; line-height: 1;
}
.kpi .sub { font-size: 0.6rem; color: #4a6080; margin-top: 0.3rem; }

/* ── CHART CARD ── */
.chart-card {
    background: #0e1520; border: 1px solid #1a2640;
    padding: 1.5rem; margin-bottom: 1.5rem; position: relative;
}
.chart-title {
    font-family: 'Orbitron', sans-serif; font-size: 0.85rem;
    font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase;
    color: #00d4ff; margin-bottom: 0.4rem;
}
.chart-sub { font-size: 0.65rem; color: #4a6080; letter-spacing: 0.08em; margin-bottom: 1rem; }
.corner-tag {
    position: absolute; top: 14px; right: 16px;
    font-size: 0.58rem; color: #2a3a50; letter-spacing: 0.15em; text-transform: uppercase;
}

/* ── SECTION LABEL ── */
.section-label {
    font-family: 'Orbitron', sans-serif; font-size: 0.68rem;
    letter-spacing: 0.28em; text-transform: uppercase;
    color: #ff2d78; margin-bottom: 1.2rem;
    display: flex; align-items: center; gap: 1rem;
}
.section-label::after { content: ""; flex: 1; height: 1px; background: #1a2640; }

/* ── DIVIDER ── */
.neon-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #1a2640, transparent);
    margin: 2.5rem 0;
}

/* ── INFO BOX ── */
.info-box {
    background: rgba(0,212,255,0.04); border: 1px solid rgba(0,212,255,0.18);
    border-left: 3px solid #00d4ff; padding: 0.9rem 1.1rem;
    font-size: 0.72rem; color: #6a90b0; margin-bottom: 1.5rem; letter-spacing: 0.04em;
}

/* ── CONTROLS ── */
.stSelectbox > div > div, .stMultiSelect > div > div {
    background: #0e1520 !important; border: 1px solid #1a2640 !important;
    border-radius: 0 !important; color: #c8d8f0 !important;
    font-family: 'IBM Plex Mono', monospace !important; font-size: 0.82rem !important;
}
[data-testid="stSlider"] > div > div > div { background: #00d4ff !important; }
label {
    color: #c8d8f0 !important; font-size: 0.68rem !important;
    letter-spacing: 0.14em !important; text-transform: uppercase !important;
    font-weight: 600 !important; font-family: 'IBM Plex Mono', monospace !important;
}

/* ── CTA END ── */
.cta-end {
    background: #0e1520; border: 1px solid #1a2640;
    border-top: 2px solid #ff2d78;
    padding: 3rem 2rem; margin-top: 2rem;
    text-align: center;
}
.cta-end h3 {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.5rem; font-weight: 900; color: #fff; margin: 0 0 0.5rem;
}
.cta-end p { font-size: 0.78rem; color: #4a6080; margin: 0 0 1.8rem; }

/* ── FOOTER ── */
.charts-footer {
    margin-top: 2.5rem; padding: 1.2rem 0; border-top: 1px solid #1a2640;
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem;
    font-size: 0.6rem; color: #4a6080; letter-spacing: 0.12em;
}
</style>
""", unsafe_allow_html=True)

# ── Plotly config ─────────────────────────────────────────────────────────────
CYAN   = "#00d4ff"
PINK   = "#ff2d78"
YELLOW = "#f5c518"
GREEN  = "#00ff9f"
PURPLE = "#a855f7"
ORANGE = "#ff6b35"
PALETTE = [CYAN, PINK, YELLOW, GREEN, PURPLE, ORANGE,
           "#60a5fa","#34d399","#fbbf24","#f87171"]

PLOT_LAYOUT = dict(
    paper_bgcolor="#0e1520", plot_bgcolor="#080c14",
    font=dict(family="IBM Plex Mono", color="#c8d8f0", size=11),
    xaxis=dict(gridcolor="#1a2640", linecolor="#1a2640", zerolinecolor="#1a2640"),
    yaxis=dict(gridcolor="#1a2640", linecolor="#1a2640", zerolinecolor="#1a2640"),
    margin=dict(l=10, r=10, t=30, b=10),
    legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="#1a2640"),
)

# ── API ───────────────────────────────────────────────────────────────────────
BASE = "https://api.jikan.moe/v4"

@st.cache_data(ttl=300, show_spinner=False)
def get_top(page=1, filt="bypopularity", limit=25):
    try:
        r = requests.get(f"{BASE}/top/anime",
                         params={"page": page, "limit": limit, "filter": filt},
                         timeout=12)
        r.raise_for_status()
        return r.json().get("data", [])
    except:
        return []

@st.cache_data(ttl=300, show_spinner=False)
def get_seasonal(year, season):
    try:
        r = requests.get(f"{BASE}/seasons/{year}/{season}",
                         params={"limit": 25}, timeout=12)
        r.raise_for_status()
        return r.json().get("data", [])
    except:
        return []

def fmt(n):
    if not n: return "0"
    if n >= 1_000_000: return f"{n/1_000_000:.2f}M"
    if n >= 1_000: return f"{n/1_000:.1f}K"
    return str(n)

def to_df(data):
    rows = []
    for a in data:
        rows.append({
            "mal_id":    a.get("mal_id"),
            "Título":    a.get("title", ""),
            "Score":     a.get("score") or 0,
            "Membros":   a.get("members") or 0,
            "Favoritos": a.get("favorites") or 0,
            "Tipo":      a.get("type", "—"),
            "Ano":       a.get("year") or 0,
            "Eps":       a.get("episodes") or 0,
            "Status":    a.get("status", "—"),
            "Gêneros":   ", ".join(g["name"] for g in a.get("genres", [])[:3]),
        })
    return pd.DataFrame(rows)

# ── NAVBAR ────────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([5, 1, 1, 1])
with c1:
    st.markdown(f"""
    <div class="navbar">
        <div class="navbar-brand">AniStats</div>
        <span class="navbar-sub">Dashboard · Jikan API</span>
        <div class="live-ind"><span class="live-dot"></span> LIVE DATA &nbsp;·&nbsp; {datetime.now().strftime('%H:%M')}</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown('<div class="nav-back">', unsafe_allow_html=True)
    if st.button("← Landing", key="nav_back", use_container_width=True):
        st.switch_page("Home.py")
    st.markdown("</div>", unsafe_allow_html=True)
with c4:
    st.markdown('<div class="nav-current">', unsafe_allow_html=True)
    st.button("📡 Dashboard", key="nav_dash", use_container_width=True, disabled=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ── LOAD DATA ─────────────────────────────────────────────────────────────────
with st.spinner("Carregando dados da API Jikan…"):
    p1 = get_top(page=1, filt="bypopularity", limit=25)
    time.sleep(0.35)
    p2 = get_top(page=2, filt="bypopularity", limit=25)
    time.sleep(0.35)
    p3 = get_top(page=3, filt="bypopularity", limit=25)
    time.sleep(0.35)
    fav_raw = get_top(page=1, filt="favorite", limit=25)

df     = to_df(p1 + p2 + p3)
df_fav = to_df(fav_raw)

# ── KPIs ──────────────────────────────────────────────────────────────────────
total_m = df["Membros"].sum()
avg_sc  = df[df["Score"] > 0]["Score"].mean()
max_sc  = df["Score"].max()
st.markdown(f"""
<div class="kpi-grid">
  <div class="kpi">
    <div class="label">Total Membros (Top 75)</div>
    <div class="val">{fmt(total_m)}</div>
    <div class="sub">usuários somados</div>
  </div>
  <div class="kpi pink">
    <div class="label">Score Médio</div>
    <div class="val">{avg_sc:.2f}</div>
    <div class="sub">de 10.00 pontos</div>
  </div>
  <div class="kpi yellow">
    <div class="label">Maior Score</div>
    <div class="val">{max_sc}</div>
    <div class="sub">{df.loc[df['Score'].idxmax(),'Título'][:20] if not df.empty else '—'}</div>
  </div>
  <div class="kpi green">
    <div class="label">Animes Analisados</div>
    <div class="val">{len(df)}</div>
    <div class="sub">via Jikan REST API</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="info-box">⚡ Todos os gráficos usam dados em tempo real da <b>Jikan API v4</b> — cache de 5 min para respeitar o rate limit.</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SEÇÃO 1 — Rankings
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-label">01 — Rankings de Popularidade</div>', unsafe_allow_html=True)

col_sl1, col_sl2 = st.columns([3, 1])
with col_sl2:
    top_n = st.slider("Qtd animes", 10, 75, 25, 5, key="top_n")

df_top = df.nlargest(top_n, "Membros").sort_values("Membros")

st.markdown('<div class="chart-card">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">Membros por Anime</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-sub">Quantidade de usuários que adicionaram à lista no MAL — cor = score</div>', unsafe_allow_html=True)
st.markdown('<div class="corner-tag">Jikan · /top/anime</div>', unsafe_allow_html=True)
fig1 = go.Figure(go.Bar(
    x=df_top["Membros"], y=df_top["Título"].str[:32], orientation="h",
    marker=dict(
        color=df_top["Score"],
        colorscale=[[0, PINK],[0.5, YELLOW],[1, CYAN]],
        colorbar=dict(title="Score", tickfont=dict(size=9), len=0.6),
        line=dict(width=0),
    ),
    text=df_top["Membros"].apply(fmt), textposition="outside",
    textfont=dict(size=9, color="#c8d8f0"),
    hovertemplate="<b>%{y}</b><br>Membros: %{x:,}<br>Score: %{marker.color:.2f}<extra></extra>",
))
fig1.update_layout(**PLOT_LAYOUT, height=max(420, top_n * 23))
fig1.update_xaxes(tickformat=".2s")
st.plotly_chart(fig1, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SEÇÃO 2 — Correlação & Distribuição
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-label">02 — Correlação & Distribuição</div>', unsafe_allow_html=True)

df_sc = df[(df["Score"] > 0) & (df["Membros"] > 0)].copy()
col2a, col2b = st.columns(2)

with col2a:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Score × Membros</div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-sub">Tamanho = favoritos · cor = tipo de anime</div>', unsafe_allow_html=True)
    fig3 = px.scatter(df_sc, x="Membros", y="Score", size="Favoritos", color="Tipo",
                      hover_name="Título", size_max=45, opacity=0.85,
                      color_discrete_sequence=PALETTE)
    fig3.update_layout(**PLOT_LAYOUT, height=380)
    fig3.update_xaxes(tickformat=".2s")
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2b:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Distribuição de Scores</div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-sub">Frequência dos scores nos top 75 animes mais populares</div>', unsafe_allow_html=True)
    fig4 = go.Figure()
    fig4.add_trace(go.Histogram(
        x=df_sc["Score"], nbinsx=20,
        marker=dict(color=CYAN, opacity=0.8, line=dict(color=PINK, width=0.8)),
        hovertemplate="Score: %{x:.1f}<br>Qtd: %{y}<extra></extra>",
    ))
    mean_sc = df_sc["Score"].mean()
    fig4.add_vline(x=mean_sc, line_color=PINK, line_width=2,
                   annotation_text=f"Média: {mean_sc:.2f}",
                   annotation_font=dict(color=PINK, size=10))
    fig4.update_layout(**PLOT_LAYOUT, height=380, showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SEÇÃO 3 — Temporadas
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-label">03 — Comparação por Temporada</div>', unsafe_allow_html=True)

col3a, col3b = st.columns(2)
with col3a:
    years = st.multiselect("Anos", [2021,2022,2023,2024,2025], default=[2023,2024,2025])
with col3b:
    season_sel = st.multiselect(
        "Temporadas", ["winter","spring","summer","fall"],
        default=["spring","summer"],
        format_func=lambda x: {"winter":"❄️ Inverno","spring":"🌸 Primavera","summer":"☀️ Verão","fall":"🍂 Outono"}[x],
    )

season_dfs = []
if years and season_sel:
    combos = [(y, s) for y in years for s in season_sel]
    prog = st.progress(0, text="Carregando temporadas…")
    for i, (y, s) in enumerate(combos):
        raw = get_seasonal(y, s)
        if raw:
            tmp = to_df(raw)
            tmp["Temporada"] = f"{s.capitalize()} {y}"
            tmp["Ano"] = y
            tmp["Season"] = s
            season_dfs.append(tmp)
        prog.progress((i + 1) / len(combos), text=f"Carregando {s} {y}…")
        time.sleep(0.2)
    prog.empty()

if season_dfs:
    df_seas = pd.concat(season_dfs, ignore_index=True)

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Membros Médios por Temporada</div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-sub">Popularidade média dos animes por temporada — cor = score médio</div>', unsafe_allow_html=True)
    df_grp = df_seas.groupby("Temporada").agg(
        Membros_Medio=("Membros","mean"),
        Score_Medio=("Score", lambda x: x[x>0].mean()),
        Qtd=("Título","count"),
    ).reset_index().sort_values("Temporada")
    fig6 = go.Figure(go.Bar(
        x=df_grp["Temporada"], y=df_grp["Membros_Medio"],
        marker=dict(
            color=df_grp["Score_Medio"],
            colorscale=[[0,PINK],[0.5,PURPLE],[1,CYAN]],
            colorbar=dict(title="Score Médio", len=0.7, tickfont=dict(size=9)),
        ),
        text=df_grp["Membros_Medio"].apply(lambda x: fmt(int(x))),
        textposition="outside", textfont=dict(size=9),
        hovertemplate="%{x}<br>Membros: %{y:,.0f}<br>Score: %{marker.color:.2f}<extra></extra>",
    ))
    fig6.update_layout(**PLOT_LAYOUT, height=380)
    fig6.update_xaxes(tickangle=-30, tickfont=dict(size=9))
    fig6.update_yaxes(tickformat=".2s")
    st.plotly_chart(fig6, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Evolução do Score Médio</div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-sub">Tendência de qualidade ao longo dos anos por temporada</div>', unsafe_allow_html=True)
    fig7 = go.Figure()
    for s in season_sel:
        sub = df_seas[df_seas["Season"]==s].groupby("Ano").agg(
            Score_Medio=("Score", lambda x: x[x>0].mean())
        ).reset_index()
        if not sub.empty:
            fig7.add_trace(go.Scatter(
                x=sub["Ano"], y=sub["Score_Medio"],
                name=s.capitalize(), mode="lines+markers",
                line=dict(width=2.5), marker=dict(size=9),
                hovertemplate=f"{s} %{{x}}<br>Score: %{{y:.2f}}<extra></extra>",
            ))
    
    st.plotly_chart(fig7, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
else:
    st.info("Selecione pelo menos um ano e uma temporada.")

st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SEÇÃO 4 — Favoritos
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-label">04 — Favoritos & Engajamento</div>', unsafe_allow_html=True)

col4a, col4b = st.columns(2)

with col4a:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Top 15 — Mais Favoritados</div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-sub">Animes com maior número de favoritos no MAL</div>', unsafe_allow_html=True)
    df_fav_top = df_fav.nlargest(15, "Favoritos").sort_values("Favoritos")
    fig8 = go.Figure(go.Bar(
        x=df_fav_top["Favoritos"], y=df_fav_top["Título"].str[:30], orientation="h",
        marker=dict(color=df_fav_top["Favoritos"],
                    colorscale=[[0,PURPLE],[1,PINK]], line=dict(width=0)),
        text=df_fav_top["Favoritos"].apply(fmt), textposition="outside", textfont=dict(size=9),
        hovertemplate="<b>%{y}</b><br>Favoritos: %{x:,}<extra></extra>",
    ))
    fig8.update_layout(**PLOT_LAYOUT, height=440, showlegend=False)
    st.plotly_chart(fig8, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col4b:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">Taxa Favoritos / Membros (%)</div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-sub">% de membros que favoritaram — indica "amor real" pelo anime</div>', unsafe_allow_html=True)
    df_rate = df[df["Membros"] > 50000].copy()
    df_rate["Taxa (%)"] = (df_rate["Favoritos"] / df_rate["Membros"] * 100).round(2)
    df_rate = df_rate.nlargest(15, "Taxa (%)").sort_values("Taxa (%)")
    fig9 = go.Figure(go.Bar(
        x=df_rate["Taxa (%)"], y=df_rate["Título"].str[:30], orientation="h",
        marker=dict(color=df_rate["Taxa (%)"], colorscale=[[0,CYAN],[1,GREEN]], line=dict(width=0)),
        text=df_rate["Taxa (%)"].apply(lambda x: f"{x:.1f}%"),
        textposition="outside", textfont=dict(size=9),
        hovertemplate="<b>%{y}</b><br>Taxa: %{x:.2f}%<extra></extra>",
    ))
    fig9.update_layout(**PLOT_LAYOUT, height=440, showlegend=False)
    st.plotly_chart(fig9, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Treemap
st.markdown('<div class="chart-card">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">Treemap — Proporção de Membros</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-sub">Área = popularidade · cor = score · agrupado por tipo</div>', unsafe_allow_html=True)
df_tm = df.nlargest(40, "Membros").copy()
df_tm["Título_curto"] = df_tm["Título"].str[:22]
fig10 = px.treemap(df_tm, path=["Tipo","Título_curto"], values="Membros", color="Score",
                   color_continuous_scale=[[0,"#1a2640"],[0.4,PURPLE],[0.7,CYAN],[1,GREEN]],
                   hover_data={"Membros":":,","Score":True})
fig10.update_traces(
    textfont=dict(family="IBM Plex Mono", size=11),
    hovertemplate="<b>%{label}</b><br>Membros: %{value:,}<br>Score: %{color:.2f}<extra></extra>",
)
fig10.update_layout(paper_bgcolor="#0e1520", font=dict(family="IBM Plex Mono", color="#c8d8f0"),
                    margin=dict(l=0, r=0, t=20, b=0), height=420)
st.plotly_chart(fig10, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SEÇÃO 5 — Histórico
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-label">05 — Evolução Histórica</div>', unsafe_allow_html=True)

df_year = df[df["Ano"] > 1990].groupby("Ano").agg(
    Score_Medio=("Score", lambda x: x[x>0].mean()),
    Membros_Medio=("Membros","mean"),
    Qtd=("Título","count"),
).reset_index()

st.markdown('<div class="chart-card">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">Popularidade Média por Ano</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-sub">Membros médios dos top 75 animes — tamanho do ponto = qtd de animes representados</div>', unsafe_allow_html=True)
fig11 = go.Figure()
fig11.add_trace(go.Scatter(
    x=df_year["Ano"], y=df_year["Membros_Medio"],
    fill="tozeroy", fillcolor="rgba(0,212,255,0.10)",
    line=dict(color=CYAN, width=2.5),
    mode="lines+markers",
    marker=dict(size=df_year["Qtd"]*5, color=CYAN, line=dict(color="#080c14", width=1.5)),
    hovertemplate="Ano: %{x}<br>Membros Médios: %{y:,.0f}<extra></extra>",
))
fig11.update_layout(**PLOT_LAYOUT, height=360)
fig11.update_yaxes(tickformat=".2s")
st.plotly_chart(fig11, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)


# ── CTA voltar ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="cta-end">
    <h3>Voltar para o início?</h3>
    <p>Veja o ranking completo, top 10 visual e busca de animes na Landing Page.</p>
</div>
""", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

_, col_btn, _ = st.columns([2, 1, 2])
with col_btn:
    st.markdown('<div class="btn-goto">', unsafe_allow_html=True)
    if st.button("← Ir para a Landing Page", key="cta_home", use_container_width=True):
        st.switch_page("Home.py")
    st.markdown("</div>", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="charts-footer">
  <span>📡 AniStats · Jikan API v4 — MyAnimeList Unofficial</span>
  <span>Streamlit · Plotly · Pandas · Requests</span>
  <span>{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</span>
</div>
""", unsafe_allow_html=True)
