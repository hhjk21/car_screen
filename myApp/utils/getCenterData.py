import json
from .getPublicData import *

def getBaseData():
    cars = list(getAllCars())
    sumCar = len(cars)
    if sumCar == 0:
        return {
            'sumCar': 0,
            'highVolume': "",
            'topCar': "",
            'mostModel': "",
            'mostBrand': "",
            'averagePrice': 0,
            'brandRanking': []
        }

    # 按销量降序排序，取销量最高车辆
    cars_sorted_by_volume = sorted(cars, key=lambda x: int(x.saleVolume) if x.saleVolume.isdigit() else 0, reverse=True)
    highVolume = cars_sorted_by_volume[0].saleVolume
    topCar = cars_sorted_by_volume[0].carName

    # 车型统计
    carModels = {}
    for i in cars:
        model_name = str(i.carModel)
        carModels[model_name] = carModels.get(model_name, 0) + 1
    carModels = sorted(carModels.items(), key=lambda x: x[1], reverse=True)
    mostModel = carModels[0][0]

    # 品牌统计
    carBrands = {}
    maxBrand = 0
    mostBrand = ''
    for i in cars:
        brand_name = str(i.brand)
        carBrands[brand_name] = carBrands.get(brand_name, 0) + 1
    for k, v in carBrands.items():
        if v > maxBrand:
            maxBrand = v
            mostBrand = k

    # 品牌排行（取前10）
    brandRanking = sorted(carBrands.items(), key=lambda x: x[1], reverse=True)[:10]

    # 平均价格
    sumPrice = 0
    for i in cars:
        price_range = json.loads(i.price)
        price_total = price_range[0] + price_range[1]
        sumPrice += price_total
    averagePrice = round(sumPrice / (sumCar * 2), 2)

    # 能源类型统计
    fuelCarCount = 0
    electricCarCount = 0
    hybridCarCount = 0
    for i in cars:
        energy_type = str(i.energyType).strip()
        if '电动' in energy_type or '纯电' in energy_type:
            electricCarCount += 1
        elif '混动' in energy_type or '插混' in energy_type or '油电混合' in energy_type or '增程' in energy_type or '轻混' in energy_type:
            hybridCarCount += 1
        elif '燃油' in energy_type or '汽油' in energy_type or '柴油' in energy_type:
            fuelCarCount += 1

    fuelCarRate = round(fuelCarCount / sumCar * 100, 2)
    electricCarRate = round(electricCarCount / sumCar * 100, 2)
    hybridRate = round(hybridCarCount / sumCar * 100, 2)

    print('sumCar:', sumCar)
    print('highVolume:', highVolume)
    print('topCar:', topCar)
    print('mostModel:', mostModel)
    print('mostBrand:', mostBrand)
    print('averagePrice:', averagePrice)
    print('brandRanking:', brandRanking)
    print('fuelCarRate:', fuelCarRate)
    print('electricCarRate:', electricCarRate)
    print('hybridRate:', hybridRate)

    return {
        'sumCar': sumCar,
        'highVolume': highVolume,
        'topCar': topCar,
        'mostModel': mostModel,
        'mostBrand': mostBrand,
        'averagePrice': averagePrice,
        'brandRanking': brandRanking,
        'fuelCarRate': fuelCarRate,
        'electricCarRate': electricCarRate,
        'hybridRate': hybridRate
    }