#%%
from matplotlib import pyplot as plt
import numpy as np
# %%
#准备数据
x = np.linspace(0,10,20)
plt.plot(x,x+0,'--')
plt.plot(x,x+1,':g')
plt.plot(x,x+2,'vb')
plt.plot(x,x+3,'sy')
plt.plot(x,x+4,'hr')
# %%
#添加图例
x = np.linspace(0,10,20)
plt.plot(x,x+0,'--',label='--')
plt.plot(x,x+1,':g',label=':g')
plt.plot(x,x+2,'vb',label='vb')
plt.plot(x,x+3,'sy',label='sy')
plt.plot(x,x+4,'hr',label='hr')
# plt.legend(loc='lower right')
plt.legend(loc=4,fancybox=True,framealpha=1,shadow=True,borderpad=1)
# %%
