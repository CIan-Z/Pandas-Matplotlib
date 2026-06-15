#导入模块
from matplotlib import pyplot as plt
#准备数据
x=[1,2,3,4,5]
squares=[1,14,39,16,25]
#调用plot方法绘制线
# plt.plot(x,squares) #注意x和squares列表中元素个数要相同
#设置线条宽度
plt.plot(x,squares,linewidth=3)
plt.rcParams['font.sans-serif']=['SimHei'] #用来正常显示中文标签，这行代码用于解决 matplotlib 绘图时中文无法正常显示的问题
#添加标题
plt.title('设置标题',fontsize=24)
#x轴添加名称
plt.xlabel('X轴',fontsize=24)
plt.ylabel('Y轴',fontsize=24)
#显示
plt.show()