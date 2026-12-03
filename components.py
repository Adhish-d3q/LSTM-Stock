"""Reusable page components."""

from __future__ import annotations

import html as html_lib
from collections.abc import Sequence

import streamlit as st


def esc(text: object) -> str:
    return html_lib.escape(str(text), quote=True)


def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


def header(title: str, symbol: str, subtitle: str) -> None:
    html(
        f'<div class="sc-header">'
        f'<h1>{esc(title)} <span class="sc-ticker-tag">{esc(symbol)}</span></h1>'
        f'<p class="sc-header-sub">{esc(subtitle)}</p>'
        f"</div>"
    )


def session_banner(message: str) -> None:
    html(f'<div class="sc-banner">{esc(message)}</div>')


def section(title: str, caption: str | None = None) -> None:
    cap = f'<div class="sc-caption">{esc(caption)}</div>' if caption else ""
    html(f'<div class="sc-section">{esc(title)}</div>{cap}')


def card(
    label: str,
    value: str,
    *,
    delta: str | None = None,
    tone: str = "flat",
    sub: str | None = None,
    accent: str = "",
    small: bool = False,
) -> str:
    pill = f'<div class="sc-delta {esc(tone)}">{esc(delta)}</div>' if delta else ""
    subline = f'<div class="sc-sub">{esc(sub)}</div>' if sub else ""
    size = " sm" if small else ""
    return (
        f'<div class="sc-card {esc(accent)}"><div class="sc-label">{esc(label)}</div>'
        f'<div class="sc-value{size}">{esc(value)}</div>{pill}{subline}</div>'
    )


def card_row(cards: Sequence[str]) -> None:
    cols = st.columns(len(cards))
    for col, markup in zip(cols, cards, strict=True):
        with col:
            html(markup)


def kv_panel(title: str, rows: Sequence[tuple[str, str]]) -> None:
    items = "".join(
        f'<div class="sc-kv"><span class="sc-kv-k">{esc(k)}</span>'
        f'<span class="sc-kv-v">{esc(v)}</span></div>'
        for k, v in rows
    )
    html(f'<div class="sc-panel"><div class="sc-panel-title">{esc(title)}</div>{items}</div>')
