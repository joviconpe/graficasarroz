import pandas as pd

data = pd.read_csv("arroz1.csv")
print(data.head())

import matplotlib.pyplot as plt
import pandas as pd

# Datos proporcionados
data = {
    'AÑO': [2021, 2022, 2023, 2024],
    'BAJO CAUCA': [81167, 63691, 65787, 76264],
    'CENTRO': [127573, 128101, 144059, 143852],
    'COSTA NORTE': [20419, 20469, 23199, 24911],
    'LLANOS': [279576, 283885, 316064, 344281],
    'SANTANDERES': [35901, 38769, 40744, 41763],
    'TOTAL NACIONAL': [544635, 534915, 589853, 631071]
}

# Crear un DataFrame
df = pd.DataFrame(data)

# Establecer el estilo de los gráficos
plt.style.use('ggplot')

# Crear un gráfico de barras para cada región
fig, ax = plt.subplots(figsize=(12, 8))

# Definir las posiciones y el ancho de las barras
bar_width = 0.15
index = pd.Index(range(len(df['AÑO'])))

# Colores para cada región
colors = ['#FF5733', '#33FF57', '#3357FF', '#F1C40F', '#8E44AD', '#2ECC71']

# Graficar cada región
for i, region in enumerate(['BAJO CAUCA', 'CENTRO', 'COSTA NORTE', 'LLANOS', 'SANTANDERES']):
    ax.bar(index + i * bar_width, df[region], bar_width, label=region, color=colors[i])

# Configurar etiquetas y título
ax.set_xlabel('Año')
ax.set_ylabel('Cantidad')
ax.set_title('Distribución Regional por Año')
ax.set_xticks(index + bar_width * 2)
ax.set_xticklabels(df['AÑO'])
ax.legend()

# Mostrar el gráfico
plt.tight_layout()
plt.show()
