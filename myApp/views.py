from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from .utils import getPublicData
from .utils import getCenterData

def center(request):
    if request.method == 'GET':
        data = getCenterData.getBaseData()
        return JsonResponse(data)
#         cars = list(getPublicData.getAllCars())
#         result = {
#             'sumCar': len(cars),
#             'highVolume': cars[0].saleVolume if cars else '0',
#             'topCar': cars[0].carName if cars else '',
#             'carList': [
#                 {
#                     'id': car.id,
#                     'brand': car.brand,
#                     'carName': car.carName,
#                     'saleVolume': car.saleVolume,
#                     'price': car.price,
#                     'manufacturer': car.manufacturer,
#                     'rank': car.rank,
#                     'carModel': car.carModel,
#                     'energyType': car.energyType,
#                     'marketTime': car.marketTime,
#                     'insure': car.insure
#                 } for car in cars
#             ]
#         }
#         return JsonResponse(result)
#
# def getAllCars(request):
#     if request.method == 'GET':
#         cars = list(getPublicData.getAllCars())
#         carList = [
#             {
#                 'id': car.id,
#                 'brand': car.brand,
#                 'carName': car.carName,
#                 'saleVolume': car.saleVolume,
#                 'price': car.price,
#                 'manufacturer': car.manufacturer,
#                 'rank': car.rank,
#                 'carModel': car.carModel,
#                 'energyType': car.energyType,
#                 'marketTime': car.marketTime,
#                 'insure': car.insure
#             } for car in cars
#         ]
#         return JsonResponse({'cars': carList})
