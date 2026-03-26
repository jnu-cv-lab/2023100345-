import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. 读取图片
img = cv2.imread('/home/djy/cv-course/lab01/作业图片.jpg')
if img is None:
    print("图片读取失败")
    exit()

# 2. 基本信息
print("图片读取成功")
h, w, c = img.shape
print(f"图像尺寸：高度={h}, 宽度={w}, 通道数={c}")
print(f"像素数据类型：{img.dtype}")

# 3. 灰度图转换并保存
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite('灰度图.jpg', gray)
print("灰度图已保存为 灰度图.jpg")

# 4. 显示原图和灰度图（  matplotlib）
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.figure()
plt.imshow(img_rgb)
plt.title('原图')
plt.axis('off')
plt.show(block=False)

plt.figure()
plt.imshow(gray, cmap='gray')
plt.title('灰度图')
plt.axis('off')
plt.show()

# 5. 任务6：裁剪左上角100x100区域并保存
crop = img[0:100, 0:100]
cv2.imwrite('裁剪区域.jpg', crop)
print("裁剪区域已保存为 裁剪区域.jpg")

print("所有任务完成！")