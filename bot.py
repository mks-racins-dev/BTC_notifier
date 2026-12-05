import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


CONFIG_PATH = Path(__file__).with_name("config.json")


def load_config():
    with CONFIG_PATH.open(encoding="utf-8") as config_file:
        config = json.load(config_file)

    interval_hours = config.get("interval_hours")
    if (
        isinstance(interval_hours, bool)
        or not isinstance(interval_hours, (int, float))
        or interval_hours <= 0
    ):
        raise ValueError("config.json must contain a positive interval_hours value")

    return float(interval_hours)


def fetch_price(symbol):
    request = Request(
        f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}",
        headers={"User-Agent": "btc-price-notifier/1.0"},
    )
    try:
        with urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise RuntimeError(f"Price API returned HTTP {error.code}") from None
    except URLError:
        raise RuntimeError("Could not reach the price API") from None

    return float(data["price"])


def get_btc_price():
    eur = fetch_price("BTCEUR")
    usd = fetch_price("BTCUSDT")
    return f"{eur:,.2f} € / ${usd:,.2f}"


def send_telegram_message(token, channel_id, message):
    request = Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=json.dumps({"chat_id": channel_id, "text": message}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=15) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        try:
            description = json.loads(error.read().decode("utf-8")).get("description")
        except (UnicodeDecodeError, json.JSONDecodeError):
            description = None
        detail = f": {description}" if description else ""
        raise RuntimeError(
            f"Telegram API returned HTTP {error.code}{detail}"
        ) from None
    except URLError:
        raise RuntimeError("Could not reach the Telegram API") from None

    if not result.get("ok"):
        description = result.get("description", "Telegram did not accept the message")
        raise RuntimeError(f"Telegram API error: {description}")


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    channel_id = os.environ.get("TELEGRAM_CHANNEL_ID")
    if not token or not channel_id:
        raise RuntimeError(
            "Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHANNEL_ID environment variables"
        )

    print("BTC price notifier started. Sending the first update now.", flush=True)
    while True:
        interval_hours = load_config()
        try:
            price = get_btc_price()
            message = f"BTC : {datetime.now():%Y-%m-%d %H:%M} : {price}"
            send_telegram_message(token, channel_id, message)
            print(f"Sent: {message}", flush=True)
        except (OSError, ValueError, KeyError, RuntimeError) as error:
            print(f"Update failed: {error}", file=sys.stderr, flush=True)

        time.sleep(interval_hours * 60 * 60)


if __name__ == "__main__":
    main()
