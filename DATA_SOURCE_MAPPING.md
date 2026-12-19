
# 35-Topic Data Source Mapping

Repository: nuhakhanomnusaiba4060-creator/Crypto-macro-dashboard
Branch: main

এই ফাইলটি MASTER_DASHBOARD_SPEC.md-এর ৩৫টি বিষয়ের Data Source Mapping।

## Status Definitions

- EXISTING — PARTIAL: কিছু Integration আছে, কিন্তু সম্পূর্ণ নয়।
- EXISTING — LIMITED: সীমিত তথ্য পাওয়া যাচ্ছে।
- NOT INTEGRATED: কার্যকর Integration পাওয়া যায়নি।
- CANDIDATE — UNVERIFIED: সম্ভাব্য Source, এখনো যাচাই হয়নি।
- DERIVED: যাচাইকৃত তথ্য থেকে হিসাব করে তৈরি করতে হবে।

কোনো Candidate Source-কে যাচাই ছাড়া Verified বলা যাবে না।
কোনো Paid API ব্যবহার করার আগে ব্যবহারকারীর অনুমতি নিতে হবে।
সব Data-তে Source, Timestamp, Freshness ও Error Status থাকতে হবে।
Spot Market Intelligence ছাড়া Futures/Margin Trading Recommendation দেওয়া যাবে না।

---

# PAGE 1 — GLOBAL MARKET INTELLIGENCE

| No. | Topic | Existing Source / Engine | Proposed Source | Initial Status |
|---|---|---|---|---|
| 01 | Cross-Asset Market Pulse | Data Engine, Macro Engine | BTC, ETH, QQQ, SOX, VIX, US10Y, DXY, Gold | EXISTING — PARTIAL |
| 02 | BTC Market Data | CoinGecko, Binance Spot | CoinGecko + Binance Spot | EXISTING — LIMITED |
| 03 | ETH Market Data | CoinGecko, Binance Spot | CoinGecko + Binance Spot | EXISTING — LIMITED |
| 04 | US Stock Market (QQQ, SOX) | Verified Integration পাওয়া যায়নি | Candidate: Stooq / Yahoo Finance | NOT INTEGRATED |
| 05 | VIX | Macro Engine / FRED | FRED VIXCLS | EXISTING — PARTIAL |
| 06 | US10Y Yield | Macro Engine / FRED | FRED DGS10 | EXISTING — PARTIAL |
| 07 | Fed Policy | Macro Engine / FRED | FRED + Federal Reserve official releases | EXISTING — PARTIAL |
| 08 | DXY and Gold | DTWEXBGS USD proxy; Gold unavailable | Exact DXY ও Gold-এর যাচাইকৃত Free Source | EXISTING — PARTIAL |
| 09 | Desk Brief & Crowding Diagnostic | Decision Engine, Market Zone, Advanced Engine | Spot Breadth, Order Book, Funding, OI, Basis | EXISTING — PARTIAL |
| 10 | Top Market Catalysts | News Collector পাওয়া যায়নি | Official RSS / Project / Regulator announcements | NOT INTEGRATED |
| 11 | 48H Catalyst Clock | Event Collector পাওয়া যায়নি | Official economic calendar ও project events | NOT INTEGRATED |

# PAGE 2 — CRYPTO FLOWS & POSITIONING

| No. | Topic | Existing Source / Engine | Proposed Source | Initial Status |
|---|---|---|---|---|
| 12 | Crypto Market Cap & Stablecoins | CoinGecko Global Data | CoinGecko + DeFiLlama Stablecoins API | EXISTING — PARTIAL |
| 13 | US Spot BTC ETF Flows | CoinBoss ETF API | Public ETF data + independent verification | EXISTING — PARTIAL |
| 14 | Derivatives Market | CoinBoss, Advanced Engine | Exchange public market data | EXISTING — PARTIAL |
| 15 | Whale Positioning | Verified Whale Integration নেই | Public Blockchain Explorer / Verified Entity Data | NOT INTEGRATED |
| 16 | 24H Liquidations | Verified Liquidation Collector নেই | Public Exchange Liquidation Data | NOT INTEGRATED |
| 17 | Long/Short Ratio | CoinBoss Long/Short API | Binance Public Futures Data API | EXISTING — PARTIAL |
| 18 | Extreme Fear Indicator | Alternative.me | Alternative.me Fear & Greed API | EXISTING — LIMITED |
| 19 | Polymarket Crowd Pricing | Integration নেই | Polymarket Public Gamma API | NOT INTEGRATED |
| 20 | Deribit BTC Options | Integration নেই | Deribit Public API | NOT INTEGRATED |

# PAGE 3 — BTC & ALTCOIN INTELLIGENCE

| No. | Topic | Existing Source / Engine | Proposed Source | Initial Status |
|---|---|---|---|---|
| 21 | BTC/USDT Tactical Range | Data Engine, Live Signals Engine | Binance Spot OHLCV | EXISTING — PARTIAL |
| 22 | BTC Technical Chart | Binance Spot Candles, TradingView | Binance Spot OHLCV | EXISTING — PARTIAL |
| 23 | Support & Resistance | Data Engine, Live Signals Engine | Binance Spot OHLCV + Defined Pivot Method | EXISTING — LIMITED |
| 24 | Scenario Pathways | Decision Engine, Market Zone | Verified Technical + Macro + Positioning Data | EXISTING — PARTIAL |
| 25 | Bullish Scenario | Existing Technical/Macro Inputs | Rule-based Bullish Conditions | DERIVED |
| 26 | Bearish Scenario | Existing Technical/Macro Inputs | Rule-based Bearish Conditions | DERIVED |
| 27 | Base Range | Existing BTC Price Structure | Volatility + Support/Resistance | DERIVED |
| 28 | Altcoin Outperformers vs BTC | Binance Spot Breadth, Cycle Engine | Binance Spot Relative Performance | EXISTING — PARTIAL |
| 29 | Squeeze Radar & Catalysts | Funding, OI, Basis, Order Book | Verified Derivatives + Liquidation + News | EXISTING — PARTIAL |
| 30 | Conditional Trade Setups | Decision Engine, Market Zone | Spot-only Conditional Entry/Invalidation | EXISTING — LIMITED |
| 31 | Prior-Day Signal Audit | Persistent Audit System পাওয়া যায়নি | Historical Signal Snapshots | NOT INTEGRATED |

# ADDITIONAL MONITORING

| No. | Topic | Existing Source / Engine | Proposed Implementation | Initial Status |
|---|---|---|---|---|
| 32 | Market Snapshot Timestamp | Individual JSON timestamps | Unified Snapshot/Freshness Panel | EXISTING — PARTIAL |
| 33 | Risk Regime & Market Bias | Market Zone Engine | Verified Inputs + Risk/Freshness Rules | EXISTING — LIMITED |
| 34 | Data Source Information | Individual Metric Source Fields | Unified Source Registry | EXISTING — PARTIAL |
| 35 | 48H Event Monitoring | Verified Event Collector নেই | Validated Catalyst/Event Feeds | NOT INTEGRATED |

---

# EXISTING REPOSITORY ENGINE MAPPING

| Engine | Existing Sources | Responsibility |
|---|---|---|
| data_engine.py | CoinGecko, Binance Spot, Alternative.me | Global Crypto Market, BTC/ETH, Technical Data, Fear & Greed |
| macro_engine.py | FRED CSV, FRED API | Inflation, Employment, Treasury Yield, USD Proxy, Macro Analysis |
| advanced_engine.py | Binance Spot, CoinBoss, Mempool.space, Coin Metrics Community | Order Book, Spot Activity, Derivatives, Mining, On-chain |
| live_signals_engine.py | Binance Spot, CoinBoss, Explore21, Alternative.me | BTC Structure, ETF Flows, Funding, OI, Basis, MVRV Z-Score |
| cycle_engine.py | Binance Spot, BlockchainCenter, FRED | ETH/BTC, Altcoin Season, Market Cycle, Recession Context |
| decision_engine.py | Existing JSON Files | Rule-based Market and Macro Decision |
| market_zone_engine.py | Existing JSON Files | Market Zone, Risk Regime, Spot Action |

---

# WORKFLOW FINDINGS

বর্তমানে দুটি Workflow পাওয়া গেছে:

1. .github/workflows/market-data.yml
   - Schedule: প্রতি ৫ মিনিট।
   - Data Engine, Advanced Engine, Macro Engine (নির্ধারিত শর্তে), Decision Engine এবং Market Zone Engine চালায়।

2. .github/workflows/crypto-dada-live.yml
   - Schedule: প্রতি ১০ মিনিট।
   - Data, Macro, Advanced, Live Signals, Decision, Market Zone এবং Cycle Engine চালায়।

দুটি Workflow একই JSON ফাইলের কিছু অংশে কাজ করে এবং একই concurrency group ব্যবহার করে।

সতর্কতা:
- Workflow দুটি এখনই Delete বা Merge করা যাবে না।
- প্রথমে সব Engine-এর Dependency এবং Output যাচাই করতে হবে।
- একই Source অপ্রয়োজনীয়ভাবে একাধিকবার সংগ্রহ করা কমাতে হবে।
- পুরোনো Snapshot-কে Live Data হিসেবে দেখানো যাবে না।

---

# VERIFIED GAPS

1. QQQ ও SOX-এর যাচাইকৃত Data Integration পাওয়া যায়নি।
2. Exact ICE DXY Integration নিশ্চিত নয়।
3. DTWEXBGS হলো Broad Trade-Weighted USD Proxy; এটি Exact DXY নয়।
4. Gold-এর যাচাইকৃত Source Integration পাওয়া যায়নি।
5. Stablecoin Supply ও Flow Integration অসম্পূর্ণ।
6. ETF Flow-এর Independent Verification প্রয়োজন।
7. Liquidation Data Integration পাওয়া যায়নি।
8. Whale Positioning Integration পাওয়া যায়নি।
9. Polymarket Integration পাওয়া যায়নি।
10. Deribit Options Integration পাওয়া যায়নি।
11. News Intelligence Integration পাওয়া যায়নি।
12. 48H Event Calendar Integration পাওয়া যায়নি।
13. Prior-Day Signal Audit-এর Persistent Storage পাওয়া যায়নি।
14. Unified Data Source Registry পাওয়া যায়নি।
15. বিভিন্ন Engine-এর Snapshot Timestamp এক নয়; Synchronization প্রয়োজন।

---

# IMPLEMENTATION PRIORITY

## Phase 1 — Existing Data Pipeline
- Existing Engines-এর Data Collection যাচাই।
- Workflow Reliability যাচাই।
- API Failure Handling যাচাই।
- Timestamp ও Freshness যাচাই।
- Duplicate Collection কমানো।

## Phase 2 — Global Market Data
- QQQ
- SOX
- Exact DXY
- Gold
- VIX
- US10Y
- Fed Policy

## Phase 3 — Crypto Flows
- Stablecoins
- ETF Flows
- Derivatives
- Whale Positioning
- Liquidations
- Long/Short Ratio
- Polymarket
- Deribit Options

## Phase 4 — News & Events
- Top Market Catalysts
- 48H Catalyst Clock
- 48H Event Monitoring

## Phase 5 — Market Intelligence
- Cross-Asset Market Pulse
- Desk Brief & Crowding Diagnostic
- BTC Tactical Range
- Support & Resistance
- Bullish/Bearish/Base Scenarios
- Altcoin Outperformers
- Squeeze Radar
- Conditional Spot Setups

## Phase 6 — Monitoring & Audit
- Prior-Day Signal Audit
- Snapshot Timestamp
- Risk Regime
- Data Source Information

---

# STRICT VERIFICATION RULES

কোনো Topic DONE করার আগে নিচের সব শর্ত পূরণ করতে হবে:

1. Actual API Endpoint যাচাই।
2. Actual API Response যাচাই।
3. Data Field ও Calculation যাচাই।
4. Source Timestamp যাচাই।
5. Data Freshness যাচাই।
6. API Failure Handling যাচাই।
7. Dashboard Display যাচাই।
8. Automated Test Pass।
9. Regression Test Pass।

শুধু কোড লেখা বা API থেকে একটি Response পাওয়া মানেই Topic DONE নয়।

Status Progression:

NOT STARTED → IN PROGRESS → TESTING → VERIFIED / DONE

প্রমাণ ছাড়া কোনো Topic DONE করা যাবে না।

---

# DATA INTEGRITY POLICY

- Fake Live Data নিষিদ্ধ।
- অনুমানকে Fact হিসেবে দেখানো যাবে না।
- Historical Data-কে Live বলা যাবে না।
- Delayed Data স্পষ্টভাবে চিহ্নিত করতে হবে।
- Unavailable Data স্পষ্টভাবে দেখাতে হবে।
- প্রতিটি গুরুত্বপূর্ণ Metric-এর Source ও Timestamp থাকতে হবে।
- API Error হলে পুরোনো Data নতুন Data হিসেবে দেখানো যাবে না।
- Paid API বা Subscription অনুমতি ছাড়া ব্যবহার করা যাবে না।
- কোনো নতুন Engine বা Duplicate Module অপ্রয়োজনে তৈরি করা যাবে না।
- MASTER_DASHBOARD_SPEC.md হবে ৩৫টি Topic-এর একমাত্র Master Scope Checklist।

এই Mapping একটি প্রাথমিক Repository Inspection। এটি কোনো Topic সম্পন্ন হওয়ার প্রমাণ নয়।
