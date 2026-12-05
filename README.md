# BTC price notifier

A small Python script that sends the current BTC price in EUR and USD to
Telegram, in the format `BTC : 2026-12-05 14:26 : 38,956.94 € / $45,310.12`.
The first update is sent immediately; later updates follow `interval_hours`
in `config.json`.

## Setup

1. Create a Telegram bot with [@BotFather](https://t.me/BotFather) and get its token.
2. Add the bot to your Telegram channel as an administrator and allow it to post messages.
3. Use the channel's public username (for example, `@my_btc_channel`) or its numeric ID
   (usually starting with `-100`) as the channel ID.
4. In PowerShell, set the credentials for the current terminal:

   ```powershell
   $env:TELEGRAM_BOT_TOKEN = "your-bot-token"
   $env:TELEGRAM_CHANNEL_ID = "@your_channel"
   ```

5. Set `interval_hours` in `config.json` to a positive number.
6. Start the notifier:

   ```powershell
   py bot.py
   ```

The script uses the Binance public ticker API and Python's standard library; no
additional packages are required. Keep the process running to receive updates.
If an update fails, the error is printed and the script retries after the
configured interval.

## Deploy to Railway

1. In [Railway](https://railway.com), create a new project from the GitHub repo
   `mks-racins-dev/BTC_notifier`.
2. In the service's **Variables**, add `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHANNEL_ID`.
3. Deploy. The `Procfile` runs `python bot.py` as a worker. Change the interval by
   editing `interval_hours` in `config.json` and pushing to `main`.

If Telegram returns HTTP 400, check that `TELEGRAM_CHANNEL_ID` is the channel's
actual public username or numeric ID and that the bot is an administrator with
permission to post. The error output includes Telegram's description.
