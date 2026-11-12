"""Verified tool catalog, source mappings, and visual asset metadata for LPH Trading Tools."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

MT4_TERMINAL = Path(r"C:\Users\ASUS\AppData\Roaming\MetaQuotes\Terminal\50CA3DFB510CC5A8F28B48D1BF2A5702\MQL4")
MT4_TPL_DIR = Path(r"C:\Users\ASUS\AppData\Roaming\MetaQuotes\Terminal\50CA3DFB510CC5A8F28B48D1BF2A5702\templates")
MT5_TERMINAL_A = Path(r"C:\Users\ASUS\AppData\Roaming\MetaQuotes\Terminal\D0E8209F77C8CF37AD8BF550E51FF075\MQL5")
MT5_TERMINAL_B = Path(r"C:\Users\ASUS\AppData\Roaming\MetaQuotes\Terminal\0B57C0447C7200324511E1CF678124B9\MQL5")
MT5_TERMINAL_C = Path(r"C:\Users\ASUS\AppData\Roaming\MetaQuotes\Terminal\D1EBFB339BCEF542D93B6AB8E4B56156\MQL5")
DOWNLOADS_DIR = Path(r"C:\Users\ASUS\Downloads")


@dataclass(frozen=True)
class ScreenshotAsset:
    """Verified authentic visual asset stored in assets/screenshots/."""

    rel_path: str
    caption: str
    kind: str = "chart_screenshot"  # chart_screenshot | settings_table | overview_banner


@dataclass(frozen=True)
class ToolCatalogSpec:
    """Specification binding a tools.json id to docs, screenshots, and video steering focus."""

    tool_id: str
    title: str
    short_role: str
    beginner_summary: str
    target_audience: str
    primary_markets: str
    primary_timeframes: str
    how_it_works_bullets: list[str]
    best_practices_bullets: list[str]
    warnings_and_honest_notes: list[str]
    screenshots: list[ScreenshotAsset] = field(default_factory=list)
    companion_docs: list[str] = field(default_factory=list)
    is_standalone_guide: bool = False  # True for deep-dive companion modules inside collections


TOOL_SPECS: dict[str, ToolCatalogSpec] = {
    "lph-extension-probability-map": ToolCatalogSpec(
        tool_id="lph-extension-probability-map",
        title="LPH Canonical Probability Suite (MT4 v4.31 / MT5 v4.31)",
        short_role="Non-Trading Statistical Pullback & D1 Extension Probability Indicator",
        beginner_summary=(
            "Measures whether today's price expansion is statistically normal or over-extended using multi-year "
            "ATR-bucketed historical candles, volume pace, and pullback survival rates across 24 forward H4/D1 bars."
        ),
        target_audience="Beginner to intermediate Gold, FX, and index traders learning not to chase extended moves.",
        primary_markets="XAUUSD (Gold), FX Majors/Crosses (EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD), US30, NAS100, BTCUSD",
        primary_timeframes="D1 (Extension Context) and H4 (Canonical Pullback Probability Map)",
        how_it_works_bullets=[
            "Combines Engine 1 (Intraday Pullback Map, 24-bar survival baseline) and Engine 2 (D1 Extension & Volume Probability) in one custom Indicator (`MT4 v4.31` & `MT5 v4.31`).",
            "Preserves verified completed-bar regime/latched-event statistics on both MT4 and MT5 (`v4.31`); the experimental `MT5 v4.32 UI Candidate` compact HUD build is quarantined in `candidates/` until live chart UI verification passes.",
            "Pullback Map separates Clean Reverts from Deep Corrections (Trigger 0.5x ATR, Zone 1 at 1.5x ATR, Zone 2 Avg Deep), showing exact sample counts and baseline lift.",
            "Places ZERO automatic trades — pure statistical decision support."
        ],
        best_practices_bullets=[
            "Install `MT4/Indicators/` (v4.31) or `MT5/Indicators/` (v4.31) — both run cleanly inside the Indicators folder.",
            "Check sample size n before trusting any bucket verdict; treat n < 30 (`MIN_MAP_SAMPLE`) as low-confidence context.",
            "Optionally pair with standalone Multi-Pair Quant Radar v3.81 (`LPH_MultiPair_Quant_Radar.zip`) or Complete Suites when scanning multiple symbols."
        ],
        warnings_and_honest_notes=[
            "MT4 and MT5 production releases ship verified `v4.31` (`.ex4`/`.mq4` and `.ex5`/`.mq5`). Unverified `MT5 v4.32 UI Candidate` stays quarantined under `candidates/lph-extension-probability-map/MT5/` until live chart visual layout verification completes.",
            "Optional separate tools (`Multi-Pair Quant Radar v3.81` and legacy `LPH_ExtensionProbabilityMap_EA`) are separated into their own standalone ZIPs and grouped suites.",
            "All statistical probabilities describe historical sample frequencies, not guaranteed future outcomes."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-extension-probability-map/canonical_probability_suite_xauusd_d1.png",
                "LPH Canonical Probability Suite on XAUUSD D1 showing EXT VERDICT, Volume Pace 1.06x, Pullback Map (Clean Revert vs Base Deep), and plotted EXT ATR target levels."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-extension-probability-map/pullback_zone_xauusd_m30.jpg",
                "XAUUSDzero M30 reaction inside Zone 1 (1.5x ATR) after Trigger (0.5x ATR), with historical Zone 2 Avg Deep and Stop Loss context."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-extension-probability-map/probability_suite_nas100_h4.png",
                "NAS100 H4 Quant & Probability Suite overlay displaying DEEP PATH zone boundaries and risk-to-reward reference levels."
            ),
        ],
    ),
    "lph-gold-retrace-probability": ToolCatalogSpec(
        tool_id="lph-gold-retrace-probability",
        title="LPH Gold Retrace Context (MT4 v2.40 / MT5 v2.50)",
        short_role="Read-Only XAUUSD Post-Extension Retrace & Time-Decay Probability Dashboard",
        beginner_summary=(
            "After Gold prints an impulse bar above 1.0x–2.0x ATR, this dashboard computes empirical probabilities for "
            "next-bar pullback hits, clean vs deep retracements, slope-regime conditioning, and 3/6/12-bar close decay."
        ),
        target_audience="Discretionary XAUUSD traders avoiding panic entries or premature fade trades after large Gold candles.",
        primary_markets="XAUUSD / XAUUSDzero (Gold spot & CFDs)",
        primary_timeframes="H1, H4, D1 (self-adjusts ATR and lookback regime per chart timeframe)",
        how_it_works_bullets=[
            "Evaluates closed impulse bars against historical ATR expansion thresholds (1.0x / 1.5x / 2.0x) and classifies EMA slope regimes in v2.50 MT5.",
            "Reports Clean Revert vs Deep Correction odds, max adverse excursion (MAE), and bar-by-bar decay probabilities.",
            "Implemented as a read-only Expert Advisor (OnTick / OnChartEvent) with zero order execution calls."
        ],
        best_practices_bullets=[
            "Install BOTH MT4 (v2.40_FINAL) and MT5 (v2.50) versions inside the Experts folder, NOT Indicators.",
            "Attach to XAUUSD H4 or H1 first and allow 1–2 seconds for MT5 multi-timeframe indicator handles to synchronize.",
            "Verify sufficient broker chart history (at least 1,000–2,000 closed bars) so historical sample counts stay robust."
        ],
        warnings_and_honest_notes=[
            "CRITICAL INSTALL NOTE: Even though this is non-trading analytics, MetaTrader compiles it as an Expert Advisor (.mq4/.mq5 in MQL4/Experts or MQL5/Experts).",
            "Requires adequate historical bar depth on XAUUSD; freshly opened charts with few bars show lower sample counts.",
            "Reference Gold conditional recovery chart shown alongside documentation illustrates W-POC / conditional scenario framing rather than an automated signal."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-gold-retrace-probability/xauusd_h4_recovery_levels_reference.png",
                "Reference XAUUSD H4 conditional probability & recovery map illustrating sample confidence intervals and structural invalidation levels."
            ),
        ],
    ),
    "lph-trendfib-volume-confluence": ToolCatalogSpec(
        tool_id="lph-trendfib-volume-confluence",
        title="LPH Auto TrendFib + Volume Confluence",
        short_role="Automated Multi-Pivot Trendline, Fibonacci & Volume Confluence Indicator",
        beginner_summary=(
            "Automatically draws highest-scoring swing trendlines (3–5+ touches), anchors valid swing Fibonacci levels "
            "(23.6% to 88.6%), and scores institutional zone confluence with tick-volume expansion confirmation."
        ),
        target_audience="FX, Gold/Silver, and Index swing/intraday traders who want objective structure without subjective line drawing.",
        primary_markets="FX Majors & Crosses, XAUUSD / XAGUSD (Metals), US30 / NAS100 / SPX500 (Indices)",
        primary_timeframes="M15, H1, H4, D1",
        how_it_works_bullets=[
            "Scans swing highs and lows using configurable PivotStrength, tests trendline touches with ATR-normalized tolerance (TouchToleranceATR), and ranks lines by touch count.",
            "Anchors Fibonacci retracement ratios above MinFibRangeATR and highlights overlapping Trendline + Fib Zones with volume spikes exceeding VolumeConfirmMultiplier.",
            "Ships with 4 verified MT4 presets (.set) tuned separately for FX, Gold, Gold+Silver, and Indices plus the included PDF optimization guide."
        ],
        best_practices_bullets=[
            "Use the asset-class preset table: FX Majors (PivotStrength 4–5, TouchToleranceATR 0.15–0.20); Metals XAU/XAG (PivotStrength 6–7, TouchToleranceATR 0.22–0.26, VolumeConfirmMultiplier 1.5–1.8); Indices (PivotStrength 6–8).",
            "Enable alerts only on H1/H4 to avoid noisy M5 intraday confluence popups.",
            "On MT4, load one of the 4 included .set presets directly from MQL4/Presets/."
        ],
        warnings_and_honest_notes=[
            "PLATFORM PARITY NOTE: The MT4 build (29,905 B) contains the full multi-pivot touch counter, ShowMinorFibLevels toggle, conditional UseVolumeConfirmation scoring, and DrawZone startTime logic. The native MT5 build (5,958 B) is a simplified lightweight visual port omitting minor Fib toggles and multi-pivot scoring.",
            "Pure chart indicator — places zero orders."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-trendfib-volume-confluence/trendfib_volume_confluence_chart.jpg",
                "LPH Auto TrendFib Volume Confluence plotted on a chart showing automatic trendline, Fibonacci levels (23.6%–78.6%), and zone confluence."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-trendfib-volume-confluence/recommended_settings_matrix.png",
                "Verified asset-class parameter tuning matrix across FX Majors, Metals (XAU/XAG), and Indices.",
                kind="settings_table",
            ),
        ],
    ),
    "lph-institutional-zones": ToolCatalogSpec(
        tool_id="lph-institutional-zones",
        title="LPH Institutional Zones v1.20",
        short_role="Volume Profile (POC/HVN/LVN), Daily/Weekly VWAP, Liquidity Levels & Structure Zone Map",
        beginner_summary=(
            "Combines composite/session Volume Profile (Point of Control, High/Low Volume Nodes), Daily & Weekly VWAP, "
            "previous day/week highs and lows (PDH/PDL), and supply/demand zones into one unified institutional structure map."
        ),
        target_audience="Price-action, orderflow, and smart-money concept traders needing clean objective S/R levels on MT4 & MT5.",
        primary_markets="XAUUSD, NAS100, US30, EURUSD, GBPUSD, USDJPY, FX Crosses, Crypto CFDs",
        primary_timeframes="M15, H1, H4, D1 (Volume Profile computes from intrabar lookback data)",
        how_it_works_bullets=[
            "Calculates static/dynamic Volume Profile histograms (POC, HVN, LVN) plus Daily/Weekly VWAP and Standard Deviation Bands.",
            "Marks PDH, PDL, Previous Week High/Low, and institutional rejection zones with optional alert modes or distraction-free NoAlerts/BlackBG/LightBG presets.",
            "Includes Dark StaticProfile, White StaticProfile, Histogram edition, and v1.20_FINAL_VERIFIED MT4/MT5 builds."
        ],
        best_practices_bullets=[
            "Treat Zones, POC, and VWAP strictly as context/reaction locations — not standalone buy/sell arrows.",
            "Pick one preset matching your chart theme (LPH_Institutional_Zones_NoAlerts_BlackBG.set or LightBG.set) or use LPH_Institutional_Zones_FX.set vs METALS INDICES.set.",
            "Allow MT4/MT5 a few seconds to load M5/M15 history when computing multi-day composite volume profiles."
        ],
        warnings_and_honest_notes=[
            "Both MT4 (v1.20_FINAL_VERIFIED) and MT5 (v1.20_FINAL) builds are custom Indicators — install under MQL4/Indicators or MQL5/Indicators.",
            "Heavy composite profile lookbacks can increase initial load time on slow VPS instances; reduce lookback bars via presets on M5 charts."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-institutional-zones/xauusd_d1_liquidity_flow_terminal.jpg",
                "Authentic XAUUSD Daily chart showing LPH Institutional Zones Volume Profile histogram, PDH/PDL levels, and Daily VWAP."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-institutional-zones/institutional_zones_nas100_h4_banner.png",
                "NAS100 H4 chart view with Weekly POC (W POC), Daily POC (D POC), Daily VWAP, PDH/PDL, Pivot levels, and amber/blue zone bands."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-institutional-zones/institutional_zones_patch_overview.png",
                "Institutional Zones v1.20 Volume Profile Engine overview highlighting POC/HVN/LVN zones and structure-map usage rule."
            ),
        ],
    ),
    "lph-macro-technical-multiscanner": ToolCatalogSpec(
        tool_id="lph-macro-technical-multiscanner",
        title="LPH Macro-Technical Multi-Scanner & Fade Context Suite",
        short_role="Fundamental Macro Bias + Multi-Timeframe (D1/H4/H1/M15) Gate Alignment & Multi-Pair Radar",
        beginner_summary=(
            "Synchronizes live macro currency strength differentials via LPH_MacroBridge_EA with chart-level D1/H4 50-EMA, "
            "TDI, NY session fade gates, and multi-pair scanners so traders only act when Macro + Technicals agree."
        ),
        target_audience="Swing and intraday FX/Gold traders who want macro bias and technical gates unified without tab switching.",
        primary_markets="28 FX Pairs + XAUUSD (Gold)",
        primary_timeframes="D1, H4, H1, M15 multi-timeframe gate engine; attach dashboard/scanner to any chart (H1/H4 recommended)",
        how_it_works_bullets=[
            "Architecture has 2 parts: LPH_MacroBridge_EA (Experts) writes shared macro CSV cache to Common/Files; Indicators (Fade Context v1.20 and MultiScanner_v1) read it locally.",
            "Decision engine enforces 4 sequential gates (D1 / Macro / Level / M15) plus NY Fade Context and H4 Extension checks ('DO NOT CHASE - H4 EXTENDED').",
            "Ships with BOTH platform-specific LPH_MacroTechnical_Core.mqh include headers (MQL4 32.5 KB placed alongside Indicators/Experts + Include, and MQL5-safe 36.8 KB) and verified .set presets."
        ],
        best_practices_bullets=[
            "Run ONE instance of LPH_MacroBridge_EA on any single utility chart (or use offline example cache CSV during weekend practice).",
            "Never mix MT4 and MT5 LPH_MacroTechnical_Core.mqh headers; follow the MT4/ and MT5/ folders cleanly.",
            "Separate optional scanners (LPH4 Multi-Scanner & Multi-Pair Quant Radar) live in their own packages and Complete Suite bundles."
        ],
        warnings_and_honest_notes=[
            "CRITICAL FIX IN THIS RELEASE: Earlier MT5 zips bundled the MQL4 LPH_MacroTechnical_Core.mqh (`StringGetChar`) causing compile failures; this updated package includes the MQL5-safe LPH_MacroTechnical_Core.mqh (`36,852` B).",
            "Inside the MT5 package, `LPH_MacroTechnical_Fade_Context_v1.20.mq5`, `LPH_MacroBridge_EA.mq5`, and the repository-fixed `LPH_MacroTechnical_MultiScanner_v1.mq5` (`src/mt5/`) all compile cleanly with 0 errors and 0 warnings against the included `LPH_MacroTechnical_Core.mqh`."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-macro-technical-multiscanner/macro_technical_fade_context_nzdjpy_h4.png",
                "LPH Macro-Technical + Fade Context panel on NZDJPYzero H4 showing Macro Base/Quote differentials, D1/H4/H1/M15 gates, NY Fade Context, and BUY READY - FAILED BREAKDOWN."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-macro-technical-multiscanner/multiscanner_quant_radar_lph4.png",
                "Multi-panel workspace combining Multi-Pair Quant Radar, LPH4 H4/D1 Multi-Scanner (BUY READY / SELL READY), and LPH MacroTechnical Multi-Scanner."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-macro-technical-multiscanner/macro_technical_alerts_cadjpy.png",
                "Live MT4 Alert popup log alongside Fade Context panel showing 'DO NOT CHASE - H4 EXTENDED (3.90 ATR)' and ALL GREEN / ALL RED multi-pair gate alerts."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-macro-technical-multiscanner/lph4_scanner_sell_ready_eurjpy.jpg",
                "Close-up of LPH4 H4/D1 Multi-Scanner highlighting an active SELL READY row on EURJPYzero with entry and TP1/TP2 projection levels."
            ),
        ],
    ),
    "lph-paxg-orderbook-dashboard": ToolCatalogSpec(
        tool_id="lph-paxg-orderbook-dashboard",
        title="LPH PAXG OrderBook & Price Walls Dashboard",
        short_role="Live Binance PAXG/USDT Order Book Imbalance, Bid/Ask Liquidity Walls & Gold Proxy Terminal",
        beginner_summary=(
            "Streams Binance PAXGUSDT depth-of-market liquidity (top 1,000–2,000 levels) directly onto your MetaTrader Gold chart "
            "to visualize Bid vs Ask volume delta, largest Bid/Ask walls, and weekend Gold proxy liquidity."
        ),
        target_audience="XAUUSD traders seeking real exchange orderbook bid/ask walls and weekend liquidity visibility.",
        primary_markets="XAUUSD (Gold CFDs), PAXGUSDT (Binance spot orderbook proxy)",
        primary_timeframes="M15, H1, H4, D1 (real-time depth updates independent of chart timeframe)",
        how_it_works_bullets=[
            "Ships in two complementary modes: PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE (EA that calls Binance REST API via MT4/MT5 WebRequest and draws Clustered Liquidity Bias & Largest Bid/Ask Walls) and LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED (Indicator reading local FILE_COMMON/paxg_data.csv).",
            "Computes live Bid Volume, Ask Volume, Delta, Largest Bid Wall, Largest Ask Wall, #2 walls, and BULLISH/BEARISH Liquidity Bias.",
            "Places zero orders — pure liquidity visualization overlay."
        ],
        best_practices_bullets=[
            "To use live API mode: open MetaTrader Tools -> Options -> Expert Advisors -> Allow WebRequest and add https://api-gcp.binance.com, https://api.binance.com, and https://data-api.binance.vision.",
            "Install PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE in Experts, OR install LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED in Indicators when feeding FILE_COMMON/paxg_data.csv.",
            "Use Binance endpoint failover settings in the Cluster Mode EA inputs if one mirror is rate-limited."
        ],
        warnings_and_honest_notes=[
            "Requires MetaTrader WebRequest URL whitelist AND 'Allow Automated Trading' / EA enabled on the chart for OnTick/WebRequest polling in Cluster Mode EA (though it places zero trades).",
            "PAXGUSDT crypto-gold pricing can carry a small basis offset vs spot XAUUSD; use the built-in basis offset / price wall comparison context."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-paxg-orderbook-dashboard/paxg_binance_orderbook_xauusd_h1.png",
                "PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE running on XAUUSDzero H1 displaying Bid/Ask volume delta, Liquidity Bias: BULLISH, and mapped Bid/Ask walls."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-paxg-orderbook-dashboard/paxg_orderbook_price_walls.jpg",
                "Detailed view of BINANCE PAXG ORDER BOOK panel highlighting Largest Ask wall (4223.66) against chart structure."
            ),
        ],
    ),
    "lph-computational-hedge-guard": ToolCatalogSpec(
        tool_id="lph-computational-hedge-guard",
        title="LPH Computational Hedge Guard (v1.00.2 RC)",
        short_role="Active Multi-Layer Automated Margin Survival, Drawdown & Computational Hedge Protection EA",
        beginner_summary=(
            "An active risk-defense Expert Advisor (Release Candidate) that monitors floating exposure, margin utilization, "
            "and structural trend breakdown to execute staged defensive hedges rather than letting runaway drawdown blow the account."
        ),
        target_audience="Experienced traders/account managers needing mechanical margin-survival protection (test on Demo first).",
        primary_markets="Symbol attached (primarily XAUUSD / FX pairs) — inspect symbol exposure caps carefully",
        primary_timeframes="H4 / H1 chart attachment (continuous tick/timer risk monitoring)",
        how_it_works_bullets=[
            "Implements multi-stage hedge activation with hysteresis & Stage 2 latches plus max gross exposure and emergency safety caps.",
            "Tracks margin level, floating drawdown percentage, net lot exposure, and core vs hedge leg ratios.",
            "Unlike LPH's read-only dashboards, THIS EA DOES execute/manage hedge orders when armed and safety gates trigger."
        ],
        best_practices_bullets=[
            "READ the included 'READ ME - computational hedge.pdf' completely before attaching to any live account.",
            "Validate all lot scaling, max gross cap, and emergency buffer inputs in Strategy Tester and on a Demo account first.",
            "Do not stack multiple conflicting trade/hedge EAs on the same Magic Number or symbol without explicit isolation."
        ],
        warnings_and_honest_notes=[
            "RELEASE CANDIDATE (v1.00.2 RC): Active order execution EA — verify on Demo first. Per internal audit notes (HedgeGuard-Safety-Report), check `TDIConfirmsAgainstCore` gate configuration carefully before unattended live deployment.",
            "Includes compiled binaries for BOTH MT4 (`.ex4` added in this update) and MT5 (`.ex5`), plus PDF safety guide and visual overview banner."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-computational-hedge-guard/hedge_guard_hero_banner.png",
                "LPH Computational Hedge Guard architecture overview banner illustrating exposure monitoring, margin survival, and active safety gates.",
                kind="overview_banner",
            ),
        ],
    ),
    "lph-analysis-risk-utilities": ToolCatalogSpec(
        tool_id="lph-analysis-risk-utilities",
        title="LPH Analysis & Risk Utilities Suite (MT4)",
        short_role="Open-Position Pain Triage, Hedge Recovery Planning, Trade Manager & Tradability Filtering",
        beginner_summary=(
            "A risk-control toolkit featuring the Open Position Pain/Risk Dashboard v4.4, Hedge Recovery Planners (v1.8/v2.0), "
            "Portfolio Pain Hedge Planner, Manual Tradability Filter (FX/Multi-Asset), and Manual Trade Manager Panel."
        ),
        target_audience="Traders managing open drawdown, multi-pair exposure, lot-sizing risk, or messy range markets.",
        primary_markets="Account-wide multi-symbol monitoring (FX, Gold, Indices, Crypto)",
        primary_timeframes="Any chart timeframe (Pain Dashboard monitors all open positions across the terminal)",
        how_it_works_bullets=[
            "Open Position Pain Risk Dashboard v4.4 ranks every open ticket and symbol by composite 'Pain Score' (P/L, adverse ATR distance, volatility) and recommends REDUCE / HEDGE WAIT / MAIN DD DRIVER actions without placing any orders.",
            "Manual Tradability Advisor v0.10 / MultiAsset v0.20 classifies market state as ORDERLY / CAUTION / CHAOTIC using efficiency ratio (ER20), EMA crosses, and spread/ATR cost.",
            "Hedge Recovery Planner v2.0 DUAL_OUTCOME & TradeManager Panel assist manual recovery zone visualization and structured risk management."
        ],
        best_practices_bullets=[
            "Dedicate a clean blank chart (or load `TGT. 3 LPH_Open Positions Pain Dashboard whole page.tpl`) for full-screen Pain Dashboard triage.",
            "Use Manual Tradability BEFORE taking discretionary setups — avoid entering during CHAOTIC / high spread-to-ATR conditions.",
            "Keep analytics dashboards (no trading) separate from optional execution helpers (`LPH_TradeManager_Panel`)."
        ],
        warnings_and_honest_notes=[
            "Collection contains BOTH read-only triage dashboards (`Open_Position_Pain_Risk_Dashboard`, `Hedge_Recovery_Planner`, `Manual_Tradability`) AND optional manual execution utilities (`TradeManager_Panel`).",
            "Cleaned in this update to remove all duplicate `- Copy` artifacts and compile missing `.ex4` binaries."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-analysis-risk-utilities/pain_risk_dashboard_fullscreen.jpg",
                "LPH Open Positions Pain Dashboard fullscreen triage view ranking worst tickets by Pain Score, symbol exposure summary, and action guide."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-analysis-risk-utilities/pain_risk_dashboard_eurusd_h4.jpg",
                "In-chart compact view of LPH Open Position Pain / Risk Dashboard overlaid cleanly in the upper right of EURUSDzero H4."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-analysis-risk-utilities/manual_tradability_usdchf.png",
                "LPH Manual Tradability Advisor showing ORDERLY regime (Score 90/100, ER20 0.37, Cross16 0, Spread/ATR 2.8%) on USDCHF."
            ),
        ],
    ),
    "lph-mt4-indicator-library": ToolCatalogSpec(
        tool_id="lph-mt4-indicator-library",
        title="LPH MT4 Indicator Library",
        short_role="Complete Compiled Library of Limitless PH Custom Chart Indicators, Presets & Regimes (MT4)",
        beginner_summary=(
            "Single clean archive of every verified LPH custom MT4 indicator — Institutional Zones, Auto TrendFib, "
            "Canonical Probability Suite v4.31, Multi-Pair Quant Radar v3.81, MacroTechnical Suite, PAXG Walls, TDI Coach T Filter, and more."
        ),
        target_audience="MT4 traders setting up a fresh terminal with all LPH indicators and verified `.set` presets in one install.",
        primary_markets="FX, Metals (XAUUSD, XAGUSD), Indices (NAS100, US30), Crypto",
        primary_timeframes="M5 through W1 depending on indicator module",
        how_it_works_bullets=[
            "Drops directly into `MQL4/Indicators/`, `MQL4/Include/`, and `MQL4/Presets/` with compiled `.ex4` binaries alongside `.mq4` source.",
            "Zero `- Copy` duplicates; includes `LPH_MacroTechnical_Core.mqh` and verified `.set` presets per asset class.",
            "Every indicator included is non-trading visual/analytical support."
        ],
        best_practices_bullets=[
            "Install `MQL4/Include/` files FIRST before loading or recompiling MacroTechnical indicators.",
            "Apply indicators selectively via provided `.set` presets or `.tpl` templates rather than stacking everything onto one chart.",
            "Restart MT4 or click Navigator -> Refresh after copying `.ex4`/`.mq4` files."
        ],
        warnings_and_honest_notes=[
            "Contains Indicators + Include headers + Presets inside the complete MT4 library archive; use our universal install guide for folder placement.",
            "Includes legacy filenames referenced by LPH templates (`TGT. 1..3*.tpl`) alongside latest `v1.20` / `v4.31` / `v3.81` builds."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-mt4-indicator-library/all_scanners_radar_tradability.png",
                "Full MT4 analytical workspace running Multi-Pair Quant Radar, LPH4 Multi-Scanner, MacroTechnical, and Multi-Asset Tradability together."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-mt4-indicator-library/pain_risk_dashboard_eurusd_h4.jpg",
                "Example chart overlay combining Institutional Zones, VWAP, and Open Position Pain Risk triage on EURUSDzero H4."
            ),
        ],
    ),
    "lph-mt4-complete-suite": ToolCatalogSpec(
        tool_id="lph-mt4-complete-suite",
        title="LPH MT4 Complete Suite (Indicators, EAs, Presets & Templates)",
        short_role="All-in-One Cleaned MT4 Institutional Package (Everything Compiled & De-duplicated)",
        beginner_summary=(
            "The master all-in-one MT4 distribution bundling all LPH indicators, read-only context EAs, risk/triage panels, "
            "`.mqh` includes, `.set` presets, and `TGT. 1–3` ready-to-load chart templates."
        ),
        target_audience="Limitless PH members installing the full ecosystem onto a fresh MT4 terminal from scratch.",
        primary_markets="All MT4 symbols (FX, Gold, Silver, Indices, Crypto)",
        primary_timeframes="All timeframes (M15–D1)",
        how_it_works_bullets=[
            "Four cleanly organized subfolders: `LPH Institutional Indicators/`, `LPH Institutional EAs/`, `Include/`, `LPH Institutional Presets/`, and `LPH Institutional Templates/`.",
            "Copies directly to `MQL4/Indicators`, `MQL4/Experts`, `MQL4/Include`, `MQL4/Presets`, and `<MT4 Data Folder>/templates/`.",
            "Templates immediately bind indicators and presets with matching verified filenames."
        ],
        best_practices_bullets=[
            "Always copy `.tpl` files into the root `<MT4 Data Folder>/templates/` folder (NOT inside `MQL4/`).",
            "Whitelist Binance & MacroBridge URLs in Tools -> Options -> Expert Advisors ONLY if you run PAXG OrderBook EA or live MacroBridge.",
            "Start with `TGT. 1 A1 fx.tpl` or `TGT. 1 A2 metals, index.tpl` before opening multi-chart scanner workspaces."
        ],
        warnings_and_honest_notes=[
            "Rebuilt cleanly to purge 10+ `- Copy` duplicate files and compile previously uncompiled `.mq4` utilities (`0 errors`).",
            "Contains both non-trading dashboards/indicators and optional manual/hedge EAs (`TradeManager_Panel`, `Weekend_Open_Pending`)."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-mt4-complete-suite/all_scanners_radar_tradability.png",
                "Multi-panel MT4 institutional workspace running Quant Radar, LPH4 Scanner, MacroTechnical, and Multi-Asset Tradability."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-mt4-complete-suite/xauusd_d1_liquidity_flow_terminal.jpg",
                "XAUUSD Daily Liquidity Flow Terminal template combining Volume Profile, PDH/PDL, Daily VWAP, and Binance PAXG OrderBook."
            ),
        ],
    ),
    "lph-institutional-templates": ToolCatalogSpec(
        tool_id="lph-institutional-templates",
        title="LPH Institutional Chart Templates Pack (MT4 `.tpl`)",
        short_role="15+ One-Click Workspace Layouts (`TGT. 1 / 2 / 3`) Binding Zones, VWAP, Scanners & Risk Panels",
        beginner_summary=(
            "Pre-configured MetaTrader 4 `.tpl` templates that apply curated indicator stacks, colors, moving averages, "
            "Volume Profile zones, COT/derivatives panels, and risk dashboards in one click."
        ),
        target_audience="Beginners who want clean, tested Limitless PH chart layouts without configuring 6 indicators manually.",
        primary_markets="FX (`A1`), Metals & Indices (`A2`), Gold & PAXG (`A3` / Orderbook), Account Risk (`TGT. 3`)",
        primary_timeframes="H1, H4, D1",
        how_it_works_bullets=[
            "`TGT. 1` templates cover core trend, FX, metals/indices, FVG/VWAP zones, Macro-Technical multiscan, and Gold PAXG Orderbook.",
            "`TGT. 2` templates cover Hedge Recovery, COT Market Intelligence, and Weekend Liquidity setups.",
            "`TGT. 3` templates cover Derivatives/Options Wall/COT, Retail Orderbook Contrarian, and whole-page Pain Dashboard."
        ],
        best_practices_bullets=[
            "Install all indicators & EAs from the MT4 Complete Suite BEFORE applying a `.tpl` template, otherwise MT4 silently skips missing components.",
            "Open File -> Open Data Folder -> `templates/` to paste `.tpl` files (NOT `MQL4/Presets/`).",
            "Note that third-party optional indicators (`FXSSI.COT`, `Ziwox COT report`, `MarketProfile`, `SpreadIndicator`, etc.) are needed only for templates referencing them."
        ],
        warnings_and_honest_notes=[
            "MT4 `.tpl` files are NOT cross-compatible with MT5 (`.tpl` format differs internally across MT4 and MT5).",
            "Some third-party Market/FXSSI tools (`FXSSI.TradingSessions`, `PivotPoints.All-In-One`) depend on external binaries you may already have installed or should omit cleanly."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-institutional-templates/xauusd_d1_liquidity_flow_terminal.jpg",
                "Gold Daily Liquidity Flow template layout showing Volume Profile histogram, VWAP, PDH/PDL, and PAXG orderbook overlay."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-institutional-templates/institutional_zones_nas100_h4_banner.png",
                "Dark Institutional Zones + TDI subwindow layout matching `TGT. 1 A2 metals, index.tpl` structure."
            ),
        ],
    ),
    "lph-mt5-indicator-library": ToolCatalogSpec(
        tool_id="lph-mt5-indicator-library",
        title="LPH MT5 Indicator Library",
        short_role="Native MetaTrader 5 Indicators + MQL5-Safe Include Headers (Fixed `LPH_MacroTechnical_Core.mqh`)",
        beginner_summary=(
            "Complete compiled `.ex5` and `.mq5` indicator library for MetaTrader 5, including fixed MQL5-native headers "
            "(`LPH_MacroTechnical_Core.mqh` and `LPH_MQL4Compat.mqh`) so source compiles cleanly in MetaEditor 5."
        ),
        target_audience="MetaTrader 5 users running native 64-bit indicators for Zones, Probability Suite, Quant Radar, MacroTechnical, and Tradability.",
        primary_markets="FX Majors & Crosses, XAUUSD, XAGUSD, NAS100, US30, Crypto",
        primary_timeframes="M15, H1, H4, D1",
        how_it_works_bullets=[
            "Includes compiled `.ex5` + `.mq5` for Canonical ProbabilitySuite MT5 v4.31, Multi-Pair Quant Radar v3.81, Institutional Zones v1.20_FINAL + StaticProfile + Histogram, MacroTechnical Fade Context v1.20, source-fixed MultiScanner v1, Manual Tradability Advisor/MultiAsset, BB LiquiditySweep, PAXG Walls Fixed, Coach T TDI Filter, Fade Regime Gate, RealTrend, Liquidity Levels, and TrendFib.",
            "Ships `Include/LPH_MacroTechnical_Core.mqh` (`36,852` B MQL5-safe version) and `Include/LPH_MQL4Compat.mqh` (`21,117` B).",
            "Cleanly removes old build `.log` files and MQL4 header mixups."
        ],
        best_practices_bullets=[
            "ALWAYS copy both `.mqh` files into `MQL5/Include/` first, then copy indicator files into `MQL5/Indicators/`.",
            "Verify indicators appear under Navigator -> Indicators (never Navigator -> Expert Advisors).",
            "Note that TrendFib MT5 is a lightweight visual port compared to MT4; use MT4 if you require Minor Fib ratios and full multi-pivot scoring."
        ],
        warnings_and_honest_notes=[
            "CRITICAL FIX: Previous MT5 indicator zip shipped an MQL4 `.mqh` header (`StringGetChar`) causing MetaEditor5 compile errors. This release fixes that with the verified MQL5 header.",
            "Excluded uncompilable draft `MultiScanner_v2.mq5`; includes compiled `MultiScanner_v1.mq5/.ex5` (`src/mt5/` fix) alongside `Fade_Context_v1.20.mq5/.ex5`."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-mt5-indicator-library/all_scanners_radar_tradability.png",
                "Multi-panel scanner, Quant Radar, MacroTechnical, and Multi-Asset Tradability workflow visualization."
            ),
        ],
    ),
    "lph-mt5-tools": ToolCatalogSpec(
        tool_id="lph-mt5-tools",
        title="LPH MT5 Analysis & Risk Utilities (EAs)",
        short_role="Native MT5 Expert-Format Risk Dashboards, OrderBook API EA, MacroBridge & Trade Manager",
        beginner_summary=(
            "Compiled MT5 Expert-format toolkit combining read-only analytics/risk EAs (Pain Risk Dashboard v4.4, Gold Retrace v2.50, "
            "Extension Probability Map, PAXG Cluster Mode OrderBook, MacroBridge) with manual trade/pending helpers (TradeManager Panel, Weekend Open Pending)."
        ),
        target_audience="MetaTrader 5 traders running native 64-bit account-risk triage dashboards, Binance PAXG live walls, or trade management panels.",
        primary_markets="Account-wide multi-symbol monitoring, XAUUSD, PAXGUSDT, FX",
        primary_timeframes="H1 / H4 / D1 depending on module",
        how_it_works_bullets=[
            "Cleanly strips accidental `.ex4` binary that slipped into the earlier MT5 EA zip.",
            "Adds compiled `.ex5` binaries for `LPH_TradeManager_Panel` and `LPH_Dynamic_PL_Audit_Patch 1.2`, plus upgrades `LPH_GoldRetrace_Context_MT5` to v2.50.",
            "Omits broken/uncompilable `LPH_Hedge_Recovery_Planner_v2_1_MT5.mq5` (19 MetaEditor5 errors) until fixed."
        ],
        best_practices_bullets=[
            "Install everything inside `MT5/Experts/` into `MQL5/Experts/`, and copy `MT5/Include/*.mqh` into `MQL5/Include/`.",
            "Check each EA's banner before enabling Algo Trading: Pain Dashboard, GoldRetrace, ExtensionMap, MacroBridge, and PAXG OrderBook EA place ZERO orders even though they run in Experts.",
            "Enable WebRequest URLs before launching PAXG Cluster Mode or MacroBridge."
        ],
        warnings_and_honest_notes=[
            "Clean `.ex5` compilation verified across every shipped `.mq5` file in this bundle.",
            "Distinguish read-only dashboards from optional active execution tools (`LPH_TradeManager_Panel`, `LPH_Weekend_Open_Pending`) before clicking Algo Trading."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-mt5-tools/pain_risk_dashboard_fullscreen.jpg",
                "LPH Open Positions Pain Risk Dashboard fullscreen layout showing per-ticket pain scores and symbol exposure triage."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-mt5-tools/manual_tradability_usdchf.png",
                "Tradability state filter companion output (`ORDERLY / CAUTION / CHAOTIC`) paired with MT5 account risk workflow."
            ),
        ],
    ),
    # Standalone deep-dive modules (for documentation + NotebookLM video coverage)
    "lph-multi-pair-quant-radar": ToolCatalogSpec(
        tool_id="lph-multi-pair-quant-radar",
        title="Multi-Pair Quant Radar v3.81 (MT4 & MT5)",
        short_role="16–24 Symbol Real-Time Pullback & Deep-Path Probability Scanner (Standalone & Suite Module)",
        beginner_summary=(
            "Scans up to 24 currency pairs, Gold, Indices, and Crypto simultaneously on H4 to spot which symbols have reached "
            "their statistically validated Trigger (0.5x ATR), Value Zone (Zone 1), or Deep Path correction zones."
        ),
        target_audience="Traders monitoring many instruments who only want to open charts that are currently in statistical value zones.",
        primary_markets="Up to 24 configurable symbols (FX Majors/Crosses, XAUUSD, US30, NAS100, BTCUSD)",
        primary_timeframes="H4 default (configurable)",
        how_it_works_bullets=[
            "Computes Clean Revert P(CLEAN) vs Deep Correction P(DEEP), exact TRIGGER price, TARGET ZONE range, and empirical sample count per symbol.",
            "Automatically handles broker symbol prefixes/suffixes (e.g., `zero`, `.a`, `m`) and renders `[SH]` symbol history notices when needed.",
            "Clicks/glances tell you whether a pair is `MONITORING`, `TRIGGER HIT`, `IN VALUE ZONE`, or `DEEP PATH` — places zero orders."
        ],
        best_practices_bullets=[
            "Keep Market Watch populated with your target symbols before loading the indicator so `SymbolSelect` finds every pair immediately.",
            "Check `SAMPLE` count (`40–72 ev`) before prioritizing a Deep Path alert.",
            "Keep only one heavy scanner per terminal on slower VPS instances."
        ],
        warnings_and_honest_notes=[
            "Packaged cleanly as a standalone download (`files/LPH_MultiPair_Quant_Radar.zip`) and included inside the MT4 Complete Suite & MT5 Indicator Library bundles.",
            "Read-only scanner — does not execute orders."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-multi-pair-quant-radar/quant_radar_and_scanners.png",
                "Multi-Pair Quant Radar top-left table showing MONITORING, DEEP PATH, IN VALUE ZONE, SHALLOW BOUNCE, P(CLEAN), P(DEEP), and Target Zones."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-multi-pair-quant-radar/quant_radar_h4_table.png",
                "Multi-Pair Quant Radar paired with LPH MacroTechnical Multi-Scanner and LPH4 H4/D1 Multi-Scanner."
            ),
        ],
        is_standalone_guide=True,
    ),
    "lph-manual-tradability-advisor": ToolCatalogSpec(
        tool_id="lph-manual-tradability-advisor",
        title="LPH Manual Tradability Advisor & Multi-Asset Filter (v0.10 / v0.20)",
        short_role="Regime Orderliness, Chop & Spread-Cost Gatekeeper (Included in Risk Utilities & Indicator Libraries)",
        beginner_summary=(
            "Prevents forced trades in choppy or expensive spreads by grading market regime orderliness 0–100 using Efficiency Ratio (ER20), "
            "moving average cross count (Cross16), ATR volatility ratio, and Spread/ATR% cost."
        ),
        target_audience="Discretionary trend and pullback traders who struggle with losing streaks in sideways chop.",
        primary_markets="Single-chart (`v0_10`) or 20-asset scanner (`MultiAsset v0_20`) across FX, Gold, and Indices",
        primary_timeframes="H1 closed bars (2-bar regime confirmation)",
        how_it_works_bullets=[
            "Labels market regime as `ORDERLY` (clean directional structure), `CAUTION` (mixed/elevated cost), or `CHAOTIC` (excess chop / high crosses / extreme cost).",
            "`v0_20 MultiAsset` scans 20 instruments in one right-hand table displaying State, Score/100, ER20, X16, ATRx, and Cost%.",
            "Displays explicit safety footer: `NEWS / PROP FLOOR: MANUAL CHECK — ADVISORY ONLY. NOT A TRADE SIGNAL.`"
        ],
        best_practices_bullets=[
            "Use `ORDERLY` as a pre-trade permission filter before looking for entries with TrendFib, Zones, or MacroTechnical.",
            "Respect the `Cost%` (Spread-to-ATR) column during rollover/Asian hours so spread friction does not eat expected edge.",
            "Never mistake an `ORDERLY` score for direction — it measures *tradability/structure quality*, not Bullish vs Bearish."
        ],
        warnings_and_honest_notes=[
            "Does NOT automatically check economic news calendar or prop-firm daily loss floor — always verify those manually as reminded on-screen.",
            "Installed under `MQL4/Indicators` or `MQL5/Indicators` (non-trading indicator)."
        ],
        screenshots=[
            ScreenshotAsset(
                "assets/screenshots/lph-manual-tradability-advisor/manual_tradability_usdchf.png",
                "LPH Manual Tradability single-chart panel showing ORDERLY Score 90/100, ER20 0.37, Cross16 0, ATR ratio 1.44x, Spread/ATR 2.8%."
            ),
            ScreenshotAsset(
                "assets/screenshots/lph-manual-tradability-advisor/multi_asset_tradability_table.png",
                "Bottom-right Multi-Asset Tradability table ranking 20 pairs (ORDERLY 7, CAUTION 13, CHAOTIC 0) alongside LPH scanners."
            ),
        ],
        is_standalone_guide=True,
    ),
}

