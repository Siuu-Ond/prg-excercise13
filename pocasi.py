import matplotlib.pyplot as plt
import numpy as np

# Data pro Brno - jeden týden (7 dní)
dny = ['Po', 'Út', 'St', 'Čt', 'Pá', 'So', 'Ne']

# Realistická data pro leden (nízké teploty)
leden = [-2, 0, -3, 1, -1, -5, -2]

# Realistická data pro červenec (vysoké teploty)
cervenec = [25, 28, 31, 26, 24, 29, 30]

# Vytvoření grafu
plt.figure(figsize=(10, 6))

# Vykreslení křivek
plt.plot(dny, leden, marker='o', linestyle='-', color='blue', label='Leden')
plt.plot(dny, cervenec, marker='o', linestyle='-', color='red', label='Červenec')

# Popisky a nadpis
plt.xlabel('Den v týdnu')
plt.ylabel('Teplota (°C)')
plt.title('Vývoj denní teploty v Brně (Leden vs. Červenec)')
plt.legend()

# Přidání mřížky pro lepší čitelnost
plt.grid(True, linestyle='--', alpha=0.7)

# Uložení grafu jako obrázek (volitelné, ale užitečné pro ověření)
# plt.savefig('teploty_brno.png')

# Zobrazení grafu
plt.show()
