from application.db.db import Db
import matplotlib.pyplot as plt
import numpy as np
from legacy.tsMetadata import TsMetadata


def plotChart(System: TsMetadata, db:Db):
    list = db.retrieve_equity()
    if len(list) > 0:
        drawDawn = list - np.maximum.accumulate(list)
        n1 = plt.subplot(2, 1, 1)
        n1.plot(list)
        n1.set_title('Evolution of equity')
        n1.set_xlabel('1 M candles')
        n1.set_ylabel('USD')

        n2 = plt.subplot(2,1,2)
        plt.plot(System.quotation)

        # plt.subplot(2, 1, 2)
        # plt.plot(drawDawn)
        # mean_dd = drawDawn.mean()
        # std_dd = drawDawn.std()
        # plt.plot(range(len(drawDawn)), [mean_dd] * len(drawDawn))
        # plt.plot(range(len(drawDawn)), [mean_dd - std_dd] * len(drawDawn))
        # plt.plot(range(len(drawDawn)), [mean_dd - 2 * std_dd] * len(drawDawn))
        plt.show()
