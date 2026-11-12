# LPH Analysis & Risk Utilities Suite (MT4)

> **Open-Position Pain Triage, Hedge Recovery Planning, Trade Manager & Tradability Filtering**
> Version: `v2.0.0 (Clean MT4)` | Platform: `MT4` | Archive Size: `ZIP • 5.1 MB` | Updated: `Nov 2026`

## Overview & Purpose

A risk-control toolkit featuring the Open Position Pain/Risk Dashboard v4.4, Hedge Recovery Planners (v1.8/v2.0), Portfolio Pain Hedge Planner, Manual Tradability Filter (FX/Multi-Asset), and Manual Trade Manager Panel.

- **Target Users:** Traders managing open drawdown, multi-pair exposure, lot-sizing risk, or messy range markets.
- **Primary Markets:** Account-wide multi-symbol monitoring (FX, Gold, Indices, Crypto)
- **Recommended Timeframes:** Any chart timeframe (Pain Dashboard monitors all open positions across the terminal)
- **Execution Safety Classification:** **Active Order Execution Utility / Hedge EA** (Verify in Strategy Tester & Demo before live use)
- **MetaTrader Install Destinations:** `MQL4/Experts/, MQL4/Indicators/`

## Verified Visuals & Chart Examples

![LPH Open Positions Pain Dashboard fullscreen triage view ranking worst tickets by Pain Score, symbol exposure summary, and action guide.](../../assets/screenshots/lph-analysis-risk-utilities/pain_risk_dashboard_fullscreen.jpg)
*LPH Open Positions Pain Dashboard fullscreen triage view ranking worst tickets by Pain Score, symbol exposure summary, and action guide.*

![In-chart compact view of LPH Open Position Pain / Risk Dashboard overlaid cleanly in the upper right of EURUSDzero H4.](../../assets/screenshots/lph-analysis-risk-utilities/pain_risk_dashboard_eurusd_h4.jpg)
*In-chart compact view of LPH Open Position Pain / Risk Dashboard overlaid cleanly in the upper right of EURUSDzero H4.*

![LPH Manual Tradability Advisor showing ORDERLY regime (Score 90/100, ER20 0.37, Cross16 0, Spread/ATR 2.8%) on USDCHF.](../../assets/screenshots/lph-analysis-risk-utilities/manual_tradability_usdchf.png)
*LPH Manual Tradability Advisor showing ORDERLY regime (Score 90/100, ER20 0.37, Cross16 0, Spread/ATR 2.8%) on USDCHF.*

## How It Works

- Open Position Pain Risk Dashboard v4.4 ranks every open ticket and symbol by composite 'Pain Score' (P/L, adverse ATR distance, volatility) and recommends REDUCE / HEDGE WAIT / MAIN DD DRIVER actions without placing any orders.
- Manual Tradability Advisor v0.10 / MultiAsset v0.20 classifies market state as ORDERLY / CAUTION / CHAOTIC using efficiency ratio (ER20), EMA crosses, and spread/ATR cost.
- Hedge Recovery Planner v2.0 DUAL_OUTCOME & TradeManager Panel assist manual recovery zone visualization and structured risk management.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Dynamic_PL_Audit_Patch 1.2.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.11 | Yes (`LPH_Dynamic_PL_Audit_Patch 1.2.ex4`) | 14 |
| `LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.80 | Yes (`LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE.ex4`) | 40 |
| `LPH_Hedge_Recovery_Planner_v2_0_DUAL_OUTCOME.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.00 | Yes (`LPH_Hedge_Recovery_Planner_v2_0_DUAL_OUTCOME.ex4`) | 43 |
| `LPH_Hedge_Risk_Manager_MT4_v1.00.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Hedge_Risk_Manager_MT4_v1.00.ex4`) | 26 |
| `LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.10 | Yes (`LPH_Manual_Tradability_Advisor_v0_10_MT4.ex4`) | 9 |
| `LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.20 | Yes (`LPH_Manual_Tradability_MultiAsset_MT4_v0_20.ex4`) | 14 |
| `LPH_Open_Position_Pain_Risk_Dashboard_v4_3_RECOVERY.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | unspecified | Yes (`LPH_Open_Position_Pain_Risk_Dashboard_v4_3_RECOVERY.ex4`) | 67 |
| `LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | unspecified | Yes (`LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE.ex4`) | 74 |
| `LPH_Portfolio_Pain_Hedge_Planner_v1_0.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.00 | Yes (`LPH_Portfolio_Pain_Hedge_Planner_v1_0.ex4`) | 27 |
| `LPH_TradeManager_Panel.mq4` | MT4 | Expert Advisor (Active Order / Trade Protection Utility) | 1.10 | Yes (`LPH_TradeManager_Panel.ex4`) | 14 |

## Verified Configuration Settings & Inputs

### `LPH_Dynamic_PL_Audit_Patch 1.2.mq4` (MT4 — 14 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Input Parameters | `AtrPeriod` | `int` | `14` | — |
| Input Parameters | `AtrMultiplier` | `double` | `0.15` | — |
| Input Parameters | `AuditTimeframe` | `ENUM_TIMEFRAMES` | `PERIOD_CURRENT` | — |
| Input Parameters | `MinimumCashTolerance` | `double` | `0.02` | — |
| Input Parameters | `SystemToleranceFactor` | `double` | `1.00` | — |
| Input Parameters | `IncludeSwapCommission` | `bool` | `true` | — |
| Input Parameters | `MaxRowsOnChart` | `int` | `30` | — |
| Input Parameters | `EnableTimerRefresh` | `bool` | `true` | — |
| Input Parameters | `TimerRefreshSeconds` | `int` | `2` | — |
| Input Parameters | `ClearCommentOnRemove` | `bool` | `true` | — |
| Input Parameters | `UseAtrTolerance` | `bool` | `false` | — |
| Input Parameters | `RateDriftPercent` | `double` | `0.20` | — |
| Input Parameters | `MaxCommissionPerLot` | `double` | `8.0` | — |
| Input Parameters | `MaxSwapPerLotPerDay` | `double` | `25.0` | — |

### `LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE.mq4` (MT4 — 40 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Scan Settings | `UseOnlyLosingTrades` | `bool` | `true` | true = average losing trades only |
| Scan Settings | `CloseAllUsesAllSymbolTrades` | `bool` | `true` | true = close-all projection includes winning/open trades too |
| Scan Settings | `MagicNumberFilter` | `int` | `-1` | -1 = all magic numbers |
| Scan Settings | `IncludeManualTrades` | `bool` | `true` | include magic number 0 |
| Scan Settings | `RefreshSeconds` | `int` | `5` | — |
| Recovery / Hedge Settings | `ProfitBufferMoney` | `double` | `5.0` | target close-all profit after recovery |
| Recovery / Hedge Settings | `UseBasketBasedTPSL` | `bool` | `true` | true = TP/SL based on close-all basket P/L, not pure ATR |
| Recovery / Hedge Settings | `HedgeSL_CloseAllLossMoney` | `double` | `-100.0` | close-all loss target if hedge fails at SL |
| Recovery / Hedge Settings | `MaxBasketTargetATR` | `double` | `4.00` | flag target as too far if BE/profit target is beyond this ATR distance |
| Recovery / Hedge Settings | `ATRTimeframe` | `int` | `PERIOD_H1` | — |
| Recovery / Hedge Settings | `ATRPeriod` | `int` | `14` | — |
| Recovery / Hedge Settings | `ConservativeTargetATR` | `double` | `0.50` | — |
| Recovery / Hedge Settings | `BalancedTargetATR` | `double` | `1.00` | — |
| Recovery / Hedge Settings | `ExtendedTargetATR` | `double` | `1.50` | — |
| Recovery / Hedge Settings | `HedgeSL_ATR_Multiple` | `double` | `0.75` | — |
| Recovery / Hedge Settings | `WorstGuardSL_ATR_Multiple` | `double` | `0.50` | — |
| Recovery / Hedge Settings | `ReduceFirstPercent` | `double` | `50.0` | DEPRECATED v1.8: no longer used for the fallback message. Kept only so existing saved input sets don't break. See Section_DynamicReduce below. |
| Recovery / Hedge Settings | `MaxHedgeToNetMultiplier` | `double` | `1.50` | — |
| Lot Control | `MinManualHedgeLot` | `double` | `0.01` | — |
| Lot Control | `MaxRecommendedHedgeLot` | `double` | `5.00` | — |
| Lot Control | `RoundLotUp` | `bool` | `true` | — |
| Display | `ShowDashboard` | `bool` | `true` | — |
| Display | `DrawRecoveryLines` | `bool` | `true` | — |
| Display | `AlertsEnabled` | `bool` | `false` | — |
| Display | `AlertLossMoney` | `double` | `-100.0` | — |
| Display | `PanelX` | `int` | `10` | — |
| Display | `PanelY` | `int` | `20` | — |
| Display | `PanelWidth` | `int` | `860` | widened in v1.8 for the new deposit/survive lines |
| Display | `PanelHeight` | `int` | `520` | heightened in v1.8 for the new deposit/survive lines |
| Display | `FontName` | `string` | `"Consolas"` | — |
| ... | *+10 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Hedge_Recovery_Planner_v2_0_DUAL_OUTCOME.mq4` (MT4 — 43 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Scan Settings | `UseOnlyLosingTrades` | `bool` | `true` | true = average losing trades only |
| Scan Settings | `CloseAllUsesAllSymbolTrades` | `bool` | `true` | true = close-all projection includes winning/open trades too |
| Scan Settings | `MagicNumberFilter` | `int` | `-1` | -1 = all magic numbers |
| Scan Settings | `IncludeManualTrades` | `bool` | `true` | include magic number 0 |
| Scan Settings | `RefreshSeconds` | `int` | `5` | — |
| Plan Stability (New In V2.0) | `FreezeMode` | `int` | `1` | — |
| Plan Stability (New In V2.0) | `FreezeTimeframe` | `ENUM_TIMEFRAMES` | `PERIOD_H1` | bar cadence for new-bar freeze |
| Plan Stability (New In V2.0) | `ManualRecompute` | `bool` | `false` | flip true to force a one-shot snapshot in manual mode |
| Recovery / Hedge Settings | `ProfitBufferMoney` | `double` | `5.0` | target close-all profit after recovery |
| Recovery / Hedge Settings | `UseBasketBasedTPSL` | `bool` | `true` | true = TP/SL based on close-all basket P/L, not pure ATR |
| Recovery / Hedge Settings | `HedgeSL_CloseAllLossMoney` | `double` | `-100.0` | close-all loss target if hedge fails at SL |
| Recovery / Hedge Settings | `MaxBasketTargetATR` | `double` | `4.00` | flag target as too far if BE/profit target is beyond this ATR distance |
| Recovery / Hedge Settings | `ATRTimeframe` | `int` | `PERIOD_H1` | — |
| Recovery / Hedge Settings | `ATRPeriod` | `int` | `14` | — |
| Recovery / Hedge Settings | `ConservativeTargetATR` | `double` | `0.50` | — |
| Recovery / Hedge Settings | `BalancedTargetATR` | `double` | `1.00` | — |
| Recovery / Hedge Settings | `ExtendedTargetATR` | `double` | `1.50` | — |
| Recovery / Hedge Settings | `HedgeSL_ATR_Multiple` | `double` | `0.75` | — |
| Recovery / Hedge Settings | `WorstGuardSL_ATR_Multiple` | `double` | `0.50` | — |
| Recovery / Hedge Settings | `ReduceFirstPercent` | `double` | `50.0` | DEPRECATED v1.8: no longer used for the fallback message. Kept only so existing saved input sets don't break. See Section_DynamicReduce below. |
| Recovery / Hedge Settings | `MaxHedgeToNetMultiplier` | `double` | `1.50` | — |
| Lot Control | `MinManualHedgeLot` | `double` | `0.01` | — |
| Lot Control | `MaxRecommendedHedgeLot` | `double` | `5.00` | — |
| Lot Control | `RoundLotUp` | `bool` | `true` | — |
| Display | `ShowDashboard` | `bool` | `true` | — |
| Display | `DrawRecoveryLines` | `bool` | `true` | — |
| Display | `AlertsEnabled` | `bool` | `false` | — |
| Display | `AlertLossMoney` | `double` | `-100.0` | — |
| Display | `PanelX` | `int` | `10` | — |
| Display | `PanelY` | `int` | `20` | — |
| ... | *+13 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Hedge_Risk_Manager_MT4_v1.00.mq4` (MT4 — 26 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Scope | `MagicNumberFilter` | `int` | `-1` | -1 = all magic numbers on current chart symbol |
| Scope | `IncludeSwapCommission` | `bool` | `true` | include current swap/commission in basket P/L estimates |
| Recovery plan | `RecoveryTargetPL` | `double` | `0.0` | desired TOTAL basket P/L at recovery exit; 0 = break-even |
| Recovery plan | `UseRiskFloor` | `bool` | `false` | optional single-price basket risk reference |
| Recovery plan | `RiskFloorPL` | `double` | `-100.0` | total basket P/L at risk exit when enabled |
| Recovery plan | `FlatLotTolerance` | `double` | `0.000001` | — |
| Display | `ShowRecoveryLines` | `bool` | `true` | — |
| Display | `PanelCorner` | `int` | `3` | 0 TL, 1 TR, 2 BL, 3 BR |
| Display | `PanelX` | `int` | `20` | — |
| Display | `PanelY` | `int` | `35` | — |
| Display | `PanelWidth` | `int` | `420` | — |
| Display | `PanelHeight` | `int` | `235` | — |
| Display | `FontSize` | `int` | `8` | — |
| Display | `FontName` | `string` | `"Arial"` | — |
| Display | `PanelBgColor` | `color` | `C'8` | — |
| Display | `PanelBorderColor` | `color` | `C'55` | — |
| Display | `HeaderColor` | `color` | `C'70` | — |
| Display | `TextColor` | `color` | `C'210` | — |
| Display | `NeutralColor` | `color` | `C'170` | — |
| Display | `LongColor` | `color` | `C'0` | — |
| Display | `ShortColor` | `color` | `C'255` | — |
| Display | `WarningColor` | `color` | `C'255` | — |
| Display | `BEColor` | `color` | `C'70` | — |
| Display | `TargetColor` | `color` | `C'0` | — |
| Display | `RiskColor` | `color` | `C'255` | — |
| Display | `RefreshSeconds` | `int` | `1` | — |

*Full input tables for all 10 modules are stored in `docs/generated/lph-analysis-risk-utilities.evidence.json`.*

## Included `.set` Presets & Configuration Examples

- **`lph multiasset tradability 2.set`** (14 parameters): `InpSymbolsCSV=XAUUSDzero,EURUSDzero,EURCHFzero,USDCADzero,USDCHFzero,BTCUSD,GBPUSDzero,XAGUSDzero,NAS100,SP500,AUDUSDzero,NZDUSDzero`, `InpScanMarketWatch=false`, `InpMaxAssets=12`, `InpEvaluationTF=60`, `InpHistoryBars=240`, `InpRefreshSeconds=60`
- **`lph multiasset tradability.set`** (14 parameters): `InpSymbolsCSV=EURUSDzero,GBPUSDzero,AUDUSDzero,USDCADzero,USDCHFzero,USDJPYzero,XAUUSD,BTCUSD,NAS100,SP500,CADJPYzero,USWTIzero`, `InpScanMarketWatch=false`, `InpMaxAssets=23`, `InpEvaluationTF=60`, `InpHistoryBars=240`, `InpRefreshSeconds=60`

## Best Practices & Workflow Tips

- Dedicate a clean blank chart (or load `TGT. 3 LPH_Open Positions Pain Dashboard whole page.tpl`) for full-screen Pain Dashboard triage.
- Use Manual Tradability BEFORE taking discretionary setups — avoid entering during CHAOTIC / high spread-to-ATR conditions.
- Keep analytics dashboards (no trading) separate from optional execution helpers (`LPH_TradeManager_Panel`).

## Honest Caveats & Risk Reminders

- Collection contains BOTH read-only triage dashboards (`Open_Position_Pain_Risk_Dashboard`, `Hedge_Recovery_Planner`, `Manual_Tradability`) AND optional manual execution utilities (`TradeManager_Panel`).
- Cleaned in this update to remove all duplicate `- Copy` artifacts and compile missing `.ex4` binaries.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
