from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from .utils import getPublicData
from .utils import getCenterData
from .utils import getCenterLeftData
from .utils import getWordCloudData
from .utils import getBottomLeftData
from .utils import getCenterRightData
from .utils import getCenterRight1Data
from .utils import getBottomRightData

def center(request):
    if request.method == 'GET':
        data = getCenterData.getBaseData()
        return JsonResponse(data)

def centerLeft1(request):
    if request.method == 'GET':
        data = getCenterLeftData.getPieBrandData()
        return JsonResponse(data)

def centerLeft2(request):
    if request.method == 'GET':
        data = getWordCloudData.getWordCloudData()
        return JsonResponse(data)

def centerRight1(request):
    if request.method == 'GET':
        data = getCenterRight1Data.getCenterRight1Data()
        return JsonResponse(data)

def centerRight2(request):
    if request.method == 'GET':
        data = getCenterRightData.getPriceRangeData()
        return JsonResponse(data)

def bottomLeft(request):
    if request.method == 'GET':
        data = getBottomLeftData.getBottomLeftData()
        return JsonResponse(data)

def bottomRight(request):
    if request.method == 'GET':
        data = getBottomRightData.getBottomRightData()
        return JsonResponse(data, safe=False)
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
