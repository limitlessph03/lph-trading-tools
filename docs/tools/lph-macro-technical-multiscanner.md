# LPH Macro-Technical Multi-Scanner & Fade Context Suite

> **Fundamental Macro Bias + Multi-Timeframe (D1/H4/H1/M15) Gate Alignment & Multi-Pair Radar**
> Version: `v1.20` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 659 KB` | Updated: `2026-11-12`

## Overview & Purpose

Synchronizes live macro currency strength differentials via LPH_MacroBridge_EA with chart-level D1/H4 50-EMA, TDI, NY session fade gates, and multi-pair scanners so traders only act when Macro + Technicals agree.

- **Target Users:** Swing and intraday FX/Gold traders who want macro bias and technical gates unified without tab switching.
- **Primary Markets:** 28 FX Pairs + XAUUSD (Gold)
- **Recommended Timeframes:** D1, H4, H1, M15 multi-timeframe gate engine; attach dashboard/scanner to any chart (H1/H4 recommended)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Experts/, MQL4/Indicators/, MQL5/Experts/, MQL5/Indicators/`
- **Required WebRequest Whitelist URLs:** `http://127.0.0.1:8080`
- **Required Include Headers (`Include/`):** `LPH_MacroTechnical_Core.mqh`
- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.

## Verified Visuals & Chart Examples

![LPH Macro-Technical + Fade Context panel on NZDJPYzero H4 showing Macro Base/Quote differentials, D1/H4/H1/M15 gates, NY Fade Context, and BUY READY - FAILED BREAKDOWN.](../../assets/screenshots/lph-macro-technical-multiscanner/macro_technical_fade_context_nzdjpy_h4.png)
*LPH Macro-Technical + Fade Context panel on NZDJPYzero H4 showing Macro Base/Quote differentials, D1/H4/H1/M15 gates, NY Fade Context, and BUY READY - FAILED BREAKDOWN.*

![Multi-panel workspace combining Multi-Pair Quant Radar, LPH4 H4/D1 Multi-Scanner (BUY READY / SELL READY), and LPH MacroTechnical Multi-Scanner.](../../assets/screenshots/lph-macro-technical-multiscanner/multiscanner_quant_radar_lph4.png)
*Multi-panel workspace combining Multi-Pair Quant Radar, LPH4 H4/D1 Multi-Scanner (BUY READY / SELL READY), and LPH MacroTechnical Multi-Scanner.*

![Live MT4 Alert popup log alongside Fade Context panel showing 'DO NOT CHASE - H4 EXTENDED (3.90 ATR)' and ALL GREEN / ALL RED multi-pair gate alerts.](../../assets/screenshots/lph-macro-technical-multiscanner/macro_technical_alerts_cadjpy.png)
*Live MT4 Alert popup log alongside Fade Context panel showing 'DO NOT CHASE - H4 EXTENDED (3.90 ATR)' and ALL GREEN / ALL RED multi-pair gate alerts.*

![Close-up of LPH4 H4/D1 Multi-Scanner highlighting an active SELL READY row on EURJPYzero with entry and TP1/TP2 projection levels.](../../assets/screenshots/lph-macro-technical-multiscanner/lph4_scanner_sell_ready_eurjpy.jpg)
*Close-up of LPH4 H4/D1 Multi-Scanner highlighting an active SELL READY row on EURJPYzero with entry and TP1/TP2 projection levels.*

## How It Works

- Architecture has 2 parts: LPH_MacroBridge_EA (Experts) writes shared macro CSV cache to Common/Files; Indicators (Fade Context v1.20 and MultiScanner_v1) read it locally.
- Decision engine enforces 4 sequential gates (D1 / Macro / Level / M15) plus NY Fade Context and H4 Extension checks ('DO NOT CHASE - H4 EXTENDED').
- Ships with BOTH platform-specific LPH_MacroTechnical_Core.mqh include headers (MQL4 32.5 KB placed alongside Indicators/Experts + Include, and MQL5-safe 36.8 KB) and verified .set presets.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_MacroBridge_EA.mq4` | MT4 | Expert Advisor Utility — Places NO Orders | 1.00 | Yes (`LPH_MacroBridge_EA.ex4`) | 10 |
| `LPH_MacroBridge_EA.mq5` | MT5 | Expert Advisor Utility — Places NO Orders | 1.00 | Yes (`LPH_MacroBridge_EA.ex5`) | 10 |
| `LPH_MacroTechnical_Fade_Context_v1.20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_MacroTechnical_Fade_Context_v1.20.ex4`) | 93 |
| `LPH_MacroTechnical_Fade_Context_v1.20.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_MacroTechnical_Fade_Context_v1.20.ex5`) | 105 |
| `LPH_MacroTechnical_MultiScanner_v1.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_MacroTechnical_MultiScanner_v1.ex4`) | 23 |
| `LPH_MacroTechnical_MultiScanner_v1.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_MacroTechnical_MultiScanner_v1.ex5`) | 20 |

## MT4 vs MT5 Parity Notes

- MT4 components: LPH_MacroBridge_EA.mq4 (1.00), LPH_MacroTechnical_Fade_Context_v1.20.mq4 (1.20), LPH_MacroTechnical_MultiScanner_v1.mq4 (unspecified); MT5 components: LPH_MacroBridge_EA.mq5 (1.00), LPH_MacroTechnical_Fade_Context_v1.20.mq5 (1.20), LPH_MacroTechnical_MultiScanner_v1.mq5 (1.00).

## Verified Configuration Settings & Inputs

### `LPH_MacroBridge_EA.mq4` (MT4 — 10 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `MacroAPIUrl` | `string` | `""` | Full URL, e.g. https://host/api/mt4/macro-heatmap |
| General Settings | `ReadOnlyAPIToken` | `string` | `""` | Optional read-only token (never logged) |
| General Settings | `FetchIntervalSeconds` | `int` | `120` | Normal poll interval |
| General Settings | `RequestTimeoutMilliseconds` | `int` | `5000` | WebRequest timeout |
| General Settings | `StaleWarningHours` | `int` | `12` | AGING threshold (panel) |
| General Settings | `DisableSignalsAfterHours` | `int` | `36` | STALE threshold (panel) |
| General Settings | `MaxResponseBytes` | `int` | `262144` | Reject oversized responses |
| General Settings | `MaxBackoffSeconds` | `int` | `900` | Cap for retry backoff |
| General Settings | `EnableBridgeLogging` | `bool` | `true` | Print status transitions to Experts log |
| General Settings | `ShowBridgePanel` | `bool` | `true` | Draw a small status panel / Comment |

### `LPH_MacroBridge_EA.mq5` (MT5 — 10 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `MacroAPIUrl` | `string` | `""` | Full URL, e.g. https://host/api/mt5/macro-heatmap |
| General Settings | `ReadOnlyAPIToken` | `string` | `""` | Optional read-only token (never logged) |
| General Settings | `FetchIntervalSeconds` | `int` | `120` | Normal poll interval |
| General Settings | `RequestTimeoutMilliseconds` | `int` | `5000` | WebRequest timeout |
| General Settings | `StaleWarningHours` | `int` | `12` | AGING threshold (panel) |
| General Settings | `DisableSignalsAfterHours` | `int` | `36` | STALE threshold (panel) |
| General Settings | `MaxResponseBytes` | `int` | `262144` | Reject oversized responses |
| General Settings | `MaxBackoffSeconds` | `int` | `900` | Cap for retry backoff |
| General Settings | `EnableBridgeLogging` | `bool` | `true` | Print status transitions to Experts log |
| General Settings | `ShowBridgePanel` | `bool` | `true` | Draw a small status panel / Comment |

### `LPH_MacroTechnical_Fade_Context_v1.20.mq4` (MT4 — 93 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Macro | `MinMacroDifferential` | `double` | `20.0` | Provisional: min /differential/ for a regime |
| Macro | `MacroConflictTolerance` | `double` | `10.0` | Provisional: 7D tolerance vs 30D regime |
| Macro | `OverrideBaseCode` | `string` | `""` | Force base currency (blank = auto) |
| Macro | `OverrideQuoteCode` | `string` | `""` | Force quote currency (blank = auto) |
| Macro | `StaleWarningHours` | `int` | `12` | AGING threshold |
| Macro | `DisableSignalsAfterHours` | `int` | `36` | STALE threshold (disables directional labels) |
| Technical | `EMAPeriod` | `int` | `50` | — |
| Technical | `EMAAppliedPrice` | `ENUM_APPLIED_PRICE` | `PRICE_CLOSE` | — |
| Technical | `EMANeutralToleranceATR` | `double` | `0.05` | ATR-scaled neutral band around the EMA |
| Technical | `TDIRSIPeriod` | `int` | `14` | — |
| Technical | `TDIPriceLinePeriod` | `int` | `2` | — |
| Technical | `TDISignalLinePeriod` | `int` | `7` | — |
| Technical | `TDIMarketBaseLinePeriod` | `int` | `40` | — |
| Technical | `TDIPrice` | `ENUM_APPLIED_PRICE` | `PRICE_CLOSE` | — |
| Technical | `ExtensionATRPeriod` | `int` | `14` | Provisional research setting |
| Technical | `H4PullbackZoneATR` | `double` | `0.50` | Provisional research setting |
| Technical | `H4MaxWatchExtensionATR` | `double` | `1.25` | Provisional research setting |
| Technical | `H4ExtendedThresholdATR` | `double` | `1.50` | Provisional research setting |
| Technical | `H4InvalidationToleranceATR` | `double` | `0.25` | Provisional research setting |
| Technical | `EnableExtensionFilter` | `bool` | `true` | — |
| Technical | `EnableM15TriggerModule` | `bool` | `true` | — |
| Technical | `M15TriggerLookbackBars` | `int` | `4` | — |
| Ny Fade Context | `EnableFadeModule` | `bool` | `true` | — |
| Ny Fade Context | `DailySlopeLookback` | `int` | `5` | Closed D1 EMA slope lookback |
| Ny Fade Context | `DailySlopeATRPeriod` | `int` | `14` | — |
| Ny Fade Context | `DailySlopeThresholdATR` | `double` | `0.15` | /EMA slope//D1 ATR per bar |
| Ny Fade Context | `LondonOpenHour` | `int` | `7` | Broker server time |
| Ny Fade Context | `LondonOpenMinute` | `int` | `0` | — |
| Ny Fade Context | `NyOpenHour` | `int` | `13` | Broker server time |
| Ny Fade Context | `NyOpenMinute` | `int` | `0` | — |
| ... | *+63 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_MacroTechnical_Fade_Context_v1.20.mq5` (MT5 — 105 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Macro | `MinMacroDifferential` | `double` | `20.0` | Provisional: min /differential/ for a regime |
| Macro | `MacroConflictTolerance` | `double` | `10.0` | Provisional: 7D tolerance vs 30D regime |
| Macro | `OverrideBaseCode` | `string` | `""` | Force base currency (blank = auto) |
| Macro | `OverrideQuoteCode` | `string` | `""` | Force quote currency (blank = auto) |
| Macro | `StaleWarningHours` | `int` | `12` | AGING threshold |
| Macro | `DisableSignalsAfterHours` | `int` | `36` | STALE threshold (disables directional labels) |
| Technical | `EMAPeriod` | `int` | `50` | — |
| Technical | `EMAAppliedPrice` | `ENUM_APPLIED_PRICE` | `PRICE_CLOSE` | — |
| Technical | `EMANeutralToleranceATR` | `double` | `0.05` | ATR-scaled neutral band around the EMA |
| Technical | `TDIRSIPeriod` | `int` | `14` | — |
| Technical | `TDIPriceLinePeriod` | `int` | `2` | — |
| Technical | `TDISignalLinePeriod` | `int` | `7` | — |
| Technical | `TDIMarketBaseLinePeriod` | `int` | `40` | — |
| Technical | `TDIPrice` | `ENUM_APPLIED_PRICE` | `PRICE_CLOSE` | — |
| Technical | `ExtensionATRPeriod` | `int` | `14` | Provisional research setting |
| Technical | `H4PullbackZoneATR` | `double` | `0.50` | Provisional research setting |
| Technical | `H4MaxWatchExtensionATR` | `double` | `1.25` | Provisional research setting |
| Technical | `H4ExtendedThresholdATR` | `double` | `1.50` | Provisional research setting |
| Technical | `H4InvalidationToleranceATR` | `double` | `0.25` | Provisional research setting |
| Technical | `EnableExtensionFilter` | `bool` | `true` | — |
| Technical | `EnableM15TriggerModule` | `bool` | `true` | — |
| Technical | `M15TriggerLookbackBars` | `int` | `4` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendADXPeriod` | `int` | `14` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendADXMin` | `double` | `20.0` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendERPeriod` | `int` | `10` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendERMin` | `double` | `0.30` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendChopPeriod` | `int` | `14` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendChopMax` | `double` | `61.8` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendEMAFast` | `int` | `8` | — |
| Adx Realtrend (H4 Evidence Gate) | `RealTrendEMASlow` | `int` | `20` | — |
| ... | *+75 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

*Full input tables for all 6 modules are stored in `docs/generated/lph-macro-technical-multiscanner.evidence.json`.*

## Included `.set` Presets & Configuration Examples

- **`LPH_MacroBridge_Default.set`** (10 parameters): `MacroAPIUrl=https://limitless-ph-heatmap.onrender.com/api/mt4/macro-heatmap`, `ReadOnlyAPIToken=`, `FetchIntervalSeconds=120`, `RequestTimeoutMilliseconds=5000`, `StaleWarningHours=12`, `DisableSignalsAfterHours=36`
- **`LPH_MacroTechnical_ActiveTrader.set`** (59 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`LPH_MacroTechnical_Default.set`** (59 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`LPH_MacroTechnical_Fade_Context_Default.set`** (99 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`Macrotechnical_Multiscanner.set`** (28 parameters): `Section_Scanner_Config====== MULTI-PAIR SCANNER CONFIG =====`, `Symbol_List=EURUSD,GBPUSD,AUDUSD,NZDUSD,USDCAD,USDCHF,USDJPY,XAUUSD,AUDCHF,AUDNZD,GBPNZD,NZDCAD,NAS100,CADJPY,CHFJPY,NZDCHF,AUDCAD,AUDJPY,EURNZD,EURAUD,EURCHF,GBPJPY,GBPCAD,NZDJPY,CADCHF,EURGBP,EURCAD,EURJPY`, `Scan_Interval_Seconds=60`, `Section_TDI_Settings====== TDI PARAMETERS =====`, `RSI_Period=14`, `RSI_Price_Line_MA=2`

## Best Practices & Workflow Tips

- Run ONE instance of LPH_MacroBridge_EA on any single utility chart (or use offline example cache CSV during weekend practice).
- Never mix MT4 and MT5 LPH_MacroTechnical_Core.mqh headers; follow the MT4/ and MT5/ folders cleanly.
- Separate optional scanners (LPH4 Multi-Scanner & Multi-Pair Quant Radar) live in their own packages and Complete Suite bundles.

## Honest Caveats & Risk Reminders

- CRITICAL FIX IN THIS RELEASE: Earlier MT5 zips bundled the MQL4 LPH_MacroTechnical_Core.mqh (`StringGetChar`) causing compile failures; this updated package includes the MQL5-safe LPH_MacroTechnical_Core.mqh (`36,852` B).
- Inside the MT5 package, `LPH_MacroTechnical_Fade_Context_v1.20.mq5`, `LPH_MacroBridge_EA.mq5`, and the repository-fixed `LPH_MacroTechnical_MultiScanner_v1.mq5` (`src/mt5/`) all compile cleanly with 0 errors and 0 warnings against the included `LPH_MacroTechnical_Core.mqh`.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
