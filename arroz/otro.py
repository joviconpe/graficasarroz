import pandas as pd
import matplotlib.pyplot as plt

# Datos
data = {
    "2021": [1077714, 1035857, 1024286, 1023929, 997250, 982086, 929429, 895701, 912091, 947982, 1066929, 1183257],
    "2022": [1306661, 1402714, 1568657, 1658232, 1740714, 1748357, 1684357, 1747257, 1851643, 1913694, 1934314, 1948714],
    "2023": [1963842, 1985000, 1927457, 1875571, 1747854, 1613186, 1581214, 1564257, 1571714, 1584679, 1596714, 1620500],
    "2024": [1688400, 1766911, 1819500, 1831500, 1838286, 1842143, 1710013, 1601857, 1562786, 1571000, 1568464, 1489494],
    "2025": [1411629, 1411268, 1414821, 1431457, 1434286, 1431429, 1317371, None, None, None, None, None]
}

meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
         "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

# Crear DataFrame
df = pd.DataFrame(data, index=meses)

# Crear gráfica de líneas
plt.figure(figsize=(12, 6))

for year in df.columns:
    plt.plot(meses, df[year], marker='o', label=year)

plt.title("Precios de arroz mes a mes (2021–2025)")
plt.xlabel("Mes")
plt.ylabel("Precio")
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(title="Año")
plt.tight_layout()
plt.show()
