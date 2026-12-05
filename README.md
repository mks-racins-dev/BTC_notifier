# BTC price notifier

A small Python script that sends the current BTC price in EUR to Telegram,
in the format `BTC : 2026-12-05 14:26 : 42,123.45 €`.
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

If Telegram returns HTTP 400, check that `TELEGRAM_CHANNEL_ID` is the channel's
actual public username or numeric ID and that the bot is an administrator with
permission to post. The error output includes Telegram's description.
