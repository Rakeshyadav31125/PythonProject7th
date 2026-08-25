import matplotlib
import numpy as np
import matplotlib.pyplot as plt

x=np.array([1,2,4,5,6])
y=np.array([1,2,3,5,7])
plt.plot(x,y,color="red",linestyle=3)

x2=np.array([2,3,4,5])
y2=np.array([3,7,8,9])
plt.subplot(2,2,3)
plt.plot(x2,y2)
plt.suptitle("whole_data")
plt.show()

#define title x label ,y label of individuble graph also set te fonts title same graph and front x-lable and y- label must be same for all graph
#define suptitle with red color and and subforms,(forms{family}).
#define the for individuble graph in red,green,yellow,pink.