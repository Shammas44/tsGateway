# from tsMetadata import TsMetadata
# from datetime import datetime
# from domain.entities.Candle import Candle
# from domain.services.engineService import send
# from domain.entities.Order import Order
# from application.fix.fix import print_fix_message


# def getTradeLogicFunc(System: TsMetadata):
#     def tradeLogic():
#         while True:
#             try:
#                 bar = System.candleFeed.get(block=True, timeout=1)
#             except:
#                 print("Finished trading logic", datetime.now())
#                 break
#             ####################################
#             #     trade logic starts here      #
#             ####################################
#             runStrategy(bar, System)
#             ####################################
#             #       trade logic ends here      #
#             ####################################
#             System.candleFeed.put(bar)
#             System.F2.clear()
#             System.F3.set()
#             System.F2.wait()

#     return tradeLogic


# def runStrategy(bar: Candle, System: TsMetadata):
#     msg = bar.to_fix()
#     response = send(msg)
#     
#     if response:
#         order = Order.from_fix(response)
#         if order:
#             System.ordersStream.put(order)

