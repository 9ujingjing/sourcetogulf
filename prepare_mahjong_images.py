# -*- coding: utf-8 -*-
"""
prepare_mahjong_images.py — 桌面麻将实拍脱敏导入（只裁切/缩放/压缩，不改动内容）

背景（2026-12-02）：~/Desktop/mahjong/ 里有 352 张图，但混着 Gulf-Mahjong 零售项目的
AI 生成海报、品牌包装盒（Senjoy Mahjong / NMJL 规则卡）、中文报价单截图、
"I <3 Dubai" 玩偶、contact sheet 索引图。按 sourcetogulf.com 主站红线，这些一律不进仓库、
不上站；主站麻将内容簇只做「定制 sourcing 样品参考」，绝不做零售语义。

只从下面三类真实实拍取图：
  1. media-intake/2026-11-23-user-confirmed-real/ —— 用户明确确认的真实产品/材料实拍
  2. 暖冬家园/ 双面月兔/ 根目录 IMG_*.JPG —— iPhone 原片，牌面摆拍
  3. 定制/图片_20261124194721_1{7..9} — 只取板材分层特写（前几张是中文报价单，排除）

遵守素材 README 的拍摄约束：
  - 色卡/样片只描述为「material reference for sampling」，不写成可选现货颜色
  - 带塑封膜的照片标注 wrapped sample condition，不暗示是拆封成品
  - 只做 crop / resize / JPEG 压缩，不改牌面、数量、形状、颜色、标记、包装
  - 成品为无损裁切的纪实照片，不是 AI 生成或编辑图

输出统一 1080x1440（3:4 竖幅，与站内既有 7 张麻将图一致，可直接复用 .photo-grid）。
原始图不复制到仓库。
用法: python3 prepare_mahjong_images.py
"""
from PIL import Image
import os

SRC = os.path.expanduser('~/Desktop/mahjong')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images', 'mahjong')
W, H = 1080, 1440

R = 'media-intake/2026-11-23-user-confirmed-real/'

# (输出名, 源文件, crop box 像素 l,t,r,b —— 均为 3:4 构图, 不含品牌/中文/人脸)
JOBS = [
    ('sample-material-swatches.jpg',
     R + '图片_20261123172010_1526_58.jpg', (373, 0, 1333, 1280)),
    ('sample-pearl-swatches.jpg',
     R + '图片_20261123172010_1529_58.jpg', (0, 0, 1280, 1707)),
    ('sample-layered-edge-green.jpg',
     '定制/图片_20261124194721_18_1422.jpg', (0, 320, 1442, 2243)),
    ('sample-layered-edge-stripe.jpg',
     '定制/图片_20261124194721_22_1422.jpg', (0, 426, 1918, 2983)),
    ('sample-backs-emerald.jpg',
     '图片_20261120133940_1357_58.jpg', (1651, 0, 4061, 3213)),
    ('sample-backs-violet.jpg',
     '图片_20261120133940_1360_58.jpg', (1651, 0, 4061, 3213)),
    ('sample-backs-blush-wrapped.jpg',
     R + '图片_20261123172052_1531_58.jpg', (0, 0, 3213, 4284)),
    ('sample-backs-emerald-wrapped.jpg',
     R + '图片_20261123172056_1533_58.jpg', (1900, 0, 4310, 3213)),
    ('sample-faces-winter.jpg',
     '暖冬家园/IMG_9945.JPG', (882, 0, 3150, 3024)),
    ('sample-faces-rabbit.jpg',
     '双面月兔/IMG_9090.JPG', (882, 0, 3150, 3024)),
    ('sample-faces-scattered.jpg',
     '双面月兔/IMG_9086.JPG', (882, 0, 3150, 3024)),
    ('sample-classic-suits.jpg',
     '图片_20261120133940_1355_58.jpg', (1651, 0, 4061, 3213)),
]

# 撤下的两张（2026-12-02 验收）：
#   图片_20261120133940_1356_58.jpg 侧面单牌 —— 裁后大片空白、细节不清，信息量太低
#   暖冬家园/IMG_9938.JPG 牌面平铺 —— 与 IMG_9945 是同一套牌的重复角度


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, rel, box in JOBS:
        p = os.path.join(SRC, rel)
        if not os.path.exists(p):
            raise SystemExit('源图不存在: %s' % p)
        im = Image.open(p).convert('RGB')
        crop = im.crop(box)
        # 允许极小的比例误差（源图分辨率取整），统一缩到 3:4
        crop = crop.resize((W, H), Image.LANCZOS)
        dst = os.path.join(OUT, name)
        crop.save(dst, 'JPEG', quality=84, optimize=True, progressive=True)
        print('%-40s %6d KB  <- %s' % (name, os.path.getsize(dst) // 1024, rel.split('/')[-1][:34]))
    print('\n共 %d 张，输出 %s' % (len(JOBS), OUT))


if __name__ == '__main__':
    main()
