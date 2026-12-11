import torch
import time

size = 10000 # 矩阵加大到 1万 x 1万
print(f"测试矩阵大小: {size} x {size}\n")

# ================= CPU 计算 =================
a = torch.randn(size, size)
b = torch.randn(size, size)
print("--- [1] CPU 正在苦哈哈地算 ---")
start = time.time()
c_cpu = a @ b
print(f"CPU 耗时: {time.time() - start:.4f} 秒\n")

# ================= GPU 计算 =================
# 关键：直接在显卡上生成数据，省去搬运时间！
a_gpu = torch.randn(size, size, device='cuda')
b_gpu = torch.randn(size, size, device='cuda')

# 显卡热身（先算个小的，把它叫醒）
_ = a_gpu @ b_gpu
torch.cuda.synchronize()

print("--- [2] GPU 正在发力 ---")
start = time.time()
c_gpu = a_gpu @ b_gpu
torch.cuda.synchronize()
print(f"GPU 耗时: {time.time() - start:.4f} 秒")