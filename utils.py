"""Utility and formatting helpers for the IBISWorld report generator."""

from constants import IMAGES_DIR, LEVEL_CLASS, TREND_CLASS


# ── HTML helpers ──────────────────────────────────────────────────────────────

def esc(text: str) -> str:
    """Basic HTML escaping."""
    if not isinstance(text, str):
        return ""
    return (text
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;"))


def with_id(html: str, sec_id: str) -> str:
    """Inject id="<sec_id>" into the first <div class="section"> in html."""
    return html.replace('<div class="section">', f'<div class="section" id="{sec_id}">', 1)


def level_badge(level: str, trend: str = None) -> str:
    cls = LEVEL_CLASS.get(level, "level-moderate")
    html = f'<span class="level-badge {cls}">{esc(level or "")}</span>'
    if trend:
        tcls = TREND_CLASS.get(trend, "")
        tcls_str = f" {tcls}" if tcls else ""
        html += f' <span class="trend-badge{tcls_str}">{esc(trend)}</span>'
    return html


def img_tag(path: str, alt: str = "", css_class: str = "section-chart-img",
            caption: str = "") -> str:
    """Return a <figure> containing an <img> with onerror fallback placeholder."""
    caption_html = (
        f'<figcaption class="chart-img-caption">{esc(caption)}</figcaption>'
        if caption else ""
    )
    return (
        f'<figure class="chart-img-box">'
        f'<img src="{path}" alt="{esc(alt)}" class="{css_class}" '
        f'onerror="this.style.opacity=\'0\';this.nextElementSibling.style.display=\'flex\';">'
        f'<div class="img-missing"><span>&#128202; {esc(alt or "Chart")}</span></div>'
        f'{caption_html}'
        f'</figure>'
    )


# ── Number formatting ─────────────────────────────────────────────────────────

def fmt_num(value, unit="", decimals=1):
    if value is None:
        return "N/A"
    try:
        v = float(value)
    except (TypeError, ValueError):
        return str(value)

    if unit in ("$ million", "$m"):
        if abs(v) >= 1000:
            return f"${v / 1000:,.1f}B"
        return f"${v:,.{decimals}f}M"
    if unit == "$":
        if abs(v) >= 1_000_000:
            return f"${v / 1_000_000:,.1f}M"
        if abs(v) >= 1000:
            return f"${v:,.0f}"
        return f"${v:,.{decimals}f}"
    if unit == "%":
        return f"{v:,.{decimals}f}%"
    if unit == "Units":
        if abs(v) >= 1_000_000:
            return f"{v / 1_000_000:,.1f}M"
        if abs(v) >= 1000:
            return f"{v:,.0f}"
        return f"{v:,.0f}"
    return f"{v:,.{decimals}f}"


def fmt_growth(value):
    if value is None:
        return ""
    try:
        v = float(value)
    except (TypeError, ValueError):
        return ""
    sign = "+" if v >= 0 else ""
    return f"{sign}{v:.1f}%"


def growth_class(value):
    if value is None:
        return "g-neu"
    try:
        v = float(value)
    except (TypeError, ValueError):
        return "g-neu"
    return "g-pos" if v > 0 else ("g-neg" if v < 0 else "g-neu")


# ── JSON section helpers ──────────────────────────────────────────────────────

def get_section(sections: list, key: str):
    """Return the value for the first dict in sections that contains key."""
    for s in sections:
        if isinstance(s, dict) and key in s:
            return s[key]
    return None


def build_image_map(sections: list) -> dict:
    """
    Parse the JSON Images section and return a dict:
        {'revenue': 'images/Revenue.png', 'lifecycle': 'images/LifeCycle.png', ...}
    Keys are lowercase image names; values are relative paths for use in <img src>.
    """
    raw = get_section(sections, "Images") or []
    result = {}
    for img in raw:
        name = img.get("Name", "")
        if name:
            result[name.lower()] = f"{IMAGES_DIR}/{name}.png"
    return result
