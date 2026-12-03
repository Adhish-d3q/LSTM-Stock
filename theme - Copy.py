"""Page styles."""

from __future__ import annotations

import streamlit as st

ACCENT = "#1F4E79"
UP = "#2E6B3F"
DOWN = "#9B2C2C"
MUTED = "#66645F"
TEXT = "#222222"
BORDER = "#DDDCD7"
PANEL = "#F6F6F4"

CSS = f"""
.stApp {{ background: #FFFFFF; color: {TEXT}; }}
header[data-testid="stHeader"] {{ background: transparent; }}
#MainMenu, footer {{ visibility: hidden; }}
.block-container {{ padding-top: 2.5rem; padding-bottom: 3rem; max-width: 1440px; }}

/* Sidebar */
[data-testid="stSidebar"] {{ background: {PANEL}; border-right: 1px solid {BORDER}; }}
[data-testid="stSidebar"] hr {{ border-color: {BORDER}; margin: 0.9rem 0; }}
.sc-brand {{ font-size: 1.3rem; font-weight: 700; color: {TEXT}; }}

/* Header and notice */
.sc-header {{
  padding: 14px 20px; margin-bottom: 10px;
  border: 1px solid {BORDER}; border-radius: 6px;
}}
.sc-header h1 {{ margin: 0; padding: 0; font-size: 1.5rem; font-weight: 700; color: {TEXT}; }}
.sc-ticker-tag {{ font-size: 0.95rem; font-weight: 400; color: {MUTED}; margin-left: 6px; }}
.sc-header-sub {{ margin: 2px 0 0 0; color: {MUTED}; font-size: 0.9rem; }}
.sc-banner {{
  padding: 8px 14px; margin-bottom: 14px; background: {PANEL};
  border: 1px solid {BORDER}; border-radius: 6px; color: {MUTED}; font-size: 0.85rem;
}}

/* Cards and tables */
.sc-card, .sc-panel {{
  border: 1px solid {BORDER}; border-radius: 6px;
  padding: 14px 16px; margin-bottom: 12px;
}}
.sc-card {{ min-height: 140px; }}
.sc-label {{ color: {MUTED}; font-size: 0.85rem; }}
.sc-value {{ font-size: 1.6rem; font-weight: 600; margin-top: 2px; font-variant-numeric: tabular-nums; }}
.sc-value.sm {{ font-size: 1.3rem; }}
.sc-delta {{ font-size: 0.9rem; font-variant-numeric: tabular-nums; }}
.sc-delta.up {{ color: {UP}; }}
.sc-delta.down {{ color: {DOWN}; }}
.sc-sub {{ color: {MUTED}; font-size: 0.8rem; margin-top: 2px; }}
.sc-panel-title {{ font-weight: 600; padding-bottom: 8px; border-bottom: 1px solid {BORDER}; }}
.sc-kv {{
  display: flex; justify-content: space-between; gap: 16px;
  padding: 8px 0; border-bottom: 1px solid #ECEBE7; font-size: 0.9rem;
}}
.sc-kv:last-child {{ border-bottom: none; padding-bottom: 0; }}
.sc-kv-k {{ color: {MUTED}; }}
.sc-kv-v {{ text-align: right; font-variant-numeric: tabular-nums; }}

/* Section headings */
.sc-section {{ margin: 12px 0 2px 0; font-size: 1.1rem; font-weight: 600; }}
.sc-caption {{ color: {MUTED}; font-size: 0.87rem; margin-bottom: 10px; }}
.sc-muted {{ color: {MUTED}; font-size: 0.8rem; }}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{ gap: 24px; border-bottom: 1px solid {BORDER}; overflow-x: auto; }}
.stTabs [data-baseweb="tab"] {{ height: 40px; padding: 0; color: {MUTED}; }}
.stTabs [aria-selected="true"] {{ color: {TEXT}; }}
.stTabs [data-baseweb="tab-highlight"] {{ background: {ACCENT}; }}
.stTabs [data-baseweb="tab-border"] {{ display: none; }}

/* Buttons */
.stButton > button {{ border-radius: 5px; border: 1px solid {BORDER}; }}
"""


def inject_css() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
