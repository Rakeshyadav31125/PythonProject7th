import matplotlib
import numpy as np
import matplotlib.pyplot as plt

# x=np.array([2,2,8,8,2])
# y=np.array([2,8,8,2,2])
# plt.plot(x,y)
# plt.show()

# x=np.array([0,1,2,3,4])
# y=np.array([0,1,0,1,0])
# plt.plot(x,y, linestyle="dotted")
# plt.show()

x=np.array([1,5,5,1])
y=np.array([1,5,1,1])
x1=np.array([0,1,2,3,4])
y1=np.array([0,1,0,1,0])
plt.plot(x,y)
plt.plot(x1,y1)
plt.grid(axis="x")
plt.grid(axis="y")
plt.show()


# a=1 
# b=2
# c=3

# x=np.array([2,4,6,8,10])
# #y=a*x+b
# y=a*x*x+b*x+c
# plt.title("Linear equation")
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.plot(x,y)
# plt.grid()
# plt.show()
