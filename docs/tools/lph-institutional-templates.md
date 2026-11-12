# LPH Institutional Chart Templates Pack (MT4 `.tpl`)

> **15+ One-Click Workspace Layouts (`TGT. 1 / 2 / 3`) Binding Zones, VWAP, Scanners & Risk Panels**
> Version: `v2.0.0 (Clean MT4)` | Platform: `MT4` | Archive Size: `ZIP • 5.1 MB` | Updated: `Nov 2026`

## Overview & Purpose

Pre-configured MetaTrader 4 `.tpl` templates that apply curated indicator stacks, colors, moving averages, Volume Profile zones, COT/derivatives panels, and risk dashboards in one click.

- **Target Users:** Beginners who want clean, tested Limitless PH chart layouts without configuring 6 indicators manually.
- **Primary Markets:** FX (`A1`), Metals & Indices (`A2`), Gold & PAXG (`A3` / Orderbook), Account Risk (`TGT. 3`)
- **Recommended Timeframes:** H1, H4, D1
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)

## Verified Visuals & Chart Examples

![Gold Daily Liquidity Flow template layout showing Volume Profile histogram, VWAP, PDH/PDL, and PAXG orderbook overlay.](../../assets/screenshots/lph-institutional-templates/xauusd_d1_liquidity_flow_terminal.jpg)
*Gold Daily Liquidity Flow template layout showing Volume Profile histogram, VWAP, PDH/PDL, and PAXG orderbook overlay.*

![Dark Institutional Zones + TDI subwindow layout matching `TGT. 1 A2 metals, index.tpl` structure.](../../assets/screenshots/lph-institutional-templates/institutional_zones_nas100_h4_banner.png)
*Dark Institutional Zones + TDI subwindow layout matching `TGT. 1 A2 metals, index.tpl` structure.*

## How It Works

- `TGT. 1` templates cover core trend, FX, metals/indices, FVG/VWAP zones, Macro-Technical multiscan, and Gold PAXG Orderbook.
- `TGT. 2` templates cover Hedge Recovery, COT Market Intelligence, and Weekend Liquidity setups.
- `TGT. 3` templates cover Derivatives/Options Wall/COT, Retail Orderbook Contrarian, and whole-page Pain Dashboard.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |

## Included `.tpl` Chart Templates

- **`TGT. 1 A1 fx trend.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI`, `LPH_RealTrend_Regime``
- **`TGT. 1 A1 fx.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `SpreadIndicator`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 1 A2 metals, index.tpl`**: `Moving Average` + Expert ``LPH_Auto_TrendFib_Volume_Confluence_v1`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `SpreadIndicator`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 1 A3 Macro-Technical w multiscan.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `SpreadIndicator`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_MacroTechnical_Fade_Context_v1.20`, `LPH_MacroTechnical_MultiScanner_v1``
- **`TGT. 1 A3 gold zones, walls, derivatives map.tpl`**: `Moving Average` + Expert ``Market\LT Watermark MT4`, `LPH_MacroTechnical_Fade_Context_v1.20``
- **`TGT. 1 FVG VWAP Bands Liquidity zones.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `Market\WH Fair Value Gap MT4`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 1 Gold PAXG Orderbook.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE``
- **`TGT. 1 fx AvolumeTrendFib.tpl`**: `Moving Average` + Expert ``LPH_Auto_TrendFib_Volume_Confluence_v1`, `SpreadIndicator`, `LPH_Open_TP_SL_Percent_Compact_NET_MT4`, `LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 2 Hedge Recovery.tpl`**: `Moving Average` + Expert ``FXSSI.TradingSessions`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `Market\LT Watermark MT4`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE``
- **`TGT. 2 LPH COT Market Intelligence.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.COT`, `Market\Ziwox COT report``
- **`TGT. 2 LPH COT,oi, nc,cm, retail positioning.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.COT`, `Market\Ziwox COT report``
- **`TGT. 2 PAXG Gold Weekend Liquidity.tpl`**: Built-in overlays only + Expert ``FXSSI.TradingSessions`, `PivotPoints.All-In-One`, `PAXG_Dashboard``
- **`TGT. 3 LPH Retail Orderbook Contrarian.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.com\FXSSI.CurrentRatio`, `FXSSI.com\FXSSI.OrderBook`, `FXSSI.com\FXSSI.StopLossClusters`, `FXSSI.com\FXSSI.ProfitRatio`, `FXSSI.com\FXSSI.TradingActivity``
- **`TGT. 3 LPH Retail Orderbook.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.com\FXSSI.CurrentRatio`, `FXSSI.com\FXSSI.OrderBook`, `FXSSI.com\FXSSI.StopLossClusters`, `FXSSI.com\FXSSI.ProfitRatio`, `FXSSI.com\FXSSI.TradingActivity``
- **`TGT. 3 LPH_Open Positions Pain Dashboard whole page.tpl`**: Built-in overlays only + Expert ``LPH_Open_Position_Pain_Risk_Dashboard_v4_3_RECOVERY``
- **`TGT. 3 derivatives,optionswall,cot.tpl`**: `Moving Average` + Expert ``Support&Resistance`, `Market\LT Watermark MT4`, `LPH_Institutional_Derivatives_Map`, `FXSSI.COT`, `Market\Ziwox COT report``

## Best Practices & Workflow Tips

- Install all indicators & EAs from the MT4 Complete Suite BEFORE applying a `.tpl` template, otherwise MT4 silently skips missing components.
- Open File -> Open Data Folder -> `templates/` to paste `.tpl` files (NOT `MQL4/Presets/`).
- Note that third-party optional indicators (`FXSSI.COT`, `Ziwox COT report`, `MarketProfile`, `SpreadIndicator`, etc.) are needed only for templates referencing them.

## Honest Caveats & Risk Reminders

- MT4 `.tpl` files are NOT cross-compatible with MT5 (`.tpl` format differs internally across MT4 and MT5).
- Some third-party Market/FXSSI tools (`FXSSI.TradingSessions`, `PivotPoints.All-In-One`) depend on external binaries you may already have installed or should omit cleanly.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
