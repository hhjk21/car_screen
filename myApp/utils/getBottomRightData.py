import re
from .getPublicData import *

def getBottomRightData():
    cars = list(getAllCars())
    if not cars:
        return []

    sorted_cars = sorted(cars, key=lambda c: int(c.saleVolume) if c.saleVolume.isdigit() else 0, reverse=True)[:10]

    result = []
    for idx, car in enumerate(sorted_cars, 1):
        price_str = car.price
        nums = re.findall(r'[\d.]+', price_str)
        if len(nums) >= 2:
            price = f'{nums[0]}-{nums[1]}'
        elif len(nums) == 1:
            price = nums[0]
        else:
            price = price_str

        result.append({
            'rank': idx,
            'carName': car.carName,
            'carImg': car.carImg or '',
            'manufacturer': car.brand,
            'model': car.energyType,
            'price': price,
            'volume': car.saleVolume,
            'insure': '3年/10万公里',
            'marketTime': car.creteTime.strftime('%Y-%m') if car.creteTime else '未知'
        })

    return result
