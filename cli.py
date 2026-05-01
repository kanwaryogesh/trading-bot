import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_input
from bot.log_config import setup_logging



def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        # ✅ Validate input
        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

        # ✅ Create client
        client = get_client()

        # ✅ Print order summary
        print("\n--- ORDER SUMMARY ---")
        print(vars(args))

        # ✅ Place order
        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        # ✅ Handle response safely
        print("\n--- ORDER RESPONSE ---")
        if order and isinstance(order, dict):
            print({
                "orderId": order.get("orderId"),
                "status": order.get("status"),
                "executedQty": order.get("executedQty"),
                "avgPrice": order.get("avgPrice", "N/A")
            })
            print("\n✅ Order placed successfully")
        else:
            print("❌ Order failed: No valid response received")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
