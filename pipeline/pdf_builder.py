"""Lightweight 16:9 illustrated PDF builder for Limitless PH guides and NotebookLM sources.

Produces compact, dark-theme widescreen PDFs combining selectable vector text with
aspect-preserved embedded screenshots and brand header graphics using Pillow + stdlib zlib.
"""

from __future__ import annotations

import io
import textwrap
import zlib
from pathlib import Path
from typing import Sequence

from PIL import Image

PAGE_W = 960  # 16:9 landscape points (13.33 in x 7.5 in at 72 pt/in)
PAGE_H = 540

_BG_RGB = (0.024, 0.039, 0.090)       # #060A17 dark navy
_CARD_RGB = (0.067, 0.098, 0.176)     # #11192D panel fill
_BORDER_RGB = (0.176, 0.239, 0.357)   # #2D3D5B subtle border
_GOLD_RGB = (0.831, 0.686, 0.216)     # #D4AF37 gold accent
_CYAN_RGB = (0.000, 0.616, 0.863)     # #009DDC Limitless cyan accent
_WHITE_RGB = (0.961, 0.969, 0.980)
_MUTED_RGB = (0.686, 0.745, 0.831)


def _pdf_safe_text(text: str) -> str:
    """Transliterate common Unicode punctuation to WinAnsi-safe ASCII and escape PDF parens."""
    replacements = {
        "\u2014": "--",
        "\u2013": "-",
        "\u2022": "*",
        "\u2192": "->",
        "\u2265": ">=",
        "\u2264": "<=",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u00b7": "*",
        "\xa0": " ",
    }
    clean = text
    for src, dst in replacements.items():
        clean = clean.replace(src, dst)
    ascii_safe = clean.encode("latin-1", errors="replace").decode("latin-1")
    return ascii_safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _draw_text(
    cmds: list[str],
    x: float,
    y: float,
    text: str,
    size: float = 11.0,
    bold: bool = False,
    color: tuple[float, float, float] = _WHITE_RGB,
) -> None:
    font = "/F2" if bold else "/F1"
    r, g, b = color
    cmds.append(f"BT {font} {size:.1f} Tf {r:.3f} {g:.3f} {b:.3f} rg {x:.1f} {y:.1f} Td ({_pdf_safe_text(text)}) Tj ET")


def _draw_rect(
    cmds: list[str],
    x: float,
    y: float,
    w: float,
    h: float,
    fill: tuple[float, float, float] | None = None,
    stroke: tuple[float, float, float] | None = None,
    line_width: float = 1.0,
) -> None:
    if fill and stroke:
        fr, fg, fb = fill
        sr, sg, sb = stroke
        cmds.append(f"q {line_width:.1f} w {fr:.3f} {fg:.3f} {fb:.3f} rg {sr:.3f} {sg:.3f} {sb:.3f} RG {x:.1f} {y:.1f} {w:.1f} {h:.1f} re B Q")
    elif fill:
        fr, fg, fb = fill
        cmds.append(f"q {fr:.3f} {fg:.3f} {fb:.3f} rg {x:.1f} {y:.1f} {w:.1f} {h:.1f} re f Q")
    elif stroke:
        sr, sg, sb = stroke
        cmds.append(f"q {line_width:.1f} w {sr:.3f} {sg:.3f} {sb:.3f} RG {x:.1f} {y:.1f} {w:.1f} {h:.1f} re S Q")


def _wrap_lines(text: str, max_chars: int) -> list[str]:
    out: list[str] = []
    for paragraph in str(text).splitlines():
        clean = paragraph.strip()
        if not clean:
            out.append("")
            continue
        out.extend(textwrap.wrap(clean, width=max_chars, break_long_words=True) or [""])
    return out


class WidescreenPdfDeck:
    """Builds a multi-page 16:9 illustrated dark-theme PDF document."""

    def __init__(self, title: str, logo_path: Path | None = None) -> None:
        self.title = title
        self._images: list[tuple[bytes, int, int]] = []  # (jpeg_bytes, px_w, px_h)
        self._logo_idx: int | None = None
        self._pages: list[list[str]] = []
        if logo_path and logo_path.is_file():
            self._logo_idx = self._register_image(logo_path, max_w=420, max_h=140, bg_hex=(17, 25, 45))

    def _register_image(
        self,
        path: Path,
        max_w: int = 1280,
        max_h: int = 720,
        bg_hex: tuple[int, int, int] = (17, 25, 45),
    ) -> int:
        with Image.open(path) as im:
            if im.mode in ("RGBA", "LA", "P"):
                rgba = im.convert("RGBA")
                canvas = Image.new("RGB", rgba.size, bg_hex)
                canvas.paste(rgba, mask=rgba.split()[-1])
                rgb = canvas
            else:
                rgb = im.convert("RGB")
            rgb.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            rgb.save(buf, format="JPEG", quality=86, optimize=True)
            idx = len(self._images)
            self._images.append((buf.getvalue(), rgb.width, rgb.height))
            return idx

    def _new_page(self, section_tag: str, page_num_hint: int | None = None) -> list[str]:
        cmds: list[str] = []
        _draw_rect(cmds, 0, 0, PAGE_W, PAGE_H, fill=_BG_RGB)
        # Top accent stripe & header bar
        _draw_rect(cmds, 0, PAGE_H - 4, PAGE_W, 4, fill=_GOLD_RGB)
        _draw_rect(cmds, 0, PAGE_H - 54, PAGE_W, 50, fill=_CARD_RGB)
        if self._logo_idx is not None:
            _, lw, lh = self._images[self._logo_idx]
            scale = min(130.0 / lw, 34.0 / lh)
            dw, dh = lw * scale, lh * scale
            cmds.append(f"q {dw:.2f} 0 0 {dh:.2f} 26 {PAGE_H - 46:.2f} cm /Im{self._logo_idx} Do Q")
            _draw_text(cmds, 174, PAGE_H - 34, section_tag, size=11.5, bold=True, color=_CYAN_RGB)
        else:
            _draw_text(cmds, 28, PAGE_H - 34, f"LIMITLESS PH  |  {section_tag}", size=12.0, bold=True, color=_GOLD_RGB)

        footer_page = f"Page {page_num_hint or (len(self._pages) + 1)}"
        _draw_text(cmds, 28, 16, f"Limitless PH Trading Tools  --  Verified Documentation & Tutorial Source", size=8.5, color=_MUTED_RGB)
        _draw_text(cmds, PAGE_W - 76, 16, footer_page, size=8.5, bold=True, color=_MUTED_RGB)
        return cmds

    def add_title_slide(
        self,
        subtitle: str,
        badges: Sequence[str],
        overview: str,
        metadata_rows: Sequence[tuple[str, str]],
    ) -> None:
        cmds = self._new_page("TOOL OVERVIEW & QUICK REFERENCE")
        title_lines = _wrap_lines(self.title, 46)[:2]
        y = PAGE_H - 102
        for line in title_lines:
            _draw_text(cmds, 36, y, line, size=24, bold=True, color=_WHITE_RGB)
            y -= 30

        sub_lines = _wrap_lines(subtitle, 84)[:2]
        for line in sub_lines:
            _draw_text(cmds, 36, y, line, size=12.5, bold=True, color=_GOLD_RGB)
            y -= 18

        # Pill badges row
        bx = 36.0
        by = y - 16
        for badge in badges[:4]:
            bw = max(90.0, len(badge) * 6.4 + 22)
            _draw_rect(cmds, bx, by, bw, 22, fill=_CARD_RGB, stroke=_CYAN_RGB)
            _draw_text(cmds, bx + 10, by + 7, badge, size=9.5, bold=True, color=_CYAN_RGB)
            bx += bw + 10

        # Left overview card
        card_top = by - 22
        card_h = card_top - 48
        _draw_rect(cmds, 36, 48, 520, card_h, fill=_CARD_RGB, stroke=_BORDER_RGB)
        _draw_text(cmds, 54, card_top - 24, "What This Tool Does (Beginner Summary)", size=13, bold=True, color=_GOLD_RGB)
        ty = card_top - 48
        for line in _wrap_lines(overview, 68)[:10]:
            _draw_text(cmds, 54, ty, line, size=10.5, color=_WHITE_RGB)
            ty -= 17

        # Right metadata facts card
        _draw_rect(cmds, 574, 48, 350, card_h, fill=_CARD_RGB, stroke=_BORDER_RGB)
        _draw_text(cmds, 592, card_top - 24, "Verified Source Facts", size=13, bold=True, color=_CYAN_RGB)
        ry = card_top - 48
        for label, val in metadata_rows[:6]:
            _draw_text(cmds, 592, ry, label.upper(), size=8.5, bold=True, color=_GOLD_RGB)
            ry -= 13
            for vline in _wrap_lines(val, 44)[:2]:
                _draw_text(cmds, 592, ry, vline, size=10.0, color=_WHITE_RGB)
                ry -= 14
            ry -= 6

        self._pages.append(cmds)

    def add_screenshot_slide(self, heading: str, image_path: Path, caption: str, bullets: Sequence[str]) -> None:
        cmds = self._new_page("VISUAL WALKTHROUGH & CHART ANATOMY")
        _draw_text(cmds, 32, PAGE_H - 82, heading, size=16.5, bold=True, color=_WHITE_RGB)

        # Left large image frame (580 x 355)
        box_x, box_y, box_w, box_h = 32.0, 96.0, 580.0, 352.0
        _draw_rect(cmds, box_x, box_y, box_w, box_h, fill=(0.015, 0.025, 0.055), stroke=_BORDER_RGB)
        if image_path.is_file():
            img_idx = self._register_image(image_path, max_w=1200, max_h=750)
            _, pw, ph = self._images[img_idx]
            scale = min((box_w - 8) / pw, (box_h - 8) / ph)
            dw, dh = pw * scale, ph * scale
            ix = box_x + (box_w - dw) / 2.0
            iy = box_y + (box_h - dh) / 2.0
            cmds.append(f"q {dw:.2f} 0 0 {dh:.2f} {ix:.2f} {iy:.2f} cm /Im{img_idx} Do Q")

        # Caption under screenshot
        cap_y = 74.0
        for line in _wrap_lines(caption, 92)[:2]:
            _draw_text(cmds, 34, cap_y, line, size=9.5, color=_MUTED_RGB)
            cap_y -= 13

        # Right coaching notes card
        _draw_rect(cmds, 628, 96, 300, 352, fill=_CARD_RGB, stroke=_BORDER_RGB)
        _draw_text(cmds, 644, 424, "How To Read This Screen", size=12.5, bold=True, color=_GOLD_RGB)
        by = 398.0
        for bullet in bullets[:6]:
            for idx, line in enumerate(_wrap_lines(bullet, 38)[:3]):
                prefix = "* " if idx == 0 else "  "
                _draw_text(cmds, 644, by, prefix + line, size=9.8, color=_WHITE_RGB)
                by -= 14
            by -= 8
            if by < 110:
                break

        self._pages.append(cmds)

    def add_bullet_slide(
        self,
        tag: str,
        heading: str,
        left_title: str,
        left_bullets: Sequence[str],
        right_title: str,
        right_bullets: Sequence[str],
    ) -> None:
        cmds = self._new_page(tag)
        _draw_text(cmds, 32, PAGE_H - 82, heading, size=17, bold=True, color=_WHITE_RGB)

        # Two equal side-by-side cards
        for col_x, col_title, accent, items in (
            (32.0, left_title, _GOLD_RGB, left_bullets),
            (492.0, right_title, _CYAN_RGB, right_bullets),
        ):
            _draw_rect(cmds, col_x, 46, 436, 396, fill=_CARD_RGB, stroke=_BORDER_RGB)
            _draw_text(cmds, col_x + 18, 418, col_title, size=13, bold=True, color=accent)
            cy = 390.0
            for item in items:
                wrapped = _wrap_lines(item, 56)[:3]
                if cy - len(wrapped) * 14 < 58:
                    break
                for idx, line in enumerate(wrapped):
                    prefix = "* " if idx == 0 else "  "
                    _draw_text(cmds, col_x + 18, cy, prefix + line, size=10.0, color=_WHITE_RGB)
                    cy -= 14
                cy -= 7

        self._pages.append(cmds)

    def add_table_slide(
        self,
        tag: str,
        heading: str,
        headers: Sequence[str],
        rows: Sequence[Sequence[str]],
        note: str = "",
    ) -> None:
        cmds = self._new_page(tag)
        _draw_text(cmds, 32, PAGE_H - 82, heading, size=16.5, bold=True, color=_WHITE_RGB)
        _draw_rect(cmds, 32, 72, 896, 372, fill=_CARD_RGB, stroke=_BORDER_RGB)

        col_x = [46.0, 265.0, 390.0, 565.0]
        col_limits = [30, 16, 22, 52]
        # Header band
        _draw_rect(cmds, 32, 412, 896, 32, fill=(0.098, 0.149, 0.271))
        for cx, h in zip(col_x, headers):
            _draw_text(cmds, cx, 423, h, size=10.5, bold=True, color=_GOLD_RGB)

        ry = 392.0
        for row in rows[:14]:
            for cx, limit, val in zip(col_x, col_limits, row):
                txt = str(val)
                if len(txt) > limit:
                    txt = txt[: limit - 3] + "..."
                _draw_text(cmds, cx, ry, txt, size=9.5, color=_WHITE_RGB)
            ry -= 22.0
            if ry < 85:
                break

        if note:
            _draw_text(cmds, 34, 48, note[:125], size=9.5, color=_CYAN_RGB)

        self._pages.append(cmds)

    def write(self, out_path: Path) -> Path:
        """Assemble PDF 1.4 byte stream cleanly and write to `out_path`."""
        out_path.parent.mkdir(parents=True, exist_ok=True)
        objects: list[bytes] = []

        def add_obj(body: bytes | str) -> int:
            objects.append(body.encode("latin-1") if isinstance(body, str) else body)
            return len(objects)

        catalog_id = add_obj("")  # placeholder 1
        pages_id = add_obj("")    # placeholder 2
        font_reg_id = add_obj("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
        font_bold_id = add_obj("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")

        img_ids: list[int] = []
        for jpeg_bytes, w, h in self._images:
            hdr = (
                f"<< /Type /XObject /Subtype /Image /Width {w} /Height {h} "
                f"/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length {len(jpeg_bytes)} >>\nstream\n"
            ).encode("latin-1")
            img_ids.append(add_obj(hdr + jpeg_bytes + b"\nendstream"))

        xobj_dict = " ".join(f"/Im{i} {oid} 0 R" for i, oid in enumerate(img_ids))
        resources_str = (
            f"<< /Font << /F1 {font_reg_id} 0 R /F2 {font_bold_id} 0 R >> "
            f"/XObject << {xobj_dict} >> >>"
        )

        page_ids: list[int] = []
        for cmds in self._pages:
            stream_bytes = ("\n".join(cmds)).encode("latin-1", errors="replace")
            compressed = zlib.compress(stream_bytes, level=6)
            content_id = add_obj(
                f"<< /Filter /FlateDecode /Length {len(compressed)} >>\nstream\n".encode("latin-1")
                + compressed
                + b"\nendstream"
            )
            page_id = add_obj(
                f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] "
                f"/Resources {resources_str} /Contents {content_id} 0 R >>"
            )
            page_ids.append(page_id)

        kids_str = " ".join(f"{pid} 0 R" for pid in page_ids)
        objects[catalog_id - 1] = f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode("latin-1")
        objects[pages_id - 1] = f"<< /Type /Pages /Kids [{kids_str}] /Count {len(page_ids)} >>".encode("latin-1")

        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets: list[int] = [0]
        for idx, obj_bytes in enumerate(objects, start=1):
            offsets.append(len(out))
            out.extend(f"{idx} 0 obj\n".encode("latin-1"))
            out.extend(obj_bytes)
            out.extend(b"\nendobj\n")

        xref_pos = len(out)
        out.extend(f"xref\n0 {len(objects) + 1}\n".encode("latin-1"))
        out.extend(b"0000000000 65535 f \n")
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
        out.extend(
            (
                f"trailer\n<< /Size {len(objects) + 1} /Root {catalog_id} 0 R >>\n"
                f"startxref\n{xref_pos}\n%%EOF\n"
            ).encode("latin-1")
        )
        out_path.write_bytes(bytes(out))
        return out_path
