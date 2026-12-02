# -*- coding: utf-8 -*-
"""
prepare_robot_images.py — 把厂家实拍图处理成可公开上站的产品图。

背景：B2B 无人装备线的原始实拍里带有厂家品牌字、中文产线标牌、投影标识、
      车牌、第三方品牌和人脸。按 SourceToGulf 红线，供应商名称、工厂、
      案例客户与任何可识别第三方信息一律不对外发布，因此原始图不进仓库、
      不上站，只输出下面 2 张脱敏成品。

选图口径：只保留与「清洁服务」直接对应的地面清扫设备。展厅里的植保无人机
      阵列、消防车、装配线、带车牌的车队、机场配送机器人一律不用 —— 机型
      与页面描述不符，或含第三方品牌 / 人脸 / 车牌 / 产线信息。

处理手段（只去信息，不改产品外观；不生成、不合成任何假图）：
  - 品牌字：用车身同色羽化色块覆盖
  - 中文产线标牌：背景景深虚化（多边形内保持车身清晰）
  - 灯带倒影 / 墙面投影：局部柔化
  - 统一裁成 900x900 方形，JPEG 渐进式压缩

用法: python3 prepare_robot_images.py [原始图目录]
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter

APP = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(APP, 'images', 'robots')
DEFAULT_SRC = ('/Users/jingjinggu/Library/Containers/com.tencent.xinWeChat/Data/'
               'Documents/xwechat_files/hello1whale_f8eb/temp/RWTemp/2026-12')
SRC = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC


def src(name):
    return os.path.join(SRC, name)


def soft_patch(im, box, color):
    """羽化色块：去掉车身上的品牌字，保留车灯等周边细节。"""
    solid = Image.new('RGB', im.size, color)
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius=10, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(6))
    return Image.composite(solid, im, mask)


def soft_blur(im, box, radius=24, feather=14):
    """局部柔化：灯带倒影、投影标识等读不清但可能带标记的区域。"""
    blurred = im.filter(ImageFilter.GaussianBlur(radius))
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rectangle(box, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(blurred, im, mask)


def depth_blur(im, polygon, radius=16, feather=18):
    """背景景深：多边形内清晰（设备主体），多边形外柔化（远处中文标牌）。"""
    blurred = im.filter(ImageFilter.GaussianBlur(radius))
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).polygon(polygon, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(im, blurred, mask)


def ride_on_sweeper():
    """驾驶式清扫车（展厅）：去车头品牌字 + 去玻璃门厂家中文字 + 方形裁切。"""
    im = Image.open(src('c516b43f7e0c61e575cd223d0902886c.jpg')).convert('RGB')
    im = im.crop((120, 520, 1320, 1720))          # 1200x1200，含车头到边刷
    im = soft_patch(im, (288, 28, 496, 104), (203, 208, 213))
    im = soft_blur(im, (0, 320, 110, 430), radius=26, feather=16)
    return im


def outdoor_sweeper():
    """浪花涂装无人清扫车（车间）：背景景深虚化去掉整排中文产线标牌。"""
    im = Image.open(src('0b4d6b54509a5aa8839546790599e058.jpg')).convert('RGB')
    im = im.crop((120, 480, 1320, 1680))
    body = [(50, 160), (960, 140), (1080, 200), (1200, 700),
            (1200, 1080), (1080, 1080), (80, 1100), (10, 920), (20, 220)]
    im = depth_blur(im, body, radius=20, feather=18)
    im = soft_blur(im, (40, 900, 90, 1010), radius=18, feather=8)
    return im


JOBS = [
    ('autonomous-ride-on-sweeper.jpg', ride_on_sweeper),
    ('autonomous-outdoor-sweeper.jpg', outdoor_sweeper),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in JOBS:
        im = fn().resize((900, 900), Image.LANCZOS)
        path = os.path.join(OUT, name)
        im.save(path, 'JPEG', quality=82, optimize=True, progressive=True)
        print('OK %-42s %4d KB' % (name, os.path.getsize(path) // 1024))


if __name__ == '__main__':
    main()
