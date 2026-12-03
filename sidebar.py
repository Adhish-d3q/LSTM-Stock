"""Sidebar controls."""

from __future__ import annotations

import streamlit as st

from . import components as ui


def render_sidebar() -> None:
    with st.sidebar:
        ui.html(
            '<div class="sc-brand-wrap">'
            '<div class="sc-brand">StockCast</div>'
            "</div>"
        )
        st.divider()

        st.selectbox(
            "Stock",
            ("NABIL - Nabil Bank", "NTC - Nepal Telecom", "CHCL - Chilime Hydropower", "NICA - NIC Asia Bank"),
            key="ui_ticker",
        )
        st.radio("Forecast period", ("1 day", "7 days", "Both"), index=2, horizontal=True, key="ui_horizon")
        st.selectbox("Model setting", ("Quick", "Standard", "Thorough"), index=1, key="ui_preset")

        col1, col2 = st.columns(2)
        with col1:
            st.button("Refresh", use_container_width=True, key="ui_refresh")
        with col2:
            st.button("Reset", use_container_width=True, key="ui_clear")

        st.divider()
        ui.html('<div class="sc-muted">For research only. Not investment advice.</div>')
