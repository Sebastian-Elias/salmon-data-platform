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
    initial_sidebar_state="collapsed",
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
        radial-gradient(circle at 12% 0%, rgba(63, 183, 180, 0.12), transparent 30rem),
        linear-gradient(180deg, #0d131a 0%, {THEME["app"]} 38%, #090d12 100%);
  }}

  .block-container {{
      max-width: 1360px;
      padding: 2.1rem 2.3rem 1.5rem;
  }}

  header[data-testid="stHeader"] {{
      background: transparent;
  }}

  #MainMenu, footer {{
      visibility: hidden;
  }}

  div[data-testid="stVerticalBlock"] {{
      gap: 0.85rem;
  }}

  .dashboard-hero {{
      display: flex;
      justify-content: space-between;
      gap: 1.25rem;
      align-items: flex-start;
      padding: 1.3rem 1.35rem;
      margin-bottom: 0.45rem;
      border: 1px solid rgba(130, 216, 212, 0.22);
      border-radius: 8px;
      background:
        linear-gradient(135deg, rgba(23, 33, 44, 0.96), rgba(17, 24, 33, 0.94)),
        linear-gradient(90deg, rgba(63, 183, 180, 0.14), rgba(229, 168, 75, 0.08));
      box-shadow: 0 18px 44px rgba(0, 0, 0, 0.28);
  }}

  .hero-kicker {{
      color: {THEME["primary_2"]};
      font-size: 0.74rem;
      font-weight: 800;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: 0.35rem;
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
      font-size: 0.92rem;
      line-height: 1.55;
      max-width: 700px;
      margin-top: 0.65rem;
  }}

  .hero-meta {{
      min-width: 220px;
      border: 1px solid {THEME["border"]};
      border-radius: 8px;
      background: rgba(11, 15, 20, 0.44);
      padding: 0.85rem 0.95rem;
  }}

  .meta-label {{
      color: {THEME["subtle"]};
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
  }}

  .meta-value {{
      color: {THEME["text"]};
      font-size: 1rem;
      font-weight: 700;
      margin-top: 0.18rem;
  }}

  .meta-note {{
      color: {THEME["subtle"]};
      font-size: 0.72rem;
      font-weight: 600;
      margin-top: 0.12rem;
  }}

  .badge-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
      margin-top: 0.9rem;
  }}

  .badge {{
      border: 1px solid {THEME["border"]};
      border-radius: 999px;
      color: {THEME["muted"]};
      background: rgba(31, 43, 54, 0.64);
      padding: 0.32rem 0.62rem;
      font-size: 0.74rem;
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
      height: 148px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      border: 1px solid {THEME["border"]};
      border-radius: 8px;
      background: linear-gradient(180deg, {THEME["surface_2"]}, {THEME["surface"]});
      padding: 1rem 1.05rem 0.9rem;
      box-shadow: 0 14px 32px rgba(0, 0, 0, 0.22);
  }}

  .kpi-card::before {{
      content: "";
      position: absolute;
      inset: 0 auto 0 0;
      width: 3px;
      background: var(--accent, {THEME["primary"]});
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
      font-size: clamp(1.35rem, 2vw, 1.82rem);
      font-weight: 800;
      line-height: 1.08;
      margin-top: 0.55rem;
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
      border: 1px solid {THEME["border"]};
      border-radius: 8px;
      background: rgba(17, 24, 33, 0.86);
      padding: 0.85rem 1rem;
      margin-top: 0.1rem;
  }}

  .panel-title {{
      color: {THEME["text"]};
      font-size: 0.95rem;
      font-weight: 800;
      line-height: 1.2;
      margin-bottom: 0.15rem;
  }}

  .panel-subtitle {{
      color: {THEME["subtle"]};
      font-size: 0.78rem;
      font-weight: 600;
  }}

  .section-title {{
      color: {THEME["text"]};
      font-size: 0.88rem;
      font-weight: 800;
      letter-spacing: 0.02em;
      margin: 0.2rem 0 0.35rem;
  }}

  .section-title span {{
      color: {THEME["subtle"]};
      font-weight: 700;
  }}

  div[data-testid="stDataFrame"] {{
      overflow: hidden;
      border: 1px solid {THEME["border"]};
      border-radius: 8px;
      background: {THEME["surface"]};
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

      .dashboard-hero, .control-panel {{
          flex-direction: column;
          align-items: stretch;
      }}

      .hero-meta {{
          min-width: unset;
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


df = load_data()

if df.empty:
    st.error("No hay datos disponibles para mostrar el dashboard.")
    st.stop()

latest = df.iloc[-1]
prev = df.iloc[-2] if len(df) > 1 else latest
year = latest["week_start"].year
avg_year = df[df["week_start"].dt.year == year]["price_clp"].mean()
min_year = df[df["week_start"].dt.year == year]["price_clp"].min()
max_year = df[df["week_start"].dt.year == year]["price_clp"].max()
first_week = df.iloc[0]["week_start"].strftime("%d-%m-%Y")
last_week = latest["week_start"].strftime("%d-%m-%Y")

st.markdown(
    f"""
<section class="dashboard-hero">
  <div>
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
  </div>
  <aside class="hero-meta">
    <div class="meta-label">Última semana</div>
    <div class="meta-value">{last_week}</div>
    <div style="height:0.75rem"></div>
    <div class="meta-label">Datos analizados</div>
    <div class="meta-value">{format_num(len(df))} observaciones</div>
    <div class="meta-note">Semanas con precio CLP/kg</div>
    <div style="height:0.75rem"></div>
    <div class="meta-label">Periodo cubierto</div>
    <div class="meta-value">{first_week} a {last_week}</div>
  </aside>
</section>
""",
    unsafe_allow_html=True,
)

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

years = sorted(df["week_start"].dt.year.unique().tolist())

st.markdown(
    f"""
<div class="control-panel">
  <div>
    <div class="panel-title">Periodo de análisis</div>
    <div class="panel-subtitle">Filtra la serie histórica usada en los gráficos.</div>
  </div>
  <div class="panel-subtitle">Desde {years[0]} hasta {years[-1]}</div>
</div>
""",
    unsafe_allow_html=True,
)

year_range = st.select_slider(
    "Rango de años",
    options=years,
    value=(years[0], years[-1]),
)

df_f = df[
    (df["week_start"].dt.year >= year_range[0])
    & (df["week_start"].dt.year <= year_range[1])
].copy()

c_left, c_right = st.columns([3, 2])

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
    st.plotly_chart(chart_layout(fig_line, 365), use_container_width=True)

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
    st.plotly_chart(chart_layout(fig_bar, 365), use_container_width=True)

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
    height=250,
)
