
#!/usr/bin/env python3
"""Cross-Asset Market Pulse collector.

Free sources only:
- Binance public Spot 24h ticker: BTCUSDT, ETHUSDT
- FRED public CSV: VIXCLS, DGS10, NASDAQSOX

QQQ, ICE DXY and Gold remain UNAVAILABLE until a reliable,
verified free source is integrated. No substitute values are used.
"""

from __future__ import annotations

import csv
import json
import logging
import os
import sys
import time
from datetime import datetime, timezone
from io import StringIO
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
OUTPUT_FILE = ROOT / "data" / "cross_asset_market_pulse.json"

BINANCE_BASE = "https://api.binance.com"
FRED_CSV_BASE = "https://fred.stlouisfed.org/graph/fredgraph.csv"

TIMEOUT_SECONDS = 15
MAX_RETRIES = 2
FRED_MAX_AGE_DAYS = 7

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("cross_asset_market_pulse")


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso_utc(value: datetime | None = None) -> str:
    value = value or utc_now()
    return value.astimezone(timezone.utc).isoformat(timespec="seconds")


def http_get(url: str) -> str:
    """GET request with timeout and limited retries."""
    headers = {
        "User-Agent": "CrossAssetMarketPulse/1.0",
        "Accept": "application/json,text/csv,*/*",
    }

    last_error = "Unknown network error"

    for attempt in range(MAX_RETRIES + 1):
        try:
            request = Request(url, headers=headers, method="GET")
            with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                status = getattr(response, "status", 200)
                if status != 200:
                    raise RuntimeError(f"HTTP status {status}")
                return response.read().decode("utf-8-sig")

        except (HTTPError, URLError, TimeoutError, RuntimeError) as exc:
            last_error = str(exc)
            if attempt < MAX_RETRIES:
                time.sleep(1.5 * (attempt + 1))

    raise RuntimeError(last_error)


def unavailable(
    name: str,
    source: str,
    reason: str,
    unit: str | None = None,
) -> dict[str, Any]:
    return {
        "name": name,
        "value": None,
        "unit": unit,
        "change_24h_pct": None,
        "observation_date": None,
        "as_of": None,
        "collected_at": iso_utc(),
        "source": source,
        "status": "UNAVAILABLE",
        "reason": reason,
    }


def collect_binance_ticker(symbol: str) -> dict[str, Any]:
    name = symbol.removesuffix("USDT")

    try:
        query = urlencode({"symbol": symbol})
        url = f"{BINANCE_BASE}/api/v3/ticker/24hr?{query}"
        payload = json.loads(http_get(url))

        price = float(payload["lastPrice"])
        change_pct = float(payload["priceChangePercent"])
        quote_volume = float(payload["quoteVolume"])
        close_time_ms = int(payload["closeTime"])

        if price <= 0 or quote_volume < 0:
            raise ValueError("Invalid ticker values")

        as_of = datetime.fromtimestamp(
            close_time_ms / 1000,
            tz=timezone.utc,
        )

        return {
            "name": name,
            "value": price,
            "unit": "USDT",
            "change_24h_pct": change_pct,
            "quote_volume_24h": quote_volume,
            "observation_date": as_of.date().isoformat(),
            "as_of": iso_utc(as_of),
            "collected_at": iso_utc(),
            "source": "Binance Spot API",
            "endpoint": url,
            "status": "LIVE",
            "reason": None,
        }

    except Exception as exc:
        logger.warning("%s collection failed: %s", symbol, exc)
        return unavailable(
            name=name,
            source="Binance Spot API",
            reason=str(exc),
            unit="USDT",
        )


def collect_fred_series(
    series_id: str,
    display_name: str,
    unit: str,
) -> dict[str, Any]:
    """Collect latest valid FRED observation and previous observation."""
    try:
        query = urlencode({"id": series_id})
        url = f"{FRED_CSV_BASE}?{query}"
        raw_csv = http_get(url)

        rows = list(csv.DictReader(StringIO(raw_csv)))
        observations: list[tuple[datetime, float]] = []

        for row in rows:
            date_text = row.get("observation_date")
            raw_value = row.get(series_id)

            if not date_text or not raw_value:
                continue

            raw_value = raw_value.strip()
            if raw_value in {"", ".", "NA", "NaN"}:
                continue

            try:
                date_value = datetime.strptime(
                    date_text.strip(), "%Y-%m-%d"
                ).replace(tzinfo=timezone.utc)
                numeric_value = float(raw_value)
            except (ValueError, TypeError):
                continue

            observations.append((date_value, numeric_value))

        if not observations:
            raise ValueError("No valid observations returned by FRED")

        observations.sort(key=lambda item: item[0])
        latest_date, latest_value = observations[-1]

        previous_value = (
            observations[-2][1] if len(observations) >= 2 else None
        )

        change_pct = None
        if (
            previous_value is not None
            and previous_value != 0
        ):
            change_pct = (
                (latest_value - previous_value)
                / abs(previous_value)
            ) * 100

        age_days = (utc_now().date() - latest_date.date()).days
        status = (
            "DELAYED"
            if age_days <= FRED_MAX_AGE_DAYS
            else "STALE"
        )

        return {
            "name": display_name,
            "value": latest_value,
            "unit": unit,
            "change_24h_pct": None,
            "change_previous_observation_pct": change_pct,
            "observation_date": latest_date.date().isoformat(),
            "as_of": iso_utc(latest_date),
            "collected_at": iso_utc(),
            "source": "Federal Reserve Economic Data (FRED)",
            "series_id": series_id,
            "endpoint": url,
            "status": status,
            "age_days": age_days,
            "reason": (
                None if status == "DELAYED"
                else f"Latest observation is {age_days} days old"
            ),
        }

    except Exception as exc:
        logger.warning("FRED %s collection failed: %s", series_id, exc)
        return unavailable(
            name=display_name,
            source="Federal Reserve Economic Data (FRED)",
            reason=str(exc),
            unit=unit,
        )


def build_market_bias(assets: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Conservative rule-based bias; not a trading signal."""
    btc = assets["BTC"]
    vix = assets["VIX"]

    btc_change = btc.get("change_24h_pct")
    vix_value = vix.get("value")

    if btc_change is None or vix_value is None:
        return {
            "bias": "INSUFFICIENT_DATA",
            "reason": "BTC 24h change or VIX data unavailable",
            "confidence": "LOW",
        }

    if vix_value >= 25 and btc_change < 0:
        bias = "RISK_OFF"
        reason = "VIX elevated and BTC 24h performance negative"
    elif vix_value < 20 and btc_change > 0:
        bias = "RISK_ON"
        reason = "VIX below 20 and BTC 24h performance positive"
    else:
        bias = "MIXED"
        reason = "BTC and VIX do not confirm a clear risk regime"

    return {
        "bias": bias,
        "reason": reason,
        "confidence": "LOW",
        "method": "Simple BTC 24h change + VIX threshold; not a forecast",
    }


def collect_market_pulse() -> dict[str, Any]:
    assets = {
        "BTC": collect_binance_ticker("BTCUSDT"),
        "ETH": collect_binance_ticker("ETHUSDT"),
        "QQQ": unavailable(
            "US Nasdaq-100 ETF (QQQ)",
            "No verified free source integrated",
            "No verified free public source configured; not substituted with NASDAQ100",
        ),
        "SOX": collect_fred_series(
            "NASDAQSOX",
            "PHLX Semiconductor Index",
            "index_points",
        ),
        "VIX": collect_fred_series(
            "VIXCLS",
            "CBOE Volatility Index",
            "index_points",
        ),
        "US10Y": collect_fred_series(
            "DGS10",
            "US 10-Year Treasury Constant Maturity Rate",
            "percent",
        ),
        "DXY": unavailable(
            "ICE US Dollar Index (DXY)",
            "No verified free source integrated",
            "FRED Broad Dollar Index is not ICE DXY; no substitution made",
        ),
        "GOLD": unavailable(
            "Gold Spot (XAU/USD)",
            "No verified free source integrated",
            "No verified free source configured",
            "USD_per_troy_ounce",
        ),
    }

    statuses = [item["status"] for item in assets.values()]
    available_count = sum(
        item["value"] is not None for item in assets.values()
    )

    if available_count == len(assets):
        overall_status = "COMPLETE"
    elif available_count > 0:
        overall_status = "PARTIAL"
    else:
        overall_status = "UNAVAILABLE"

    return {
        "schema_version": "1.0",
        "dashboard_topic": "01",
        "dashboard_topic_name": "Cross-Asset Market Pulse",
        "generated_at": iso_utc(),
        "overall_status": overall_status,
        "summary": {
            "available_assets": available_count,
            "total_assets": len(assets),
            "risk_regime": build_market_bias(assets),
        },
        "assets": assets,
        "data_quality": {
            "no_synthetic_values": True,
            "unavailable_assets_are_not_substituted": True,
            "statuses": {
                "LIVE": statuses.count("LIVE"),
                "DELAYED": statuses.count("DELAYED"),
                "STALE": statuses.count("STALE"),
                "UNAVAILABLE": statuses.count("UNAVAILABLE"),
            },
        },
    }


def save_output(payload: dict[str, Any]) -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = OUTPUT_FILE.with_suffix(".json.tmp")
    temporary_file.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary_file, OUTPUT_FILE)


def main() -> int:
    logger.info("Starting Cross-Asset Market Pulse collection")

    payload = collect_market_pulse()
    save_output(payload)

    logger.info(
        "Collection finished: %s | available=%s/%s | output=%s",
        payload["overall_status"],
        payload["summary"]["available_assets"],
        payload["summary"]["total_assets"],
        OUTPUT_FILE,
    )

    print(json.dumps(payload, indent=2, ensure_ascii=False))

    # Partial data is a valid collection result.
    # Return non-zero only if every asset is unavailable.
    return 0 if payload["overall_status"] != "UNAVAILABLE" else 1


if __name__ == "__main__":
    sys.exit(main())
