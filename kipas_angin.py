# import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Menyiapkan himpunan Fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101), 'kecepatan')

# Membership function (suhu)
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['Panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Membership function (kelembapan)
kelembapan['Rendah'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['Tinggi'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Membership function (kecepatan)
kecepatan['Lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['Cepat'] = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# Aturan Fuzzy
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Rendah'], kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] | kelembapan['Sedang'], kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Tinggi'], kecepatan['Cepat'])

# Control system
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)

# Input nilai
system.input['suhu'] = 30
system.input['kelembapan'] = 70

# Hitung output
system.compute()
print("Kecepatan kipas:", system.output['kecepatan'])

# Tampilkan grafik
suhu.view()
kelembapan.view()
kecepatan.view(sim=system)
plt.show()