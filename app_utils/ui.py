"""Presentation helpers for the Streamlit showcase."""
from __future__ import annotations

import streamlit as st

PRIMARY = "#041a2f"
ACCENT = "#14c8c0"
HIGHLIGHT = "#f6a623"
LIGHT = "#f7fbff"


def inject_theme() -> None:
    """Inject custom CSS aligned with the reference mock-up."""
    st.markdown(
        """ <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600&family=Space+Mono:wght@600&display=swap');

        /* ── GLOBAL ──────────────────────────────────────────────── */
        html, body, .main, .stApp {
            background-color: #f7fbff !important;
            color: #0f253a !important;
        }
        .main h1, .main h2, .main h3, .main h4, .main h5, .main h6,
        .main p, .main li, .main label,
        .main .stMarkdown, .main .stText {
            color: #0f253a !important;
        }

        /* ── SIDEBAR ────────────────────────────────────────────── */
        [data-testid="stSidebar"] {
            background-color: #041a2f !important;
        }
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3, [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span, [data-testid="stSidebar"] div,
        [data-testid="stSidebar"] label, [data-testid="stSidebar"] .stMarkdown,
        [data-testid="stSidebarNav"] span {
            color: #ffffff !important;
        }

        /* ── WIDGET LABELS ──────────────────────────────────────── */
        .main .stSlider label, .main .stNumberInput label,
        .main .stSelectbox label, .main .stDateInput label,
        .main .stTimeInput label,
        .main [data-testid="stWidgetLabel"],
        .main [data-testid="stMetricLabel"] {
            color: #0f253a !important;
        }
        [data-testid="stMetricValue"] { color: #041a2f !important; }

        /* ── HERO ────────────────────────────────────────────────── */
        .hero {
            background: linear-gradient(135deg, #041a2f, #0f3856) !important;
            padding: 2.8rem;
            border-radius: 34px;
            color: #ffffff !important;
            box-shadow: 0 25px 60px rgba(0,0,0,0.35);
            position: relative;
            overflow: hidden;
            margin-bottom: 1.5rem;
        }
        .hero::after {
            content: '';
            position: absolute;
            inset: 0;
            background: radial-gradient(circle at 80% 10%, rgba(255,255,255,0.25), transparent 50%);
            opacity: 0.6;
            pointer-events: none;
        }
        .hero h1, .hero h2, .hero h3, .hero h4,
        .hero p, .hero span, .hero div, .hero li {
            color: #ffffff !important;
        }

        /* ── PILL (badge inside hero) ───────────────────────────── */
        .pill {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.2rem 1rem;
            border-radius: 999px;
            background-color: rgba(255,255,255,0.18);
            text-transform: uppercase;
            font-size: 0.78rem;
            letter-spacing: 0.1em;
            color: #ffffff !important;
            margin-bottom: 0.8rem;
        }

        /* ── CHIP (section badge) ───────────────────────────────── */
        .chip {
            display: inline-block;
            background: linear-gradient(120deg, #14c8c0, #6cf2da);
            color: #042339 !important;
            font-weight: 700;
            border-radius: 999px;
            padding: 0.2rem 0.9rem;
            font-size: 0.75rem;
            letter-spacing: 0.08em;
        }

        /* ── GRIDS ───────────────────────────────────────────────── */
        .hero-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 1.2rem;
            margin-top: 1.5rem;
        }
        .insight-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 1rem;
            margin: 1.4rem 0;
        }
        .diamond-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
            gap: 1.2rem;
            margin: 1rem 0;
        }

        /* ── CARD ────────────────────────────────────────────────── */
        .card {
            background: #ffffff !important;
            border-radius: 22px;
            padding: 1.2rem 1.4rem;
            box-shadow: 0 4px 16px rgba(4,26,47,0.08);
            border: 1px solid rgba(4,26,47,0.06);
            color: #0f253a !important;
            margin-bottom: 0.8rem;
        }
        .card h3 {
            color: #041a2f !important;
            font-size: 1.05rem;
            margin-top: 0;
            margin-bottom: 0.6rem;
        }
        .card p, .card li { color: #0f253a !important; }

        /* ── STORY CARD ──────────────────────────────────────────── */
        .story-card {
            background: #eaf6ff !important;
            border: 1px solid #c8dff0;
            border-radius: 16px;
            padding: 1.5rem;
            color: #0f253a !important;
        }
        .story-card h3 {
            color: #041a2f !important;
            margin-top: 0;
            margin-bottom: 0.6rem;
        }
        .story-card p, .story-card li { color: #0f253a !important; }

        /* ── INSIGHT CARD ────────────────────────────────────────── */
        .insight-card {
            background: #ffffff !important;
            border-radius: 20px;
            padding: 1.2rem;
            box-shadow: 0 4px 12px rgba(4,26,47,0.08);
            border: 1px solid rgba(4,26,47,0.06);
        }
        .insight-card h4 {
            margin: 0 0 0.3rem 0;
            font-size: 0.9rem;
            color: #566882 !important;
            text-transform: uppercase;
            letter-spacing: 0.06em;
        }
        .insight-card .value {
            font-size: 2rem;
            font-weight: 700;
            color: #041a2f !important;
            line-height: 1.1;
        }
        .insight-card p {
            color: #566882 !important;
            font-size: 0.85rem;
            margin-top: 0.3rem;
        }

        /* ── DIAMOND CARD ────────────────────────────────────────── */
        .diamond-card {
            background: #ffffff !important;
            border-radius: 22px;
            padding: 1rem 1.4rem;
            text-align: center;
            box-shadow: 0 4px 12px rgba(4,26,47,0.08);
            border: 1px solid rgba(4,26,47,0.06);
        }
        .diamond-card .label {
            font-size: 0.8rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #566882 !important;
        }
        .diamond-card .metric {
            font-size: 1.4rem;
            font-weight: 700;
            color: #041a2f !important;
            margin-top: 0.2rem;
        }

        /* ── VIZ FRAME ───────────────────────────────────────────── */
        .viz-frame {
            background: #ffffff;
            border-radius: 24px;
            padding: 1rem;
            box-shadow: 0 8px 24px rgba(4,26,47,0.08);
            border: 1px solid rgba(4,26,47,0.05);
        }

        /* ── STAT VALUE (stat_card helper) ───────────────────────── */
        .stat-value {
            font-size: 2.1rem;
            font-weight: 700;
            color: #041a2f !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def stat_card(title: str, value: str, subtitle: str | None = None) -> None:
    subtitle = subtitle or ""
    st.markdown(
        f""" <div class="card">
            <h3>{title}</h3>
            <div class="stat-value">{value}</div>
            <div style="color:#5b6c86;font-size:0.9rem;margin-top:0.3rem">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_heading(title: str, subtitle: str | None = None) -> None:
    subtitle_html = (
        f"<div style='color:#566882;margin-top:0.25rem;font-size:0.95rem;'>{subtitle}</div>" if subtitle
        else "" )
    st.markdown(
        f""" <div style="margin-top:2.2rem;margin-bottom:1rem;">
            <span class="chip">INSIGHT</span>
            <h2 style="margin-bottom:0.2rem;font-size:1.8rem;font-weight:700;color:#041a2f;">{title}</h2>
            {subtitle_html}
        </div>
        """,
        unsafe_allow_html=True,
    )
