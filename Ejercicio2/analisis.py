"""
Análisis de Ventas - Script de análisis de datos con Pandas y Matplotlib
Analiza datos de ventas desde un archivo CSV y genera visualizaciones
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar datos del CSV
print("="*60)
print("ANÁLISIS DE DATOS DE VENTAS")
print("="*60)
print("\n[1/5] Cargando datos del CSV...")

df = pd.read_csv('ventas.csv', parse_dates=['fecha'])
print(f"[OK] Datos cargados: {len(df)} registros")
print(f"[OK] Columnas: {', '.join(df.columns.tolist())}")
print(f"[OK] Tipos de datos:")
print(df.dtypes)
print("\nPrimeras filas:")
print(df.head())

# 2. Calcular ventas totales por mes
print("\n" + "="*60)
print("[2/5] Calculando ventas totales por mes...")
print("="*60)

# Crear columna de mes
df['mes'] = df['fecha'].dt.to_period('M')

# Calcular ingresos por fila
df['ingreso'] = df['cantidad'] * df['precio']

# Agrupar por mes y sumar ingresos
ventas_por_mes = df.groupby('mes')['ingreso'].sum().sort_index()

print("\nVentas por mes:")
print("-" * 40)
for mes, venta in ventas_por_mes.items():
    print(f"{mes}: €{venta:,.2f}")
print("-" * 40)
print(f"Total general: €{ventas_por_mes.sum():,.2f}")

# 3. Determinar producto más vendido y con mayor ingresos
print("\n" + "="*60)
print("[3/5] Analizando productos...")
print("="*60)

ventas_prod = df.groupby('producto').agg({
    'cantidad': 'sum',
    'ingreso': 'sum'
}).sort_values('ingreso', ascending=False)

mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax()

print(f"\n[+] Producto mas vendido en unidades:")
print(f"   -> {mas_vendido}: {ventas_prod.loc[mas_vendido, 'cantidad']:.0f} unidades")

print(f"\n[$] Producto con mayores ingresos:")
print(f"   -> {mayor_ingreso}: €{ventas_prod.loc[mayor_ingreso, 'ingreso']:,.2f}")

print("\n[*] Resumen por producto:")
print("-" * 60)
print(f"{'Producto':<15} {'Unidades':>12} {'Ingresos':>15}")
print("-" * 60)
for producto, row in ventas_prod.iterrows():
    print(f"{producto:<15} {row['cantidad']:>12.0f} €{row['ingreso']:>14,.2f}")
print("-" * 60)

# 4. Graficar ventas por mes
print("\n" + "="*60)
print("[4/5] Generando gráfico de ventas por mes...")
print("="*60)

# Convertir índice a string para mejor visualización
ventas_por_mes_plot = ventas_por_mes.copy()
ventas_por_mes_plot.index = ventas_por_mes_plot.index.astype(str)

plt.figure(figsize=(10, 6))
plt.bar(ventas_por_mes_plot.index, ventas_por_mes_plot.values, color='#2E86AB')
plt.title("Ventas Totales por Mes", fontsize=16, fontweight='bold')
plt.xlabel("Mes", fontsize=12)
plt.ylabel("Ventas (€)", fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3, linestyle='--')

# Añadir valores en las barras
for i, (mes, valor) in enumerate(ventas_por_mes_plot.items()):
    plt.text(i, valor, f'€{valor:,.0f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig("ventas_por_mes.png", dpi=300, bbox_inches='tight')
print("[OK] Grafico guardado: ventas_por_mes.png")

# 5. Graficar top 5 productos por ingresos
print("\n" + "="*60)
print("[5/5] Generando gráfico de top 5 productos...")
print("="*60)

top5 = ventas_prod.nlargest(5, 'ingreso')

plt.figure(figsize=(10, 6))
colors = ['#A23B72', '#F18F01', '#C73E1D', '#6A994E', '#2E86AB']
bars = plt.bar(top5.index, top5['ingreso'], color=colors)
plt.title("Top 5 Productos por Ingresos", fontsize=16, fontweight='bold')
plt.ylabel("Ingresos (€)", fontsize=12)
plt.xlabel("Producto", fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3, linestyle='--')

# Añadir valores en las barras
for i, (producto, row) in enumerate(top5.iterrows()):
    plt.text(i, row['ingreso'], f"€{row['ingreso']:,.0f}",
             ha='center', va='bottom', fontsize=9)
    plt.text(i, row['ingreso']/2, f"{row['cantidad']:.0f} uds",
             ha='center', va='center', fontsize=8, color='white', fontweight='bold')

plt.tight_layout()
plt.savefig("top5_productos.png", dpi=300, bbox_inches='tight')
print("[OK] Grafico guardado: top5_productos.png")

# Mostrar ambos gráficos
print("\n" + "="*60)
print("ANÁLISIS COMPLETADO")
print("="*60)
print("\n[OK] Todos los graficos han sido generados exitosamente")
print("[OK] Archivos creados:")
print("  - ventas_por_mes.png")
print("  - top5_productos.png")
print("\nMostrando graficos...")

plt.show()
