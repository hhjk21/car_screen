from .getPublicData import *
import re

def parsePrice(priceStr):
    """
    解析价格字符串 "[6.58, 9.48]" -> 6.58 (使用最低价作为分类依据)
    """
    try:
        nums = re.findall(r'[\d.]+', priceStr)
        if len(nums) >= 1:
            return float(nums[0])
        return 0
    except:
        return 0


def getPriceRangeData():
    """
    汽车销售价格分布数据
    - categories: 价格区间列表
    - barData: 各价格区间总销量（横向柱状图）
    - pieData: 环形图数据 [{name, value}]
    - total: 总销量
    """
    cars = list(getAllCars())
    if not cars:
        return {
            'categories': [],
            'barData': [],
            'pieData': [],
            'total': 0
        }

    # 价格区间定义（单位：万元）
    priceRanges = [
        ('0-5w', lambda p: p < 5),
        ('5-10w', lambda p: 5 <= p < 10),
        ('10-20w', lambda p: 10 <= p < 20),
        ('20-30w', lambda p: 20 <= p < 30),
        ('30w以上', lambda p: p >= 30),
    ]

    # 初始化销量字典
    rangeVolume = {name: 0 for name, _ in priceRanges}

    # 遍历所有车型，按价格区间汇总销量
    validCount = 0
    for car in cars:
        if not car.saleVolume.isdigit():
            continue
        price = parsePrice(car.price)
        if price <= 0:
            continue
        vol = int(car.saleVolume)
        validCount += 1
        for name, condition in priceRanges:
            if condition(price):
                rangeVolume[name] += vol
                break

    # 构造返回数据
    categories = []
    barData = []
    pieData = []
    for name, _ in priceRanges:
        v = rangeVolume[name]
        categories.append(name)
        barData.append(v)
        pieData.append({'name': name, 'value': v})

    total = sum(barData)

    print(f'价格分布 有效车型数: {validCount}, 总销量: {total}')
    print(f'各区间销量: {list(zip(categories, barData))}')

    return {
        'categories': categories,
        'barData': barData,
        'pieData': pieData,
        'total': total
    }
