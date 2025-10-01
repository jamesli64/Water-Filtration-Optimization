import matplotlib.pyplot as plt

# Data points
x = [10, 20, 30, 40]
y = [3.3, 8.4, 14.2, 20.5]

# Create the plot
plt.figure(figsize=(8, 6))
plt.plot(x, y, marker='o', linestyle='-', label='')

# Adding labels and title
plt.title('Énergie économisée par un système de pression variée', fontsize=14)
plt.xlabel('concentration (g/L)', fontsize=12)
plt.ylabel('Énergie économisée (%)', fontsize=12)
plt.grid(True)
plt.legend()

# Show the plot
plt.show()

