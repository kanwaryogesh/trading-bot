Trading Bot (Binance Futures Testnet)



Features:

\- Market and Limit orders

\- Buy and Sell support

\- CLI input

\- Logging of requests and errors

\- Error handling with fallback response



How to run:



Market Order:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001



Limit Order:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000



Project Structure:

\- cli.py

\- bot/

\- logs/app.log

\- requirements.txt



Notes:

\- Uses Binance Futures Testnet

\- API errors handled with fallback response



