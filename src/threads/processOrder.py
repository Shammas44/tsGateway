# from domain.entities.Candle import Candle
# from tsMetadata import TsMetadata
# from datetime import datetime
# from domain.entities.Order import Order
# from domain.services.engineService import send
# import application.fix.fix as fix
# from application.fix.fixDictionary import OrderStatus, OrderType, OrderSide


# def getProcessOrderFunc(System: TsMetadata):
#     def processOrder():
#         while True:
#             try:
#                 candle = System.candleFeed.get(block=True, timeout=1)
#             except:
#                 print("Finished processing orders at", datetime.now())
#                 break

#             while True:
#                 try:
#                     order = System.ordersStream.get(block=False)
#                     emulateBrokerExecution(candle, order)
#                     updateSystem(order)
#                     # System.updateMarketPosition(order)
#                 except:
#                     order = None
#                     break

#             System.F3.clear()
#             System.F1.set()
#             System.F3.wait()

#     return processOrder


# def updateSystem(order: Order):
#     if order.status == OrderStatus.EXECUTED:
#         msg = order.to_fix()
#         send(msg)


# def emulateBrokerExecution(candle: Candle, order: Order):
#     if order.type == OrderType.MARKET:
#         # Here we actually receive order status from broker
#         order.status = OrderStatus.EXECUTED

#         # Emulating bad execution
#         if order.side == OrderSide.BUY:
#             order.price = candle.close + 0.00005
#         if order.side == OrderSide.SELL:
#             order.price = candle.close
