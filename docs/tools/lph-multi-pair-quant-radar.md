# Multi-Pair Quant Radar v3.81 (MT4 & MT5)

> **16–24 Symbol Real-Time Pullback & Deep-Path Probability Scanner (Standalone & Suite Module)**
> Version: `v3.81` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 133 KB` | Updated: `Nov 2026`

## Overview & Purpose

Scans up to 24 currency pairs, Gold, Indices, and Crypto simultaneously on H4 to spot which symbols have reached their statistically validated Trigger (0.5x ATR), Value Zone (Zone 1), or Deep Path correction zones.

- **Target Users:** Traders monitoring many instruments who only want to open charts that are currently in statistical value zones.
- **Primary Markets:** Up to 24 configurable symbols (FX Majors/Crosses, XAUUSD, US30, NAS100, BTCUSD)
- **Recommended Timeframes:** H4 default (configurable)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Indicators/, MQL5/Indicators/`

## Verified Visuals & Chart Examples

![Multi-Pair Quant Radar top-left table showing MONITORING, DEEP PATH, IN VALUE ZONE, SHALLOW BOUNCE, P(CLEAN), P(DEEP), and Target Zones.](../../assets/screenshots/lph-multi-pair-quant-radar/quant_radar_and_scanners.png)
*Multi-Pair Quant Radar top-left table showing MONITORING, DEEP PATH, IN VALUE ZONE, SHALLOW BOUNCE, P(CLEAN), P(DEEP), and Target Zones.*

![Multi-Pair Quant Radar paired with LPH MacroTechnical Multi-Scanner and LPH4 H4/D1 Multi-Scanner.](../../assets/screenshots/lph-multi-pair-quant-radar/quant_radar_h4_table.png)
*Multi-Pair Quant Radar paired with LPH MacroTechnical Multi-Scanner and LPH4 H4/D1 Multi-Scanner.*

## How It Works

- Computes Clean Revert P(CLEAN) vs Deep Correction P(DEEP), exact TRIGGER price, TARGET ZONE range, and empirical sample count per symbol.
- Automatically handles broker symbol prefixes/suffixes (e.g., `zero`, `.a`, `m`) and renders `[SH]` symbol history notices when needed.
- Clicks/glances tell you whether a pair is `MONITORING`, `TRIGGER HIT`, `IN VALUE ZONE`, or `DEEP PATH` — places zero orders.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `Multi-Pair_Quant_Radar_MT4_v3_81.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 3.81 | Yes (`Multi-Pair_Quant_Radar_MT4_v3_81.ex4`) | 26 |
| `Multi-Pair_Quant_Radar_MT5_v3_81.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 3.81 | Yes (`Multi-Pair_Quant_Radar_MT5_v3_81.ex5`) | 26 |

## Verified Configuration Settings & Inputs

### `Multi-Pair_Quant_Radar_MT4_v3_81.mq4` (MT4 — 26 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Inputs (MT4 extern) | `InpSymbolsList` | `string` | `"XAUUSD,EURUSD,GBPUSD,USDJPY,AUDUSD,USDCAD,USDCHF,NZDUSD,BTCUSD,US30,NAS100"` | 1. Watchlist (comma-separated) |
| Inputs (MT4 extern) | `InpScanTF` | `int` | `PERIOD_H4` | Timeframe to scan (M15..MN1 values, e.g. PERIOD_H4) |
| Inputs (MT4 extern) | `InpTimerSeconds` | `int` | `5` | Refresh interval (seconds) |
| Inputs (MT4 extern) | `InpAutoResolveSymbols` | `bool` | `true` | Auto-resolve broker suffix/prefix symbols (must be in Market Watch) |
| Inputs (MT4 extern) | `InpHistoryBars` | `int` | `3000` | History bars per symbol (min 500) |
| Inputs (MT4 extern) | `InpEMA8` | `int` | `8` | 2. Strategy & filter settings |
| Inputs (MT4 extern) | `InpEMA20` | `int` | `20` | — |
| Inputs (MT4 extern) | `InpEMA50` | `int` | `50` | — |
| Inputs (MT4 extern) | `InpATR` | `int` | `14` | — |
| Inputs (MT4 extern) | `InpDeepATR` | `double` | `0.50` | Deep trigger (x ATR below event) |
| Inputs (MT4 extern) | `InpZone1ATR` | `double` | `1.50` | Zone 1 (x ATR below event) |
| Inputs (MT4 extern) | `InpZone2ATR` | `double` | `2.60` | Zone 2 (x ATR below event) |
| Inputs (MT4 extern) | `InpSurvBars` | `int` | `12` | Survival lookahead bars |
| Inputs (MT4 extern) | `InpMaxEventAgeBars` | `int` | `24` | Max event age to display |
| Inputs (MT4 extern) | `InpUseSlopeFilter` | `bool` | `true` | Filter by EMA50 slope |
| Inputs (MT4 extern) | `InpMinSlopeATR` | `double` | `0.05` | — |
| Inputs (MT4 extern) | `InpMinSample` | `int` | `30` | Events needed before P(%) is reliable (else greyed, marked *) |
| Inputs (MT4 extern) | `InpAlertPopup` | `bool` | `true` | 3. Smart alerts |
| Inputs (MT4 extern) | `InpAlertPush` | `bool` | `false` | — |
| Inputs (MT4 extern) | `InpAlertSound` | `bool` | `true` | — |
| Inputs (MT4 extern) | `InpPanelCorner` | `int` | `CORNER_LEFT_UPPER` | 4. Scanner dashboard UI |
| Inputs (MT4 extern) | `InpPanelX` | `int` | `20` | — |
| Inputs (MT4 extern) | `InpPanelY` | `int` | `35` | — |
| Inputs (MT4 extern) | `InpRowHeight` | `int` | `22` | — |
| Inputs (MT4 extern) | `InpTriggerColor` | `color` | `C'255` | — |
| Inputs (MT4 extern) | `InpZoneColor` | `color` | `C'255` | — |

### `Multi-Pair_Quant_Radar_MT5_v3_81.mq5` (MT5 — 26 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Inputs | `InpSymbolsList` | `string` | `"XAUUSD,EURUSD,GBPUSD,USDJPY,AUDUSD,USDCAD,USDCHF,NZDUSD,BTCUSD,US30,NAS100"` | Comma-separated Symbol List |
| Inputs | `InpScanTF` | `ENUM_TIMEFRAMES` | `PERIOD_H4` | Timeframe to Scan (H4, D1, H1) |
| Inputs | `InpTimerSeconds` | `int` | `5` | Refresh Interval (Seconds) |
| Inputs | `InpAutoResolveSymbols` | `bool` | `true` | Auto-resolve broker suffix/prefix symbols |
| Inputs | `InpHistoryBars` | `int` | `3000` | History bars per symbol (min 500) - small windows give meaningless % |
| Inputs | `InpEMA8` | `int` | `8` | — |
| Inputs | `InpEMA20` | `int` | `20` | — |
| Inputs | `InpEMA50` | `int` | `50` | — |
| Inputs | `InpATR` | `int` | `14` | — |
| Inputs | `InpDeepATR` | `double` | `0.50` | Deep Trigger (x ATR below event) |
| Inputs | `InpZone1ATR` | `double` | `1.50` | Zone 1 (x ATR below event) |
| Inputs | `InpZone2ATR` | `double` | `2.60` | Zone 2 (x ATR below event) |
| Inputs | `InpSurvBars` | `int` | `12` | Survival lookahead bars |
| Inputs | `InpMaxEventAgeBars` | `int` | `24` | Max event age to display |
| Inputs | `InpUseSlopeFilter` | `bool` | `true` | Filter by EMA50 slope |
| Inputs | `InpMinSlopeATR` | `double` | `0.05` | — |
| Inputs | `InpMinSample` | `int` | `30` | Events needed before P(%) is treated as reliable (else greyed, marked *) |
| Inputs | `InpAlertPopup` | `bool` | `true` | Desktop Popup Alert |
| Inputs | `InpAlertPush` | `bool` | `false` | Push Notification to Mobile App |
| Inputs | `InpAlertSound` | `bool` | `true` | Sound Audio Alert |
| Inputs | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_LEFT_UPPER` | Dashboard Corner |
| Inputs | `InpPanelX` | `int` | `20` | Dashboard X Offset (pixels) |
| Inputs | `InpPanelY` | `int` | `35` | Dashboard Y Offset (pixels) |
| Inputs | `InpRowHeight` | `int` | `22` | Table Row Height |
| Inputs | `InpTriggerColor` | `color` | `C'255` | Trigger Color |
| Inputs | `InpZoneColor` | `color` | `C'255` | Zone Color |

## Best Practices & Workflow Tips

- Keep Market Watch populated with your target symbols before loading the indicator so `SymbolSelect` finds every pair immediately.
- Check `SAMPLE` count (`40–72 ev`) before prioritizing a Deep Path alert.
- Keep only one heavy scanner per terminal on slower VPS instances.

## Honest Caveats & Risk Reminders

- Packaged cleanly as a standalone download (`files/LPH_MultiPair_Quant_Radar.zip`) and included inside the MT4 Complete Suite & MT5 Indicator Library bundles.
- Read-only scanner — does not execute orders.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
