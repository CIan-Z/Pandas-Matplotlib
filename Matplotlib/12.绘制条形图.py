#%%
from matplotlib import pyplot as plt
import numpy as np
# %%
#准备数据
x = [2020,2025,2030,2035]
y = [12000,30000,10000,50000]
plt.rcParams['font.sans-serif']=['SimHei'] #用来正常显示中文标签
#调用bar绘制条形图
plt.bar(x,y,width=2)
#设置xlabel  ylabel
plt.xlabel('年份')
plt.ylabel('销量')
#添加标题
plt.title('4年销量')
#调用xticks()
x_ticks = [f'{i}年' for i in x]
plt.xticks(x,x_ticks)
# %%
#使用barh绘制条形图
x
# %%
y
# %%
#调用barh()绘制
# plt.barh(x,y)
#设置条的高度
plt.barh(x,y,height=2)
#xlabel ylabel
plt.xlabel('销量')
plt.ylabel('年份')
plt.title('4年销量')
#修改y轴的刻度
y_ticks = [f'{i}年' for i in x]
plt.yticks(x,y_ticks)
# %%
#不同的柱设置不同的颜色
x = range(5)
list(x)
# %%
y = [10,-13,14,-20,43]
bars = plt.bar(x,y,color='lightblue')
for b, height in zip(bars,y):
    if height<0:
        b.set(color='lightgreen')

# %%
