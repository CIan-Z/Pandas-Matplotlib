#导入模块
from matplotlib import pyplot as plt
#准备数据
x=[1,2,3,4,5]
squares=[1,14,39,16,25]
#调用plot方法绘制线
# plt.plot(x,squares) #注意x和squares列表中元素个数要相同
#设置线条宽度
plt.plot(x,squares,linewidth=3)
#添加标题
plt.title('Numbers',fontsize=24)
#x轴添加名称
plt.xlabel('datas',fontsize=24)
plt.ylabel('squares',fontsize=24)
#显示
plt.show()