## 实验一：Python视觉开发环境搭建与图像基本读写

## 1. 实验环境
- 操作系统：Windows 11 + WSL（Ubuntu 22.04）
- 开发工具：VS Code
- Python 环境：虚拟环境（.venv-basic）
- 核心库：OpenCV、NumPy

## 2. 项目结构说明
- `作业1.py`：实验一源代码
- `作业图片.jpg`：原始测试图片
- `灰度图.jpg`：处理生成的灰度图
- `变暗图.jpg`（或 `裁剪区域.jpg`）：使用 NumPy 处理的图片
- `requirements-basic.txt`：环境依赖清单（可选）

## 3. 实验内容实现
- **任务1 & 2**：使用 `cv2.imread` 读取图片，并打印其尺寸（810x1214）和通道数（3），像素数据类型（uint8）。
- **任务3 & 4**：由于 WSL 终端环境不支持 GUI 弹出窗口，已通过保存文件验证图片显示效果。
- **任务5**：成功将 BGR 图像转为 Gray 灰度图并保存为 `灰度图.jpg`。
- **任务6**：利用 NumPy 将图像每个像素值减半（或裁剪左上角100x100区域），保存为 `变暗图.jpg`（或 `裁剪区域.jpg`）。

## 4. 运行结果
- 原图：`作业图片.jpg`
- 灰度图：`灰度图.jpg`
- 处理结果图：`变暗图.jpg`（或 `裁剪区域.jpg`）

- 代码：
- # 2023100345-
2023100345自动化邓佳瑶作业1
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
