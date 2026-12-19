
# Crypto Macro Dashboard — Master Specification

## Project Scope

এই প্রজেক্টে নির্ধারিত ৩৫টি বিষয় নিয়ে একটি নতুন Crypto & Global Market Intelligence Dashboard তৈরি করা হবে।

- Target repository: `nuhakhanomnusaiba4060-creator/Crypto-macro-dashboard`
- Branch: `main`
- Total required topics: 35
- Language: Bengali
- Priority: Accurate, verifiable market intelligence
- Trading scope: Spot market intelligence
- Paid API: ব্যবহারকারীর অনুমতি ছাড়া ব্যবহার করা যাবে না।
- পুরোনো Dashboard-এর ফিচার সংরক্ষণ বা পুনরায় যুক্ত করা এই কাজের অংশ নয়।
- এই ৩৫টি বিষয়ের বাইরে নতুন ফিচার যোগ করা যাবে না, ব্যবহারকারীর অনুমতি ছাড়া।

## Completion Rules

প্রতিটি বিষয়ের Status নিচের ধাপ অনুসরণ করবে:

1. NOT STARTED
2. IN PROGRESS
3. TESTING
4. VERIFIED / DONE

কোনো বিষয়কে VERIFIED / DONE বলা যাবে না যতক্ষণ না:

- প্রয়োজনীয় Data Source যাচাই হয়েছে।
- বাস্তব ডেটা পাওয়া যাচ্ছে।
- Data Timestamp প্রদর্শিত হচ্ছে।
- API/Data failure যথাযথভাবে পরিচালিত হচ্ছে।
- Dashboard-এ সঠিকভাবে প্রদর্শিত হচ্ছে।
- সংশ্লিষ্ট Test সফল হয়েছে।
- বিদ্যমান সম্পন্ন কাজের Regression হয়নি।

অনুমান, Placeholder বা Fake Live Data-কে Verified Data হিসেবে দেখানো যাবে না।

---

# PAGE 1 — GLOBAL MARKET INTELLIGENCE

| No. | Topic | Status |
|---|---|---|
| 01 | Cross-Asset Market Pulse | NOT STARTED |
| 02 | BTC Market Data | NOT STARTED |
| 03 | ETH Market Data | NOT STARTED |
| 04 | US Stock Market (QQQ, SOX) | NOT STARTED |
| 05 | VIX | NOT STARTED |
| 06 | US10Y Yield | NOT STARTED |
| 07 | Fed Policy | NOT STARTED |
| 08 | DXY and Gold | NOT STARTED |
| 09 | Desk Brief & Crowding Diagnostic | NOT STARTED |
| 10 | Top Market Catalysts | NOT STARTED |
| 11 | 48H Catalyst Clock | NOT STARTED |

# PAGE 2 — CRYPTO FLOWS & POSITIONING

| No. | Topic | Status |
|---|---|---|
| 12 | Crypto Market Cap & Stablecoins | NOT STARTED |
| 13 | US Spot BTC ETF Flows | NOT STARTED |
| 14 | Derivatives Market | NOT STARTED |
| 15 | Whale Positioning | NOT STARTED |
| 16 | 24H Liquidations | NOT STARTED |
| 17 | Long/Short Ratio | NOT STARTED |
| 18 | Extreme Fear Indicator | NOT STARTED |
| 19 | Polymarket Crowd Pricing | NOT STARTED |
| 20 | Deribit BTC Options | NOT STARTED |

# PAGE 3 — BTC & ALTCOIN INTELLIGENCE

| No. | Topic | Status |
|---|---|---|
| 21 | BTC/USDT Tactical Range | NOT STARTED |
| 22 | BTC Technical Chart | NOT STARTED |
| 23 | Support & Resistance | NOT STARTED |
| 24 | Scenario Pathways | NOT STARTED |
| 25 | Bullish Scenario | NOT STARTED |
| 26 | Bearish Scenario | NOT STARTED |
| 27 | Base Range | NOT STARTED |
| 28 | Altcoin Outperformers vs BTC | NOT STARTED |
| 29 | Squeeze Radar & Catalysts | NOT STARTED |
| 30 | Conditional Trade Setups | NOT STARTED |
| 31 | Prior-Day Signal Audit | NOT STARTED |

# ADDITIONAL MONITORING

| No. | Topic | Status |
|---|---|---|
| 32 | Market Snapshot Timestamp | NOT STARTED |
| 33 | Risk Regime & Market Bias | NOT STARTED |
| 34 | Data Source Information | NOT STARTED |
| 35 | 48H Event Monitoring | NOT STARTED |

---

## Mandatory Data Quality Requirements

প্রতিটি প্রাসঙ্গিক বিষয়ের ক্ষেত্রে:

- Data Source ও API Endpoint নথিভুক্ত করতে হবে।
- সর্বশেষ Data Timestamp দেখাতে হবে।
- Live, Delayed, Historical, Unavailable—ডেটার প্রকৃত অবস্থা দেখাতে হবে।
- API failure হলে স্পষ্ট Error বা Unavailable অবস্থা দেখাতে হবে।
- Historical Data এবং Live Data আলাদা রাখতে হবে।
- কোনো Data পাওয়া না গেলে অনুমান করে সংখ্যা দেখানো যাবে না।
- Paid Data Provider যুক্ত করার আগে ব্যবহারকারীর অনুমতি নিতে হবে।

## Development Rules

1. শুধু নির্ধারিত ৩৫টি বিষয় বাস্তবায়ন করতে হবে।
2. একটি বিষয় শেষ করে পরীক্ষা ও যাচাইয়ের পর পরবর্তী বিষয়ে যেতে হবে।
3. অপ্রয়োজনীয় ফাইল, Duplicate Module, Workflow বা Overengineering করা যাবে না।
4. বিদ্যমান কাজ নষ্ট করে কোনো পরিবর্তন করা যাবে না।
5. প্রতিটি পরিবর্তনের পর প্রয়োজনীয় Tests চালাতে হবে।
6. GitHub Actions এবং Dashboard-এর বাস্তব ফলাফল যাচাই করতে হবে।
7. কোনো কাজ যাচাই ছাড়া DONE চিহ্নিত করা যাবে না।
8. ব্যবহারকারীর অনুমতি ছাড়া অন্য Repository পরিবর্তন করা যাবে না।

## Master Progress

- Total Topics: 35
- Verified / DONE: 0
- In Progress: 0
- Testing: 0
- Not Started: 35

**এই ফাইলই হবে ৩৫টি বিষয়ের একমাত্র Master Scope ও Verification Checklist।**
