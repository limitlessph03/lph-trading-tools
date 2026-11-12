# LPH Gold Retrace Context (MT4 v2.40 / MT5 v2.50)

> **Read-Only XAUUSD Post-Extension Retrace & Time-Decay Probability Dashboard**
> Version: `MT4 v2.40 / MT5 v2.50` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 237 KB` | Updated: `Nov 2026`

## Overview & Purpose

After Gold prints an impulse bar above 1.0x–2.0x ATR, this dashboard computes empirical probabilities for next-bar pullback hits, clean vs deep retracements, slope-regime conditioning, and 3/6/12-bar close decay.

- **Target Users:** Discretionary XAUUSD traders avoiding panic entries or premature fade trades after large Gold candles.
- **Primary Markets:** XAUUSD / XAUUSDzero (Gold spot & CFDs)
- **Recommended Timeframes:** H1, H4, D1 (self-adjusts ATR and lookback regime per chart timeframe)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Experts/, MQL5/Experts/`

## Verified Visuals & Chart Examples

![Reference XAUUSD H4 conditional probability & recovery map illustrating sample confidence intervals and structural invalidation levels.](../../assets/screenshots/lph-gold-retrace-probability/xauusd_h4_recovery_levels_reference.png)
*Reference XAUUSD H4 conditional probability & recovery map illustrating sample confidence intervals and structural invalidation levels.*

## How It Works

- Evaluates closed impulse bars against historical ATR expansion thresholds (1.0x / 1.5x / 2.0x) and classifies EMA slope regimes in v2.50 MT5.
- Reports Clean Revert vs Deep Correction odds, max adverse excursion (MAE), and bar-by-bar decay probabilities.
- Implemented as a read-only Expert Advisor (OnTick / OnChartEvent) with zero order execution calls.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_GoldRetrace_Context_MT4_v2.40_FINAL.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.40 | Yes (`LPH_GoldRetrace_Context_MT4_v2.40_FINAL.ex4`) | 41 |
| `LPH_GoldRetrace_Context_MT5.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.50 | Yes (`LPH_GoldRetrace_Context_MT5.ex5`) | 41 |

## MT4 vs MT5 Parity Notes

- Version difference: MT4 `LPH_GoldRetrace_Context_MT4_v2.40_FINAL.mq4` reports v2.40, whereas MT5 `LPH_GoldRetrace_Context_MT5.mq5` reports v2.50.

## Verified Configuration Settings & Inputs

### `LPH_GoldRetrace_Context_MT4_v2.40_FINAL.mq4` (MT4 — 41 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Inputs | `InpSymbol` | `string` | `""` | blank = chart symbol |
| Inputs | `InpATRPeriod` | `int` | `14` | — |
| Inputs | `InpPriorRunBars` | `int` | `20` | — |
| Inputs | `InpMinRunUpPct` | `double` | `5.0` | — |
| Inputs | `InpMinBodyATR` | `double` | `0.40` | — |
| Inputs | `InpModerateMaxATR` | `double` | `1.00` | — |
| Inputs | `InpMediumMaxATR` | `double` | `2.00` | — |
| Inputs | `InpForward3Days` | `int` | `3` | — |
| Inputs | `InpForward5Days` | `int` | `5` | — |
| Inputs | `InpMaxHistoryBars` | `int` | `20000` | scan cap; 0 = all available |
| Inputs | `InpMinBucketEvents` | `int` | `30` | fallback to ALL below this N |
| Inputs | `InpRecoveryUsesClose` | `bool` | `true` | closed reclaim, not intraday high |
| Inputs | `InpUseVolumeContext` | `bool` | `true` | — |
| Inputs | `InpVolMAPeriod` | `int` | `20` | — |
| Inputs | `InpHighVolRatio` | `double` | `1.25` | initial estimate from canonical suite |
| Inputs | `InpMinVolumeEvents` | `int` | `30` | fallback to body bucket below this N |
| Inputs | `InpModernStartYear` | `int` | `2020` | — |
| Inputs | `InpRecentStartYear` | `int` | `2022` | — |
| Inputs | `InpRegimeEMAPeriod` | `int` | `50` | structural trend classifier |
| Inputs | `InpRegimeSlopeBars` | `int` | `20` | EMA slope lookback in D1 bars |
| Inputs | `InpRegimeHalfLifeYears` | `double` | `4.0` | event-level recency weighting |
| Inputs | `InpSameRegimeBoost` | `double` | `1.50` | extra weight for same structural regime |
| Inputs | `InpMinWeightedEffectiveN` | `double` | `20.0` | below this, action falls back to matched-context P5 |
| Inputs | `InpUseRegimeWeightedAction` | `bool` | `true` | use weighted P5 for action headline when reliable |
| Inputs | `InpUseDecay` | `bool` | `true` | — |
| Inputs | `InpDecayStepATR` | `double` | `0.25` | P(next +0.25 ATR / already reached X) |
| Inputs | `InpDecayMaxATR` | `double` | `2.00` | — |
| Inputs | `InpDecayStrongPct` | `double` | `60.0` | display/action classification only |
| Inputs | `InpDecayWeakPct` | `double` | `45.0` | — |
| Inputs | `InpActiveWindowDays` | `int` | `5` | — |
| ... | *+11 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_GoldRetrace_Context_MT5.mq5` (MT5 — 41 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Inputs | `InpSymbol` | `string` | `""` | blank = chart symbol |
| Inputs | `InpATRPeriod` | `int` | `14` | — |
| Inputs | `InpPriorRunBars` | `int` | `20` | — |
| Inputs | `InpMinRunUpPct` | `double` | `5.0` | — |
| Inputs | `InpMinBodyATR` | `double` | `0.40` | — |
| Inputs | `InpModerateMaxATR` | `double` | `1.00` | — |
| Inputs | `InpMediumMaxATR` | `double` | `2.00` | — |
| Inputs | `InpForward3Days` | `int` | `3` | — |
| Inputs | `InpForward5Days` | `int` | `5` | — |
| Inputs | `InpMaxHistoryBars` | `int` | `20000` | scan cap; 0 = all available |
| Inputs | `InpMinBucketEvents` | `int` | `30` | fallback to ALL below this N |
| Inputs | `InpModernStartYear` | `int` | `2020` | modern Gold era |
| Inputs | `InpRecentStartYear` | `int` | `2022` | recent Gold era |
| Inputs | `InpRegimeEMAPeriod` | `int` | `50` | D1 structural trend classifier |
| Inputs | `InpRegimeSlopeBars` | `int` | `20` | EMA slope lookback in D1 bars |
| Inputs | `InpRegimeHalfLifeYears` | `double` | `4.0` | recency half-life for event weighting |
| Inputs | `InpSameRegimeBoost` | `double` | `1.50` | extra weight for same structural regime |
| Inputs | `InpMinWeightedEffectiveN` | `double` | `20.0` | weighted historical read falls back below this N |
| Inputs | `InpUseRegimeWeightedAction` | `bool` | `true` | retain legacy input; selects historical P5 display |
| Inputs | `InpRecoveryUsesClose` | `bool` | `true` | closed reclaim, not intraday high |
| Inputs | `InpUseVolumeContext` | `bool` | `true` | — |
| Inputs | `InpVolMAPeriod` | `int` | `20` | — |
| Inputs | `InpHighVolRatio` | `double` | `1.25` | initial estimate from canonical suite |
| Inputs | `InpMinVolumeEvents` | `int` | `30` | fallback to body bucket below this N |
| Inputs | `InpUseDecay` | `bool` | `true` | — |
| Inputs | `InpDecayStepATR` | `double` | `0.25` | P(next +0.25 ATR / already reached X) |
| Inputs | `InpDecayMaxATR` | `double` | `2.00` | — |
| Inputs | `InpDecayStrongPct` | `double` | `60.0` | legacy input retained; no action classification |
| Inputs | `InpDecayWeakPct` | `double` | `45.0` | legacy input retained; no action classification |
| Inputs | `InpActiveWindowDays` | `int` | `5` | — |
| ... | *+11 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

## Best Practices & Workflow Tips

- Install BOTH MT4 (v2.40_FINAL) and MT5 (v2.50) versions inside the Experts folder, NOT Indicators.
- Attach to XAUUSD H4 or H1 first and allow 1–2 seconds for MT5 multi-timeframe indicator handles to synchronize.
- Verify sufficient broker chart history (at least 1,000–2,000 closed bars) so historical sample counts stay robust.

## Honest Caveats & Risk Reminders

- CRITICAL INSTALL NOTE: Even though this is non-trading analytics, MetaTrader compiles it as an Expert Advisor (.mq4/.mq5 in MQL4/Experts or MQL5/Experts).
- Requires adequate historical bar depth on XAUUSD; freshly opened charts with few bars show lower sample counts.
- Reference Gold conditional recovery chart shown alongside documentation illustrates W-POC / conditional scenario framing rather than an automated signal.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
