import logging
logging.basicConfig(level=logging.DEBUG)
from bot.orders import place_order

try:
    res = place_order('BTCUSDT', 'BUY', 'MARKET', 0.001)
    print("SUCCESS")
    print(res)
except Exception as e:
    import traceback
    traceback.print_exc()
