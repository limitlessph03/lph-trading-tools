# Limitless PH Tutorial Source: LPH Macro-Technical Multi-Scanner & Fade Context Suite

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Macro-Technical Multi-Scanner & Fade Context Suite
- **Role:** Fundamental Macro Bias + Multi-Timeframe (D1/H4/H1/M15) Gate Alignment & Multi-Pair Radar
- **Version & Platforms:** `v1.20` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_MacroTechnical_MultiScanner.zip` (`ZIP • 659 KB`)
- **Supported Markets:** 28 FX Pairs + XAUUSD (Gold)
- **Recommended Timeframes:** D1, H4, H1, M15 multi-timeframe gate engine; attach dashboard/scanner to any chart (H1/H4 recommended)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Experts/, MQL4/Indicators/, MQL5/Experts/, MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Synchronizes live macro currency strength differentials via LPH_MacroBridge_EA with chart-level D1/H4 50-EMA, TDI, NY session fade gates, and multi-pair scanners so traders only act when Macro + Technicals agree.

**Who should use it:** Swing and intraday FX/Gold traders who want macro bias and technical gates unified without tab switching.

### Core Engine Capabilities (Verified in Source Code)
- Architecture has 2 parts: LPH_MacroBridge_EA (Experts) writes shared macro CSV cache to Common/Files; Indicators (Fade Context v1.20 and MultiScanner_v1) read it locally.
- Decision engine enforces 4 sequential gates (D1 / Macro / Level / M15) plus NY Fade Context and H4 Extension checks ('DO NOT CHASE - H4 EXTENDED').
- Ships with BOTH platform-specific LPH_MacroTechnical_Core.mqh include headers (MQL4 32.5 KB placed alongside Indicators/Experts + Include, and MQL5-safe 36.8 KB) and verified .set presets.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `macro_technical_fade_context_nzdjpy_h4.png`
- **Visual Focus:** LPH Macro-Technical + Fade Context panel on NZDJPYzero H4 showing Macro Base/Quote differentials, D1/H4/H1/M15 gates, NY Fade Context, and BUY READY - FAILED BREAKDOWN.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/macro_technical_fade_context_nzdjpy_h4.png`

### Screen 2: `multiscanner_quant_radar_lph4.png`
- **Visual Focus:** Multi-panel workspace combining Multi-Pair Quant Radar, LPH4 H4/D1 Multi-Scanner (BUY READY / SELL READY), and LPH MacroTechnical Multi-Scanner.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/multiscanner_quant_radar_lph4.png`

### Screen 3: `macro_technical_alerts_cadjpy.png`
- **Visual Focus:** Live MT4 Alert popup log alongside Fade Context panel showing 'DO NOT CHASE - H4 EXTENDED (3.90 ATR)' and ALL GREEN / ALL RED multi-pair gate alerts.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/macro_technical_alerts_cadjpy.png`

### Screen 4: `lph4_scanner_sell_ready_eurjpy.jpg`
- **Visual Focus:** Close-up of LPH4 H4/D1 Multi-Scanner highlighting an active SELL READY row on EURJPYzero with entry and TP1/TP2 projection levels.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/lph4_scanner_sell_ready_eurjpy.jpg`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. FIRST copy required `.mqh` headers (LPH_MacroTechnical_Core.mqh) into `Include/` matching your platform (`MQL4/Include` for MT4 or `MQL5/Include` for MT5).
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Experts/, MQL4/Indicators/, MQL5/Experts/, MQL5/Indicators/`.
5. Copy `.set` preset files (LPH_MacroBridge_Default.set, LPH_MacroTechnical_ActiveTrader.set, LPH_MacroTechnical_Default.set, LPH_MacroTechnical_Fade_Context_Default.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: http://127.0.0.1:8080.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 5. MT4 vs MT5 Parity Differences (Important Honest Disclosure)
- MT4 components: LPH_MacroBridge_EA.mq4 (1.00), LPH_MacroTechnical_Fade_Context_v1.20.mq4 (1.20), LPH_MacroTechnical_MultiScanner_v1.mq4 (unspecified); MT5 components: LPH_MacroBridge_EA.mq5 (1.00), LPH_MacroTechnical_Fade_Context_v1.20.mq5 (1.20), LPH_MacroTechnical_MultiScanner_v1.mq5 (1.00).

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_MacroBridge_EA.mq4` (MT4)
Role: Expert Advisor Utility — Places NO Orders | Total configurable inputs: 10

- `MacroAPIUrl` (`string` = `""`) -- Full URL, e.g. https://host/api/mt4/macro-heatmap
- `ReadOnlyAPIToken` (`string` = `""`) -- Optional read-only token (never logged)
- `FetchIntervalSeconds` (`int` = `120`) -- Normal poll interval
- `RequestTimeoutMilliseconds` (`int` = `5000`) -- WebRequest timeout
- `StaleWarningHours` (`int` = `12`) -- AGING threshold (panel)
- `DisableSignalsAfterHours` (`int` = `36`) -- STALE threshold (panel)
- `MaxResponseBytes` (`int` = `262144`) -- Reject oversized responses
- `MaxBackoffSeconds` (`int` = `900`) -- Cap for retry backoff
- `EnableBridgeLogging` (`bool` = `true`) -- Print status transitions to Experts log
- `ShowBridgePanel` (`bool` = `true`) -- Draw a small status panel / Comment

### Configuration Inputs for `LPH_MacroBridge_EA.mq5` (MT5)
Role: Expert Advisor Utility — Places NO Orders | Total configurable inputs: 10

- `MacroAPIUrl` (`string` = `""`) -- Full URL, e.g. https://host/api/mt5/macro-heatmap
- `ReadOnlyAPIToken` (`string` = `""`) -- Optional read-only token (never logged)
- `FetchIntervalSeconds` (`int` = `120`) -- Normal poll interval
- `RequestTimeoutMilliseconds` (`int` = `5000`) -- WebRequest timeout
- `StaleWarningHours` (`int` = `12`) -- AGING threshold (panel)
- `DisableSignalsAfterHours` (`int` = `36`) -- STALE threshold (panel)
- `MaxResponseBytes` (`int` = `262144`) -- Reject oversized responses
- `MaxBackoffSeconds` (`int` = `900`) -- Cap for retry backoff
- `EnableBridgeLogging` (`bool` = `true`) -- Print status transitions to Experts log
- `ShowBridgePanel` (`bool` = `true`) -- Draw a small status panel / Comment

### Verified `.set` Presets Ready to Load
- **`LPH_MacroBridge_Default.set`**: MacroAPIUrl=https://limitless-ph-heatmap.onrender.com/api/mt4/macro-heatmap, ReadOnlyAPIToken=, FetchIntervalSeconds=120, RequestTimeoutMilliseconds=5000, StaleWarningHours=12
- **`LPH_MacroTechnical_ActiveTrader.set`**: Inp_Macro=----- Macro -----, MinMacroDifferential=20.0, MacroConflictTolerance=10.0, OverrideBaseCode=, OverrideQuoteCode=
- **`LPH_MacroTechnical_Default.set`**: Inp_Macro=----- Macro -----, MinMacroDifferential=20.0, MacroConflictTolerance=10.0, OverrideBaseCode=, OverrideQuoteCode=
- **`LPH_MacroTechnical_Fade_Context_Default.set`**: Inp_Macro=----- Macro -----, MinMacroDifferential=20.0, MacroConflictTolerance=10.0, OverrideBaseCode=, OverrideQuoteCode=
- **`Macrotechnical_Multiscanner.set`**: Section_Scanner_Config====== MULTI-PAIR SCANNER CONFIG =====, Symbol_List=EURUSD,GBPUSD,AUDUSD,NZDUSD,USDCAD,USDCHF,USDJPY,XAUUSD,AUDCHF,AUDNZD,GBPNZD,NZDCAD,NAS100,CADJPY,CHFJPY,NZDCHF,AUDCAD,AUDJPY,EURNZD,EURAUD,EURCHF,GBPJPY,GBPCAD,NZDJPY,CADCHF,EURGBP,EURCAD,EURJPY, Scan_Interval_Seconds=60, Section_TDI_Settings====== TDI PARAMETERS =====, RSI_Period=14

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Run ONE instance of LPH_MacroBridge_EA on any single utility chart (or use offline example cache CSV during weekend practice).
- Never mix MT4 and MT5 LPH_MacroTechnical_Core.mqh headers; follow the MT4/ and MT5/ folders cleanly.
- Separate optional scanners (LPH4 Multi-Scanner & Multi-Pair Quant Radar) live in their own packages and Complete Suite bundles.
- **Honest Note:** CRITICAL FIX IN THIS RELEASE: Earlier MT5 zips bundled the MQL4 LPH_MacroTechnical_Core.mqh (`StringGetChar`) causing compile failures; this updated package includes the MQL5-safe LPH_MacroTechnical_Core.mqh (`36,852` B).
- **Honest Note:** Inside the MT5 package, `LPH_MacroTechnical_Fade_Context_v1.20.mq5`, `LPH_MacroBridge_EA.mq5`, and the repository-fixed `LPH_MacroTechnical_MultiScanner_v1.mq5` (`src/mt5/`) all compile cleanly with 0 errors and 0 warnings against the included `LPH_MacroTechnical_Core.mqh`.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
