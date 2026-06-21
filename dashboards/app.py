import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import text

from src.config.database import get_engine

st.set_page_config(
    page_title="Salmon Data Platform",
    page_icon="SP",
    layout="wide",
    initial_sidebar_state="expanded",
)

THEME = {
    "app": "#0b0f14",
    "surface": "#111821",
    "surface_2": "#17212c",
    "surface_3": "#1f2b36",
    "text": "#f4f7fb",
    "muted": "#9aa8b7",
    "subtle": "#6f8194",
    "border": "#253444",
    "primary": "#3fb7b4",
    "primary_2": "#82d8d4",
    "amber": "#e5a84b",
    "green": "#5fd18b",
    "red": "#ef6f6c",
    "blue": "#6da7ff",
    "grid": "rgba(154, 168, 183, 0.16)",
}

st.markdown(
    f"""
<style>
  html, body, [class*="css"] {{
      font-family: "Inter", system-ui, -apple-system, BlinkMacSystemFont,
        "Segoe UI", sans-serif;
  }}

  .stApp {{
      color: {THEME["text"]};
      background:
        radial-gradient(ellipse at 8% 0%,   rgba(63, 183, 180, 0.20), transparent 28rem),
        radial-gradient(ellipse at 92% 100%, rgba(229, 168, 75, 0.09),  transparent 36rem),
        radial-gradient(ellipse at 55% 45%, rgba(109, 167, 255, 0.05), transparent 50rem),
        linear-gradient(180deg, #0d131a 0%, {THEME["app"]} 38%, #090d12 100%);
  }}

  .block-container {{
      max-width: 1680px;
      padding: 1rem 1.6rem 0.5rem;
  }}

  header[data-testid="stHeader"] {{
      background: transparent;
  }}

  #MainMenu, footer {{
      visibility: hidden;
  }}

  div[data-testid="stVerticalBlock"] {{
      gap: 0.6rem;
  }}

  [data-testid="stSidebar"] {{
      background:
        radial-gradient(ellipse at 50% 0%,   rgba(63, 183, 180, 0.18), transparent 50%),
        radial-gradient(ellipse at 0%  100%, rgba(109, 167, 255, 0.06), transparent 60%),
        linear-gradient(180deg, #0f1520 0%, {THEME["app"]} 50%, #090d12 100%);
      border-right: 1px solid rgba(63, 183, 180, 0.13);
      box-shadow:
        4px 0 32px rgba(0, 0, 0, 0.42),
        inset -1px 0 0 rgba(63, 183, 180, 0.07);
  }}

  section[data-testid="stSidebar"] > div:first-child {{
      padding: 1.1rem 1.1rem 0.8rem;
      overflow-y: hidden;
  }}

  [data-testid="stSidebarCollapseButton"],
  [data-testid="stBaseButton-headerNoPadding"] {{
      display: none !important;
  }}

  [data-testid="stSidebar"] .hero-title {{
      font-size: 1.05rem;
      line-height: 1.2;
  }}

  [data-testid="stSidebar"] .flag-norway {{
      width: 1.55rem;
      height: 1.55rem;
  }}

  .sidebar-divider {{
      border: none;
      border-top: 1px solid {THEME["border"]};
      margin: 0.65rem 0;
  }}

  .hero-kicker {{
      color: {THEME["primary_2"]};
      font-size: 0.68rem;
      font-weight: 800;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: 0.2rem;
  }}

  .flag-norway {{
      position: relative;
      display: inline-block;
      flex: 0 0 auto;
      width: 2.05rem;
      height: 2.05rem;
      overflow: hidden;
      border-radius: 999px;
      background:
        linear-gradient(90deg, transparent 0 27%, #fff 27% 39%,
          #00205b 39% 50%, #fff 50% 62%, transparent 62%),
        linear-gradient(180deg, transparent 0 35%, #fff 35% 47%,
          #00205b 47% 58%, #fff 58% 70%, transparent 70%),
        #ba0c2f;
      box-shadow:
        0 0 0 1px rgba(255, 255, 255, 0.2),
        0 8px 18px rgba(0, 0, 0, 0.24);
  }}

  .hero-title {{
      display: flex;
      align-items: center;
      gap: 0.72rem;
      color: {THEME["text"]};
      font-size: clamp(1.6rem, 2.5vw, 2.45rem);
      font-weight: 800;
      letter-spacing: 0;
      line-height: 1.04;
      margin: 0;
  }}

  .hero-copy {{
      color: {THEME["muted"]};
      font-size: 0.76rem;
      line-height: 1.45;
      max-width: 700px;
      margin-top: 0.4rem;
  }}

  .hero-meta {{
      border: 1px solid rgba(63, 183, 180, 0.14);
      border-radius: 8px;
      background: rgba(11, 15, 20, 0.52);
      padding: 0.6rem 0.75rem;
      box-shadow:
        0 4px 14px rgba(0, 0, 0, 0.28),
        inset 0 1px 0 rgba(255, 255, 255, 0.06);
  }}

  .meta-label {{
      color: {THEME["subtle"]};
      font-size: 0.65rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
  }}

  .meta-value {{
      color: {THEME["text"]};
      font-size: 0.84rem;
      font-weight: 700;
      margin-top: 0.1rem;
  }}

  .meta-note {{
      color: {THEME["subtle"]};
      font-size: 0.65rem;
      font-weight: 600;
      margin-top: 0.08rem;
  }}

  .badge-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.3rem;
      margin-top: 0.5rem;
  }}

  .badge {{
      border: 1px solid {THEME["border"]};
      border-radius: 999px;
      color: {THEME["muted"]};
      background: rgba(31, 43, 54, 0.64);
      padding: 0.18rem 0.48rem;
      font-size: 0.68rem;
      font-weight: 700;
      white-space: nowrap;
  }}

  .badge.primary {{
      border-color: rgba(63, 183, 180, 0.52);
      color: {THEME["primary_2"]};
      background: rgba(63, 183, 180, 0.10);
  }}

  .kpi-card {{
      position: relative;
      box-sizing: border-box;
      height: 112px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      border: 1px solid rgba(63, 183, 180, 0.14);
      border-radius: 10px;
      background:
        linear-gradient(150deg, {THEME["surface_2"]} 0%, {THEME["surface"]} 60%, #0d131a 100%);
      padding: 0.75rem 1rem 0.7rem;
      box-shadow:
        0 1px 3px rgba(0, 0, 0, 0.22),
        0 8px 24px rgba(0, 0, 0, 0.38),
        0 28px 52px rgba(0, 0, 0, 0.26),
        inset 0 1px 0 rgba(255, 255, 255, 0.10),
        inset 0 0 0 1px rgba(255, 255, 255, 0.025);
  }}

  .kpi-card::after {{
      content: "";
      position: absolute;
      top: -12px;
      left: 50%;
      transform: translateX(-50%);
      width: 65%;
      height: 48px;
      background: var(--accent, {THEME["primary"]});
      opacity: 0.13;
      filter: blur(20px);
      border-radius: 50%;
      pointer-events: none;
  }}

  .kpi-label {{
      color: {THEME["muted"]};
      font-size: 0.73rem;
      font-weight: 800;
      letter-spacing: 0.07em;
      line-height: 1.25;
      text-transform: uppercase;
  }}

  .kpi-value {{
      color: {THEME["text"]};
      font-size: clamp(1.15rem, 1.6vw, 1.5rem);
      font-weight: 800;
      line-height: 1.08;
      margin-top: 0.35rem;
      word-break: break-word;
  }}

  .kpi-delta {{
      display: inline-flex;
      align-self: flex-start;
      align-items: center;
      gap: 0.3rem;
      margin-top: auto;
      border-radius: 999px;
      padding: 0.22rem 0.52rem;
      font-size: 0.74rem;
      font-weight: 800;
  }}

  .kpi-delta.pos {{
      color: {THEME["green"]};
      background: rgba(95, 209, 139, 0.12);
  }}

  .kpi-delta.neg {{
      color: {THEME["red"]};
      background: rgba(239, 111, 108, 0.12);
  }}

  .kpi-note {{
      color: {THEME["subtle"]};
      font-size: 0.72rem;
      font-weight: 600;
      line-height: 1.32;
      margin-top: auto;
  }}

  .control-panel {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 1rem;
      border: 1px solid rgba(37, 52, 68, 0.55);
      border-radius: 10px;
      background: linear-gradient(135deg, rgba(23, 33, 44, 0.92) 0%, rgba(11, 15, 20, 0.94) 100%);
      padding: 0.85rem 1rem;
      margin-top: 0.1rem;
      box-shadow:
        0 4px 12px rgba(0, 0, 0, 0.22),
        0 16px 36px rgba(0, 0, 0, 0.18),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);
  }}

  [data-testid="column"]:has(#filter-panel-anchor) {{
      background:
        radial-gradient(ellipse at 50% 0%, rgba(63, 183, 180, 0.14), transparent 50%),
        radial-gradient(ellipse at 50% 100%, rgba(109, 167, 255, 0.05), transparent 60%),
        linear-gradient(180deg, #0f1520 0%, {THEME["app"]} 55%, #090d12 100%);
      border-left: 1px solid rgba(63, 183, 180, 0.13);
      border-radius: 10px;
      box-shadow:
        -6px 0 28px rgba(0, 0, 0, 0.42),
        inset 1px 0 0 rgba(63, 183, 180, 0.07);
      padding: 1.4rem 1rem 1.4rem !important;
  }}

  .filter-panel-title {{
      color: {THEME["text"]};
      font-size: 0.82rem;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
  }}

  .filter-section-label {{
      color: {THEME["muted"]};
      font-size: 0.70rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      margin-top: 0.6rem;
  }}

  .filter-section-hint {{
      color: {THEME["subtle"]};
      font-size: 0.70rem;
      font-weight: 600;
      line-height: 1.4;
      margin-top: 0.18rem;
      margin-bottom: 0.5rem;
  }}

  .section-title {{
      color: {THEME["text"]};
      font-size: 0.82rem;
      font-weight: 800;
      letter-spacing: 0.02em;
      margin: 0.3rem 0 0.25rem;
  }}

  .section-title span {{
      color: {THEME["subtle"]};
      font-weight: 700;
  }}

  div[data-testid="stDataFrame"] {{
      overflow: hidden;
      border: 1px solid rgba(63, 183, 180, 0.12);
      border-radius: 8px;
      background: {THEME["surface"]};
      box-shadow:
        0 4px 14px rgba(0, 0, 0, 0.26),
        0 18px 38px rgba(0, 0, 0, 0.20),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);
  }}

  div[data-testid="stDataFrame"] div[role="grid"] {{
      border: none;
  }}

  [data-testid="stSlider"] {{
      padding-top: 0.15rem;
  }}

  [data-testid="stSlider"] label {{
      color: {THEME["muted"]} !important;
      font-weight: 700;
  }}

  [data-testid="stSlider"] div[data-baseweb="slider"] > div > div {{
      background-color: rgba(63, 183, 180, 0.22) !important;
  }}

  [data-testid="stSlider"] div[data-baseweb="slider"] > div > div > div {{
      background-color: {THEME["primary"]} !important;
  }}

  [data-testid="stSlider"] [role="slider"] {{
      background-color: {THEME["primary_2"]} !important;
      border-color: {THEME["primary_2"]} !important;
      box-shadow: 0 0 0 4px rgba(63, 183, 180, 0.14) !important;
  }}

  @media (max-width: 720px) {{
      .block-container {{
          padding: 1.25rem 1rem 1rem;
      }}

      .control-panel {{
          flex-direction: column;
          align-items: stretch;
      }}

      .flag-norway {{
          width: 1.7rem;
          height: 1.7rem;
      }}
  }}
</style>
""",
    unsafe_allow_html=True,
)


def format_clp(value: float) -> str:
    return f"${value:,.0f}".replace(",", ".")


def format_num(value: float, decimals: int = 0) -> str:
    return f"{value:,.{decimals}f}".replace(",", ".")


def pct_change(current: float, previous: float) -> float:
    if previous == 0:
        return 0
    return (current - previous) / previous * 100


def kpi(label, value, delta=None, note="", accent=None):
    style = f' style="--accent:{accent};"' if accent else ""
    label = escape(str(label))
    value = escape(str(value))
    note = escape(str(note))
    if delta is None:
        delta_html = ""
    else:
        delta_class = "pos" if delta >= 0 else "neg"
        symbol = "+" if delta >= 0 else "-"
        delta_html = (
            f'<div class="kpi-delta {delta_class}">'
            f"{symbol}{abs(delta):.1f}% vs semana anterior</div>"
        )
    note_html = f'<div class="kpi-note">{note}</div>' if note else ""
    return (
        f'<div class="kpi-card"{style}>'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f"{delta_html}"
        f"{note_html}"
        "</div>"
    )


def section_title(title, detail=""):
    detail_html = f" <span>{detail}</span>" if detail else ""
    st.markdown(
        f'<div class="section-title">{title}{detail_html}</div>',
        unsafe_allow_html=True,
    )


def chart_layout(fig, height=330):
    fig.update_layout(
        height=height,
        margin=dict(l=8, r=8, t=18, b=8),
        paper_bgcolor=THEME["surface"],
        plot_bgcolor=THEME["surface"],
        font=dict(color=THEME["muted"], family="Inter, sans-serif", size=12),
        hovermode="x unified",
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=THEME["muted"]),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
        ),
        xaxis=dict(
            gridcolor=THEME["grid"],
            zeroline=False,
            showline=False,
            tickfont=dict(color=THEME["muted"]),
        ),
        yaxis=dict(
            gridcolor=THEME["grid"],
            zeroline=False,
            showline=False,
            tickfont=dict(color=THEME["muted"]),
        ),
    )
    return fig


@st.cache_data(ttl=3600)
def load_data():
    engine = get_engine()
    query = text(
        """
        SELECT week_start, price_nok, valor_usd_nok, valor_usd_clp, price_clp
        FROM v_salmon_price_clp
        WHERE price_clp IS NOT NULL
        ORDER BY week_start
        """
    )
    with engine.connect() as conn:
        return pd.read_sql(query, conn, parse_dates=["week_start"])


@st.cache_data(ttl=3600)
def load_source_counts():
    engine = get_engine()
    query = text(
        """
        SELECT
            (SELECT COUNT(*) FROM salmon_prices) AS salmon_prices,
            (SELECT COUNT(*) FROM usd_nok_rates) AS usd_nok_rates,
            (SELECT COUNT(*) FROM exchange_rates) AS usd_clp_rates
        """
    )
    with engine.connect() as conn:
        return pd.read_sql(query, conn).iloc[0]


df = load_data()

if df.empty:
    st.error("No hay datos disponibles para mostrar el dashboard.")
    st.stop()

source_counts = load_source_counts()
total_source_rows = int(source_counts.sum())
latest = df.iloc[-1]
prev = df.iloc[-2] if len(df) > 1 else latest
year = latest["week_start"].year
avg_year = df[df["week_start"].dt.year == year]["price_clp"].mean()
min_year = df[df["week_start"].dt.year == year]["price_clp"].min()
max_year = df[df["week_start"].dt.year == year]["price_clp"].max()
first_week = df.iloc[0]["week_start"].strftime("%d-%m-%Y")
last_week = latest["week_start"].strftime("%d-%m-%Y")

st.sidebar.markdown(
    f"""
<div class="hero-kicker">Inteligencia de mercado</div>
<h1 class="hero-title">
  <span class="flag-norway"></span>
  Precio del salmón noruego en CLP
</h1>
<div class="hero-copy">
  Seguimiento semanal del precio de exportación de salmón atlántico fresco
  desde Noruega, expresado en pesos chilenos mediante conversión
  NOK a USD y USD a CLP.
</div>
<div class="badge-row">
  <span class="badge primary">Salmón Atlántico</span>
  <span class="badge primary">Fresco refrigerado</span>
  <span class="badge">Exportaciones Noruegas</span>
  <span class="badge">NOK / USD / CLP</span>
</div>
<hr class="sidebar-divider">
<aside class="hero-meta">
  <div class="meta-label">Última semana</div>
  <div class="meta-value">{last_week}</div>
  <div style="height:0.4rem"></div>
  <div class="meta-label">Datos analizados</div>
  <div class="meta-value">{format_num(total_source_rows)} datos fuente</div>
  <div class="meta-note">
    Precios, USD/NOK y USD/CLP · {format_num(len(df))} semanas calculadas
  </div>
  <div style="height:0.4rem"></div>
  <div class="meta-label">Periodo cubierto</div>
  <div class="meta-value">{first_week} a {last_week}</div>
</aside>
""",
    unsafe_allow_html=True,
)

years = sorted(df["week_start"].dt.year.unique().tolist())

if "show_filters" not in st.session_state:
    st.session_state.show_filters = False
if "yr_range" not in st.session_state:
    st.session_state.yr_range = (years[0], years[-1])

year_range = st.session_state.yr_range

df_f = df[
    (df["week_start"].dt.year >= year_range[0])
    & (df["week_start"].dt.year <= year_range[1])
].copy()

_, btn_col = st.columns([9, 1])
with btn_col:
    if st.button(
        "✕ Filtros" if st.session_state.show_filters else "⚙ Filtros",
        use_container_width=True,
    ):
        st.session_state.show_filters = not st.session_state.show_filters

if st.session_state.show_filters:
    main_col, filter_col = st.columns([4, 1])
else:
    main_col = st.container()
    filter_col = None

with main_col:
    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(
        kpi(
            "Precio CLP/kg",
            format_clp(latest["price_clp"]),
            pct_change(latest["price_clp"], prev["price_clp"]),
            "Precio convertido a moneda local",
            THEME["primary"],
        ),
        unsafe_allow_html=True,
    )
    k2.markdown(
        kpi(
            "Precio NOK/kg",
            f'{latest["price_nok"]:.2f} NOK',
            pct_change(latest["price_nok"], prev["price_nok"]),
            "Precio base de exportación",
            THEME["blue"],
        ),
        unsafe_allow_html=True,
    )
    k3.markdown(
        kpi(
            f"Promedio {year}",
            format_clp(avg_year),
            None,
            f"Rango anual {format_clp(min_year)} a {format_clp(max_year)}",
            THEME["amber"],
        ),
        unsafe_allow_html=True,
    )
    k4.markdown(
        kpi(
            "USD/CLP",
            format_clp(latest["valor_usd_clp"]),
            None,
            "Tipo de cambio utilizado",
            THEME["green"],
        ),
        unsafe_allow_html=True,
    )

    st.markdown('<div style="margin-top:0.9rem"></div>', unsafe_allow_html=True)

    c_left, c_right = st.columns(2)

    with c_left:
        section_title("Precio histórico CLP/kg", "salmón atlántico fresco")
        fig_line = px.line(
            df_f,
            x="week_start",
            y="price_clp",
            labels={"week_start": "", "price_clp": "CLP/kg"},
            template="plotly_dark",
            color_discrete_sequence=[THEME["primary_2"]],
        )
        fig_line.update_traces(
            line_width=2.8,
            hovertemplate="%{x|%d-%m-%Y}<br>CLP/kg: %{y:,.0f}<extra></extra>",
        )
        fig_line.update_yaxes(tickprefix="$", separatethousands=True)
        st.plotly_chart(chart_layout(fig_line, 255), use_container_width=True)

    with c_right:
        section_title("Promedio anual", "CLP/kg")
        df_annual = (
            df_f.groupby(df_f["week_start"].dt.year)["price_clp"]
            .mean()
            .round(0)
            .reset_index()
            .rename(columns={"week_start": "año", "price_clp": "avg"})
        )
        fig_bar = px.bar(
            df_annual,
            x="año",
            y="avg",
            labels={"año": "", "avg": "CLP/kg"},
            template="plotly_dark",
            color="avg",
            color_continuous_scale=[THEME["surface_3"], THEME["amber"]],
        )
        fig_bar.update_traces(
            marker_line_width=0,
            hovertemplate="Año %{x}<br>Promedio: %{y:,.0f}<extra></extra>",
        )
        fig_bar.update_layout(coloraxis_showscale=False)
        fig_bar.update_yaxes(tickprefix="$", separatethousands=True)
        st.plotly_chart(chart_layout(fig_bar, 255), use_container_width=True)

    section_title("Últimas 10 semanas", "precios y tipos de cambio")
    df_t = df.tail(10).sort_values("week_start", ascending=False).copy()
    df_t["Semana"] = df_t["week_start"].dt.strftime("%Y-%m-%d")
    df_t["NOK/kg"] = df_t["price_nok"].apply(lambda value: f"{value:.2f}")
    df_t["USD/NOK"] = df_t["valor_usd_nok"].apply(lambda value: f"{value:.4f}")
    df_t["USD/CLP"] = df_t["valor_usd_clp"].apply(format_clp)
    df_t["CLP/kg"] = df_t["price_clp"].apply(format_clp)

    st.dataframe(
        df_t[["Semana", "NOK/kg", "USD/NOK", "USD/CLP", "CLP/kg"]],
        use_container_width=True,
        hide_index=True,
        height=170,
    )

if filter_col is not None:
    with filter_col:
        st.markdown(
            '<div id="filter-panel-anchor"></div>'
            '<div class="filter-panel-title">Filtros</div>'
            '<hr class="sidebar-divider">'
            '<div class="filter-section-label">Rango de años</div>'
            '<div class="filter-section-hint">Filtra la serie histórica usada en los gráficos.</div>',
            unsafe_allow_html=True,
        )
        sel = st.select_slider(
            "yr",
            options=years,
            value=st.session_state.yr_range,
            label_visibility="collapsed",
        )
        if sel != st.session_state.yr_range:
            st.session_state.yr_range = sel
            st.rerun()
