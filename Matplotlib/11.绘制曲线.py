#%%
from matplotlib import pyplot as plt
# %%
#准备数据
#x是200个点
x = range(-100,100)
# y = x**2
y = [i**2 for i in x]
#设置风格
plt.style.use('ggplot')
#调用plot
plt.plot(x,y)
#保存图片
# plt.savefig('y=x的平方.jpg')
# plt.savefig('保存图片.png')
plt.savefig('设置风格保存图片')
# %%
#绘制正弦曲线
#生成x数据
import numpy as np
#等差数列 从0开始到10，生成100个
x = np.linspace(0, 10,100)
x
# %%
#生成y
sin_y = np.sin(x)
#绘制正弦曲线
plt.plot(x,sin_y,label='sin')
#绘制余弦曲线
plt.plot(x,np.cos(x),label='cos')
plt.legend()
# %%
