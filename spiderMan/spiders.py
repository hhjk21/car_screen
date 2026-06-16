import requests
from lxml import etree
import csv
import os
import time
import json
import pandas as pd
import re
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', '车辆可视化大屏test.settings')
django.setup()
from myApp.models import carInfo
class spider(object):
    def __init__(self):
        # 原代码只能读取10个数据，找offect删除回到主函数 self.spiderUrl = 'https://www.dongchedi.com/motor/pc/car/rank_data?aid=1839&app_name=auto_web_pc&city_name=%E5%93%88%E5%B0%94%E6%BB%A8&count=10&offset=10&month=&new_energy_type=&rank_data_type=11&brand_id=&price=&manufacturer=&outter_detail_type=&nation=0'
        self.spiderUrl = 'https://www.dongchedi.com/motor/pc/car/rank_data?aid=1839&app_name=auto_web_pc&city_name=%E7%A6%8F%E5%B7%9E&count=10&&month=&new_energy_type=&rank_data_type=11&brand_id=&price=&manufacturer=&series_type=&nation=0'
        # 应对反爬措施
        self.headers = {
            'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0'

        }
    def init(self):
        if not os.path.exists('./temp.csv'):
            with open('./temp.csv', 'a', newline='', encoding='utf-8') as wf:
                write = csv.writer(wf)
                write.writerow(["brand", "carName", "carImg", "saleVolume", "price", "manufacturer", "rank", "carModel", "energyType", "marketTime", "insure"])
    def get_page(self):# 获取页数里面的值
        with open('./spiderPage.txt', 'r') as r_f:
            # readlines是读取最后一个数据，strip是去掉空格
            return r_f.readlines()[-1].strip()

    def set_page(self, newPage):# 使它的值增加或减少
        with open('./spiderPage.txt', 'a') as a_f:
            a_f.write('\n' + str(newPage))
    def main(self):
        count = self.get_page()
        params = {
            'offset':int(count)
        }
        # 定义变量存储爬取的数据
        print("数据从{}开始爬取".format(int(count)+1))
        pageJson = requests.get(self.spiderUrl, headers=self.headers, params=params).json()
        pageJson = pageJson["data"]["list"]
        # print(pageJson)
        try:
            for index, car in enumerate(pageJson):
                carData = []
                print("正在爬取第%d个数据" % (index + 1) + "")
                # 品牌名
                carData.append(car["brand_name"])
                # 车名
                carData.append(car["series_name"])
                # 图片链接
                carData.append(car["image"])
                carData.append(car["count"])
                # 价格
                price = []
                carData.append(car["min_price"])
                carData.append(car["max_price"])
                carData.append(price)
                # 厂商
                carData.append(car["sub_brand_name"])
                # 排名
                carData.append(car["rank"])
                # 第二个页面
                carNumber = car["series_id"]
                infoHTML = requests.get("https://www.dongchedi.com/auto/params-carIds-x-%s" % carNumber,
                                        headers=self.headers)
                infoHTMLpath = etree.HTML(infoHTML.text)
                # carHodel，xpath是获取数据的
                carModel = infoHTMLpath.xpath("//div[@data-row-anchor='jb']/div[2]/div/text()")[0]  # 本来为列表函数，用[0]是取出元素
                carData.append(carModel)
                # energyType
                energyType = infoHTMLpath.xpath("//div[@data-row-anchor='fuel_form']/div[2]/div/text()")[0]
                carData.append(energyType)
                # marketTime
                marketTime = infoHTMLpath.xpath("//div[@data-row-anchor='market_time']/div[2]/div/text()")[0]
                carData.append(marketTime)
                # insure
                insure = infoHTMLpath.xpath("//div[@data-row-anchor='period']/div[2]/div/text()")[0]
                carData.append(insure)
                print(carData)
                self.save_to_csv(carData)
        except:
            pass
            # break
        self.set_page(int(count)+10)
        self.main()
    def save_to_csv(self, resultData):
        with open('./temp.csv', 'a', newline='', encoding='utf-8') as f:
             writer = csv.writer(f)
             # 将每条数据传入csv
             writer.writerow(resultData)
        # self.set_page(int(count)+10)

    #删除csv文件中的错误缺失数据
    def clear_csv(self):
        df = pd.read_csv('./temp.csv')
        df.dropna(inplace=True)
        df.drop_duplicates(inplace=True)
        print("总数量为%d"%df.shape[0])
        return df.values

    #存入数据库的函数
    def save_to_sql(self):
        data = self.clear_csv()
        for car in data:
            carInfo.objects.create(
                brand = car[0],
                carName = car[1],
                carImg=car[2],
                saleVolume=car[3],
                price=car[4],
                manufacturer=car[5],
                rank=car[6],
                carModel=car[7],
                energyType=car[8],
                marketTime=car[9],
                insure=car[10],

            )


if __name__ == '__main__':
    spiderObj = spider()

    #spiderObj.init()

    # spiderObj.main() #爬取数据到csv文件
    spiderObj.save_to_sql()