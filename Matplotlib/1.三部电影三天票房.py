#%%
from matplotlib import pyplot as plt
#准备
real_names=['电影1','电影2','电影3']
real_num1=[5453,7548,6543]
real_num2=[1840,4013,3421]
real_num3=[1080,1673,2342]
plt.rcParams['font.sans-serif']=['SimHei'] #用来正常显示中文标签
#设置画布大小figure(figsize=(w,h))
plt.figure(figsize=(8,6),dpi=80) #（640，480）
#调用bar绘制
x = range(len(real_names))
width = 0.3
plt.bar(x,real_num1,width=width,color='g',label=real_names[0])
plt.bar([i+width for i in x],real_num2,color='b',width=width,label=real_names[1])
plt.bar([i+2*width for i in x],real_num3,color='r',width=width,label=real_names[2])
#设置xlabel  ylabel
# plt.xlabel('天')
plt.ylabel('票房数')
#设置title
plt.title('3天3部电影票房')
x_ticks = [f'第{i+1}天' for i in x]
plt.xticks([i+width for i in x],x_ticks)
#添加图例
plt.legend()
# %%
#条形图使用示例  barh
data = range(200, 225, 5)
bar_labels=['a','b','c','d','e']
#设置画布
plt.figure(figsize=(8,6))
x = range(len(bar_labels))
bars = plt.barh(x,data,height=0.6)
#设置yticks
plt.yticks(x,bar_labels,fontsize=24)
#在指定坐标位置设置内容  text
for bar,d in zip(bars,data):
    x = bar.get_width()+bar.get_width()*0.05
    y = bar.get_y()+bar.get_height()/2
    text_data = d
    plt.text(x,y,text_data,fontsize=24)
# %%
