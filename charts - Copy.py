"""Charts drawn from sample data."""

from __future__ import annotations

import plotly.graph_objects as go


def _base_layout(height: int, title: str | None = None) -> dict:
    layout = {
        "template": "plotly_white",
        "paper_bgcolor": "#FFFFFF",
        "plot_bgcolor": "#FFFFFF",
        "height": height,
        "margin": {"l": 14, "r": 14, "t": 40 if title else 16, "b": 16},
        "font": {"family": "Source Sans Pro, sans-serif", "color": "#66645F", "size": 11},
        "xaxis": {
            "gridcolor": "#ECEBE7",
            "zeroline": False,
            "showline": True,
            "linecolor": "#DDDCD7",
        },
        "yaxis": {
            "gridcolor": "#ECEBE7",
            "zeroline": False,
            "side": "right",
        },
        "showlegend": False,
    }
    if title:
        layout["title"] = {"text": title, "font": {"size": 14, "color": "#222222"}}
    return layout


SAMPLE_PRICES = {
    "NABIL": [478, 480, 477, 482, 484, 483, 487, 490, 488, 491, 493, 491, 495, 498, 496, 499, 502, 500, 503, 505, 503, 507, 509, 506, 508, 511, 513, 509, 508, 512],
    "NTC": [880, 884, 882, 886, 883, 887, 890, 888, 892, 889, 891, 895, 893, 896, 894, 898, 895, 897, 900, 898, 896, 899, 902, 900, 897, 901, 903, 900, 902, 905],
    "CHCL": [470, 474, 479, 476, 481, 485, 482, 488, 492, 489, 494, 491, 487, 490, 495, 498, 494, 497, 493, 489, 492, 496, 491, 488, 493, 490, 486, 489, 488, 486],
    "NICA": [352, 350, 353, 355, 354, 351, 353, 356, 358, 355, 357, 360, 358, 356, 359, 362, 360, 357, 359, 361, 364, 362, 360, 363, 365, 362, 364, 367, 365, 366],
    "HIDCL": [212, 214, 213, 211, 214, 216, 215, 213, 216, 218, 217, 215, 217, 219, 218, 216, 215, 217, 220, 219, 217, 218, 221, 220, 218, 219, 222, 221, 220, 221],
}
DAYS = list(range(-29, 1))


def overview_chart() -> go.Figure:
    fig = go.Figure(go.Scatter(x=DAYS, y=SAMPLE_PRICES["NABIL"], mode="lines", line={"color": "#1F4E79", "width": 2}))
    fig.update_layout(**_base_layout(300, "Closing price (Rs.), last 30 trading days"))
    fig.update_xaxes(title_text="Trading days (0 = latest)")
    return fig


def compare_chart(symbols: list[str]) -> go.Figure:
    colors = {"NABIL": "#1F4E79", "NTC": "#8A5A2B", "CHCL": "#4F6F52", "NICA": "#6B6B6B", "HIDCL": "#7A3E48"}
    fig = go.Figure()
    for symbol in symbols:
        prices = SAMPLE_PRICES[symbol]
        indexed = [round(v / prices[0] * 100, 2) for v in prices]
        fig.add_trace(go.Scatter(x=DAYS, y=indexed, mode="lines", name=symbol, line={"color": colors[symbol], "width": 2}))
    layout = _base_layout(340)
    layout.update(showlegend=True, legend={"orientation": "h", "y": 1.1, "x": 0})
    fig.update_layout(**layout)
    fig.update_xaxes(title_text="Trading days (0 = latest)")
    return fig


def forecast_fan_chart() -> go.Figure:
    hist_x = list(range(-15, 1))
    hist_y = SAMPLE_PRICES["NABIL"][-16:]
    fc_x = [0, 1, 3, 5, 7]
    fc_y = [512.0, 514.1, 516.0, 517.7, 519.6]
    upper = [512.0, 519.4, 524.0, 527.8, 531.2]
    lower = [512.0, 508.8, 508.2, 508.0, 507.9]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=hist_x, y=hist_y, mode="lines", name="Actual", line={"color": "#66645F", "width": 2}))
    fig.add_trace(
        go.Scatter(
            x=fc_x + fc_x[::-1],
            y=upper + lower[::-1],
            fill="toself",
            fillcolor="rgba(31,78,121,0.10)",
            line={"color": "rgba(0,0,0,0)"},
            hoverinfo="skip",
            name="80% range",
        )
    )
    fig.add_trace(go.Scatter(x=fc_x, y=fc_y, mode="lines+markers", name="Forecast", line={"color": "#1F4E79", "width": 2.4}))
    layout = _base_layout(340)
    layout["showlegend"] = True
    layout["legend"] = {"orientation": "h", "y": 1.1, "x": 0}
    fig.update_layout(**layout)
    fig.update_xaxes(title_text="Trading days (0 = latest)")
    return fig


def bar_preview(title: str) -> go.Figure:
    labels = ["NABIL", "NTC", "NICA", "HIDCL", "CHCL", "UPPER"]
    values = [1.42, 1.18, 0.96, 0.74, -0.35, -0.62]
    colors = ["#2E6B3F" if v >= 0 else "#9B2C2C" for v in values]
    fig = go.Figure(go.Bar(x=labels, y=values, marker_color=colors))
    fig.update_layout(**_base_layout(300, title))
    return fig
