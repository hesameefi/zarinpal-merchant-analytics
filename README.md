# 🏛️ ZarinPal Merchant Decision Intelligence Platform (v3.6)
### پایگاه هوش تجاری و تصمیم‌گیری استراتژیک پذیرندگان زرین‌پال

[![Live Demo](https://img.shields.io/badge/Live%20Demo-zarin.shop4bit.ir-emerald?style=for-the-badge&logo=googlechrome&logoColor=white)](https://zarin.shop4bit.ir)
[![Engine](https://img.shields.io/badge/OLAP%20Engine-DuckDB%20(2.21M%20Txs)-F59E0B?style=for-the-badge&logo=duckdb&logoColor=white)](https://duckdb.org)
[![Backend](https://img.shields.io/badge/Backend-FastAPI%20%7C%20Python%203.11-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

---

## 🌟 English Overview

**ZarinPal Merchant Decision Intelligence** is an enterprise-grade financial observability and strategic decision intelligence platform designed to process, analyze, and optimize **2.21+ Million real payment transactions** with sub-15ms OLAP query response times.

Built for the **ZarinPal Big Hackathon Challenge**, this platform transforms massive transactional datasets into concrete revenue-generating interventions, actionable engineering recommendations, and board-ready strategic dossiers.

### 🚀 Key Technical Pillars & Modules

1. **⚡ High-Velocity DuckDB OLAP Core:**
   - Processes 2.21M transaction rows (~310MB) in-memory with vectorised execution.
   - Sub-15ms latency across multi-dimensional aggregations, funnel cohorts, and merchant benchmarking.

2. **📈 6 Calibrated Real-Time Analytical Charts:**
   - **Time Series Trend:** Daily GMV vs. Conversion tracking.
   - **Conversion Funnel:** Granular drop-off analysis across Init → Paid → Verify.
   - **Category Benchmarking:** Market share vs. peer-group comparative index.
   - **Customer Loyalty Cohorts:** 1-time, repeat, loyal, and VIP card segmentation.
   - **PSP Payment Matrix:** Conversion rate, attempts, and initiation latency (ms) per gateway.
   - **Retry Dynamics:** Success rate and revenue recovery in retry attempts #2 and #3.

3. **💡 Actionable Revenue Recovery Advisor:**
   - Filter-aware AI advisor calculating quantified Toman impact across 4 critical levers (Smart Routing, Auto-Verify Webhook, In-Session Retry, and Latency Pooling).

4. **🎮 Interactive Revenue Simulator 2.0:**
   - 4 dynamic sliders allowing real-time ROI calculation of engineering interventions on merchant GMV.

5. **⚖️ Side-by-Side Deep Comparator & AI Verdict:**
   - Real-time head-to-head comparison between 2 categories, 2 merchants, or 2 PSP gateways with automated AI synthesis.

6. **🎯 4-Quadrant Merchant Financial Health Matrix:**
   - Categorizes all network merchants into 4 strategic quadrants:
     - 🌟 **Stars (ستارگان):** High volume & high conversion (>58%).
     - 💸 **Leakage Prone (در خطر نشتی):** High volume but high unverified reverse losses.
     - 🐌 **Switch Constrained (افت سوئیچ):** Low conversion due to PSP latency/failure.
     - 💤 **Dormant / Growth (در حال رشد):** Emerging merchants with <100 sessions.

7. **🏛️ Executive AI Strategic Dossier & Board-Ready PDF (`/report/dossier`):**
   - 1-click executive brief for C-Level executives featuring 30-second summary, bottleneck audit, unrealized profit matrix, and 48-hour tactical roadmap.

8. **📊 Multi-Sheet Enterprise Excel Export (`.xlsx`):**
   - 5 dedicated RTL worksheets including KPIs, 200 Top Merchants Leaderboard, PSP Gateway Matrix, Loyalty Cohorts, and Merchant Health Matrix.

---

## 🇮🇷 معرفی سامانه به زبان فارسی

**پایگاه هوش تجاری و تصمیم‌گیری پذیرندگان زرین‌پال** یک پلتفرم جامع تحلیل داده، پایش سلامت مالی و بهینه‌سازی درآمد است که با تحلیل بیش از **۲.۲۱ میلیون تراکنش واقعی** و پاسخ‌دهی در کمتر از ۱۵ میلی‌ثانیه، بینش‌های عملیاتی و استراتژیک را در اختیار مدیران ارشد و پذیرندگان قرار می‌دهد.

### 💎 قابلیت‌های برجسته پلتفرم

* **موتور تحلیلی DuckDB OLAP:** تحلیل آنی ۲.۲ میلیون رکورد بدون نیاز به پایگاه‌های داده سنگین با مصرف بهینه رم.
* **مشاور هوشمند احیای درآمد:** شناسایی دقیق نشتی ۱۱.۶ میلیارد تومانی ناشی از عدم ارسال متد Verify و ارائه راهکارهای فنی با تخمین سود خالص +۳۳.۶ میلیارد تومان.
* **پرونده استراتژیک مدیرعامل:** سند تصمیم‌گیری آماده ارائه به هیئت مدیره در سایز استاندارد A4 با طراحی رسمی و خروجی چاپی لوکس.
* **ابزار مقایسه تطبیقی دوگانه (Side-by-Side):** مقایسه رو‌در‌رو صنف به صنف، پذیرنده به پذیرنده و درگاه به درگاه با داوری تحلیلی هوش مصنوعی.
* **ماتریس ۴‌گانه سلامت پذیرندگان:** طبقه‌بندی پذیرندگان به ستارگان، در خطر نشتی، افت سوئیچ و در حال رشد.
* **خروجی اکسل چندبرگه‌ای ۵ شیته:** شامل تمام جداول، شاخص‌ها و محاسبات مالی با فرمت‌بندی رسمی RTL.
* **پشتیبانی دوزبانه (فارسی / انگلیسی) و حالت شب/روز (Dark/Light).**

---

## 🛠️ Tech Stack & Architecture

- **Backend:** FastAPI, Python 3.11, Uvicorn
- **Analytics Engine:** DuckDB OLAP (Vectorized SQL Execution)
- **Reporting & Export:** OpenPyXL, Jinja2, HTML5 Print Engine
- **Frontend:** Vanilla JS (ES6+), Glassmorphism CSS3, Chart.js 4.4
- **Deployment:** Ubuntu 24.04, Nginx Reverse Proxy, PM2 Process Manager, Let's Encrypt SSL

---

## 🚀 Quick Start & Installation

### 1. Clone Repository
```bash
git clone https://github.com/hesameefi/zarinpal-merchant-analytics.git
cd zarinpal-merchant-analytics
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run Server
```bash
python server.py
# Or with uvicorn:
uvicorn server:app --host 0.0.0.0 --port 3030 --reload
```

Open browser at: `http://localhost:3030`

---

## 📡 Core API Endpoints

| Endpoint | Method | Description |
| :--- | :---: | :--- |
| `/` | `GET` | Main Web Analytics Dashboard |
| `/api/health` | `GET` | System health check & DuckDB status |
| `/api/filters` | `GET` | Business categories & active merchants |
| `/api/overview` | `GET` | Core KPIs (GMV, Conversion Rate, Unverified Loss) |
| `/api/trends` | `GET` | Daily volume & success rate time-series |
| `/api/psp-routing` | `GET` | Gateway performance matrix & latency |
| `/api/funnel` | `GET` | Payment lifecycle conversion funnel |
| `/api/loyalty` | `GET` | Card cohorts & buyer repeat rates |
| `/api/categories/benchmark` | `GET` | Category market share & benchmark index |
| `/api/merchants` | `GET` | Paginated leaderboard of top merchants |
| `/api/actionable-insights` | `GET` | AI-driven revenue recovery recommendations |
| `/api/compare` | `GET` | Side-by-side entity comparator with AI verdict |
| `/api/executive-dossier` | `GET` | Strategic brief data payload for C-Level executives |
| `/report/print` | `GET` | Official printable A4 audit report |
| `/report/dossier` | `GET` | Official printable A4 CEO Strategic Dossier |
| `/api/export/excel` | `GET` | 5-Sheet official Excel workbook (`.xlsx`) |

---

## 👨‍💻 Author & Acknowledgements
Developed with passion for the **ZarinPal Big Hackathon Challenge 2026**.
Live Platform: [https://zarin.shop4bit.ir](https://zarin.shop4bit.ir)
