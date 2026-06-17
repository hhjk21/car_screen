from .getPublicData import *

def getBottomLeftData():
    """
    品牌销量统计柱状图数据
    - category: 品牌列表（按销量降序）
    - barData: 品牌当前总销量
    - lineData: 品牌车型数（作为对比维度）
    - rateData: 同比增长率（基于平均值计算）
    """
    cars = list(getAllCars())
    if not cars:
        return {
            'category': [],
            'barData': [],
            'lineData': [],
            'rateData': []
        }

    # 1. 按品牌汇总销量
    brand_volume = {}
    brand_count = {}
    for car in cars:
        brand = car.brand
        if not car.saleVolume.isdigit():
            continue
        vol = int(car.saleVolume)
        brand_volume[brand] = brand_volume.get(brand, 0) + vol
        brand_count[brand] = brand_count.get(brand, 0) + 1

    # 2. 按销量降序排序，取 Top 15
    sorted_brands = sorted(brand_volume.items(),
                            key=lambda x: x[1],
                            reverse=True)[:15]

    # 3. 计算平均值，用于生成增长率
    if sorted_brands:
        avg_volume = sum(v for _, v in sorted_brands) / len(sorted_brands)
    else:
        avg_volume = 0

    category = []
    barData = []
    lineData = []
    rateData = []

    for brand, volume in sorted_brands:
        category.append(brand)
        barData.append(volume)
        # 车型数作为背景柱
        lineData.append(brand_count.get(brand, 0))
        # 增长率 = (当前销量 - 平均值) / 平均值
        if avg_volume > 0:
            rate = (volume - avg_volume) / avg_volume
            rateData.append(round(rate, 2))
        else:
            rateData.append(0)

    print('bottomLeft 品牌数：', len(category))
    print('top5：', category[:5], barData[:5])

    return {
        'category': category,
        'barData': barData,
        'lineData': lineData,
        'rateData': rateData
    }
