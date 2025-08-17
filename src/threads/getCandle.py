# from contracts.Exchange import Exchange
# from legacy.tsMetadata import TsMetadata
# from domain.entities.Candle import Candle


# def getCandleFunc(System: TsMetadata, exchange: Exchange):
#     def getCandle():

#         def onCandle(candle: Candle):
#             System.candleFeed.put(candle)
#             System.quotation.append(candle.close)
#             System.F1.clear()
#             System.F2.set()
#             System.F1.wait()

#         exchange.subscribeToCandle(onCandle)

#     return getCandle
