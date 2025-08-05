
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Leer y procesar el CSV
df = pd.read_csv("arroz.csv")
df1 = pd.read_csv("arroz1.csv")


# Reemplazar puntos y comas para convertir a float
for col in df.columns[1:]:  # Ignorar la columna "mes"
    df[col] = df[col].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False).astype(float)

# Preparación del gráfico
fig, ax = plt.subplots(figsize=(12, 6))

meses = df["mes"]
years = df.columns[1:]
lines = []
data = []

# Crear una línea vacía para cada año
for year in years:
    line, = ax.plot([], [], label=year)
    lines.append(line)
    data.append(df[year].values)

# Estética
ax.set_title("Precio del arroz por mes (2021–2025)")
ax.set_xlabel("Mes")
ax.set_ylabel("Precio en moneda local")
ax.set_xticks(range(len(meses)))
ax.set_xticklabels(meses, rotation=45)
ax.set_xlim(0, len(meses)-1)
ax.set_ylim(df.iloc[:, 1:].min().min() * 0.95, df.iloc[:, 1:].max().max() * 1.05)
ax.grid(True)
ax.legend(title="Año")
plt.tight_layout()

# Función de animación
def animate(frame):
    for i, line in enumerate(lines):
        x = list(range(frame + 1))
        y = data[i][:frame + 1]
        line.set_data(x, y)
    return lines

# Crear animación: un frame por cada mes
ani = animation.FuncAnimation(fig, animate, frames=len(meses), interval=500, blit=False, repeat=False)

# Mostrar gráfico
plt.show()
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
