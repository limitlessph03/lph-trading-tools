# LPH Manual Tradability Advisor & Multi-Asset Filter (v0.10 / v0.20)

> **Regime Orderliness, Chop & Spread-Cost Gatekeeper (Included in Risk Utilities & Indicator Libraries)**
> Version: `v0.10 / v0.20` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 5.1 MB` | Updated: `Nov 2026`

## Overview & Purpose

Prevents forced trades in choppy or expensive spreads by grading market regime orderliness 0–100 using Efficiency Ratio (ER20), moving average cross count (Cross16), ATR volatility ratio, and Spread/ATR% cost.

- **Target Users:** Discretionary trend and pullback traders who struggle with losing streaks in sideways chop.
- **Primary Markets:** Single-chart (`v0_10`) or 20-asset scanner (`MultiAsset v0_20`) across FX, Gold, and Indices
- **Recommended Timeframes:** H1 closed bars (2-bar regime confirmation)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Indicators/, MQL5/Indicators/`

## Verified Visuals & Chart Examples

![LPH Manual Tradability single-chart panel showing ORDERLY Score 90/100, ER20 0.37, Cross16 0, ATR ratio 1.44x, Spread/ATR 2.8%.](../../assets/screenshots/lph-manual-tradability-advisor/manual_tradability_usdchf.png)
*LPH Manual Tradability single-chart panel showing ORDERLY Score 90/100, ER20 0.37, Cross16 0, ATR ratio 1.44x, Spread/ATR 2.8%.*

![Bottom-right Multi-Asset Tradability table ranking 20 pairs (ORDERLY 7, CAUTION 13, CHAOTIC 0) alongside LPH scanners.](../../assets/screenshots/lph-manual-tradability-advisor/multi_asset_tradability_table.png)
*Bottom-right Multi-Asset Tradability table ranking 20 pairs (ORDERLY 7, CAUTION 13, CHAOTIC 0) alongside LPH scanners.*

## How It Works

- Labels market regime as `ORDERLY` (clean directional structure), `CAUTION` (mixed/elevated cost), or `CHAOTIC` (excess chop / high crosses / extreme cost).
- `v0_20 MultiAsset` scans 20 instruments in one right-hand table displaying State, Score/100, ER20, X16, ATRx, and Cost%.
- Displays explicit safety footer: `NEWS / PROP FLOOR: MANUAL CHECK — ADVISORY ONLY. NOT A TRADE SIGNAL.`

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Manual_Tradability_Advisor_v0_10.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.10 | Yes (`LPH_Manual_Tradability_Advisor_v0_10.ex5`) | 8 |
| `LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.10 | Yes (`LPH_Manual_Tradability_Advisor_v0_10_MT4.ex4`) | 9 |
| `LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.20 | Yes (`LPH_Manual_Tradability_MultiAsset_MT4_v0_20.ex4`) | 14 |
| `LPH_Manual_Tradability_MultiAsset_MT5_v0_20.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.20 | Yes (`LPH_Manual_Tradability_MultiAsset_MT5_v0_20.ex5`) | 14 |

## MT4 vs MT5 Parity Notes

- MT4 components: LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4 (0.10), LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4 (0.20); MT5 components: LPH_Manual_Tradability_Advisor_v0_10.mq5 (0.10), LPH_Manual_Tradability_MultiAsset_MT5_v0_20.mq5 (0.20).

## Verified Configuration Settings & Inputs

### `LPH_Manual_Tradability_Advisor_v0_10.mq5` (MT5 — 8 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpEvaluationTF` | `ENUM_TIMEFRAMES` | `PERIOD_H1` | — |
| General Settings | `InpHistoryBars` | `int` | `240` | — |
| General Settings | `InpRefreshSeconds` | `int` | `20` | — |
| General Settings | `InpStaleQuoteSeconds` | `int` | `180` | — |
| General Settings | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_RIGHT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `20` | — |
| General Settings | `InpPanelY` | `int` | `35` | — |
| General Settings | `InpWriteResearchLog` | `bool` | `false` | — |

### `LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4` (MT4 — 9 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpEvaluationTF` | `ENUM_TIMEFRAMES` | `PERIOD_H1` | — |
| General Settings | `InpHistoryBars` | `int` | `240` | — |
| General Settings | `InpRefreshSeconds` | `int` | `20` | — |
| General Settings | `InpStaleQuoteSeconds` | `int` | `180` | — |
| General Settings | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_RIGHT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `20` | — |
| General Settings | `InpPanelY` | `int` | `35` | — |
| General Settings | `InpWriteResearchLog` | `bool` | `false` | — |
| General Settings | `InpPriorSpreadFallback` | `bool` | `true` | — |

### `LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4` (MT4 — 14 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpSymbolsCSV` | `string` | `"XAUUSD,EURUSD,EURCHF,USDCAD,USDCHF,BTCUSD"` | — |
| General Settings | `InpScanMarketWatch` | `bool` | `false` | false = list above; true = first symbols in Market Watch |
| General Settings | `InpMaxAssets` | `int` | `12` | hard-capped at MAX_ASSETS |
| General Settings | `InpEvaluationTF` | `ENUM_TIMEFRAMES` | `PERIOD_H1` | — |
| General Settings | `InpHistoryBars` | `int` | `240` | — |
| General Settings | `InpRefreshSeconds` | `int` | `20` | — |
| General Settings | `InpStaleQuoteSeconds` | `int` | `180` | — |
| General Settings | `InpRequireNewQuoteSinceAttach` | `bool` | `true` | — |
| General Settings | `InpPriorSpreadFallback` | `bool` | `true` | — |
| General Settings | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_RIGHT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `15` | — |
| General Settings | `InpPanelY` | `int` | `30` | — |
| General Settings | `InpFontSize` | `int` | `9` | — |
| General Settings | `InpWriteResearchLog` | `bool` | `false` | — |

### `LPH_Manual_Tradability_MultiAsset_MT5_v0_20.mq5` (MT5 — 14 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpSymbolsCSV` | `string` | `"XAUUSD,EURUSD,EURCHF,USDCAD,USDCHF,BTCUSD"` | — |
| General Settings | `InpScanMarketWatch` | `bool` | `false` | false = list above; true = first symbols in Market Watch |
| General Settings | `InpMaxAssets` | `int` | `12` | hard-capped at MAX_ASSETS |
| General Settings | `InpEvaluationTF` | `ENUM_TIMEFRAMES` | `PERIOD_H1` | — |
| General Settings | `InpHistoryBars` | `int` | `240` | — |
| General Settings | `InpRefreshSeconds` | `int` | `20` | — |
| General Settings | `InpStaleQuoteSeconds` | `int` | `180` | — |
| General Settings | `InpRequireNewQuoteSinceAttach` | `bool` | `true` | — |
| General Settings | `InpPriorSpreadFallback` | `bool` | `true` | — |
| General Settings | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_RIGHT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `15` | — |
| General Settings | `InpPanelY` | `int` | `30` | — |
| General Settings | `InpFontSize` | `int` | `9` | — |
| General Settings | `InpWriteResearchLog` | `bool` | `false` | — |

## Included `.set` Presets & Configuration Examples

- **`lph multiasset tradability 2.set`** (14 parameters): `InpSymbolsCSV=XAUUSDzero,EURUSDzero,EURCHFzero,USDCADzero,USDCHFzero,BTCUSD,GBPUSDzero,XAGUSDzero,NAS100,SP500,AUDUSDzero,NZDUSDzero`, `InpScanMarketWatch=false`, `InpMaxAssets=12`, `InpEvaluationTF=60`, `InpHistoryBars=240`, `InpRefreshSeconds=60`
- **`lph multiasset tradability.set`** (14 parameters): `InpSymbolsCSV=EURUSDzero,GBPUSDzero,AUDUSDzero,USDCADzero,USDCHFzero,USDJPYzero,XAUUSD,BTCUSD,NAS100,SP500,CADJPYzero,USWTIzero`, `InpScanMarketWatch=false`, `InpMaxAssets=23`, `InpEvaluationTF=60`, `InpHistoryBars=240`, `InpRefreshSeconds=60`

## Best Practices & Workflow Tips

- Use `ORDERLY` as a pre-trade permission filter before looking for entries with TrendFib, Zones, or MacroTechnical.
- Respect the `Cost%` (Spread-to-ATR) column during rollover/Asian hours so spread friction does not eat expected edge.
- Never mistake an `ORDERLY` score for direction — it measures *tradability/structure quality*, not Bullish vs Bearish.

## Honest Caveats & Risk Reminders

- Does NOT automatically check economic news calendar or prop-firm daily loss floor — always verify those manually as reminded on-screen.
- Installed under `MQL4/Indicators` or `MQL5/Indicators` (non-trading indicator).
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
