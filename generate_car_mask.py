"""
生成汽车形状的 mask PNG 图片
用于 echarts-wordcloud 的 maskImage
"""
from PIL import Image, ImageDraw

# 创建 600x400 的图片
W, H = 600, 400
img = Image.new('L', (W, H), 0)  # 黑色背景
draw = ImageDraw.Draw(img)

# 绘制白色汽车轮廓（侧视图）
# 车身上半部分
draw.polygon([
    (100, 250),   # 左下角
    (140, 180),   # 左侧车顶
    (220, 130),   # 车顶前部
    (380, 130),   # 车顶后部
    (460, 180),   # 右侧车顶
    (500, 250),   # 右下角
    (100, 250)    # 闭合
], fill=255)

# 车身下半部分（底盘）
draw.rectangle([100, 250, 500, 310], fill=255)

# 车轮
draw.ellipse([140, 280, 220, 360], fill=255)  # 左前轮
draw.ellipse([380, 280, 460, 360], fill=255)  # 右后轮

# 车轮中心（黑色，使车轮有空心效果）
draw.ellipse([165, 305, 195, 335], fill=0)  # 左前轮中心
draw.ellipse([405, 305, 435, 335], fill=0)  # 右后轮中心

# 车身装饰（车窗）
draw.polygon([
    (180, 180),
    (240, 145),
    (360, 145),
    (420, 180)
], fill=0)  # 黑色车窗

# 前后车窗分隔
draw.line([(290, 145), (290, 180)], fill=0, width=3)

img.save('big-screen-vue-datav-master/public/car_mask.png')
print('汽车mask图片已生成：big-screen-vue-datav-master/public/car_mask.png')
