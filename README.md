# ai-autostereogram

自動立體圖（Autostereogram / Magic Eye）實驗專案。第一階段先用 Python 在本地產生深度圖與 stereogram，並準備可部署到 GitHub Pages 的 Jekyll 靜態頁。

## Python 本地生圖

安裝依賴：

```bash
pip install -r requirements.txt
```

若使用專案規格提到的 conda 環境：

```bash
conda activate toby
```

產生預設深度圖與自動立體圖：

```bash
python scripts/generate_stereogram.py
```

輸出位置：

- `assets/generated/depth.png`
- `assets/generated/stereogram.png`

使用自己的深度圖：

```bash
python scripts/generate_stereogram.py --depth path/to/depth.png
```

深度圖規則：黑色 `0` 代表遠，白色 `255` 代表近。

## GitHub Pages

目前建議在 GitHub Pages 設定使用 **Deploy from a branch**：

- Branch: `main`
- Folder: `/ (root)`

部署後測試頁：

```text
https://toydogcat.github.io/ai-autostereogram/test/
```

本站使用 Jekyll。若要本地預覽：

```bash
bundle install
bundle exec jekyll serve
```

GitHub Pages 預設路徑設定在 `_config.yml`：

```yaml
baseurl: "/ai-autostereogram"
```
