from flask import Flask, jsonify, render_template
import random
import math
from datetime import datetime, timedelta

app = Flask(__name__)

# ── Seed data generators ──────────────────────────────────────────────────────

def jitter(base, pct=0.06):
    """Return base value ± pct%  (simulates live data drift)."""
    return round(base * (1 + random.uniform(-pct, pct)), 2)

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

PRODUCTS = ["NovaPro X1", "ArcLight 360", "QuantumEdge", "StellarCore",
            "ZenPad Ultra", "HorizonKit", "PulseSync", "VaultDrive"]

REGIONS   = ["North America", "Europe", "Asia-Pacific", "Latin America",
             "Middle East", "Africa"]

CATEGORIES = ["Electronics", "Software", "Services", "Hardware",
              "Subscriptions", "Consulting"]

CUSTOMERS  = ["Apex Corp", "BlueWave Inc", "Crestline Ltd", "Driftwood Co",
              "Elevate LLC", "FusionTech", "GlacierGrp", "Horizon Sys"]

STATUSES   = ["Completed", "Completed", "Completed", "Pending", "Refunded"]


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/kpis")
def kpis():
    return jsonify({
        "revenue":      {"value": jitter(4_820_340), "change": round(jitter(12.4), 1), "label": "Total Revenue",   "prefix": "$", "suffix": ""},
        "orders":       {"value": int(jitter(18_742)),  "change": round(jitter(8.7),  1), "label": "Total Orders",    "prefix": "",  "suffix": ""},
        "customers":    {"value": int(jitter(6_391)),   "change": round(jitter(5.2),  1), "label": "Active Customers","prefix": "",  "suffix": ""},
        "profit_margin":{"value": round(jitter(34.8), 1),"change":round(jitter(2.1),  1), "label": "Profit Margin",  "prefix": "",  "suffix": "%"},
        "avg_order":    {"value": jitter(257.40),       "change": round(jitter(3.8),  1), "label": "Avg Order Value", "prefix": "$", "suffix": ""},
        "churn_rate":   {"value": round(jitter(2.3), 2),"change":round(jitter(-0.4), 1), "label": "Churn Rate",     "prefix": "",  "suffix": "%"},
    })


@app.route("/api/revenue-trend")
def revenue_trend():
    base = [310, 280, 360, 390, 420, 400, 510, 490, 570, 610, 640, 700]
    prev = [260, 250, 300, 330, 360, 350, 440, 410, 490, 530, 560, 610]
    return jsonify({
        "labels":   MONTHS,
        "current":  [round(v * jitter(1, 0.04) * 1000) for v in base],
        "previous": [round(v * jitter(1, 0.03) * 1000) for v in prev],
    })


@app.route("/api/sales-by-category")
def sales_by_category():
    shares = [32, 21, 18, 13, 10, 6]
    return jsonify({
        "labels": CATEGORIES,
        "values": [round(s * jitter(1, 0.07)) for s in shares],
    })


@app.route("/api/top-products")
def top_products():
    revenues = [920, 780, 640, 530, 470, 390, 310, 260]
    units    = [3100, 2600, 2100, 1800, 1550, 1300, 1050, 870]
    return jsonify({
        "labels":   PRODUCTS,
        "revenues": [round(r * jitter(1, 0.06) * 1000) for r in revenues],
        "units":    [round(u * jitter(1, 0.06))        for u in units],
    })


@app.route("/api/region-performance")
def region_performance():
    targets = [85, 78, 92, 61, 54, 40]
    actuals = [round(t * jitter(1, 0.08)) for t in targets]
    return jsonify({
        "labels":  REGIONS,
        "targets": targets,
        "actuals": actuals,
    })


@app.route("/api/transactions")
def transactions():
    txns = []
    now  = datetime.now()
    for i in range(12):
        ts   = now - timedelta(minutes=random.randint(i * 8, i * 8 + 30))
        txns.append({
            "id":       f"TXN-{random.randint(100000, 999999)}",
            "customer": random.choice(CUSTOMERS),
            "product":  random.choice(PRODUCTS),
            "amount":   round(random.uniform(120, 4800), 2),
            "status":   random.choice(STATUSES),
            "time":     ts.strftime("%H:%M:%S"),
        })
    return jsonify(txns)


@app.route("/api/hourly-traffic")
def hourly_traffic():
    hours = [f"{h:02d}:00" for h in range(24)]
    # bell-curve peaking around 14:00
    visits  = [int(200 + 800 * math.exp(-0.5 * ((h - 14) / 4) ** 2) * jitter(1, 0.10))
               for h in range(24)]
    conv    = [round(random.uniform(2.5, 8.5), 1) for _ in range(24)]
    return jsonify({"labels": hours, "visits": visits, "conversion": conv})


@app.route("/api/live-ticker")
def live_ticker():
    tickers = [
        {"sym": "NVDA",  "price": jitter(875.20),  "chg": round(jitter(3.4), 2)},
        {"sym": "MSFT",  "price": jitter(412.50),  "chg": round(jitter(1.2), 2)},
        {"sym": "AAPL",  "price": jitter(189.80),  "chg": round(jitter(-0.6), 2)},
        {"sym": "AMZN",  "price": jitter(182.30),  "chg": round(jitter(2.1), 2)},
        {"sym": "GOOGL", "price": jitter(171.40),  "chg": round(jitter(0.9), 2)},
        {"sym": "META",  "price": jitter(494.70),  "chg": round(jitter(-1.3), 2)},
    ]
    return jsonify(tickers)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
