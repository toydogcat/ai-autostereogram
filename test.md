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
      這版加入彩色紋理、圖片紋理，以及深度圖平滑。
    </p>

    <h2>Pica 原圖預覽</h2>
    <p>腳本會從這張 RGBA 圖的輪廓與亮度建立可用的深度圖。</p>
    <figure>
      <img src="{{ '/assets/generated/pica_source.png' | relative_url }}" alt="Pica source preview">
      <figcaption>Source image preview copied into deployable assets.</figcaption>
    </figure>

    <h2>Pica 深度圖</h2>
    <p>黑色代表遠，白色代表近。這張圖已套用 Gaussian smooth，讓立體效果比較不容易破碎。</p>
    <figure>
      <img src="{{ '/assets/generated/pica_depth.png' | relative_url }}" alt="Pica depth map for autostereogram">
      <figcaption>Pica depth map: smoothed alpha and luminance based depth.</figcaption>
    </figure>

    <h2>彩色 Pica 自動立體圖</h2>
    <p>這張使用 Pica 深度圖搭配 RGB random-dot pattern，通常是比較容易測出立體效果的版本。</p>
    <figure>
      <img src="{{ '/assets/generated/pica_color_stereogram.png' | relative_url }}" alt="Pica generated color random dot Magic Eye autostereogram">
      <figcaption>Generated with RGB random-dot pattern and smoothed Pica depth.</figcaption>
    </figure>

    <h2>圖片紋理自動立體圖</h2>
    <p>這張圖使用 <code>proj_spec/pica.png</code> 當 pattern texture 生成，用來測 spec v2 的圖片紋理能力。</p>
    <figure>
      <img src="{{ '/assets/generated/pica_stereogram.png' | relative_url }}" alt="Pica generated texture Magic Eye autostereogram">
      <figcaption>Generated with image texture pattern and smoothed depth.</figcaption>
    </figure>

    <h2>彩色 Random-Dot 範例</h2>
    <p>這張是一般彩色隨機紋理版本，用來對照圖片紋理的效果。</p>
    <figure>
      <img src="{{ '/assets/generated/stereogram.png' | relative_url }}" alt="Generated color random dot Magic Eye autostereogram">
      <figcaption>Generated with RGB random-dot pattern.</figcaption>
    </figure>

    <h2>本地重生圖片</h2>
    <pre><code>conda activate toby
python scripts/generate_stereogram.py
python scripts/generate_stereogram.py --source-image proj_spec/pica.png --prefix pica_color --width 900 --pattern-width 120 --max-shift 34 --seed 11
python scripts/generate_stereogram.py --source-image proj_spec/pica.png --texture proj_spec/pica.png --prefix pica --width 900 --pattern-width 120 --max-shift 34 --seed 11</code></pre>
  </article>
</main>
