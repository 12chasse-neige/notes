#!/usr/bin/env python3
"""Generate Day and Dark Chasse_neige Academic Manuscript 16:9 PPTX templates.

Run via:
  uv run --with python-pptx --with pillow --with matplotlib --with lxml python templates/chasse-neige-ppt/build_templates.py
"""

from __future__ import annotations

import io
import math
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from lxml import etree
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.package import Part
from pptx.oxml.ns import qn
from pptx.parts.image import ImagePart
from pptx.util import Emu, Inches, Pt

ROOT_DIR = Path(__file__).resolve().parent
REPO_ROOT = ROOT_DIR.parent.parent
PARCHMENT_DIR = REPO_ROOT / "docs" / "public" / "parchment"
SCORE_PATH = REPO_ROOT / "docs" / "public" / "scores" / "chasse-neige-incipit.png"

SLIDE_W_IN = 13.333333
SLIDE_H_IN = 7.5
SLIDE_W = Inches(SLIDE_W_IN)
SLIDE_H = Inches(SLIDE_H_IN)

FONT_DISPLAY = "IM FELL English"
FONT_SC = "IM FELL English SC"
FONT_SERIF = "IM FELL DW Pica"
FONT_CJK = "LXGW WenKai GB Screen"
FONT_MONO = "SF Mono"

# Characters rendered via LXGW WenKai GB Screen when mixed into IM FELL runs
WENKAI_SYMBOL_CHARS = set("≡ΔδΨΛλ̃ηρσχ☉≪≤≈−◆◇❖♩♭♮♯→")


def _needs_wenkai_for_latin(ch: str) -> bool:
    cp = ord(ch)
    return (
        ch in WENKAI_SYMBOL_CHARS
        or 0x0370 <= cp <= 0x03FF  # Greek
        or 0x2070 <= cp <= 0x209F  # Unicode superscripts/subscripts
        or 0x2190 <= cp <= 0x27BF  # Arrows, math operators, symbols
    )


def split_font_runs(text: str) -> list[tuple[str, bool]]:
    """Split text into contiguous chunks of (substring, needs_wenkai_latin)."""
    if not text:
        return []
    chunks: list[tuple[str, bool]] = []
    cur = text[0]
    cur_flag = _needs_wenkai_for_latin(text[0])
    for ch in text[1:]:
        flag = _needs_wenkai_for_latin(ch)
        if flag == cur_flag:
            cur += ch
        else:
            chunks.append((cur, cur_flag))
            cur = ch
            cur_flag = flag
    chunks.append((cur, cur_flag))
    return chunks


@dataclass(frozen=True)
class ThemePalette:
    name: str
    slug: str
    output_filename: str
    parchment_file: str
    is_dark: bool

    paper_base: str
    paper_surface: str
    paper_surface_alpha: float
    paper_soft: str
    paper_slip: str

    ink: str
    ink_2: str
    ink_3: str

    rubric: str
    rubric_soft_alpha: float
    prussian: str
    prussian_soft_alpha: float
    olive: str
    olive_soft_alpha: float
    amber: str
    amber_alpha: float

    rule_color: str
    rule_alpha: float
    rule_strong_color: str
    rule_strong_alpha: float

    deckle_outer: tuple[int, int, int]
    deckle_outer_alpha: float
    deckle_mid: tuple[int, int, int]
    deckle_mid_alpha: float
    edge_shadow_alpha: float


DAY_PALETTE = ThemePalette(
    name="Chasse_neige Manuscript (Day)",
    slug="day",
    output_filename="Chasse-neige-Manuscript-Day.pptx",
    parchment_file="light-heavy.webp",
    is_dark=False,
    paper_base="#E6D5B6",
    paper_surface="#F4E9D3",
    paper_surface_alpha=0.82,
    paper_soft="#F0E4CC",
    paper_slip="#EFE2C8",
    ink="#21160E",
    ink_2="#463322",
    ink_3="#654B35",
    rubric="#862218",
    rubric_soft_alpha=0.105,
    prussian="#1F414B",
    prussian_soft_alpha=0.11,
    olive="#485128",
    olive_soft_alpha=0.12,
    amber="#BC842A",
    amber_alpha=0.26,
    rule_color="#302010",
    rule_alpha=0.24,
    rule_strong_color="#24160A",
    rule_strong_alpha=0.52,
    deckle_outer=(88, 54, 20),
    deckle_outer_alpha=0.34,
    deckle_mid=(126, 84, 36),
    deckle_mid_alpha=0.12,
    edge_shadow_alpha=0.28,
)

DARK_PALETTE = ThemePalette(
    name="Chasse_neige Manuscript (Dark)",
    slug="dark",
    output_filename="Chasse-neige-Manuscript-Dark.pptx",
    parchment_file="dark-heavy.webp",
    is_dark=True,
    paper_base="#1A140E",
    paper_surface="#241C14",
    paper_surface_alpha=0.84,
    paper_soft="#292017",
    paper_slip="#241C14",
    ink="#E8D9BE",
    ink_2="#BCA889",
    ink_3="#AA9475",
    rubric="#E2826D",
    rubric_soft_alpha=0.14,
    prussian="#82B0BA",
    prussian_soft_alpha=0.14,
    olive="#A6B278",
    olive_soft_alpha=0.14,
    amber="#D09B44",
    amber_alpha=0.26,
    rule_color="#E8D9BE",
    rule_alpha=0.20,
    rule_strong_color="#E8D9BE",
    rule_strong_alpha=0.42,
    deckle_outer=(4, 3, 2),
    deckle_outer_alpha=0.68,
    deckle_mid=(10, 7, 4),
    deckle_mid_alpha=0.28,
    edge_shadow_alpha=0.58,
)


def hex_to_rgb(hex_str: str) -> RGBColor:
    s = hex_str.lstrip("#")
    return RGBColor(int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def hex_to_tuple(hex_str: str) -> tuple[int, int, int]:
    s = hex_str.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def set_solid_fill_alpha(fill, hex_str: str, alpha: float = 1.0) -> None:
    """Apply an sRGB fill with optional opacity (<a:alpha val='...'/>)."""
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(hex_str)
    if alpha < 0.999:
        solid_fill = fill._fill._solidFill
        srgb = solid_fill.find(qn("a:srgbClr"))
        if srgb is not None:
            for old in srgb.findall(qn("a:alpha")):
                srgb.remove(old)
            el = etree.SubElement(srgb, qn("a:alpha"))
            el.set("val", str(int(round(max(0.0, min(1.0, alpha)) * 100000))))


def set_line_color(line, hex_str: str, width_pt: float, alpha: float = 1.0, dash: str | None = None) -> None:
    line.width = Pt(width_pt)
    line.color.rgb = hex_to_rgb(hex_str)
    ln = line._get_or_add_ln()
    if alpha < 0.999:
        solid = ln.find(qn("a:solidFill"))
        if solid is not None:
            srgb = solid.find(qn("a:srgbClr"))
            if srgb is not None:
                for old in srgb.findall(qn("a:alpha")):
                    srgb.remove(old)
                el = etree.SubElement(srgb, qn("a:alpha"))
                el.set("val", str(int(round(max(0.0, min(1.0, alpha)) * 100000))))
    if dash:
        for old in ln.findall(qn("a:prstDash")):
            ln.remove(old)
        prst = etree.SubElement(ln, qn("a:prstDash"))
        prst.set("val", dash)


def apply_run_fonts(
    run,
    size_pt: float,
    color_hex: str,
    latin_font: str = FONT_SERIF,
    ea_font: str = FONT_CJK,
    bold: bool = False,
    italic: bool = False,
    char_spacing_pt: float | None = None,
    baseline_pct: int | None = None,
) -> None:
    """Set run properties and insert <a:ea>/<a:cs> strictly after <a:latin>."""
    # Automatically use LXGW WenKai GB Screen for Greek/Math/Music glyphs absent from IM FELL
    if run.text and any(_needs_wenkai_for_latin(ch) for ch in run.text) and latin_font in (FONT_DISPLAY, FONT_SERIF, FONT_SC):
        latin_font = FONT_CJK

    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = hex_to_rgb(color_hex)
    run.font.name = latin_font

    rPr = run._r.get_or_add_rPr()
    if char_spacing_pt is not None:
        rPr.set("spc", str(int(round(char_spacing_pt * 100))))
    if baseline_pct is not None:
        rPr.set("baseline", str(baseline_pct))

    for tag in ("a:ea", "a:cs"):
        for existing in rPr.findall(qn(tag)):
            rPr.remove(existing)

    latin_el = rPr.find(qn("a:latin"))
    ea_el = etree.Element(qn("a:ea"))
    ea_el.set("typeface", ea_font)
    cs_el = etree.Element(qn("a:cs"))
    cs_el.set("typeface", latin_font)

    if latin_el is not None:
        idx = list(rPr).index(latin_el) + 1
        rPr.insert(idx, cs_el)
        rPr.insert(idx, ea_el)
    else:
        rPr.append(ea_el)
        rPr.append(cs_el)


def build_parchment_background(palette: ThemePalette, cover_variant: bool = False) -> bytes:
    """Render a 2560x1440 parchment background matching base.css & tokens.css."""
    width, height = 2560, 1440
    tile = Image.open(PARCHMENT_DIR / palette.parchment_file).convert("RGB")
    tile_size = 640
    tile_scaled = tile.resize((tile_size, tile_size), Image.Resampling.BICUBIC)
    tile_arr = np.asarray(tile_scaled, dtype=np.float32)

    ys = np.arange(height) % tile_size
    xs = np.arange(width) % tile_size
    canvas = tile_arr[np.ix_(ys, xs)].copy()

    # Normalized coordinates 0..1
    nx = np.linspace(0.0, 1.0, width, dtype=np.float32)[None, :]
    ny = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]

    # Left/right deckle gradient matching --vignette
    dist_lr = np.minimum(nx, 1.0 - nx)
    outer_w = 0.085 if cover_variant else 0.065
    mid_w = 0.22 if cover_variant else 0.16

    outer_alpha = np.clip(1.0 - dist_lr / outer_w, 0.0, 1.0) ** 1.4
    mid_alpha = np.clip(1.0 - dist_lr / mid_w, 0.0, 1.0) ** 1.2

    # Soft top/bottom folio edge inset shadow
    dist_tb = np.minimum(ny, 1.0 - ny)
    tb_shadow_w = 0.11 if cover_variant else 0.075
    tb_alpha = np.clip(1.0 - dist_tb / tb_shadow_w, 0.0, 1.0) ** 1.7

    # Cover elliptical focal glow in upper-left/center & darker corner burnish
    c_outer = np.array(palette.deckle_outer, dtype=np.float32)
    c_mid = np.array(palette.deckle_mid, dtype=np.float32)

    a_mid = (palette.deckle_mid_alpha * (1.25 if cover_variant else 1.0)) * mid_alpha
    canvas = canvas * (1.0 - a_mid[:, :, None] if a_mid.ndim == 2 else 1.0) + c_mid[None, None, :] * a_mid[:, :, None]

    a_outer = (palette.deckle_outer_alpha * (1.15 if cover_variant else 0.92)) * outer_alpha
    canvas = canvas * (1.0 - a_outer[:, :, None]) + c_outer[None, None, :] * a_outer[:, :, None]

    a_edge = (palette.edge_shadow_alpha * (1.15 if cover_variant else 0.85)) * tb_alpha
    canvas = canvas * (1.0 - a_edge[:, :, None]) + c_outer[None, None, :] * a_edge[:, :, None]

    if cover_variant and not palette.is_dark:
        # Subtle warm sunlit highlight on upper-left hero region
        r2 = ((nx - 0.24) / 0.42) ** 2 + ((ny - 0.30) / 0.45) ** 2
        glow = 0.18 * np.exp(-r2)
        warm = np.array([255.0, 248.0, 232.0], dtype=np.float32)
        canvas = canvas * (1.0 - glow[:, :, None]) + warm[None, None, :] * glow[:, :, None]
    elif cover_variant and palette.is_dark:
        r2 = ((nx - 0.34) / 0.44) ** 2 + ((ny - 0.32) / 0.46) ** 2
        glow = 0.09 * np.exp(-r2)
        amber = np.array([232.0, 182.0, 102.0], dtype=np.float32)
        canvas = canvas * (1.0 - glow[:, :, None]) + amber[None, None, :] * glow[:, :, None]

    out_img = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8), mode="RGB")
    buf = io.BytesIO()
    out_img.save(buf, format="JPEG", quality=90, optimize=True)
    return buf.getvalue()


def build_liszt_score_plate(palette: ThemePalette) -> bytes:
    """Create transparent-background engraved Liszt score PNG in theme ink."""
    raw = Image.open(SCORE_PATH).convert("LA")
    l_arr = np.asarray(raw.getchannel("L"), dtype=np.float32)
    a_arr = np.asarray(raw.getchannel("A"), dtype=np.float32)

    # Combine existing alpha channel with stroke darkness (handles both transparent LA & scanned backgrounds)
    stroke_strength = np.clip((248.0 - l_arr) * 1.35, 0.0, 255.0)
    alpha = np.where(a_arr < 250.0, a_arr, stroke_strength)

    ink_rgb = hex_to_tuple(palette.ink)
    rgba = np.zeros((l_arr.shape[0], l_arr.shape[1], 4), dtype=np.uint8)
    rgba[:, :, 0] = ink_rgb[0]
    rgba[:, :, 1] = ink_rgb[1]
    rgba[:, :, 2] = ink_rgb[2]
    rgba[:, :, 3] = np.clip(alpha, 0.0, 255.0).astype(np.uint8)

    out = Image.fromarray(rgba, mode="RGBA")
    buf = io.BytesIO()
    out.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def build_science_figure(palette: ThemePalette) -> bytes:
    """Render a transparent-background 2-panel GW inspiral figure styled for the theme."""
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Georgia", "Times New Roman", "DejaVu Serif"],
            "mathtext.fontset": "cm",
            "axes.edgecolor": palette.ink_3,
            "axes.linewidth": 0.9,
            "xtick.color": palette.ink_2,
            "ytick.color": palette.ink_2,
            "text.color": palette.ink,
        }
    )

    fig, (ax1, ax2) = plt.subplots(
        2,
        1,
        figsize=(7.6, 4.7),
        dpi=300,
        sharex=True,
        layout="constrained",
        gridspec_kw={"height_ratios": [1.15, 1.0], "hspace": 0.08},
    )
    fig.patch.set_alpha(0.0)

    tau = np.linspace(-6.0, -0.18, 1200)
    # Effective amplitude and chirping phase
    amp = 0.42 * (-tau) ** (-0.28)
    phase = 14.5 * (-tau) ** 0.625
    h_plus = amp * np.cos(phase)

    # Top panel: waveform & envelope
    ax1.set_facecolor("none")
    ax1.fill_between(tau, -amp, amp, color=palette.prussian, alpha=0.09, linewidth=0)
    ax1.plot(tau, amp, linestyle="--", linewidth=1.1, color=palette.prussian, alpha=0.85, label=r"Quadrupole envelope $\pm A(t)$")
    ax1.plot(tau, -amp, linestyle="--", linewidth=1.1, color=palette.prussian, alpha=0.85)
    ax1.plot(tau, h_plus, linewidth=1.35, color=palette.rubric, label=r"Strain polarization $h_+(t)$")
    ax1.axhline(0.0, color=palette.ink_3, linewidth=0.6, alpha=0.45)
    ax1.set_ylabel(r"Strain $h_+ / h_0$", fontsize=11, color=palette.ink)
    ax1.set_ylim(-1.05, 1.05)
    ax1.legend(loc="upper left", frameon=False, fontsize=9.5, ncol=2)
    ax1.set_title("Compact Binary Inspiral Chirp & Post-Newtonian Phase", fontsize=12, color=palette.ink, pad=8, loc="left")

    # Bottom panel: frequency evolution comparison
    ax2.set_facecolor("none")
    omega_0pn = 0.082 * (-tau) ** (-3.0 / 8.0)
    omega_pn = omega_0pn * (1.0 + 0.055 * (-tau) ** (-0.45))
    omega_tidal = omega_pn * (1.0 + 0.075 * (-tau) ** (-0.85))
    ax2.plot(tau, omega_0pn, linestyle=":", linewidth=1.4, color=palette.ink_3, label=r"Newtonian $0\mathrm{PN}$")
    ax2.plot(tau, omega_pn, linestyle="--", linewidth=1.4, color=palette.prussian, label=r"$3.5\mathrm{PN}$ point-particle")
    ax2.plot(tau, omega_tidal, linewidth=1.65, color=palette.olive, label=r"$3.5\mathrm{PN}$ + tidal $\tilde{\Lambda}=400$")
    ax2.set_xlabel(r"Retarded time to coalescence $(t - t_c) / M\;[10^2]$", fontsize=11, color=palette.ink)
    ax2.set_ylabel(r"$(M \omega_{\mathrm{GW}})^{2/3}$", fontsize=11, color=palette.ink)
    ax2.set_xlim(-6.0, -0.15)
    ax2.set_ylim(0.03, 0.23)
    ax2.legend(loc="upper left", frameon=False, fontsize=9.2)

    for ax in (ax1, ax2):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(True, linestyle=(0, (3, 3)), linewidth=0.55, color=palette.ink_3, alpha=0.25)
        ax.tick_params(labelsize=9.5)

    buf = io.BytesIO()
    fig.savefig(buf, format="PNG", dpi=300, transparent=True, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


def add_image_part(prs: Presentation, img_bytes: bytes, ext: str, filename_stem: str) -> ImagePart:
    content_type = "image/jpeg" if ext == "jpg" else "image/png"
    partname = prs.part.package.next_partname(f"/ppt/media/{filename_stem}_%d.{ext}")
    return ImagePart(partname, content_type, prs.part.package, img_bytes)


def set_background_image(target_part, prs: Presentation, img_part: ImagePart) -> None:
    """Attach a stretched blipFill background cleanly on a SlideMaster or SlideLayout."""
    rId = target_part.relate_to(img_part, RT.IMAGE)
    cSld = target_part._element.find(qn("p:cSld"))
    for old_bg in cSld.findall(qn("p:bg")):
        cSld.remove(old_bg)

    bg = etree.Element(qn("p:bg"))
    bgPr = etree.SubElement(bg, qn("p:bgPr"))
    blipFill = etree.SubElement(bgPr, qn("a:blipFill"), dpi="0", rotWithShape="1")
    etree.SubElement(blipFill, qn("a:blip")).set(qn("r:embed"), rId)
    stretch = etree.SubElement(blipFill, qn("a:stretch"))
    etree.SubElement(stretch, qn("a:fillRect"))
    etree.SubElement(bgPr, qn("a:effectLst"))
    cSld.insert(0, bg)


def update_ooxml_theme(prs: Presentation, palette: ThemePalette) -> None:
    """Rewrite theme1.xml clrScheme and fontScheme to match Chasse_neige tokens."""
    master_part = prs.slide_masters[0].part
    theme_part = master_part.part_related_by(RT.THEME)
    theme_el = etree.fromstring(theme_part.blob)

    theme_el.set("name", palette.name)
    themeElements = theme_el.find(qn("a:themeElements"))

    # 1. Color scheme
    clrScheme = themeElements.find(qn("a:clrScheme"))
    clrScheme.set("name", palette.name)
    color_map = {
        "dk1": palette.ink,
        "lt1": palette.paper_base,
        "dk2": palette.ink_2,
        "lt2": palette.paper_slip,
        "accent1": palette.rubric,
        "accent2": palette.prussian,
        "accent3": palette.olive,
        "accent4": palette.ink_3,
        "accent5": palette.amber,
        "accent6": palette.paper_soft,
        "hlink": palette.prussian,
        "folHlink": palette.rubric,
    }
    for slot, hex_val in color_map.items():
        node = clrScheme.find(qn(f"a:{slot}"))
        if node is not None:
            for child in list(node):
                node.remove(child)
            srgb = etree.SubElement(node, qn("a:srgbClr"))
            srgb.set("val", hex_val.lstrip("#").upper())

    # 2. Font scheme
    fontScheme = themeElements.find(qn("a:fontScheme"))
    fontScheme.set("name", "Chasse_neige Manuscript")
    for branch, latin_name in (("majorFont", FONT_DISPLAY), ("minorFont", FONT_SERIF)):
        branch_el = fontScheme.find(qn(f"a:{branch}"))
        if branch_el is None:
            continue
        latin = branch_el.find(qn("a:latin"))
        if latin is not None:
            latin.set("typeface", latin_name)
        ea = branch_el.find(qn("a:ea"))
        if ea is not None:
            ea.set("typeface", FONT_CJK)
        cs = branch_el.find(qn("a:cs"))
        if cs is not None:
            cs.set("typeface", latin_name)
        for script_tag in ("Hans", "Hant"):
            found = False
            for f_el in branch_el.findall(qn("a:font")):
                if f_el.get("script") == script_tag:
                    f_el.set("typeface", FONT_CJK)
                    found = True
            if not found:
                etree.SubElement(branch_el, qn("a:font"), script=script_tag, typeface=FONT_CJK)

    theme_part._blob = etree.tostring(theme_el, xml_declaration=True, encoding="UTF-8", standalone=True)


def clear_all_shapes(container_part) -> None:
    """Remove all shapes from a master or layout spTree while keeping spTree header intact."""
    spTree = container_part._element.find(qn("p:cSld")).find(qn("p:spTree"))
    for child in list(spTree):
        tag = etree.QName(child).localname
        if tag not in ("nvGrpSpPr", "grpSpPr"):
            spTree.remove(child)


def next_shape_id(spTree) -> int:
    ids = [1]
    for el in spTree.iter():
        if etree.QName(el).localname == "cNvPr" and el.get("id"):
            try:
                ids.append(int(el.get("id")))
            except ValueError:
                pass
    return max(ids) + 1


def add_layout_placeholder(
    layout,
    name: str,
    ph_type: str,
    idx: int | None,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    size_pt: float,
    color_hex: str,
    latin_font: str = FONT_SERIF,
    ea_font: str = FONT_CJK,
    bold: bool = False,
    italic: bool = False,
    align: str = "l",
    anchor: str = "t",
    line_spacing_pct: int = 120000,
) -> None:
    """Create a styled placeholder directly inside a slideLayout's spTree."""
    spTree = layout._element.find(qn("p:cSld")).find(qn("p:spTree"))
    sid = next_shape_id(spTree)
    sp = etree.SubElement(spTree, qn("p:sp"))
    nvSpPr = etree.SubElement(sp, qn("p:nvSpPr"))
    etree.SubElement(nvSpPr, qn("p:cNvPr"), id=str(sid), name=name)
    cNvSpPr = etree.SubElement(nvSpPr, qn("p:cNvSpPr"))
    etree.SubElement(cNvSpPr, qn("a:spLocks"), noGrp="1")
    nvPr = etree.SubElement(nvSpPr, qn("p:nvPr"))
    ph_attrs = {"type": ph_type}
    if idx is not None:
        ph_attrs["idx"] = str(idx)
    etree.SubElement(nvPr, qn("p:ph"), **ph_attrs)

    spPr = etree.SubElement(sp, qn("p:spPr"))
    xfrm = etree.SubElement(spPr, qn("a:xfrm"))
    etree.SubElement(xfrm, qn("a:off"), x=str(int(Inches(left_in))), y=str(int(Inches(top_in))))
    etree.SubElement(xfrm, qn("a:ext"), cx=str(int(Inches(width_in))), cy=str(int(Inches(height_in))))
    prstGeom = etree.SubElement(spPr, qn("a:prstGeom"), prst="rect")
    etree.SubElement(prstGeom, qn("a:avLst"))

    txBody = etree.SubElement(sp, qn("p:txBody"))
    etree.SubElement(txBody, qn("a:bodyPr"), wrap="square", anchor=anchor, lIns="0", rIns="0", tIns="0", bIns="0")
    lstStyle = etree.SubElement(txBody, qn("a:lstStyle"))
    lvl1 = etree.SubElement(lstStyle, qn("a:lvl1pPr"), algn=align)
    lnSpc = etree.SubElement(lvl1, qn("a:lnSpc"))
    etree.SubElement(lnSpc, qn("a:spcPct"), val=str(line_spacing_pct))
    defRPr = etree.SubElement(lvl1, qn("a:defRPr"), sz=str(int(round(size_pt * 100))), b="1" if bold else "0", i="1" if italic else "0")
    solid = etree.SubElement(defRPr, qn("a:solidFill"))
    etree.SubElement(solid, qn("a:srgbClr"), val=color_hex.lstrip("#").upper())
    etree.SubElement(defRPr, qn("a:latin"), typeface=latin_font)
    etree.SubElement(defRPr, qn("a:ea"), typeface=ea_font)
    etree.SubElement(defRPr, qn("a:cs"), typeface=latin_font)

    p = etree.SubElement(txBody, qn("a:p"))
    pPr = etree.SubElement(p, qn("a:pPr"), algn=align)
    endPara = etree.SubElement(p, qn("a:endParaRPr"), lang="zh-CN")


def add_master_running_footer(master, palette: ThemePalette) -> None:
    """Add bottom folio hairline rule, italic colophon, and slide-number field on SlideMaster."""
    spTree = master._element.find(qn("p:cSld")).find(qn("p:spTree"))

    # Running hairline rule at y=6.92"
    rule_sp = etree.SubElement(spTree, qn("p:sp"))
    nv_r = etree.SubElement(rule_sp, qn("p:nvSpPr"))
    etree.SubElement(nv_r, qn("p:cNvPr"), id=str(next_shape_id(spTree)), name="Master Footer Rule")
    etree.SubElement(nv_r, qn("p:cNvSpPr"))
    etree.SubElement(nv_r, qn("p:nvPr"))
    spPr_r = etree.SubElement(rule_sp, qn("p:spPr"))
    xfrm_r = etree.SubElement(spPr_r, qn("a:xfrm"))
    etree.SubElement(xfrm_r, qn("a:off"), x=str(int(Inches(0.65))), y=str(int(Inches(6.92))))
    etree.SubElement(xfrm_r, qn("a:ext"), cx=str(int(Inches(SLIDE_W_IN - 1.30))), cy=str(int(Pt(0.9))))
    prst_r = etree.SubElement(spPr_r, qn("a:prstGeom"), prst="rect")
    etree.SubElement(prst_r, qn("a:avLst"))
    sf_r = etree.SubElement(spPr_r, qn("a:solidFill"))
    clr_r = etree.SubElement(sf_r, qn("a:srgbClr"), val=palette.rule_strong_color.lstrip("#").upper())
    etree.SubElement(clr_r, qn("a:alpha"), val=str(int(round(palette.rule_strong_alpha * 100000))))
    ln_r = etree.SubElement(spPr_r, qn("a:ln"))
    etree.SubElement(ln_r, qn("a:noFill"))

    # Left italic colophon textbox
    left_sp = etree.SubElement(spTree, qn("p:sp"))
    nv_l = etree.SubElement(left_sp, qn("p:nvSpPr"))
    etree.SubElement(nv_l, qn("p:cNvPr"), id=str(next_shape_id(spTree)), name="Master Colophon")
    etree.SubElement(nv_l, qn("p:cNvSpPr"), txBox="1")
    etree.SubElement(nv_l, qn("p:nvPr"))
    spPr_l = etree.SubElement(left_sp, qn("p:spPr"))
    xfrm_l = etree.SubElement(spPr_l, qn("a:xfrm"))
    etree.SubElement(xfrm_l, qn("a:off"), x=str(int(Inches(0.65))), y=str(int(Inches(6.99))))
    etree.SubElement(xfrm_l, qn("a:ext"), cx=str(int(Inches(9.5))), cy=str(int(Inches(0.32))))
    prst_l = etree.SubElement(spPr_l, qn("a:prstGeom"), prst="rect")
    etree.SubElement(prst_l, qn("a:avLst"))
    tx_l = etree.SubElement(left_sp, qn("p:txBody"))
    etree.SubElement(tx_l, qn("a:bodyPr"), wrap="square", lIns="0", rIns="0", tIns="0", bIns="0")
    etree.SubElement(tx_l, qn("a:lstStyle"))
    p_l = etree.SubElement(tx_l, qn("a:p"))
    etree.SubElement(p_l, qn("a:pPr"), algn="l")
    r_l = etree.SubElement(p_l, qn("a:r"))
    rPr_l = etree.SubElement(r_l, qn("a:rPr"), lang="en-US", sz="950", i="1")
    sf_l = etree.SubElement(rPr_l, qn("a:solidFill"))
    etree.SubElement(sf_l, qn("a:srgbClr"), val=palette.ink_3.lstrip("#").upper())
    etree.SubElement(rPr_l, qn("a:latin"), typeface=FONT_DISPLAY)
    etree.SubElement(rPr_l, qn("a:ea"), typeface=FONT_CJK)
    etree.SubElement(rPr_l, qn("a:cs"), typeface=FONT_DISPLAY)
    t_l = etree.SubElement(r_l, qn("a:t"))
    t_l.text = "Chasse_neige  ·  Physics & Mathematics Manuscript Seminar  ·  Set in IM Fell & LXGW WenKai"

    # Right dynamic slide number field inside a p:sp shape on master
    sid = next_shape_id(spTree)
    sp = etree.SubElement(spTree, qn("p:sp"))
    nvSpPr = etree.SubElement(sp, qn("p:nvSpPr"))
    etree.SubElement(nvSpPr, qn("p:cNvPr"), id=str(sid), name="Master Slide Number")
    cNvSpPr = etree.SubElement(nvSpPr, qn("p:cNvSpPr"), txBox="1")
    nvPr = etree.SubElement(nvSpPr, qn("p:nvPr"))
    spPr = etree.SubElement(sp, qn("p:spPr"))
    xfrm = etree.SubElement(spPr, qn("a:xfrm"))
    etree.SubElement(xfrm, qn("a:off"), x=str(int(Inches(SLIDE_W_IN - 2.25))), y=str(int(Inches(6.99))))
    etree.SubElement(xfrm, qn("a:ext"), cx=str(int(Inches(1.60))), cy=str(int(Inches(0.32))))
    prstGeom = etree.SubElement(spPr, qn("a:prstGeom"), prst="rect")
    etree.SubElement(prstGeom, qn("a:avLst"))
    txBody = etree.SubElement(sp, qn("p:txBody"))
    etree.SubElement(txBody, qn("a:bodyPr"), wrap="none", lIns="0", rIns="0", tIns="0", bIns="0")
    etree.SubElement(txBody, qn("a:lstStyle"))
    p = etree.SubElement(txBody, qn("a:p"))
    etree.SubElement(p, qn("a:pPr"), algn="r")

    # Prefix "fol. "
    r1 = etree.SubElement(p, qn("a:r"))
    rPr1 = etree.SubElement(r1, qn("a:rPr"), lang="en-US", sz="950", i="1")
    sf1 = etree.SubElement(rPr1, qn("a:solidFill"))
    etree.SubElement(sf1, qn("a:srgbClr"), val=palette.ink_3.lstrip("#").upper())
    etree.SubElement(rPr1, qn("a:latin"), typeface=FONT_DISPLAY)
    etree.SubElement(rPr1, qn("a:ea"), typeface=FONT_CJK)
    etree.SubElement(rPr1, qn("a:cs"), typeface=FONT_DISPLAY)
    t1 = etree.SubElement(r1, qn("a:t"))
    t1.text = "fol. "

    # Dynamic slide number field
    fld = etree.SubElement(p, qn("a:fld"), id=f"{{{uuid.uuid4()}}}", type="slidenum")
    rPr2 = etree.SubElement(fld, qn("a:rPr"), lang="en-US", sz="950", i="1")
    sf2 = etree.SubElement(rPr2, qn("a:solidFill"))
    etree.SubElement(sf2, qn("a:srgbClr"), val=palette.rubric.lstrip("#").upper())
    etree.SubElement(rPr2, qn("a:latin"), typeface=FONT_DISPLAY)
    etree.SubElement(rPr2, qn("a:ea"), typeface=FONT_CJK)
    etree.SubElement(rPr2, qn("a:cs"), typeface=FONT_DISPLAY)
    etree.SubElement(fld, qn("a:pPr"), algn="r")
    t2 = etree.SubElement(fld, qn("a:t"))
    t2.text = "1"


def clear_slide_placeholders(slide) -> None:
    """Remove inherited layout placeholders from a populated showcase slide so no ghost boxes appear."""
    spTree = slide._element.find(qn("p:cSld")).find(qn("p:spTree"))
    for sp in list(spTree.findall(qn("p:sp"))):
        nvPr = sp.find(qn("p:nvSpPr")).find(qn("p:nvPr"))
        if nvPr.find(qn("p:ph")) is not None:
            spTree.remove(sp)


def configure_master_and_layouts(prs: Presentation, palette: ThemePalette) -> dict[str, object]:
    """Configure 16:9 canvas, theme, master backgrounds/footer, and 11 named layouts."""
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    update_ooxml_theme(prs, palette)

    bg_folio_part = add_image_part(prs, build_parchment_background(palette, cover_variant=False), "jpg", f"parchment_folio_{palette.slug}")
    bg_cover_part = add_image_part(prs, build_parchment_background(palette, cover_variant=True), "jpg", f"parchment_cover_{palette.slug}")

    master = prs.slide_masters[0]
    clear_all_shapes(master.part)
    set_background_image(master.part, prs, bg_folio_part)
    add_master_running_footer(master, palette)

    layout_specs = [
        ("01_Cover_Frontispiece", True, [
            ("Cover Title", "title", None, 0.72, 1.85, 6.9, 1.35, 42, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Cover Subtitle", "subTitle", 1, 0.72, 3.25, 6.7, 1.25, 16, palette.ink_3, FONT_DISPLAY, False, True, "l"),
        ]),
        ("02_Agenda_Ledger", False, [
            ("Agenda Title", "title", None, 0.65, 0.48, 9.6, 0.78, 28, palette.ink, FONT_DISPLAY, False, False, "l"),
        ]),
        ("03_Section_Divider", True, [
            ("Section Title", "title", None, 1.40, 2.75, 10.53, 1.20, 40, palette.ink, FONT_DISPLAY, False, False, "ctr"),
            ("Section Subtitle", "subTitle", 1, 1.90, 4.10, 9.53, 0.90, 17, palette.ink_2, FONT_DISPLAY, False, True, "ctr"),
        ]),
        ("04_Content_Reading", False, [
            ("Reading Title", "title", None, 0.65, 0.48, 12.0, 0.78, 26, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Reading Body", "body", 1, 0.65, 1.55, 7.65, 4.95, 15, palette.ink, FONT_SERIF, False, False, "l"),
            ("Reading Slip Body", "body", 2, 8.65, 1.95, 4.03, 4.30, 13.5, palette.ink_2, FONT_SERIF, False, False, "l"),
        ]),
        ("05_Derivation_Equations", False, [
            ("Derivation Title", "title", None, 0.65, 0.48, 12.0, 0.78, 26, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Derivation Steps", "body", 1, 0.65, 1.55, 8.20, 5.05, 14.5, palette.ink, FONT_SERIF, False, False, "l"),
            ("Assumptions Margin", "body", 2, 9.15, 1.85, 3.53, 4.60, 13, palette.ink_2, FONT_SERIF, False, False, "l"),
        ]),
        ("06_Figure_Plate", False, [
            ("Plate Title", "title", None, 0.65, 0.48, 12.0, 0.78, 26, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Figure Analysis", "body", 1, 8.45, 1.65, 4.23, 4.75, 14, palette.ink, FONT_SERIF, False, False, "l"),
        ]),
        ("07_Two_Column_Compare", False, [
            ("Compare Title", "title", None, 0.65, 0.48, 12.0, 0.78, 26, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Left Column", "body", 1, 0.65, 1.80, 5.75, 4.10, 14, palette.ink, FONT_SERIF, False, False, "l"),
            ("Right Column", "body", 2, 6.93, 1.80, 5.75, 4.10, 14, palette.ink, FONT_SERIF, False, False, "l"),
        ]),
        ("08_Booktabs_Table", False, [
            ("Table Title", "title", None, 0.65, 0.48, 12.0, 0.78, 26, palette.ink, FONT_DISPLAY, False, False, "l"),
        ]),
        ("09_Theorem_Quote", False, [
            ("Theorem Title", "title", None, 0.65, 0.48, 12.0, 0.78, 24, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Statement Body", "body", 1, 1.45, 2.25, 10.43, 3.10, 21, palette.ink, FONT_DISPLAY, False, True, "l"),
        ]),
        ("10_Closing_Colophon", True, [
            ("Closing Title", "title", None, 0.90, 2.15, 6.90, 1.20, 40, palette.ink, FONT_DISPLAY, False, False, "l"),
            ("Closing Lead", "subTitle", 1, 0.90, 3.40, 6.90, 1.10, 16, palette.ink_2, FONT_DISPLAY, False, True, "l"),
        ]),
        ("11_Blank_Parchment", False, [
            ("Freeform Title", "title", None, 0.65, 0.48, 12.0, 0.78, 26, palette.ink, FONT_DISPLAY, False, False, "l"),
        ]),
    ]

    layouts: dict[str, object] = {}
    for idx_layout, (name, hide_master_sp, placeholders) in enumerate(layout_specs):
        layout = master.slide_layouts[idx_layout]
        clear_all_shapes(layout.part)
        cSld = layout._element.find(qn("p:cSld"))
        cSld.set("name", name)

        if hide_master_sp:
            layout._element.set("showMasterSp", "0")
            set_background_image(layout.part, prs, bg_cover_part)
        else:
            if "showMasterSp" in layout._element.attrib:
                del layout._element.attrib["showMasterSp"]
            for old_bg in cSld.findall(qn("p:bg")):
                cSld.remove(old_bg)

        for ph_args in placeholders:
            ph_name, ph_type, ph_idx, l, t, w, h, sz, col, lfont, bld, itl, algn = ph_args
            add_layout_placeholder(layout, ph_name, ph_type, ph_idx, l, t, w, h, sz, col, lfont, FONT_CJK, bld, itl, algn)

        layouts[name] = layout

    return layouts


def add_textbox(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    text: str = "",
    size_pt: float = 14,
    color_hex: str = "#21160E",
    latin_font: str = FONT_SERIF,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.25,
    char_spacing_pt: float | None = None,
):
    box = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    if text:
        for chunk, use_wk in split_font_runs(text):
            r = p.add_run()
            r.text = chunk
            apply_run_fonts(
                r,
                size_pt,
                color_hex,
                FONT_CJK if use_wk else latin_font,
                FONT_CJK,
                bold=bold,
                italic=False if use_wk else italic,
                char_spacing_pt=char_spacing_pt,
            )
    return box


def add_rect(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    fill_hex: str | None = None,
    fill_alpha: float = 1.0,
    line_hex: str | None = None,
    line_pt: float = 1.0,
    line_alpha: float = 1.0,
    dash: str | None = None,
):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    shp.shadow.inherit = False
    if fill_hex is None:
        shp.fill.background()
    else:
        set_solid_fill_alpha(shp.fill, fill_hex, fill_alpha)
    if line_hex is None:
        shp.line.fill.background()
    else:
        set_line_color(shp.line, line_hex, line_pt, line_alpha, dash=dash)
    return shp


def add_rule_h(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    hex_str: str,
    thickness_pt: float = 1.0,
    alpha: float = 1.0,
    dash: str | None = None,
):
    if dash:
        conn = slide.shapes.add_connector(
            MSO_CONNECTOR.STRAIGHT,
            Inches(left_in),
            Inches(top_in),
            Inches(left_in + width_in),
            Inches(top_in),
        )
        conn.shadow.inherit = False
        set_line_color(conn.line, hex_str, thickness_pt, alpha=alpha, dash=dash)
        return conn
    return add_rect(slide, left_in, top_in, width_in, thickness_pt / 72.0, fill_hex=hex_str, fill_alpha=alpha)


def add_rule_v(slide, left_in: float, top_in: float, height_in: float, hex_str: str, thickness_pt: float = 1.0, alpha: float = 1.0):
    return add_rect(slide, left_in, top_in, thickness_pt / 72.0, height_in, fill_hex=hex_str, fill_alpha=alpha)


def add_slide_header(
    slide,
    palette: ThemePalette,
    kicker: str,
    title: str,
    right_tag: str = "",
) -> None:
    """Consistent Chasse_neige top masthead: small-caps kicker, serif title, strong bottom rule."""
    add_textbox(
        slide,
        0.65,
        0.34,
        7.5,
        0.24,
        kicker.upper(),
        size_pt=9.5,
        color_hex=palette.rubric,
        latin_font=FONT_SC,
        char_spacing_pt=1.4,
    )
    if right_tag:
        add_textbox(
            slide,
            8.2,
            0.34,
            4.48,
            0.24,
            right_tag,
            size_pt=10,
            color_hex=palette.ink_3,
            latin_font=FONT_DISPLAY,
            italic=True,
            align=PP_ALIGN.RIGHT,
        )
    add_textbox(
        slide,
        0.65,
        0.58,
        12.03,
        0.58,
        title,
        size_pt=25,
        color_hex=palette.ink,
        latin_font=FONT_DISPLAY,
        line_spacing=1.1,
    )
    add_rule_h(slide, 0.65, 1.24, 12.03, palette.rule_strong_color, thickness_pt=1.2, alpha=palette.rule_strong_alpha)


def add_rich_runs(
    paragraph,
    segments: Iterable[tuple[str, dict]],
    default_size: float,
    default_color: str,
    default_font: str = FONT_SERIF,
) -> None:
    for text, opts in segments:
        base_size = opts.get("size", default_size)
        is_sub = opts.get("sub", False)
        is_sup = opts.get("sup", False)
        baseline_pct = -26000 if is_sub else (30000 if is_sup else opts.get("baseline"))
        run_size = opts.get("size", base_size * 0.72 if (is_sub or is_sup) else default_size)
        base_font = opts.get("font", default_font)
        base_italic = opts.get("italic", False)

        for chunk, use_wk in split_font_runs(text):
            r = paragraph.add_run()
            r.text = chunk
            apply_run_fonts(
                r,
                size_pt=run_size,
                color_hex=opts.get("color", default_color),
                latin_font=FONT_CJK if use_wk else base_font,
                ea_font=opts.get("ea", FONT_CJK),
                bold=opts.get("bold", False),
                italic=False if use_wk else base_italic,
                baseline_pct=baseline_pct,
            )


def add_rich_textbox(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    segments: list[tuple[str, dict]],
    size_pt: float,
    color_hex: str,
    latin_font: str = FONT_SERIF,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.25,
):
    box = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    add_rich_runs(p, segments, size_pt, color_hex, latin_font)
    return box


def add_diamond_bullets(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    items: list[list[tuple[str, dict]]],
    palette: ThemePalette,
    size_pt: float = 14.5,
    accent_hex: str | None = None,
    space_after_pt: float = 10,
    line_spacing: float = 1.32,
) -> None:
    accent = accent_hex or palette.rubric
    box = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    for idx, segments in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after_pt)
        r_mark = p.add_run()
        r_mark.text = "◆  "
        apply_run_fonts(r_mark, size_pt * 0.72, accent, FONT_SERIF)
        add_rich_runs(p, segments, size_pt, palette.ink, FONT_SERIF)


def build_deck(palette: ThemePalette) -> Path:
    prs = Presentation()
    layouts = configure_master_and_layouts(prs, palette)
    score_bytes = build_liszt_score_plate(palette)
    fig_bytes = build_science_figure(palette)

    # ------------------------------------------------------------------
    # Slide 1: 01_Cover_Frontispiece
    # ------------------------------------------------------------------
    s1 = prs.slides.add_slide(layouts["01_Cover_Frontispiece"])
    clear_slide_placeholders(s1)

    add_textbox(
        s1, 0.72, 1.15, 6.8, 0.30,
        "ATELIER OF PHYSICS, MATHEMATICS & MUSICA",
        size_pt=11, color_hex=palette.rubric, latin_font=FONT_SC, char_spacing_pt=1.8,
    )
    add_textbox(
        s1, 0.72, 1.56, 6.8, 1.55,
        "致密双星引力波波形与\n潮汐形变参量限制",
        size_pt=36, color_hex=palette.ink, latin_font=FONT_DISPLAY, line_spacing=1.15,
    )
    add_textbox(
        s1, 0.72, 3.30, 6.7, 0.90,
        "Gravitational Waveform Modeling, Post-Newtonian Phase Evolution,\nand Neutron Star Equation-of-State Inference",
        size_pt=15.5, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True, line_spacing=1.32,
    )
    add_rule_h(s1, 0.72, 4.35, 3.8, palette.rubric, thickness_pt=1.4, alpha=0.85)
    add_textbox(
        s1, 0.72, 4.55, 6.6, 0.42,
        "♩   Franz Liszt · Étude d’exécution transcendante No. 12, “Chasse-neige” in B♭ minor",
        size_pt=12.5, color_hex=palette.ink_2, latin_font=FONT_DISPLAY, italic=True,
    )
    add_rule_h(s1, 0.72, 5.00, 6.2, palette.rule_strong_color, thickness_pt=0.75, dash="sysDash", alpha=palette.rule_strong_alpha)

    # Right score engraving plate (.incipit-plate)
    add_rect(
        s1, 7.72, 2.02, 4.92, 2.48,
        fill_hex=palette.paper_surface, fill_alpha=palette.paper_surface_alpha,
        line_hex=palette.rule_strong_color, line_pt=1.2, line_alpha=palette.rule_strong_alpha,
    )
    s1.shapes.add_picture(io.BytesIO(score_bytes), Inches(7.92), Inches(2.28), width=Inches(4.52))
    add_textbox(
        s1, 7.92, 4.02, 2.5, 0.28,
        "Opening measures · S. 139 No. 12",
        size_pt=10.5, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True,
    )
    add_textbox(
        s1, 10.22, 4.02, 2.22, 0.28,
        "Breitkopf & Härtel, 1852",
        size_pt=10.5, color_hex=palette.prussian, latin_font=FONT_DISPLAY, italic=True, align=PP_ALIGN.RIGHT,
    )

    # Bottom double rule & presenter metadata
    add_rule_h(s1, 0.72, 6.32, 11.92, palette.rule_strong_color, thickness_pt=1.5, alpha=palette.rule_strong_alpha)
    add_rule_h(s1, 0.72, 6.38, 11.92, palette.rule_color, thickness_pt=0.7, alpha=palette.rule_alpha)
    add_textbox(
        s1, 0.72, 6.50, 7.5, 0.36,
        "主讲人：Chasse_neige   ·   致密星物理与引力波天文学组会",
        size_pt=12.5, color_hex=palette.ink_2, latin_font=FONT_SERIF,
    )
    add_textbox(
        s1, 8.5, 6.50, 4.14, 0.36,
        "2026 年 12 月  ·  B♭ minor",
        size_pt=12.5, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True, align=PP_ALIGN.RIGHT,
    )

    # ------------------------------------------------------------------
    # Slide 2: 02_Agenda_Ledger
    # ------------------------------------------------------------------
    s2 = prs.slides.add_slide(layouts["02_Agenda_Ledger"])
    clear_slide_placeholders(s2)
    add_slide_header(s2, palette, "Syllabus & Structure  ·  报告提纲", "Three Volumes · 汇报结构", "I · II · III")

    add_rule_h(s2, 0.65, 1.72, 12.03, palette.rule_strong_color, thickness_pt=1.6, alpha=palette.rule_strong_alpha)
    add_rule_h(s2, 0.65, 6.30, 12.03, palette.rule_strong_color, thickness_pt=1.6, alpha=palette.rule_strong_alpha)

    cols = [
        ("Vol. I", "Physics & Chirp", "物理背景与啁啾信号", palette.rubric,
         "从牛顿四极矩辐射到后牛顿（PN）相位展开，分离质量啁啾与有限尺度潮汐修正项。", "§ 01 — 02"),
        ("Vol. II", "Tidal Deformability", "中子星物态与潮汐参数", palette.prussian,
         "基于 TOV 方程与四极潮汐微扰 k₂，建立约化潮汐参数 Λ̃ 对双星致密度的敏感约束。", "§ 03 — 04"),
        ("Vol. III", "Inference & Data", "参数反演与误差对比", palette.olive,
         "构建 Fisher 信息矩阵与 MCMC 采样对照，评估下一代探测器信噪比及偏差。", "§ 05 — 06"),
    ]
    col_w = 12.03 / 3.0
    for i, (num, en_title, zh_title, accent, desc, tag) in enumerate(cols):
        x = 0.65 + i * col_w
        if i > 0:
            add_rule_v(s2, x, 1.72, 4.58, palette.rule_strong_color, thickness_pt=1.0, alpha=palette.rule_strong_alpha)
        pad_x = x + 0.28
        inner_w = col_w - 0.56
        add_textbox(s2, pad_x, 1.98, 2.0, 0.30, num.upper(), size_pt=12, color_hex=accent, latin_font=FONT_SC, char_spacing_pt=1.2)
        add_textbox(s2, pad_x + inner_w - 1.0, 1.96, 1.0, 0.30, "❖", size_pt=14, color_hex=accent, latin_font=FONT_CJK, align=PP_ALIGN.RIGHT)
        add_textbox(s2, pad_x, 2.38, inner_w, 0.52, en_title, size_pt=23, color_hex=palette.ink, latin_font=FONT_DISPLAY)
        add_textbox(s2, pad_x, 2.90, inner_w, 0.40, zh_title, size_pt=15.5, color_hex=accent, latin_font=FONT_SERIF, bold=True)
        add_textbox(s2, pad_x, 3.48, inner_w, 1.85, desc, size_pt=14, color_hex=palette.ink_2, latin_font=FONT_SERIF, line_spacing=1.42)
        add_rule_h(s2, pad_x, 5.56, inner_w, palette.rule_strong_color, thickness_pt=0.8, dash="sysDash", alpha=palette.rule_strong_alpha)
        add_textbox(s2, pad_x, 5.72, 2.0, 0.34, tag, size_pt=11.5, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True)
        add_textbox(s2, pad_x + inner_w - 1.6, 5.72, 1.6, 0.34, "Proceed →", size_pt=12, color_hex=accent, latin_font=FONT_DISPLAY, italic=True, align=PP_ALIGN.RIGHT)

    # ------------------------------------------------------------------
    # Slide 3: 03_Section_Divider
    # ------------------------------------------------------------------
    s3 = prs.slides.add_slide(layouts["03_Section_Divider"])
    clear_slide_placeholders(s3)

    add_textbox(
        s3, 1.4, 2.05, 10.53, 0.35,
        "PART I   ·   THEORETICAL FRAMEWORK",
        size_pt=13, color_hex=palette.rubric, latin_font=FONT_SC, align=PP_ALIGN.CENTER, char_spacing_pt=2.0,
    )
    add_rule_h(s3, 4.15, 2.58, 2.10, palette.rule_strong_color, thickness_pt=1.0, alpha=palette.rule_strong_alpha)
    add_textbox(s3, 6.25, 2.40, 0.83, 0.36, "❖", size_pt=16, color_hex=palette.rubric, latin_font=FONT_CJK, align=PP_ALIGN.CENTER)
    add_rule_h(s3, 7.08, 2.58, 2.10, palette.rule_strong_color, thickness_pt=1.0, alpha=palette.rule_strong_alpha)

    add_textbox(
        s3, 1.1, 2.95, 11.13, 1.35,
        "旋近相位展开与潮汐形变微扰",
        size_pt=38, color_hex=palette.ink, latin_font=FONT_DISPLAY, align=PP_ALIGN.CENTER, line_spacing=1.18,
    )
    add_textbox(
        s3, 1.6, 4.35, 10.13, 0.90,
        "From Newtonian Quadrupole Inspiral to Finite-Size Tidal Corrections in Binary Neutron Stars",
        size_pt=17, color_hex=palette.ink_2, latin_font=FONT_DISPLAY, italic=True, align=PP_ALIGN.CENTER, line_spacing=1.35,
    )

    # ------------------------------------------------------------------
    # Slide 4: 04_Content_Reading (Reading Folio + Reading Slip Card)
    # ------------------------------------------------------------------
    s4 = prs.slides.add_slide(layouts["04_Content_Reading"])
    clear_slide_placeholders(s4)
    add_slide_header(s4, palette, "Section 1.2  ·  物理机制综述", "主干分析与右栏书签笺要点", "Reading Folio")

    add_diamond_bullets(
        s4, 0.65, 1.56, 7.55, 4.95,
        items=[
            [("啁啾质量主导零阶波形：", {"bold": True, "color": palette.rubric}),
             ("在旋近早期，双星轨道频率随时间单调递增，波形振幅与相位主要由 ", {}),
             ("M", {"italic": True}), ("c", {"sub": True, "italic": True}),
             (" = (", {}), ("m", {"italic": True}), ("1", {"sub": True}), ("m", {"italic": True}), ("2", {"sub": True}),
             (")", {}), ("3/5", {"sup": True}), (" / (", {}),
             ("m", {"italic": True}), ("1", {"sub": True}), (" + ", {}), ("m", {"italic": True}), ("2", {"sub": True}),
             (")", {}), ("1/5", {"sup": True}),
             (" 控制，测量精度可达千分之一量级。", {})],
            [("对称质量比 η 解除个体质量简并：", {"bold": True}),
             ("进入 1PN 与 1.5PN 自旋-轨道耦合阶后，频率演化对 η = ", {}),
             ("m", {"italic": True}), ("1", {"sub": True}), ("m", {"italic": True}), ("2", {"sub": True}),
             (" / ", {}), ("M", {"italic": True}), ("2", {"sup": True}),
             (" 与有效自旋 χ", {}), ("eff", {"sub": True}),
             (" 敏感，从而拆分双星质量比与角动量投影。", {})],
            [("潮汐形变引入 5PN 相位超前：", {"bold": True, "color": palette.prussian}),
             ("中子星在外场潮汐梯度 ", {}), ("E", {"italic": True}), ("ij", {"sub": True, "italic": True}),
             (" 作用下感生四极矩 ", {}), ("Q", {"italic": True}), ("ij", {"sub": True, "italic": True}),
             (" = −λ ", {}), ("E", {"italic": True}), ("ij", {"sub": True, "italic": True}),
             ("，额外耗散轨道能量使并合略微提前，高频率段波形相位显着偏离点粒子极限。", {})],
            [("多信使先验收紧物态方程窗口：", {"bold": True}),
             ("结合 GW170817 与 NICER 质量-半径联合分布，可直接排除极端硬核状态方程。", {})],
        ],
        palette=palette,
        size_pt=14.5,
        space_after_pt=14,
    )

    # Right-hand Reading Slip (书签预览笺)
    add_rect(
        s4, 8.55, 1.56, 4.13, 5.05,
        fill_hex=palette.paper_slip, fill_alpha=0.96,
        line_hex=palette.rule_strong_color, line_pt=1.0, line_alpha=palette.rule_strong_alpha,
    )
    add_rule_h(s4, 8.55, 1.56, 4.13, palette.rubric, thickness_pt=2.6, alpha=1.0)
    add_textbox(s4, 8.82, 1.78, 2.6, 0.30, "❖  Reading Slip · 书签批注", size_pt=12.5, color_hex=palette.rubric, latin_font=FONT_DISPLAY, italic=True)
    # Small badge
    add_rect(s4, 11.45, 1.78, 0.96, 0.27, fill_hex=palette.rubric, fill_alpha=palette.rubric_soft_alpha, line_hex=palette.rubric, line_pt=0.8)
    add_textbox(s4, 11.45, 1.79, 0.96, 0.25, "Key Note", size_pt=9.5, color_hex=palette.rubric, latin_font=FONT_SERIF, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_rule_h(s4, 8.82, 2.18, 3.59, palette.rule_strong_color, thickness_pt=0.9, alpha=palette.rule_strong_alpha)
    add_textbox(s4, 8.82, 2.34, 3.59, 0.28, "ASTROPHYSICS / COMPACT OBJECTS", size_pt=9.5, color_hex=palette.ink_3, latin_font=FONT_SC, char_spacing_pt=0.8)
    add_textbox(s4, 8.82, 2.64, 3.59, 0.65, "约化潮汐形变参量 Λ̃ 与致密度标度律", size_pt=16.5, color_hex=palette.ink, latin_font=FONT_DISPLAY, line_spacing=1.2)
    add_diamond_bullets(
        s4, 8.82, 3.40, 3.59, 2.45,
        items=[
            [("k", {"italic": True, "bold": True}), ("2", {"sub": True, "bold": True}),
             (" 通常落于 0.05 – 0.15 区间，随致密度 ", {}), ("C", {"italic": True}), (" = GM/(Rc", {}), ("2", {"sup": True}), (") 增大单调递减。", {})],
            [("高阶修正：", {"bold": True}), (" 2PN 以上波形模板需校准至数值相对论（NR）并合前 10 圈。", {})],
            [("实用阈值：", {"bold": True}), (" SNR > 30 时 90% 置信上限收紧至 Λ̃ < 720。", {})],
        ],
        palette=palette, size_pt=12.5, accent_hex=palette.prussian, space_after_pt=8, line_spacing=1.28,
    )
    add_rule_h(s4, 8.82, 5.98, 3.59, palette.rule_strong_color, thickness_pt=0.8, alpha=palette.rule_strong_alpha)
    add_textbox(s4, 8.82, 6.12, 3.59, 0.30, "来源：Black Hole & Compact Objects §4.3", size_pt=11, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True)

    # ------------------------------------------------------------------
    # Slide 5: 05_Derivation_Equations
    # ------------------------------------------------------------------
    s5 = prs.slides.add_slide(layouts["05_Derivation_Equations"])
    clear_slide_placeholders(s5)
    add_slide_header(s5, palette, "Section 2.1  ·  解析推导页", "稳相近似（SPA）与潮汐相位修正推导", "Derivation Sheet")

    steps = [
        ("1.", "静力学潮汐响应与 Love 数定义",
         [("Q", {"italic": True}), ("ij", {"sub": True, "italic": True}),
          (" = −λ ", {}), ("E", {"italic": True}), ("ij", {"sub": True, "italic": True}),
          (" ,       Λ ≡ λ / (GM/c", {}), ("2", {"sup": True}), (")", {}), ("5", {"sup": True}),
          (" = (2/3) ", {}), ("k", {"italic": True}), ("2", {"sub": True}),
          (" · (Rc", {}), ("2", {"sup": True}), ("/GM)", {}), ("5", {"sup": True})],
         "(1)"),
        ("2.", "轨道结合能与光度微扰（领头 5PN 项）",
         [("δΨ", {}), ("tidal", {"sub": True, "italic": True}),
          ("(", {}), ("f", {"italic": True}), (") = − (39 / 16) · Λ̃ · (πGM", {}),
          ("tot", {"sub": True, "italic": True}), ("f / c", {}), ("3", {"sup": True}), (")", {}),
          ("5/3", {"sup": True}), (" · (1 / η)", {})],
         "(2)"),
        ("3.", "约化潮汐形变参量加权形式（用于双星参数反演）",
         [("Λ̃ = (16 / 13) [ (", {}),
          ("m", {"italic": True}), ("1", {"sub": True}), (" + 12", {}), ("m", {"italic": True}), ("2", {"sub": True}), (") ", {}),
          ("m", {"italic": True}), ("1", {"sub": True}), ("4", {"sup": True}), (" Λ", {}), ("1", {"sub": True}),
          (" + (", {}), ("m", {"italic": True}), ("2", {"sub": True}), (" + 12", {}), ("m", {"italic": True}), ("1", {"sub": True}), (") ", {}),
          ("m", {"italic": True}), ("2", {"sub": True}), ("4", {"sup": True}), (" Λ", {}), ("2", {"sub": True}),
          (" ] / (", {}), ("m", {"italic": True}), ("1", {"sub": True}), (" + ", {}), ("m", {"italic": True}), ("2", {"sub": True}), (")", {}), ("5", {"sup": True})],
         "(3)"),
    ]
    y_cursor = 1.54
    for num, label, eq_runs, eq_tag in steps:
        add_textbox(s5, 0.65, y_cursor, 0.45, 0.36, num, size_pt=16, color_hex=palette.rubric, latin_font=FONT_DISPLAY, bold=True)
        add_textbox(s5, 1.05, y_cursor + 0.02, 7.6, 0.34, label, size_pt=14.5, color_hex=palette.ink, latin_font=FONT_SERIF, bold=True)
        # Equation band
        add_rect(
            s5, 1.05, y_cursor + 0.42, 7.65, 0.92,
            fill_hex=palette.paper_surface, fill_alpha=palette.paper_surface_alpha,
            line_hex=palette.rule_color, line_pt=0.8, line_alpha=palette.rule_alpha,
        )
        add_rule_v(s5, 1.05, y_cursor + 0.42, 0.92, palette.rubric, thickness_pt=2.0, alpha=0.85)
        add_rich_textbox(
            s5, 1.24, y_cursor + 0.44, 6.65, 0.88,
            eq_runs, size_pt=15, color_hex=palette.ink, latin_font=FONT_SERIF,
            align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
        )
        add_textbox(
            s5, 7.98, y_cursor + 0.44, 0.60, 0.88,
            eq_tag, size_pt=12.5, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True,
            align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
        )
        y_cursor += 1.66

    # Right sidebar: .custom-block.tip style (Prussian accent)
    add_rect(
        s5, 9.05, 1.54, 3.63, 4.98,
        fill_hex=palette.prussian, fill_alpha=palette.prussian_soft_alpha,
        line_hex=palette.rule_color, line_pt=0.75, line_alpha=palette.rule_alpha,
    )
    add_rule_v(s5, 9.05, 1.54, 4.98, palette.prussian, thickness_pt=2.6, alpha=1.0)
    add_textbox(s5, 9.32, 1.76, 3.15, 0.36, "Notation & Validity Limits", size_pt=16, color_hex=palette.prussian, latin_font=FONT_DISPLAY, italic=True)
    add_diamond_bullets(
        s5, 9.32, 2.26, 3.15, 4.05,
        items=[
            [("绝热近似成立条件：", {"bold": True}), (" 轨道频率远低于星体基频 f-mode，即 ", {}), ("f", {"italic": True}), ("GW", {"sub": True}), (" ≪ 1.5 kHz。", {})],
            [("可嵌入原生公式：", {"bold": True}), (" 选中上方公式条，在 PowerPoint 中按 ", {}), ("Ctrl + =", {"font": FONT_MONO, "size": 11}), (" 即可插入原生 LaTeX/OMML 数学公式。", {})],
            [("等质量极限：", {"bold": True}), (" 当 ", {}), ("m", {"italic": True}), ("1", {"sub": True}), (" = ", {}), ("m", {"italic": True}), ("2", {"sub": True}), (" 且 Λ", {}), ("1", {"sub": True}), (" = Λ", {}), ("2", {"sub": True}), (" 时，Λ̃ 退化为单星无量纲值 Λ。", {})],
        ],
        palette=palette, size_pt=12.8, accent_hex=palette.prussian, space_after_pt=11, line_spacing=1.32,
    )

    # ------------------------------------------------------------------
    # Slide 6: 06_Figure_Plate
    # ------------------------------------------------------------------
    s6 = prs.slides.add_slide(layouts["06_Figure_Plate"])
    clear_slide_placeholders(s6)
    add_slide_header(s6, palette, "Section 3.1  ·  图版与数据对照", "双星旋近波形与后牛顿相位演进", "Figure Plate")

    # Left double-bordered plate mimicking .vp-doc img
    add_rect(
        s6, 0.65, 1.52, 7.65, 4.78,
        fill_hex=palette.paper_surface, fill_alpha=palette.paper_surface_alpha,
        line_hex=palette.rule_strong_color, line_pt=2.2, line_alpha=palette.rule_strong_alpha,
    )
    add_rect(
        s6, 0.72, 1.59, 7.51, 4.64,
        fill_hex=None,
        line_hex=palette.rule_color, line_pt=0.75, line_alpha=palette.rule_alpha,
    )
    s6.shapes.add_picture(io.BytesIO(fig_bytes), Inches(0.84), Inches(1.68), width=Inches(7.27))

    add_rich_textbox(
        s6, 0.65, 6.40, 7.65, 0.34,
        [("Fig. 1 — Simulated quadrupole waveform amplitude and (", {"italic": True}),
         ("Mω", {"italic": True}), (")", {"italic": True}), ("2/3", {"sup": True, "italic": True}),
         (" chirp evolution for BNS inspiral.", {"italic": True})],
        size_pt=11.5, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, align=PP_ALIGN.CENTER,
    )

    # Right analysis panel
    add_textbox(s6, 8.62, 1.54, 4.06, 0.36, "Key Quantitative Findings", size_pt=17, color_hex=palette.rubric, latin_font=FONT_DISPLAY, italic=True)
    add_rule_h(s6, 8.62, 1.96, 4.06, palette.rule_strong_color, thickness_pt=1.0, alpha=palette.rule_strong_alpha)
    add_diamond_bullets(
        s6, 8.62, 2.15, 4.06, 2.75,
        items=[
            [("高频相位分离显着：", {"bold": True}), (" 距并合最后 200M 内，Λ̃ = 400 引入的相位超前超过 1.4 rad。", {})],
            [("振幅包络一致：", {"bold": True}), (" 潮汐效应在旋近阶段仅改变相位，几乎不影响四极振幅包络。", {})],
            [("截断灵敏度：", {"bold": True}), (" 将截止频率从 1 kHz 提至接触频率可将 σ", {}), ("Λ", {"sub": True}), (" 压缩约 28%。", {})],
        ],
        palette=palette, size_pt=13, space_after_pt=10,
    )

    # Bottom metric summary slip on right column
    add_rect(
        s6, 8.62, 5.05, 4.06, 1.40,
        fill_hex=palette.rubric, fill_alpha=palette.rubric_soft_alpha,
        line_hex=None,
    )
    add_rule_v(s6, 8.62, 5.05, 1.40, palette.rubric, thickness_pt=2.5)
    add_textbox(s6, 8.85, 5.18, 3.65, 0.28, "BENCHMARK PRECISION (O4-LIKE)", size_pt=10, color_hex=palette.rubric, latin_font=FONT_SC, char_spacing_pt=0.9)
    add_rich_textbox(
        s6, 8.85, 5.52, 3.72, 0.72,
        [("Δ", {"bold": True}), ("M", {"italic": True, "bold": True}), ("c", {"sub": True, "bold": True}),
         (" / ", {"bold": True}), ("M", {"italic": True, "bold": True}), ("c", {"sub": True, "bold": True}),
         (" ≈ 0.08%   |   ΔΛ̃ ≤ 180 (ρ = 32)", {"bold": True})],
        size_pt=14.5, color_hex=palette.ink, latin_font=FONT_DISPLAY,
    )

    # ------------------------------------------------------------------
    # Slide 7: 07_Two_Column_Compare
    # ------------------------------------------------------------------
    s7 = prs.slides.add_slide(layouts["07_Two_Column_Compare"])
    clear_slide_placeholders(s7)
    add_slide_header(s7, palette, "Section 4.1  ·  双栏对比", "双黑洞（BBH）与双中子星（BNS）信号特征对比", "Comparative Ledger")

    panels = [
        (0.65, "Case I · Binary Black Holes (BBH)", "真空广义相对论双黑洞并合", palette.rubric, palette.rubric_soft_alpha,
         [
             [("无物质潮汐形变：", {"bold": True}), (" 无毛定理保证静态潮汐 Love 数严格满足 ", {}), ("k", {"italic": True}), ("2", {"sub": True}), (" = 0，因此 Λ̃ = 0。", {})],
             [("高频铃宕（Ringdown）：", {"bold": True}), (" 并合后快速弛豫至 Kerr 准正规模态，无并合后辐射余波。", {})],
             [("系统学主要来源：", {"bold": True}), (" 自旋进动（χ", {}), ("p", {"sub": True, "italic": True}), ("）与高阶谐波倾角简并。", {})],
         ]),
        (6.85, "Case II · Binary Neutron Stars (BNS)", "致密核物质与电磁对应体事件", palette.prussian, palette.prussian_soft_alpha,
         [
             [("有限尺度潮汐响应：", {"bold": True}), (" 由核物质状态方程决定 Λ̃ ∈ [100, 800]，高阶旋近段相位贡献突出。", {})],
             [("长程在带信号：", {"bold": True}), (" 低质量导致旋近持续数十秒，累积上千个波周期供积分。", {})],
             [("并合后千新星与短暴：", {"bold": True}), (" 产生电磁对应体，提供独立红移测量打破距离-倾角简并。", {})],
         ]),
    ]
    for x, head_en, head_zh, accent, soft_a, bullets in panels:
        add_rect(
            s7, x, 1.54, 5.83, 4.05,
            fill_hex=palette.paper_surface, fill_alpha=palette.paper_surface_alpha,
            line_hex=palette.rule_strong_color, line_pt=1.0, line_alpha=palette.rule_strong_alpha,
        )
        add_rule_h(s7, x, 1.54, 5.83, accent, thickness_pt=2.5)
        add_rect(s7, x + 0.01, 1.58, 5.81, 0.88, fill_hex=accent, fill_alpha=soft_a * 0.85)
        add_textbox(s7, x + 0.25, 1.66, 5.33, 0.34, head_en, size_pt=16, color_hex=accent, latin_font=FONT_DISPLAY, italic=True)
        add_textbox(s7, x + 0.25, 2.02, 5.33, 0.36, head_zh, size_pt=14, color_hex=palette.ink, latin_font=FONT_SERIF, bold=True)
        add_rule_h(s7, x + 0.25, 2.50, 5.33, palette.rule_color, thickness_pt=0.8, alpha=palette.rule_alpha)
        add_diamond_bullets(s7, x + 0.25, 2.72, 5.33, 2.70, bullets, palette, size_pt=13.5, accent_hex=accent, space_after_pt=12)

    # Bottom synthesis strip
    add_rect(s7, 0.65, 5.80, 12.03, 0.78, fill_hex=palette.paper_slip, fill_alpha=0.92, line_hex=palette.rule_color, line_pt=0.8, line_alpha=palette.rule_alpha)
    add_rule_v(s7, 0.65, 5.80, 0.78, palette.olive, thickness_pt=2.5)
    add_textbox(
        s7, 0.90, 5.86, 11.55, 0.66,
        "综合结论：BNS 较长的在带时间赋予极高的啁啾质量精度，而高频率处的相位截断偏移则直接映射致密星半径与核物质压力。",
        size_pt=13.5, color_hex=palette.ink, latin_font=FONT_SERIF, anchor=MSO_ANCHOR.MIDDLE,
    )

    # ------------------------------------------------------------------
    # Slide 8: 08_Booktabs_Table
    # ------------------------------------------------------------------
    s8 = prs.slides.add_slide(layouts["08_Booktabs_Table"])
    clear_slide_placeholders(s8)
    add_slide_header(s8, palette, "Section 4.2  ·  学术三线表", "代表性中子星物态方程与 GW170817 限制对照", "Booktabs Table")

    rows_data = [
        [("EoS 模型", {}),
         [("最大质量 ", {}), ("M", {"italic": True}), ("max", {"sub": True}), (" [M", {}), ("☉", {}), ("]", {})],
         [("1.4 M", {}), ("☉", {}), (" 半径 ", {}), ("R", {"italic": True}), ("1.4", {"sub": True}), (" [km]", {})],
         [("约化潮汐 Λ", {}), ("1.4", {"sub": True})],
         ("对称能斜率 L [MeV]", {}),
         ("GW170817 一致性", {})],
        ["APR4", "2.19", "11.34", "262", "57.6", "一致（核心参考）"],
        ["SLy4", "2.05", "11.71", "310", "45.9", "一致"],
        ["DD2", "2.42", "13.21", "680", "55.0", "边缘受限（偏硬）"],
        ["MPA1", "2.46", "12.47", "487", "62.1", "一致"],
        ["MS1b", "2.78", "14.52", "1240", "79.0", "已排除（Λ̃ > 720）"],
    ]

    tbl_left, tbl_top, tbl_w, tbl_h = 0.65, 1.68, 12.03, 3.85
    tbl_shape = s8.shapes.add_table(len(rows_data), 6, Inches(tbl_left), Inches(tbl_top), Inches(tbl_w), Inches(tbl_h))
    tbl = tbl_shape.table
    col_widths = [1.28, 2.25, 2.38, 1.72, 2.25, 2.15]
    for c_idx, cw in enumerate(col_widths):
        tbl.columns[c_idx].width = Inches(cw)

    # Strip default PowerPoint table shading styles and apply transparent booktabs rules
    tblPr = tbl._tbl.tblPr
    for style_id in tblPr.findall(qn("a:tableStyleId")):
        tblPr.remove(style_id)

    ink_hex_up = palette.ink.lstrip("#").upper()
    ink2_hex_up = palette.ink_2.lstrip("#").upper()
    rule_hex_up = palette.ink_3.lstrip("#").upper()

    def set_cell_border(tcPr, side: str, width_pt: float | None, color_up: str, dashed: bool = False) -> None:
        tag = qn(f"a:ln{side}")
        for old in tcPr.findall(tag):
            tcPr.remove(old)
        ln = etree.SubElement(tcPr, tag, w=str(int(round((width_pt or 0.5) * 12700))))
        if width_pt is None:
            etree.SubElement(ln, qn("a:noFill"))
        else:
            sf = etree.SubElement(ln, qn("a:solidFill"))
            srgb = etree.SubElement(sf, qn("a:srgbClr"), val=color_up)
            if dashed:
                etree.SubElement(srgb, qn("a:alpha"), val="38000")
                etree.SubElement(ln, qn("a:prstDash"), val="dash")
            else:
                etree.SubElement(ln, qn("a:prstDash"), val="solid")

    for r_idx, row_vals in enumerate(rows_data):
        is_hdr = r_idx == 0
        is_last = r_idx == len(rows_data) - 1
        tbl.rows[r_idx].height = Inches(0.64 if is_hdr else 0.56)
        for c_idx, val in enumerate(row_vals):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.background()
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.06)
            cell.margin_bottom = Inches(0.06)

            tcPr = cell._tc.get_or_add_tcPr()
            set_cell_border(tcPr, "L", None, ink_hex_up)
            set_cell_border(tcPr, "R", None, ink_hex_up)
            if is_hdr:
                set_cell_border(tcPr, "T", 1.8, ink_hex_up)
                set_cell_border(tcPr, "B", 1.0, ink2_hex_up)
            elif is_last:
                set_cell_border(tcPr, "T", 0.6, rule_hex_up, dashed=True)
                set_cell_border(tcPr, "B", 1.8, ink_hex_up)
            else:
                set_cell_border(tcPr, "T", 0.6, rule_hex_up, dashed=True)
                set_cell_border(tcPr, "B", None, ink_hex_up)

            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c_idx in (0, 5) else PP_ALIGN.CENTER
            text_color = palette.ink if is_hdr else (palette.rubric if (is_last and c_idx == 5) else palette.ink_2)
            if isinstance(val, list):
                hdr_segs = [(s, {**o, "bold": is_hdr}) for s, o in val]
                add_rich_runs(p, hdr_segs, 13, text_color, FONT_SERIF)
            elif isinstance(val, tuple):
                add_rich_runs(p, [(val[0], {**val[1], "bold": is_hdr})], 13, text_color, FONT_SERIF)
            else:
                add_rich_runs(p, [(val, {"bold": is_hdr or c_idx == 0})], 13, text_color, FONT_SERIF)

    # Table footnote & highlight callout
    add_textbox(
        s8, 0.65, 5.72, 12.03, 0.85,
        "注：表中参考物态数值按 1.4 M☉ 典型冷催化中子星求解 TOV 及潮汐微扰方程得到；GW170817（低自旋先验）90% 上限 Λ̃ < 720 显着倾向半径小于 13 km 的中等偏软状态方程。",
        size_pt=13, color_hex=palette.ink_2, latin_font=FONT_SERIF, line_spacing=1.36,
    )

    # ------------------------------------------------------------------
    # Slide 9: 09_Theorem_Quote
    # ------------------------------------------------------------------
    s9 = prs.slides.add_slide(layouts["09_Theorem_Quote"])
    clear_slide_placeholders(s9)
    add_slide_header(s9, palette, "Section 5  ·  定理与关键结论", "主要定理 / 核心结论强调版式", "Theorem & Conclusion")

    add_rect(
        s9, 0.95, 1.82, 11.43, 4.18,
        fill_hex=palette.rubric, fill_alpha=palette.rubric_soft_alpha,
        line_hex=None,
    )
    add_rule_v(s9, 0.95, 1.82, 4.18, palette.rubric, thickness_pt=3.0)
    add_textbox(s9, 1.30, 1.88, 1.1, 1.2, "“", size_pt=76, color_hex=palette.rubric, latin_font=FONT_DISPLAY)

    add_textbox(
        s9, 2.25, 2.22, 9.55, 2.35,
        "In the adiabatic inspiral regime, the tidal Love number k₂ enters the gravitational-wave phasing first at 5PN order through a single mass-weighted parameter Λ̃, cleanly separating strong-field equation-of-state physics from the point-particle chirp.\n在绝热旋近区间，潮汐形变通过单一加权参量 Λ̃ 于 5PN 阶进入引力波相位，从而将致密核物质物态约束与点粒子啁啾演化解耦。",
        size_pt=17.5, color_hex=palette.ink, latin_font=FONT_DISPLAY, italic=True, line_spacing=1.38,
    )
    add_rule_h(s9, 2.25, 4.86, 5.2, palette.rule_strong_color, thickness_pt=0.9, alpha=palette.rule_strong_alpha)
    add_textbox(
        s9, 2.25, 5.02, 9.55, 0.42,
        "FLANAGAN & HINDERER (2008)  ·  PHYS. REV. D 77, 021502(R)  ·  EQUATION §2.4",
        size_pt=11, color_hex=palette.ink_3, latin_font=FONT_SC, char_spacing_pt=1.2,
    )

    # ------------------------------------------------------------------
    # Slide 10: 10_Closing_Colophon
    # ------------------------------------------------------------------
    s10 = prs.slides.add_slide(layouts["10_Closing_Colophon"])
    clear_slide_placeholders(s10)

    add_textbox(
        s10, 0.85, 1.65, 6.8, 0.32,
        "END OF FOLIO  ·  感谢聆听，请多指正",
        size_pt=11.5, color_hex=palette.rubric, latin_font=FONT_SC, char_spacing_pt=1.6,
    )
    add_textbox(
        s10, 0.85, 2.05, 6.8, 1.25,
        "Thank You ·\nQuestions & Discussion",
        size_pt=34, color_hex=palette.ink, latin_font=FONT_DISPLAY, line_spacing=1.12,
    )
    add_textbox(
        s10, 0.85, 3.35, 6.8, 0.90,
        "欢迎就双星波形模型、数值求解细节及物态参数限制交流讨论。",
        size_pt=17, color_hex=palette.ink_2, latin_font=FONT_SERIF, italic=True,
    )
    add_rule_h(s10, 0.85, 4.35, 6.2, palette.rule_strong_color, thickness_pt=1.2, alpha=palette.rule_strong_alpha)

    add_textbox(
        s10, 0.85, 4.58, 6.8, 1.15,
        "Notebook Archive:   https://12chasse-neige.github.io/notes/\nRepository:              github.com/12chasse-neige/notes\nColophon:               Set in IM Fell English, IM Fell DW Pica & LXGW WenKai GB Screen",
        size_pt=12.5, color_hex=palette.ink_3, latin_font=FONT_SERIF, line_spacing=1.5,
    )

    # Decorative right score plate on closing slide
    add_rect(
        s10, 8.05, 2.25, 4.55, 2.30,
        fill_hex=palette.paper_surface, fill_alpha=palette.paper_surface_alpha,
        line_hex=palette.rule_strong_color, line_pt=1.0, line_alpha=palette.rule_strong_alpha,
    )
    s10.shapes.add_picture(io.BytesIO(score_bytes), Inches(8.22), Inches(2.48), width=Inches(4.20))
    add_textbox(
        s10, 8.22, 4.10, 4.20, 0.28,
        "B♭ minor · Finis",
        size_pt=11, color_hex=palette.ink_3, latin_font=FONT_DISPLAY, italic=True, align=PP_ALIGN.CENTER,
    )

    out_path = ROOT_DIR / palette.output_filename
    prs.save(out_path)
    return out_path


def main() -> None:
    for pal in (DAY_PALETTE, DARK_PALETTE):
        out = build_deck(pal)
        print(f"Generated {out} ({out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
