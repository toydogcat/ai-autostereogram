
我們要用 Github Pages
風格用 /home/toymsi/documents/projects/Github/ai-war 這邊，我們要用一樣的

## 網站技術 🛠️

本站採用現代靜態網頁技術建構，追求極致的讀取速度與穩定性：

- **核心框架**: [Jekyll](https://jekyllrb.com/) (Static Site Generator) 
- **代管平台**: GitHub Pages 🌐
- **樣式系統**: SASS/SCSS (具備 RWD 響應式佈局) 📱
- **模板引擎**: Liquid (處理多國語言切換與自動化分頁)
- **互動效果**: Vanilla JavaScript (原生腳本開發，包含影片彈窗與圖片預載功能) ⚡
- **第三方整合**: [不蒜子 (Busuanzi)](http://busuanzi.ibruce.info/) 訪客計數器、SVG 圖示系統集


如果要用 python 環境，用 conda toby

# 目標
自動立體圖（Autostereogram），也常被叫做 Magic Eye 圖。
我們 step 1，要先建立用python 本地生圖。

# 一、準備項目

## python 套件

pip install numpy pillow matplotlib

## 一張「深度圖（Depth Map）」

* 這是靈魂：
黑（0）→ 遠
白（255）→ 近

你要先幫我生

# 二、最小可運作版本（直接跑）
```python
import numpy as np
from PIL import Image

def generate_stereogram(depth_map, pattern_width=100, max_shift=30):
    depth = np.array(depth_map).astype(np.float32) / 255.0
    h, w = depth.shape

    # 隨機紋理
    pattern = np.random.randint(0, 256, (h, pattern_width), dtype=np.uint8)

    output = np.zeros((h, w), dtype=np.uint8)

    for y in range(h):
        for x in range(w):
            shift = int(depth[y, x] * max_shift)

            if x < pattern_width:
                output[y, x] = pattern[y, x]
            else:
                output[y, x] = output[y, x - pattern_width + shift]

    return Image.fromarray(output)

# 讀取深度圖
depth_img = Image.open("depth.png").convert("L")

stereo = generate_stereogram(depth_img)

stereo.save("stereogram.png")
stereo.show()
```
