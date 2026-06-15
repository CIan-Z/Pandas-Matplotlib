#%%
from matplotlib import pyplot as plt
import numpy as np
#获取正太分布数据
x = np.random.randn(1000)
#绘制直方图  hist
# plt.hist(x)
plt.hist(x,bins=100)
# %%
 # 获取数据
data = [45, 49, 42, 42, 36, 37, 31, 38, 35, 39, 43, 33, 34, 36, 35, 36, 34, 32, 36, 32, 37, 33, 32, 38, 35]
max(data)
# %%
min(data)
# %%
#设置组距 
bin_width =2
#计算组数
bin_count = int((max(data)-min(data))/bin_width)
bin_count
# %%
#设置xticks
x_ticks = range(min(data),max(data)+1,bin_width)
plt.xticks(x_ticks)
plt.hist(data,bin_count)
# %%
