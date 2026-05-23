import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="AniRank · Home",
    page_icon="⛩️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;700;900&family=Space+Mono:wght@400;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #e8e8e8 !important;
    color: #0d0d0d !important;
    font-family: 'Space Mono', monospace !important;
}

#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stSidebarNav"],
[data-testid="stSidebar"] { display: none !important; visibility: hidden !important; }

/* ── NAVBAR ── */
.navbar {
    background: #0d0d0d;
    display: flex; align-items: center; justify-content: space-between;
    padding: 0.85rem 2rem;
    margin: -1rem -1rem 0 -1rem;
    border-bottom: 3px solid #d4a017;
}
.navbar-brand {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 1.35rem; font-weight: 900; color: #f5f0e8;
    letter-spacing: 0.02em;
}
.navbar-brand em { color: #d4a017; font-style: normal; }
.navbar-tag {
    font-size: 0.6rem; color: #555; letter-spacing: 0.2em;
    text-transform: uppercase; margin-left: 0.8rem;
}

/* nav buttons */
.stButton button {
    border-radius: 0 !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    padding: 8px 22px !important;
    transition: all 0.18s !important;
}
.nav-current button {
    background: #d4a017 !important;
    border: 2px solid #d4a017 !important;
    color: #000 !important;
    font-weight: 700 !important;
}
            
.nav-other button {
    border: 2px solid #555 !important;
    color: #000 !important;
}

.btn-cta button {
    background: #c0392b !important;
    border: 2px solid #c0392b !important;
    color: #fff !important;
    -webkit-text-fill-color: #fff !important;
    font-size: 0.85rem !important;
    padding: 12px 36px !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
}
.btn-cta button:hover {
    background: #d4a017 !important;
    border-color: #d4a017 !important;
    color: #0d0d0d !important;
    -webkit-text-fill-color: #0d0d0d !important;
}

/* ── HERO ── */
.hero {
    background: #0d0d0d;
    padding: 5rem 4rem 4.5rem;
    margin: 0 -1rem 3rem -1rem;
    position: relative; overflow: hidden;
}
.hero::before {
    content: "アニメ";
    position: absolute; right: -20px; top: -50px;
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 14rem; font-weight: 900;
    opacity: 0.05; color: #d4a017;
    line-height: 1; pointer-events: none;
    user-select: none;
}
.hero::after {
    content: "";
    position: absolute; bottom: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, #c0392b, #d4a017, #c0392b);
}
.hero-eyebrow {
    display: inline-block;
    background: #c0392b; color: #fff;
    font-size: 0.65rem; letter-spacing: 0.25em;
    text-transform: uppercase; padding: 4px 14px;
    margin-bottom: 2rem; font-weight: 700;
}
.hero h1 {
    font-family: 'Zen Kaku Gothic New', sans-serif !important;
    font-size: clamp(3.2rem, 6vw, 6.5rem) !important;
    font-weight: 900 !important; line-height: 0.92 !important;
    margin: 0 0 2rem !important; letter-spacing: -0.03em;
    color: #f5f0e8 !important;
}
.hero h1 em { color: #d4a017; font-style: normal; }
.hero-sub {
    font-size: 0.95rem; color: #bbb;
    letter-spacing: 0.04em; max-width: 520px;
    line-height: 1.8; margin-bottom: 2.5rem;
}
.hero-stats {
    display: flex; gap: 3rem; flex-wrap: wrap;
    padding-top: 2rem;
    border-top: 1px solid #1e1e1e;
}
.hero-stat .num {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 2.4rem; font-weight: 900; color: #f5f0e8; line-height: 1;
}
.hero-stat .lbl {
    font-size: 0.62rem; color: #666;
    letter-spacing: 0.18em; text-transform: uppercase; margin-top: 4px;
}

/* ── SECTION ── */
.section-head {
    border-bottom: 2px solid #0d0d0d;
    padding-bottom: 0.7rem; margin: 2.5rem 0 1.5rem;
    display: flex; align-items: baseline; gap: 1rem;
}
.section-head h2 {
    font-family: 'Zen Kaku Gothic New', sans-serif !important;
    font-size: 1.7rem !important; font-weight: 900 !important; margin: 0 !important;
    color: #0d0d0d !important;
}
.section-head span {
    font-size: 0.65rem; color: #6b6860;
    letter-spacing: 0.18em; text-transform: uppercase;
}

/* ── METRIC CARDS ── */
.metric-row { display: flex; gap: 1rem; margin-bottom: 2rem; flex-wrap: wrap; }
.metric-card {
    flex: 1; min-width: 140px;
    background: #fff; border: 1px solid #e0dbd0;
    border-top: 3px solid #c0392b; padding: 1.3rem 1.2rem;
}
.metric-card.gold  { border-top-color: #d4a017; }
.metric-card.green { border-top-color: #27ae60; }
.metric-card.ink   { border-top-color: #0d0d0d; }
.metric-card .lbl {
    font-size: 0.6rem; color: #6b6860;
    letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.4rem;
}
.metric-card .val {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 2.1rem; font-weight: 900; line-height: 1; color: #0d0d0d;
}
.metric-card .sub { font-size: 0.62rem; color: #6b6860; margin-top: 0.3rem; }

/* ── ANIME GRID ── */
.anime-grid { display: flex; flex-wrap: wrap; gap: 1rem; margin-top: 1rem; }
.anime-card {
    background: #fff; border: 1px solid #e0dbd0;
    width: calc(20% - 0.85rem); min-width: 155px;
    position: relative; transition: transform 0.2s, box-shadow 0.2s;
}
.anime-card:hover { transform: translateY(-5px); box-shadow: 5px 5px 0 #0d0d0d; }
.anime-card img { width: 100%; aspect-ratio: 2/3; object-fit: cover; display: block; }
.rank-badge {
    position: absolute; top: 8px; left: 8px;
    background: #0d0d0d; color: #d4a017;
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-weight: 900; font-size: 0.95rem; padding: 2px 9px;
}
.card-body { padding: 0.8rem; }
.card-title {
    font-size: 0.78rem; font-weight: 700; line-height: 1.35;
    margin-bottom: 0.5rem; color: #0d0d0d;
    display: -webkit-box; -webkit-line-clamp: 2;
    -webkit-box-orient: vertical; overflow: hidden;
}
.card-meta { display: flex; justify-content: space-between; font-size: 0.62rem; color: #6b6860; }
.star { color: #d4a017; margin-right: 2px; }

/* ── TABLE ── */
.styled-table { width: 100%; border-collapse: collapse; font-size: 0.8rem; }
.styled-table th {
    background: #0d0d0d; color: #d4a017;
    font-size: 0.62rem; letter-spacing: 0.15em; text-transform: uppercase;
    padding: 11px 13px; text-align: left;
}
.styled-table td { padding: 10px 13px; border-bottom: 1px solid #e0dbd0; color: #0d0d0d; }
.styled-table tr:nth-child(even) td { background: #faf7f2; }
.styled-table tr:hover td { background: #f0ebe0; }

/* ── SELECTBOX ── */
.stSelectbox > div > div {
    border: 2px solid #0d0d0d !important; border-radius: 0 !important;
    background: #fff !important; font-family: 'Space Mono', monospace !important;
    font-size: 0.82rem !important;
}
.stTextInput input {
    border: 2px solid #0d0d0d !important; border-radius: 0 !important;
    background: #fff !important; font-family: 'Space Mono', monospace !important;
    font-size: 0.82rem !important;
}
label {
    color: #0d0d0d !important; font-size: 0.68rem !important;
    letter-spacing: 0.12em !important; text-transform: uppercase !important;
    font-weight: 700 !important;
}

/* ── CTA BAND ── */
.cta-band {
    background: #0d0d0d;
    padding: 3.5rem 3rem;
    margin: 3.5rem -1rem 0 -1rem;
    text-align: center;
    position: relative;
}
.cta-band::before {
    content: "";
    position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, #c0392b, #d4a017, #c0392b);
}
.cta-band h3 {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 2.2rem; font-weight: 900; margin: 0 0 0.6rem;
    color: #f5f0e8;
}
.cta-band h3 em { color: #d4a017; font-style: normal; }
.cta-band p { font-size: 0.85rem; color: #888; margin: 0 0 2rem; line-height: 1.7; }

/* ── LIVE DOT ── */
.live-dot {
    display: inline-block; width: 7px; height: 7px; border-radius: 50%;
    background: #27ae60; margin-right: 5px; animation: blink 1.4s infinite;
    vertical-align: middle;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.2} }

/* ── FOOTER ── */
.footer-bar {
    margin-top: 3rem; padding-top: 1.3rem;
    border-top: 1px solid #e0dbd0;
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem;
    font-size: 0.62rem; color: #6b6860; letter-spacing: 0.1em;
}
</style>
""", unsafe_allow_html=True)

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
def search_anime(query, limit=10):
    try:
        r = requests.get(f"{BASE}/anime",
                         params={"q": query, "limit": limit,
                                 "order_by": "members", "sort": "desc"},
                         timeout=10)
        r.raise_for_status()
        return r.json().get("data", [])
    except:
        return []

def fmt(n):
    if not n: return "0"
    if n >= 1_000_000: return f"{n/1_000_000:.2f}M"
    if n >= 1_000: return f"{n/1_000:.1f}K"
    return str(n)

def score_color(s):
    if not s: return "#999"
    if s >= 8.5: return "#27ae60"
    if s >= 7.5: return "#f39c12"
    if s >= 6.5: return "#e67e22"
    return "#e74c3c"

# ── NAVBAR ────────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([5, 1, 1, 1])
with c1:
    st.markdown("""
    <div class="navbar">
        <div class="navbar-brand">Ani<em>Rank</em><span class="navbar-tag">⛩️ Live · Jikan API</span></div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown('<div class="nav-current">', unsafe_allow_html=True)
    st.button("⛩️ Landing", key="nav_home", use_container_width=True, disabled=True)
    st.markdown("</div>", unsafe_allow_html=True)
with c4:
    st.markdown('<div class="nav-other">', unsafe_allow_html=True)
    if st.button("📡 Dashboard →", key="nav_dash", use_container_width=True):
        st.switch_page("pages/Dashboard.py")
    st.markdown("</div>", unsafe_allow_html=True)

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">⛩️ Live Data · Jikan API · MyAnimeList</div>
    <h1>O Ranking<br>de <em>Animes</em><br>que você<br>merecia.</h1>
    <p class="hero-sub">
        Dados em tempo real direto do MyAnimeList.<br>
        Popularidade, scores e favoritos dos animes mais amados do mundo.
    </p>
    <div class="hero-stats">
        <div class="hero-stat"><div class="num">75+</div><div class="lbl">Animes rastreados</div></div>
        <div class="hero-stat"><div class="num">∞</div><div class="lbl">Dados ao vivo</div></div>
        <div class="hero-stat"><div class="num">0</div><div class="lbl">Custo — é free</div></div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── DATA ──────────────────────────────────────────────────────────────────────
with st.spinner("Carregando ranking…"):
    anime_list = get_top(page=1, filt="bypopularity", limit=25)

if anime_list:
    total_m = sum(a.get("members", 0) for a in anime_list)
    scored  = [a for a in anime_list if a.get("score")]
    avg_sc  = sum(a["score"] for a in scored) / len(scored) if scored else 0
    top_sc  = max((a.get("score", 0) or 0 for a in anime_list), default=0)

    # ── KPIs
    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-card">
            <div class="lbl">Membros somados</div>
            <div class="val">{fmt(total_m)}</div>
            <div class="sub">top 25 animes</div>
        </div>
        <div class="metric-card gold">
            <div class="lbl">Score médio</div>
            <div class="val">{avg_sc:.2f}</div>
            <div class="sub">de 10.00</div>
        </div>
        <div class="metric-card green">
            <div class="lbl">Melhor score</div>
            <div class="val">{top_sc}</div>
            <div class="sub">{next((a['title'][:18] for a in anime_list if a.get('score')==top_sc),'—')}</div>
        </div>
        <div class="metric-card ink">
            <div class="lbl">Atualizado</div>
            <div class="val" style="font-size:1.2rem">{datetime.now().strftime('%H:%M')}</div>
            <div class="sub"><span class="live-dot"></span>tempo real</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Filter + ranking
    st.markdown('<div class="section-head"><h2>Top Ranking</h2><span>por popularidade · membros MAL</span></div>', unsafe_allow_html=True)

    col_f1, col_f2 = st.columns([2, 1])
    with col_f1:
        rank_filter = st.selectbox(
            "Ordenar por",
            ["bypopularity","byranking","airing","upcoming","favorite"],
            format_func=lambda x: {
                "bypopularity": "👥 Mais Membros",
                "byranking":    "⭐ Maior Score",
                "airing":       "📡 Em Exibição",
                "upcoming":     "🕐 Em Breve",
                "favorite":     "❤️ Mais Favoritados",
            }[x],
        )

    if rank_filter != "bypopularity":
        with st.spinner("Atualizando…"):
            anime_list = get_top(page=1, filt=rank_filter, limit=25)

    # ── Card grid top 10
    st.markdown("#### 🎴 Top 10")
    cards_html = '<div class="anime-grid">'
    for i, a in enumerate(anime_list[:10]):
        img   = a.get("images", {}).get("jpg", {}).get("image_url", "")
        title = a.get("title", "—")
        score = a.get("score") or "—"
        mems  = fmt(a.get("members", 0))
        rank  = a.get("rank") or (i + 1)
        year  = a.get("year") or "—"
        cards_html += f"""
        <div class="anime-card">
            <img src="{img}" alt="{title}" loading="lazy"/>
            <div class="rank-badge">#{rank}</div>
            <div class="card-body">
                <div class="card-title">{title}</div>
                <div class="card-meta">
                    <span><span class="star">★</span>{score}</span>
                    <span>👥{mems}</span>
                    <span>{year}</span>
                </div>
            </div>
        </div>"""
    cards_html += "</div>"
    st.markdown(cards_html, unsafe_allow_html=True)

    # ── Full table
    st.markdown('<div class="section-head" style="margin-top:2.5rem"><h2>Tabela Completa</h2><span>top 25</span></div>', unsafe_allow_html=True)
    rows = ""
    for i, a in enumerate(anime_list):
        score = a.get("score") or "—"
        sc_c  = score_color(a.get("score"))
        rows += f"""<tr>
            <td><b>#{a.get('rank', i+1)}</b></td>
            <td><b>{a.get('title','—')}</b></td>
            <td style="color:{sc_c};font-weight:700">{'★ '+str(score) if score!='—' else '—'}</td>
            <td>{fmt(a.get('members',0))}</td>
            <td>{a.get('type','—')}</td>
            <td>{a.get('episodes') or '—'}</td>
            <td>{a.get('status','—')}</td>
            <td>{a.get('year') or '—'}</td>
        </tr>"""
    st.markdown(f"""
    <table class="styled-table">
        <thead><tr>
            <th>Rank</th><th>Título</th><th>Score</th>
            <th>Membros</th><th>Tipo</th><th>Eps</th><th>Status</th><th>Ano</th>
        </tr></thead>
        <tbody>{rows}</tbody>
    </table>""", unsafe_allow_html=True)

    # ── Busca
    st.markdown('<div class="section-head" style="margin-top:2.5rem"><h2>Busca Rápida</h2><span>pesquise qualquer anime</span></div>', unsafe_allow_html=True)
    query = st.text_input("", placeholder="Ex: Naruto, One Piece, Demon Slayer…", key="search")
    if query:
        with st.spinner(f"Buscando '{query}'…"):
            results = search_anime(query)
        if results:
            cards2 = '<div class="anime-grid">'
            for a in results:
                img    = a.get("images", {}).get("jpg", {}).get("image_url", "")
                title  = a.get("title", "—")
                score  = a.get("score") or "—"
                mems   = fmt(a.get("members", 0))
                genres = ", ".join(g["name"] for g in a.get("genres", [])[:2]) or "—"
                cards2 += f"""
                <div class="anime-card">
                    <img src="{img}" alt="{title}" loading="lazy"/>
                    <div class="card-body">
                        <div class="card-title">{title}</div>
                        <div class="card-meta">
                            <span><span class="star">★</span>{score}</span>
                            <span>👥{mems}</span>
                        </div>
                        <div style="font-size:0.62rem;color:#888;margin-top:4px">{genres}</div>
                    </div>
                </div>"""
            cards2 += "</div>"
            st.markdown(cards2, unsafe_allow_html=True)
        else:
            st.warning("Nenhum resultado encontrado.")

# ── CTA band ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="cta-band">
    <h3>Quer ver os <em>gráficos</em>?</h3>
    <p>Análises detalhadas de popularidade, correlações,<br>temporadas, favoritos e muito mais.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
_, col_btn, _ = st.columns([2, 1, 2])
with col_btn:
    st.markdown('<div class="btn-cta">', unsafe_allow_html=True)
    if st.button("📡 Ir para o Dashboard →", key="cta_dash", use_container_width=True):
        st.switch_page("pages/Dashboard.py")
    st.markdown("</div>", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="footer-bar">
    <span>⛩️ AniRank · Dados via <b>Jikan API</b> (MyAnimeList unofficial)</span>
    <span>Streamlit · Requests · Pandas</span>
    <span>{datetime.now().strftime('%d/%m/%Y %H:%M')}</span>
</div>
""", unsafe_allow_html=True)
