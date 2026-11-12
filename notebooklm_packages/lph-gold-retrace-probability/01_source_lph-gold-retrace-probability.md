# Limitless PH Tutorial Source: LPH Gold Retrace Context (MT4 v2.40 / MT5 v2.50)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Gold Retrace Context (MT4 v2.40 / MT5 v2.50)
- **Role:** Read-Only XAUUSD Post-Extension Retrace & Time-Decay Probability Dashboard
- **Version & Platforms:** `MT4 v2.40 / MT5 v2.50` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_Gold_Retrace_Probability_MT4_MT5.zip` (`ZIP • 237 KB`)
- **Supported Markets:** XAUUSD / XAUUSDzero (Gold spot & CFDs)
- **Recommended Timeframes:** H1, H4, D1 (self-adjusts ATR and lookback regime per chart timeframe)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Experts/, MQL5/Experts/`

## 2. Beginner Concept: Why Traders Use This Tool
After Gold prints an impulse bar above 1.0x–2.0x ATR, this dashboard computes empirical probabilities for next-bar pullback hits, clean vs deep retracements, slope-regime conditioning, and 3/6/12-bar close decay.

**Who should use it:** Discretionary XAUUSD traders avoiding panic entries or premature fade trades after large Gold candles.

### Core Engine Capabilities (Verified in Source Code)
- Evaluates closed impulse bars against historical ATR expansion thresholds (1.0x / 1.5x / 2.0x) and classifies EMA slope regimes in v2.50 MT5.
- Reports Clean Revert vs Deep Correction odds, max adverse excursion (MAE), and bar-by-bar decay probabilities.
- Implemented as a read-only Expert Advisor (OnTick / OnChartEvent) with zero order execution calls.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `xauusd_h4_recovery_levels_reference.png`
- **Visual Focus:** Reference XAUUSD H4 conditional probability & recovery map illustrating sample confidence intervals and structural invalidation levels.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/xauusd_h4_recovery_levels_reference.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Experts/, MQL5/Experts/`.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 5. MT4 vs MT5 Parity Differences (Important Honest Disclosure)
- Version difference: MT4 `LPH_GoldRetrace_Context_MT4_v2.40_FINAL.mq4` reports v2.40, whereas MT5 `LPH_GoldRetrace_Context_MT5.mq5` reports v2.50.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_GoldRetrace_Context_MT4_v2.40_FINAL.mq4` (MT4)
Role: Read-Only Expert Advisor Dashboard — Places NO Orders | Total configurable inputs: 41

- `InpSymbol` (`string` = `""`) -- blank = chart symbol
- `InpATRPeriod` (`int` = `14`)
- `InpPriorRunBars` (`int` = `20`)
- `InpMinRunUpPct` (`double` = `5.0`)
- `InpMinBodyATR` (`double` = `0.40`)
- `InpModerateMaxATR` (`double` = `1.00`)
- `InpMediumMaxATR` (`double` = `2.00`)
- `InpForward3Days` (`int` = `3`)
- `InpForward5Days` (`int` = `5`)
- `InpMaxHistoryBars` (`int` = `20000`) -- scan cap; 0 = all available
- `InpMinBucketEvents` (`int` = `30`) -- fallback to ALL below this N
- `InpRecoveryUsesClose` (`bool` = `true`) -- closed reclaim, not intraday high
- `InpUseVolumeContext` (`bool` = `true`)
- `InpVolMAPeriod` (`int` = `20`)
- `InpHighVolRatio` (`double` = `1.25`) -- initial estimate from canonical suite
- `InpMinVolumeEvents` (`int` = `30`) -- fallback to body bucket below this N

### Configuration Inputs for `LPH_GoldRetrace_Context_MT5.mq5` (MT5)
Role: Read-Only Expert Advisor Dashboard — Places NO Orders | Total configurable inputs: 41

- `InpSymbol` (`string` = `""`) -- blank = chart symbol
- `InpATRPeriod` (`int` = `14`)
- `InpPriorRunBars` (`int` = `20`)
- `InpMinRunUpPct` (`double` = `5.0`)
- `InpMinBodyATR` (`double` = `0.40`)
- `InpModerateMaxATR` (`double` = `1.00`)
- `InpMediumMaxATR` (`double` = `2.00`)
- `InpForward3Days` (`int` = `3`)
- `InpForward5Days` (`int` = `5`)
- `InpMaxHistoryBars` (`int` = `20000`) -- scan cap; 0 = all available
- `InpMinBucketEvents` (`int` = `30`) -- fallback to ALL below this N
- `InpModernStartYear` (`int` = `2020`) -- modern Gold era
- `InpRecentStartYear` (`int` = `2022`) -- recent Gold era
- `InpRegimeEMAPeriod` (`int` = `50`) -- D1 structural trend classifier
- `InpRegimeSlopeBars` (`int` = `20`) -- EMA slope lookback in D1 bars
- `InpRegimeHalfLifeYears` (`double` = `4.0`) -- recency half-life for event weighting

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Install BOTH MT4 (v2.40_FINAL) and MT5 (v2.50) versions inside the Experts folder, NOT Indicators.
- Attach to XAUUSD H4 or H1 first and allow 1–2 seconds for MT5 multi-timeframe indicator handles to synchronize.
- Verify sufficient broker chart history (at least 1,000–2,000 closed bars) so historical sample counts stay robust.
- **Honest Note:** CRITICAL INSTALL NOTE: Even though this is non-trading analytics, MetaTrader compiles it as an Expert Advisor (.mq4/.mq5 in MQL4/Experts or MQL5/Experts).
- **Honest Note:** Requires adequate historical bar depth on XAUUSD; freshly opened charts with few bars show lower sample counts.
- **Honest Note:** Reference Gold conditional recovery chart shown alongside documentation illustrates W-POC / conditional scenario framing rather than an automated signal.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
