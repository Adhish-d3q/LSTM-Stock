"""StockCast dashboard for NEPSE. Layout only, using sample data."""

from __future__ import annotations

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import streamlit as st  # noqa: E402

st.set_page_config(
    page_title="StockCast",
    layout="wide",
    initial_sidebar_state="expanded",
)

from ui import charts, components as ui, sidebar, theme  # noqa: E402

TAB_LABELS = (
    "Overview",
    "Forecast",
    "Evaluation",
    "Screener",
    "Compare",
    "Watchlist",
    "Data",
    "Models",
    "Methodology",
)


def main() -> None:
    theme.inject_css()
    sidebar.render_sidebar()

    ui.header("Nabil Bank Limited", "NABIL", "NEPSE · Commercial Banks")
    ui.session_banner("Sample data, not live prices")

    tabs = st.tabs(list(TAB_LABELS))

    # 1. Overview
    with tabs[0]:
        ui.card_row(
            [
                ui.card("Last close", "Rs. 512.00", delta="+0.79%", tone="up", sub="Change from previous day"),
                ui.card("1-day forecast", "Rs. 514.10", delta="+0.41%", tone="up", sub="Range: Rs. 508.80 to 519.40"),
                ui.card("7-day forecast", "Rs. 519.60", delta="+1.48%", tone="up", sub="Range: Rs. 507.90 to 531.20"),
                ui.card("30-day volatility", "21.4%", sub="Annualised"),
            ]
        )

        left, right = st.columns([7, 5])
        with left:
            st.plotly_chart(charts.overview_chart(), use_container_width=True, config={"displayModeBar": False}, key="chart_overview")
        with right:
            ui.kv_panel(
                "Summary",
                [
                    ("52-week high", "Rs. 548.00"),
                    ("52-week low", "Rs. 441.00"),
                    ("Average volume (30 days)", "84,300"),
                ],
            )
            c1, c2 = st.columns(2)
            with c1:
                st.button("Add to watchlist", use_container_width=True, key="btn_ov_watch")
            with c2:
                st.button("Export", use_container_width=True, key="btn_ov_export")

    # 2. Forecast
    with tabs[1]:
        ui.section("Price forecast", "The shaded area is the 80% forecast range.")
        st.plotly_chart(charts.forecast_fan_chart(), use_container_width=True, config={"displayModeBar": False}, key="chart_forecast")
        ui.card_row(
            [
                ui.card("Next day", "Rs. 514.10", delta="+0.41%", tone="up", small=True),
                ui.card("In 7 days", "Rs. 519.60", delta="+1.48%", tone="up", small=True),
                ui.card("Typical error", "0.0112", small=True, sub="Standard deviation of residuals"),
            ]
        )

    # 3. Evaluation
    with tabs[2]:
        ui.section("Model accuracy", "Tested on data the model did not see during training.")
        ui.card_row(
            [
                ui.card("Skill vs. naive", "+0.042", sub="Based on return error (MSE)", small=True),
                ui.card("Direction accuracy", "53.8%", sub="p = 0.24", small=True),
                ui.card("Lag check", "Inconclusive", sub="5% significance level", small=True),
                ui.card("Range coverage", "79.2%", sub="Target is 80%", small=True),
            ]
        )

    # 4. Screener
    with tabs[3]:
        ui.section("Screener", "Stocks ranked by model score, adjusted for risk.")
        c1, c2, c3 = st.columns([2, 2, 1], vertical_alignment="bottom")
        with c1:
            st.selectbox("Sector", ("All sectors", "Commercial Banks", "Hydropower", "Others"), key="ui_scr_sec")
        with c2:
            st.selectbox("Direction", ("All", "Up", "Flat", "Down"), key="ui_scr_dir")
        with c3:
            st.button("Apply", type="primary", use_container_width=True, key="btn_scr_run")
        st.plotly_chart(charts.bar_preview("Model score"), use_container_width=True, config={"displayModeBar": False}, key="chart_screener")

    # 5. Compare
    with tabs[4]:
        ui.section("Compare stocks", "Price change, with the first day set to 100.")
        picked = st.multiselect("Stocks", ["NABIL", "NTC", "CHCL", "NICA", "HIDCL"], default=["NABIL", "NTC", "CHCL"], key="ui_cmp_sel")
        st.plotly_chart(charts.compare_chart(picked), use_container_width=True, config={"displayModeBar": False}, key="chart_compare")

    # 6. Watchlist
    with tabs[5]:
        ui.section("Watchlist")
        ui.card_row(
            [
                ui.card("NABIL", "Rs. 512.00", delta="+0.79%", tone="up", small=True, sub="Commercial Banks"),
                ui.card("NTC", "Rs. 905.00", delta="+0.33%", tone="up", small=True, sub="Others"),
                ui.card("CHCL", "Rs. 486.00", delta="-0.41%", tone="down", small=True, sub="Hydropower"),
            ]
        )
        st.button("Remove selected", key="btn_wl_rm")

    # 7. Data
    with tabs[6]:
        ui.section("Price data", "Download price history or check a NEPSE CSV file.")
        c1, c2 = st.columns(2)
        with c1:
            st.button("Download CSV", use_container_width=True, key="btn_data_dl")
        with c2:
            st.button("Check CSV file", use_container_width=True, key="btn_data_val")
        ui.kv_panel(
            "Latest trading day",
            [("Open", "Rs. 508.00"), ("High", "Rs. 515.90"), ("Low", "Rs. 506.50"), ("Close", "Rs. 512.00"), ("Volume", "78,420")],
        )

    # 8. Models
    with tabs[7]:
        ui.section("Models")
        c1, c2 = st.columns([3, 1])
        with c1:
            ui.kv_panel(
                "Current model",
                [("Name", "NABIL_standard"), ("Type", "LSTM, 2 layers (64, 32)"), ("Input window", "60 days"), ("Forecasts", "1 and 7 days"), ("Status", "Not loaded")],
            )
        with c2:
            st.button("Train model", type="primary", use_container_width=True, key="btn_mod_train")
            st.button("Delete model", use_container_width=True, key="btn_mod_del")

    # 9. Methodology
    with tabs[8]:
        ui.section("Methodology")
        ui.kv_panel(
            "How the model works",
            [
                ("Inputs", "12 indicators, including returns, volatility, RSI, MACD and moving averages"),
                ("Data split", "70 / 15 / 15 in date order, with gaps to prevent data leaks"),
                ("Scaling", "Fitted on training data only"),
                ("Checks", "Compared with simple baselines, plus significance and lag tests"),
            ],
        )


main()
