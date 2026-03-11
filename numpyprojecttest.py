'''
第一步：模拟生成数据（代替加载真实数据集）
为了让你直接运行代码，我们用 numpy 生成一些模拟的“手写数字”数据。
场景：假设我们有 1000 张图片，每张图片是 28x28 像素（共 784 个特征），分为 10 个类别（0-9）。
维度挑战：原始数据通常是 (样本数, 高, 宽)，但机器学习模型通常需要 (样本数, 特征总数)。
'''
import numpy as np

# 设置随机种子，保证结果可复现
np.random.seed(43)

# 1. 生成模拟数据
num_samples = 4
img_height = 2
img_width = 2
num_classes = 10
X_raw = np.random.randint(0, 5, size=(4, 2, 2,3))
print(X_raw)
print('----------------------------')
print(X_raw.sum(axis=0))
print('=======================')
print(X_raw.sum(axis=0).sum(axis=2))