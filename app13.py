import matplotlib.pyplot as plt

VDS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

ID_0  = [0, 10, 16, 18, 18, 18, 18, 18, 18, 19, 20]
ID_1  = [0, 8, 12, 14, 14, 14, 14, 14, 14, 15, 16]
ID_2  = [0, 6, 9, 10, 10, 10, 10, 10, 10, 11, 12]
ID_3  = [0, 4, 6, 7, 7, 7, 7, 7, 7, 8, 9]
ID_4  = [0, 2, 3, 3, 3, 3, 3, 3, 3, 4, 5]

plt.scatter(VDS, ID_0, label='VGS = 0 V')
plt.scatter(VDS, ID_1, label='VGS = -1 V')
plt.scatter(VDS, ID_2, label='VGS = -2 V')
plt.scatter(VDS, ID_3, label='VGS = -3 V')
plt.scatter(VDS, ID_4, label='VGS = -4 V')

plt.plot(VDS, ID_0)
plt.plot(VDS, ID_1)
plt.plot(VDS, ID_2)
plt.plot(VDS, ID_3)
plt.plot(VDS, ID_4)

plt.xlabel('Drain-Source Voltage (VDS) in V')
plt.ylabel('Drain Current (ID) in mA')
plt.title('JFET Drain Characteristics')

plt.grid(True)
plt.legend()

plt.show()
