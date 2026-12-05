# BTC price notifier

A small Python script that sends the current BTC price in USD to Telegram.
The first update is sent immediately; later updates follow `interval_hours`
in `config.json`.

## Setup

1. Create a Telegram bot with [@BotFather](https://t.me/BotFather) and get its token.
2. Send the bot a message, then get your chat ID using a Telegram bot such as `@userinfobot`.
3. In PowerShell, set the credentials for the current terminal:

   ```powershell
   $env:TELEGRAM_BOT_TOKEN = "your-bot-token"
   $env:TELEGRAM_CHAT_ID = "your-chat-id"
   ```

4. Set `interval_hours` in `config.json` to a positive number.
5. Start the notifier:

   ```powershell
   py bot.py
   ```

The script uses the Binance public ticker API and Python's standard library; no
additional packages are required. Keep the process running to receive updates.
If an update fails, the error is printed and the script retries after the
configured interval.
