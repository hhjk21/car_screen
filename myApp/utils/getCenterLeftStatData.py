import time
from datetime import datetime
from .getPublicData import *

def getLeftStatData():
    """
    获取左侧4个数据卡片统计数据
    映射关系（贴合汽车业务）：
      - 热销车型 = 销量 > 5000 的车型数
      - 在售车型 = 车辆总数
      - 待售车型 = 销量 < 100 的车型数（销量极低）
      - 滞销车型 = 销量 100-500 的车型数（销量较低）
    """
    cars = list(getAllCars())
    if not cars:
        return {
            'hotSale': 0,
            'onSale': 0,
            'pendingSale': 0,
            'unsalable': 0
        }

    # 在售车型
    onSale = len(cars)

    # 销量分级统计
    hotSale = 0
    pendingSale = 0
    unsalable = 0
    for car in cars:
        if car.saleVolume.isdigit():
            vol = int(car.saleVolume)
            if vol > 5000:
                hotSale += 1
            elif vol < 100:
                pendingSale += 1
            elif 100 <= vol < 500:
                unsalable += 1

    print('hotSale(热销):', hotSale)
    print('onSale(在售):', onSale)
    print('pendingSale(待售):', pendingSale)
    print('unsalable(滞销):', unsalable)

    return {
        'hotSale': hotSale,
        'onSale': onSale,
        'pendingSale': pendingSale,
        'unsalable': unsalable
    }

