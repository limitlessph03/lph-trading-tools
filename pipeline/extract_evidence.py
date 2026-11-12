"""Static MQL4/MQL5, preset (.set), and template (.tpl) evidence extractor.

Extracts verified tool metadata, runtime classification (Indicator vs Read-Only EA
Dashboard vs Active Risk/Execution EA), input settings, external URLs, includes,
file I/O, supported markets, and MT4/MT5 parity differences directly from source.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

_TOKEN_OR_COMMENT_RE = re.compile(r'"(?:\\.|[^"\\])*"|/\*[\s\S]*?\*/|//[^\r\n]*')
_PROPERTY_RE = re.compile(
    r'^\s*#property\s+(version|copyright|description|indicator_chart_window|indicator_separate_window)\b(.*)$',
    re.MULTILINE,
)
_INCLUDE_RE = re.compile(r'^\s*#include\s+[<"]([^>"]+)[>"]', re.MULTILINE)
_URL_RE = re.compile(r"https?://[A-Za-z0-9._:/?&=+-]+")
_GROUP_RE = re.compile(r'^\s*(?:input\s+group|sinput\s+group)\s+"([^"]+)"\s*;', re.MULTILINE)
_SECTION_RE = re.compile(r"^\s*//\s*[=\-\*]{2,}\s*([^=\-\*\r\n]{3,}?)\s*[=\-\*]*\s*$")
_TPL_XML_NAME_RE = re.compile(r"^<name>([^<]+)</name>$", re.IGNORECASE)

_TRADE_CALL_PATTERNS = (
    r"\bOrderSend\s*\(",
    r"\bOrderClose\s*\(",
    r"\bOrderModify\s*\(",
    r"\bOrderDelete\s*\(",
    r"\bPositionOpen\s*\(",
    r"\bPositionClose\s*\(",
    r"\bPositionModify\s*\(",
    r"\bBuy\s*\(",
    r"\bSell\s*\(",
)

_READONLY_STATEMENT_HINTS = (
    "decision support only",
    "places no orders",
    "does not place trades",
    "read-only",
    "advisory only",
    "no automatic execution",
)


@dataclass
class InputSetting:
    """Single extracted MQL input/extern setting with section context and default value."""

    section: str
    type_name: str
    name: str
    default: str
    comment: str = ""


@dataclass
class SourceEvidence:
    """Verified evidence record parsed from one .mq4/.mq5 file."""

    filename: str
    platform: str
    component_role: str
    classification: str
    install_folder: str
    version: str
    descriptions: list[str] = field(default_factory=list)
    includes: list[str] = field(default_factory=list)
    web_urls: list[str] = field(default_factory=list)
    uses_file_common: bool = False
    places_orders: bool = False
    trade_functions_found: list[str] = field(default_factory=list)
    readonly_notices: list[str] = field(default_factory=list)
    supported_timeframes_mentioned: list[str] = field(default_factory=list)
    supported_markets_mentioned: list[str] = field(default_factory=list)
    inputs: list[InputSetting] = field(default_factory=list)
    line_count: int = 0
    size_bytes: int = 0
    has_compiled_binary: bool = False
    compiled_binary_name: str = ""


def strip_comments(source_text: str) -> str:
    """Remove C-style block and line comments while preserving string literals (including https:// URLs)."""
    return _TOKEN_OR_COMMENT_RE.sub(
        lambda m: m.group(0) if m.group(0).startswith('"') else "",
        source_text,
    )


def _decode_text(raw: bytes) -> str:
    """Decode MQL4/5 or MetaTrader preset/template text (UTF-8, UTF-16LE, or CP1252)."""
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")) or b"\x00" in raw[:64]:
        for enc in ("utf-16", "utf-16-le", "utf-16-be"):
            try:
                return raw.decode(enc)
            except UnicodeDecodeError:
                continue
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def _extract_properties(raw_text: str) -> tuple[str, list[str], bool]:
    """Return (version, descriptions, has_indicator_property) from #property directives."""
    version = ""
    descriptions: list[str] = []
    has_indicator_prop = False
    for match in _PROPERTY_RE.finditer(raw_text):
        prop_name = match.group(1).strip()
        tail = match.group(2).strip().strip('"').strip()
        if prop_name == "version" and not version:
            version = tail
        elif prop_name == "description" and tail:
            descriptions.append(tail)
        elif prop_name in ("indicator_chart_window", "indicator_separate_window"):
            has_indicator_prop = True
    return version, descriptions, has_indicator_prop


_MULTI_INPUT_HEAD_RE = re.compile(
    r"^\s*(?:extern|input)\s+(?!group\b)([A-Za-z_][A-Za-z0-9_<>]*)\s+(.+?);\s*(?://\s*(.*))?$"
)
_HEADER_VAL_RE = re.compile(r'^"[-=\s]*([^"=-]+(?:\s+[^"=-]+)*)[-=\s]*"$')


def _split_top_level_commas(expr: str) -> list[str]:
    """Split comma-separated MQL declarations while ignoring commas inside quotes/braces."""
    parts: list[str] = []
    buf: list[str] = []
    in_quotes = False
    depth = 0
    for ch in expr:
        if ch == '"':
            in_quotes = not in_quotes
        elif not in_quotes:
            if ch in "{[(":
                depth += 1
            elif ch in "}])":
                depth = max(0, depth - 1)
            elif ch == "," and depth == 0:
                parts.append("".join(buf).strip())
                buf = []
                continue
        buf.append(ch)
    if buf:
        parts.append("".join(buf).strip())
    return [p for p in parts if p]


def _extract_inputs(raw_text: str) -> list[InputSetting]:
    """Parse MQL4/MQL5 extern/input parameters along with preceding group/section headers."""
    settings: list[InputSetting] = []
    current_section = "General Settings"
    for line in raw_text.splitlines():
        group_match = _GROUP_RE.match(line)
        if group_match:
            current_section = group_match.group(1).strip()
            continue
        section_match = _SECTION_RE.match(line)
        if section_match:
            candidate = section_match.group(1).strip()
            if len(candidate) <= 80:
                current_section = candidate
            continue
        head_match = _MULTI_INPUT_HEAD_RE.match(line)
        if not head_match:
            continue
        type_name = head_match.group(1).strip()
        rest = head_match.group(2).strip()
        comment = (head_match.group(3) or "").strip()
        for decl in _split_top_level_commas(rest):
            if "=" not in decl:
                continue
            name_part, val_part = decl.split("=", 1)
            name = name_part.strip()
            default_val = val_part.strip().rstrip(",")
            # Detect visual separator strings like `input string Section_Analysis = "----- ANALYSIS SETTINGS -----";`
            hdr_m = _HEADER_VAL_RE.match(default_val)
            if type_name == "string" and hdr_m and ("---" in default_val or "===" in default_val):
                current_section = hdr_m.group(1).strip().title()
                continue
            settings.append(
                InputSetting(
                    section=current_section,
                    type_name=type_name,
                    name=name,
                    default=default_val,
                    comment=comment,
                )
            )
    return settings


def _detect_classification(
    platform: str,
    code_no_comments: str,
    raw_text: str,
    has_indicator_prop: bool,
) -> tuple[str, str, str, list[str]]:
    """Determine (component_role, classification, install_folder, trade_functions_found)."""
    has_oncalc = bool(re.search(r"\bOnCalculate\s*\(", code_no_comments))
    has_ontick = bool(re.search(r"\bOnTick\s*\(", code_no_comments))
    has_chart_event = bool(re.search(r"\bOnChartEvent\s*\(", code_no_comments))

    trade_funcs: list[str] = []
    if "OrderSend(" in code_no_comments or re.search(r"\bOrderSend\s*\(", code_no_comments):
        trade_funcs.append("OrderSend")
    for pattern in _TRADE_CALL_PATTERNS:
        found = re.findall(pattern, code_no_comments)
        for item in found:
            name = item.split("(")[0].strip()
            if name not in trade_funcs:
                trade_funcs.append(name)

    # Check if CTrade object calls .Buy/.Sell/.PositionOpen/.PositionClose
    has_ctrade_exec = bool(
        re.search(r"\bCTrade\b", code_no_comments)
        and re.search(r"\.(Buy|Sell|PositionOpen|PositionClose|PositionModify|OrderDelete)\s*\(", code_no_comments)
    )
    if has_ctrade_exec and "CTrade" not in trade_funcs:
        trade_funcs.append("CTrade")

    # Avoid false positive if helper function inside a read-only panel is named PositionOpen(...)
    places_orders = bool(
        re.search(r"\b(OrderSend|OrderClose|OrderModify|OrderDelete)\s*\(", code_no_comments)
        or has_ctrade_exec
    )
    if not places_orders:
        trade_funcs = []

    is_indicator = (has_indicator_prop or has_oncalc) and not has_ontick
    base_dir = "MQL4" if platform == "MT4" else "MQL5"
    if is_indicator:
        return (
            "Indicator",
            "Custom Chart / Separate-Window Indicator (Non-Trading)",
            f"{base_dir}/Indicators/",
            trade_funcs,
        )
    if places_orders:
        return (
            "Expert Advisor",
            "Expert Advisor (Active Order / Trade Protection Utility)",
            f"{base_dir}/Experts/",
            trade_funcs,
        )
    role_hint = "Read-Only Expert Advisor Dashboard" if (has_ontick or has_chart_event) else "Expert Advisor Utility"
    return (
        "Expert Advisor (Read-Only)",
        f"{role_hint} — Places NO Orders",
        f"{base_dir}/Experts/",
        [],
    )


def _extract_mentions(raw_text: str) -> tuple[list[str], list[str], list[str]]:
    """Extract verified timeframes, market symbols, and explicit read-only notices in source text."""
    lower = raw_text.lower()
    timeframes = []
    for tf in ("M1", "M5", "M15", "M30", "H1", "H4", "D1", "W1", "MN1"):
        if re.search(rf"\b(PERIOD_{tf}|{tf})\b", raw_text):
            timeframes.append(tf)

    markets = []
    market_tokens = (
        "XAUUSD",
        "XAGUSD",
        "PAXGUSDT",
        "EURUSD",
        "GBPUSD",
        "USDJPY",
        "USDCHF",
        "USDCAD",
        "AUDUSD",
        "NZDUSD",
        "EURJPY",
        "GBPJPY",
        "AUDJPY",
        "US30",
        "NAS100",
        "US100",
        "SPX500",
        "BTCUSD",
    )
    for sym in market_tokens:
        if sym in raw_text.upper():
            markets.append(sym)

    notices = []
    for line in raw_text.splitlines():
        stripped = line.strip()
        if any(hint in stripped.lower() for hint in _READONLY_STATEMENT_HINTS):
            clean = stripped.strip('/* "')
            if 8 <= len(clean) <= 140 and clean not in notices:
                notices.append(clean)
            if len(notices) >= 4:
                break

    return timeframes, markets, notices


def parse_mql_source(
    filename: str,
    raw_bytes: bytes,
    compiled_names: set[str] | None = None,
) -> SourceEvidence:
    """Parse an MQL4 or MQL5 file bytes payload into a SourceEvidence record."""
    text = _decode_text(raw_bytes)
    platform = "MT4" if filename.lower().endswith(".mq4") else "MT5"
    version, descriptions, has_ind_prop = _extract_properties(text)
    code_clean = strip_comments(text)
    role, classification, install_folder, trade_funcs = _detect_classification(
        platform=platform,
        code_no_comments=code_clean,
        raw_text=text,
        has_indicator_prop=has_ind_prop,
    )
    includes = sorted(set(_INCLUDE_RE.findall(text)))
    web_urls = []
    if "WebRequest" in code_clean:
        non_prop_lines = "\n".join(
            ln for ln in code_clean.splitlines() if not ln.lstrip().startswith("#property")
        )
        for url in _URL_RE.findall(non_prop_lines):
            root = "/".join(url.split("/")[:3])
            if root not in web_urls and "mql5.com" not in root.lower():
                web_urls.append(root)
    uses_file_common = "FILE_COMMON" in code_clean
    tfs, markets, notices = _extract_mentions(text)
    inputs = _extract_inputs(text)

    stem = filename.rsplit(".", 1)[0]
    expected_bin = f"{stem}.{'ex4' if platform == 'MT4' else 'ex5'}"
    has_bin = bool(compiled_names and expected_bin in compiled_names)

    return SourceEvidence(
        filename=filename,
        platform=platform,
        component_role=role,
        classification=classification,
        install_folder=install_folder,
        version=version or "unspecified",
        descriptions=descriptions,
        includes=includes,
        web_urls=web_urls,
        uses_file_common=uses_file_common,
        places_orders=bool(trade_funcs),
        trade_functions_found=trade_funcs,
        readonly_notices=notices,
        supported_timeframes_mentioned=tfs,
        supported_markets_mentioned=markets,
        inputs=inputs,
        line_count=len(text.splitlines()),
        size_bytes=len(raw_bytes),
        has_compiled_binary=has_bin,
        compiled_binary_name=expected_bin if has_bin else "",
    )


def parse_set_file(filename: str, raw_bytes: bytes) -> dict[str, Any]:
    """Parse a MetaTrader .set preset file into ordered parameter key/value pairs."""
    text = _decode_text(raw_bytes)
    values: dict[str, str] = {}
    for line in text.splitlines():
        clean = line.strip()
        if not clean or clean.startswith(";"):
            continue
        if "=" in clean:
            key, val = clean.split("=", 1)
            key = key.strip()
            # MetaTrader .set lines can look like key=value||default||min||step||max
            primary_val = val.split("||", 1)[0].strip()
            if key and not key.endswith((",F", ",1", ",2", ",3")):
                values[key] = primary_val
    return {"filename": filename, "param_count": len(values), "values": values}


def parse_tpl_file(filename: str, raw_bytes: bytes) -> dict[str, Any]:
    """Parse a MetaTrader .tpl template file to list referenced indicators and experts."""
    text = _decode_text(raw_bytes)
    indicators: list[str] = []
    experts: list[str] = []
    in_expert = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        lower = line.lower()
        if lower == "<expert>":
            in_expert = True
            continue
        if lower == "</expert>":
            in_expert = False
            continue
        val = ""
        if lower.startswith("name="):
            val = line.split("=", 1)[1].strip()
        else:
            xml_match = _TPL_XML_NAME_RE.match(line)
            if xml_match:
                val = xml_match.group(1).strip()
        if not val or val in ("main", "Custom Indicator"):
            continue
        target = experts if in_expert else indicators
        if val not in target:
            target.append(val)
    return {"filename": filename, "indicators": indicators, "experts": experts}


def compare_platform_parity(sources: list[SourceEvidence]) -> list[str]:
    """Detect verifiable differences between MT4 and MT5 sources in a package."""
    mt4 = [s for s in sources if s.platform == "MT4"]
    mt5 = [s for s in sources if s.platform == "MT5"]
    if not mt4 or not mt5:
        return []
    notes: list[str] = []
    m4_vers = sorted({f"{s.filename} ({s.version})" for s in mt4})
    m5_vers = sorted({f"{s.filename} ({s.version})" for s in mt5})
    if len(mt4) == 1 and len(mt5) == 1:
        s4, s5 = mt4[0], mt5[0]
        if s4.version != s5.version:
            notes.append(
                f"Version difference: MT4 `{s4.filename}` reports v{s4.version}, whereas MT5 `{s5.filename}` reports v{s5.version}."
            )
        if abs(len(s4.inputs) - len(s5.inputs)) >= 5 or s5.line_count < s4.line_count * 0.5:
            notes.append(
                f"Implementation / parity difference: MT4 `{s4.filename}` ({s4.line_count} lines, {len(s4.inputs)} inputs) "
                f"vs MT5 `{s5.filename}` ({s5.line_count} lines, {len(s5.inputs)} inputs)."
            )
        in4 = {i.name for i in s4.inputs}
        in5 = {i.name for i in s5.inputs}
        missing_in_mt5 = sorted(in4 - in5)
        if missing_in_mt5 and s5.line_count < s4.line_count * 0.5:
            sample = ", ".join(missing_in_mt5[:6])
            notes.append(
                f"Simplified MT5 port detected: MT5 `{s5.filename}` omits MT4 input(s): {sample}."
            )
    else:
        notes.append(f"MT4 components: {', '.join(m4_vers[:6])}; MT5 components: {', '.join(m5_vers[:6])}.")
    return notes


def extract_tool_evidence(
    tool_entry: dict[str, Any],
    source_files: dict[str, bytes],
    preset_files: dict[str, bytes] | None = None,
    template_files: dict[str, bytes] | None = None,
    compiled_binaries: set[str] | None = None,
    extra_notes: list[str] | None = None,
) -> dict[str, Any]:
    """Build a complete verified evidence dictionary for a tool or package."""
    compiled_set = compiled_binaries or set()
    sources: list[SourceEvidence] = []
    for fname in sorted(source_files):
        sources.append(parse_mql_source(fname, source_files[fname], compiled_set))

    presets = [parse_set_file(k, preset_files[k]) for k in sorted(preset_files or {})]
    templates = [parse_tpl_file(k, template_files[k]) for k in sorted(template_files or {})]

    all_urls = sorted({u for s in sources for u in s.web_urls})
    all_includes = sorted({inc for s in sources for inc in s.includes})
    all_tfs = sorted({tf for s in sources for tf in s.supported_timeframes_mentioned})
    all_markets = sorted({m for s in sources for m in s.supported_markets_mentioned})
    any_file_common = any(s.uses_file_common for s in sources)
    any_orders = any(s.places_orders for s in sources)
    install_folders = sorted({s.install_folder for s in sources})

    return {
        "tool_id": tool_entry["id"],
        "name": tool_entry["name"],
        "version": tool_entry.get("version", ""),
        "platform": tool_entry.get("platform", ""),
        "category": tool_entry.get("category", ""),
        "featured": bool(tool_entry.get("featured", False)),
        "install_folders": install_folders,
        "places_orders_in_code": any_orders,
        "requires_webrequest_urls": all_urls,
        "uses_file_common": any_file_common,
        "custom_includes": [i for i in all_includes if "lph" in i.lower() or "gold" in i.lower() or "compat" in i.lower()],
        "all_includes": all_includes,
        "supported_timeframes": all_tfs,
        "supported_markets": all_markets,
        "platform_parity_notes": compare_platform_parity(sources),
        "extra_verified_notes": extra_notes or [],
        "sources": [asdict(s) for s in sources],
        "presets": presets,
        "templates": templates,
    }


def write_evidence_json(evidence: dict[str, Any], out_path: Path) -> Path:
    """Persist extracted tool evidence JSON with UTF-8 encoding."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(evidence, indent=2), encoding="utf-8")
    return out_path
