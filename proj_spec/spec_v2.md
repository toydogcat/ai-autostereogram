# 圖片
皮卡丘：/home/toymsi/documents/projects/Github/ai-autostereogram/proj_spec/pica.png

# 六、升級版（讓效果更好）

你可以加：

✅ 彩色紋理

pattern = np.random.randint(0, 256, (h, pattern_width, 3), dtype=np.uint8)

✅ 用圖片當 pattern

pattern_img = Image.open("texture.jpg").resize((pattern_width, h))
pattern = np.array(pattern_img)

✅ 平滑 depth（超重要）

from scipy.ndimage import gaussian_filter
depth = gaussian_filter(depth, sigma=2)


