#%%
from matplotlib import pyplot as plt
import numpy as np
# %%
#准备数据
x = np.linspace(0, 10,100)
y = np.sin(x)
#绘制散点图 scatter()
plt.scatter(x, y)
# %%
#plot(x,y,'o')
plt.plot(x,y,'o')
# %%
#绘制不同大小不同颜色
np.random.rand()
# %%
x = np.random.rand(100)
y = np.random.rand(100)
x
# %%
#绘制散点图
#颜色
color=np.random.rand(100)
#大小
size = np.random.rand(100)*1000
plt.scatter(x,y,c=color,s=size,alpha=0.7)
# %%
