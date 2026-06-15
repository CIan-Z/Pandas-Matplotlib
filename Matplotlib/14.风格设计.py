from matplotlib import pyplot as plt
#查看matplotlib中有哪些
print(plt.style.available)
#使用风格
plt.style.use('_mpl-gallery-nogrid')
plt.plot([1,2],[3,4])
plt.show()

