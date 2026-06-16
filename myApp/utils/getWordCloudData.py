import json
import time
from .getPublicData import *

def getWordCloudData():
    """
    获取词云图数据
    词条策略：品牌 + 车名（如 "比亚迪 秦PLUS"）
    权重：销量累加
    过滤：销量 < 50 的车型
    数量：前 80 个
    """
    cars = list(getAllCars())
    if not cars:
        return {'wordCloudData': []}

    word_dict = {}
    for car in cars:
        if not car.saleVolume.isdigit():
            continue
        vol = int(car.saleVolume)
        if vol < 50:
            continue
        # 词条：品牌 + 车名
        key = f"{car.brand} {car.carName}"
        word_dict[key] = word_dict.get(key, 0) + vol

    # 排序取前 40
    sorted_words = sorted(word_dict.items(),
                          key=lambda x: x[1],
                          reverse=True)[:40]

    word_cloud_data = [{'name': k, 'value': v} for k, v in sorted_words]
    print('词云数据条数：', len(word_cloud_data))
    print('前5个：', word_cloud_data[:5])

    return {'wordCloudData': word_cloud_data}
