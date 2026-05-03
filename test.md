---
layout: default
title: Autostereogram 線上測試
permalink: /test/
---

<main class="article-page">
  <article class="article">
    <p class="article__eyebrow">Online Test</p>
    <h1>Autostereogram 線上測試</h1>
    <p>
      這篇文章用來確認 GitHub Pages 部署後，Jekyll、SASS、Liquid 路徑與生成圖片都能正常運作。
      下方第一張是深度圖，第二張是由 Python 腳本產生的自動立體圖。
    </p>

    <h2>深度圖</h2>
    <p>黑色代表遠，白色代表近。這張圖目前由 <code>scripts/generate_stereogram.py</code> 自動產生。</p>
    <figure>
      <img src="{{ '/assets/generated/depth.png' | relative_url }}" alt="Sample depth map for autostereogram">
      <figcaption>Depth map: black is far, white is near.</figcaption>
    </figure>

    <h2>自動立體圖</h2>
    <p>上線後可以直接用這張圖測試 Magic Eye 效果，也能確認圖片資源路徑是否正確。</p>
    <figure>
      <img src="{{ '/assets/generated/stereogram.png' | relative_url }}" alt="Generated Magic Eye autostereogram">
      <figcaption>Generated autostereogram output.</figcaption>
    </figure>

    <h2>本地重生圖片</h2>
    <pre><code>conda activate toby
python scripts/generate_stereogram.py</code></pre>
  </article>
</main>
