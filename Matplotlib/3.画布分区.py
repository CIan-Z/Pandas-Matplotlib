#%%
from matplotlib import pyplot as plt
import numpy as np
# %%
#subplot()画布分区
x = np.linspace(0,10,100)
plt.plot(x,np.sin(x))
plt.plot(x,np.cos(x))
# %%
#subplot()画布分区
#将画布分为2行2列在第三个区域绘制图形
plt.subplot(2,2,3) 
plt.plot(x,np.sin(x))
plt.subplot(2,2,1)
plt.plot(x,np.cos(x))
# %%
#subplot(221)
plt.subplot(221)
plt.plot(x,np.sin(x))
plt.subplot(224)
plt.plot(x,np.cos(x))
# %%
#使用subplots()进行画布分区
fig,ax =plt.subplots(nrows=2,ncols=3)
#获取第一行第一列分区
ax[0][0].plot(x,np.sin(x))
#获取第二行第三列分区
ax[1][2].plot(x,np.cos(x))
# %%
fig,ax =plt.subplots(nrows=2,ncols=3)
#ax[行索引,列索引]
ax[0,0].plot(x,np.sin(x))
ax[1,2].plot(x,np.sin(x))
# %%
# %%
