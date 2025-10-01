import matplotlib.pyplot as plt

# Original data for pressure and time
time_1_original = [2.0000000000000013, 3.9999999999999587, 5.9999999999999165, 7.999999999999874,
                   9.999999999999831, 11.999999999999789, 13.999999999999746, 15.999999999999703,
                   18.000000000000014, 20.000000000000327, 22.00000000000064, 24.000000000000952,
                   26.000000000001265, 28.000000000001577, 30.00000000000189]

pressure_1 = [7209110.030491454, 7208166.896812354, 7207283.07845682, 7206462.115334897,
              7205708.028089308, 7205025.211471382, 7204418.154665565, 7203890.886639186,
              7203446.067132546, 7203083.782470288, 7202800.396741043, 7202588.096237052,
              7202435.657323762, 7202330.289271817, 7202259.699860353]

pressure_2 = [4456904.530921729, 4588369.449700791, 4733490.649179802, 4894838.955377569,
              5075702.813983409, 5280362.524528044, 5514502.031251965, 5785846.669810919,
              6105187.063146287, 6488094.390649937, 6957944.367297946, 7551592.323832215,
              8330893.189976477, 9408593.700238116, 11015163.914898688]

# Multiply time data by 20
time_1 = [t * 20 for t in time_1_original]
time_2 = [t * 20 for t in time_1_original]

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(time_1, pressure_1, label="Système d'osmose inverse à pression constante", marker='o')
plt.plot(time_2, pressure_2, label="Système d'osmose inverse à pression variée", marker='x')
plt.title("Pression appliquée en fonction du temps (pour une concentration de 30 g/L)")
plt.xlabel("Temps (secondes)")
plt.ylabel("Pression (Pascals)")
plt.legend()
plt.grid(True)
plt.show()
