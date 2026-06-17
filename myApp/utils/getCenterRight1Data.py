from .getPublicData import *

def getCenterRight1Data():
    """
    获取销量排行榜数据（油车电车对比）
    返回格式：
    {
        'header': ['#', '车名', '销量/台', '能源'],
        'data': [
            ['1', '星愿', '44274', '纯电动'],
            ...
        ]
    }
    """
    cars = list(getAllCars())
    if not cars:
        return {
            'header': ['#', '车名', '销量/台', '能源'],
            'data': []
        }

    # 按销量降序排序，只取前20名
    sorted_cars = sorted(cars, key=lambda c: int(c.saleVolume) if c.saleVolume.isdigit() else 0, reverse=True)[:20]

    # 构建数据
    header = ['#', '车名', '销量/台', '能源']
    data = []
    for idx, car in enumerate(sorted_cars, 1):
        vol = car.saleVolume if car.saleVolume.isdigit() else '0'
        energy = car.energyType
        data.append([str(idx), car.carName, vol, energy])

    print(f'销量排行榜 数据量: {len(data)}')
    print(f'前3名: {data[:3]}')

    return {
        'header': header,
        'data': data
    }
