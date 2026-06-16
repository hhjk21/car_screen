import json
import time
from datetime import date
from .getPublicData import *

def getPieBrandData():
    cars = list(getAllCars())
    
    todayBuild = 0
    totalCompleted = len(cars)
    compiling = 0
    failed = 0
    
    today = date.today()
    
    for car in cars:
        if car.creteTime and car.creteTime == today:
            todayBuild += 1
        
        if car.saleVolume.isdigit():
            vol = int(car.saleVolume)
            if vol < 100:
                compiling += 1
            if vol < 500:
                failed += 1
    
    carsVolume = {}
    for i in cars:
        if carsVolume.get(i.brand, -1) == -1:
            carsVolume[str(i.brand)] = int(i.saleVolume) if i.saleVolume.isdigit() else 0
        else:
            carsVolume[str(i.brand)] += int(i.saleVolume) if i.saleVolume.isdigit() else 0
    carsVolumeSorted = sorted(carsVolume.items(), key=lambda x: x[1], reverse=True)[:10]
    lastPieList = []
    for k, v in carsVolumeSorted:
        lastPieList.append({
            'name': k,
            'value': v
        })
    
    return {
        'lastPieList': lastPieList,
        'todayBuild': todayBuild,
        'totalCompleted': totalCompleted,
        'compiling': compiling,
        'failed': failed
    }