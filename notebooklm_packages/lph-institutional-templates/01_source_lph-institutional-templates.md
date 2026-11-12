# Limitless PH Tutorial Source: LPH Institutional Chart Templates Pack (MT4 `.tpl`)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Institutional Chart Templates Pack (MT4 `.tpl`)
- **Role:** 15+ One-Click Workspace Layouts (`TGT. 1 / 2 / 3`) Binding Zones, VWAP, Scanners & Risk Panels
- **Version & Platforms:** `v2.0.0 (Clean MT4)` (`MT4`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/MT4_LPH_Institutional_Indicators_and_EAs.zip` (`ZIP • 5.1 MB`)
- **Supported Markets:** FX (`A1`), Metals & Indices (`A2`), Gold & PAXG (`A3` / Orderbook), Account Risk (`TGT. 3`)
- **Recommended Timeframes:** H1, H4, D1
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `Indicators / Experts`

## 2. Beginner Concept: Why Traders Use This Tool
Pre-configured MetaTrader 4 `.tpl` templates that apply curated indicator stacks, colors, moving averages, Volume Profile zones, COT/derivatives panels, and risk dashboards in one click.

**Who should use it:** Beginners who want clean, tested Limitless PH chart layouts without configuring 6 indicators manually.

### Core Engine Capabilities (Verified in Source Code)
- `TGT. 1` templates cover core trend, FX, metals/indices, FVG/VWAP zones, Macro-Technical multiscan, and Gold PAXG Orderbook.
- `TGT. 2` templates cover Hedge Recovery, COT Market Intelligence, and Weekend Liquidity setups.
- `TGT. 3` templates cover Derivatives/Options Wall/COT, Retail Orderbook Contrarian, and whole-page Pain Dashboard.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `xauusd_d1_liquidity_flow_terminal.jpg`
- **Visual Focus:** Gold Daily Liquidity Flow template layout showing Volume Profile histogram, VWAP, PDH/PDL, and PAXG orderbook overlay.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/xauusd_d1_liquidity_flow_terminal.jpg`

### Screen 2: `institutional_zones_nas100_h4_banner.png`
- **Visual Focus:** Dark Institutional Zones + TDI subwindow layout matching `TGT. 1 A2 metals, index.tpl` structure.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/institutional_zones_nas100_h4_banner.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Indicators/`.
6. For `.tpl` templates (MT4 only), copy `.tpl` files into `<MT4 Data Folder>/templates/` (NOT inside `MQL4/`).
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
- Pre-configured templates and visual overlays apply directly with default parameters.

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Install all indicators & EAs from the MT4 Complete Suite BEFORE applying a `.tpl` template, otherwise MT4 silently skips missing components.
- Open File -> Open Data Folder -> `templates/` to paste `.tpl` files (NOT `MQL4/Presets/`).
- Note that third-party optional indicators (`FXSSI.COT`, `Ziwox COT report`, `MarketProfile`, `SpreadIndicator`, etc.) are needed only for templates referencing them.
- **Honest Note:** MT4 `.tpl` files are NOT cross-compatible with MT5 (`.tpl` format differs internally across MT4 and MT5).
- **Honest Note:** Some third-party Market/FXSSI tools (`FXSSI.TradingSessions`, `PivotPoints.All-In-One`) depend on external binaries you may already have installed or should omit cleanly.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
