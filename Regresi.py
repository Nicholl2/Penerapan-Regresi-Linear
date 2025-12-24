import numpy as np
import matplotlib.pyplot as plt

tahun = np.array([2021, 2022, 2023, 2024])
kehilangan_hutan = np.array([840000, 890000, 1400000, 1100000])

b, a = np.polyfit(tahun, kehilangan_hutan, 1)

prediksi = a + b * tahun

plt.scatter(tahun, kehilangan_hutan)
plt.plot(tahun, prediksi)
plt.xlabel("Tahun")
plt.ylabel("Kehilangan Tutupan Hutan (ha)")
plt.title("Regresi Linear Kehilangan Tutupan Hutan di Indonesia")
plt.show()
