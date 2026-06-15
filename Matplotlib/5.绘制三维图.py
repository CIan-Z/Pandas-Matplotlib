#%%  在导入 pyplot 前强制指定一个稳定的后端 
import matplotlib
matplotlib.use('Qt5Agg')   # 可选，解决 PyCharm 后端渲染 让图形在独立窗口弹出
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
x = np.linspace(-10,10,100)
y = np.linspace(-10,10,100)
X, Y = np.meshgrid(x, y)
Z = np.sqrt(X**2 + Y**2)
# 二维图单独创建
fig2d, ax2d = plt.subplots()
ax2d.contourf(X, Y, Z)
ax2d.set_title('等高线图')
plt.show()  # 先显示二维图，或者删除这行，下面显示三维图
# 三维图
fig3d = plt.figure()
ax3d = fig3d.add_subplot(111, projection='3d')
surf = ax3d.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none')
ax3d.view_init(elev=25, azim=60)
fig3d.colorbar(surf)
plt.show()

# %%
