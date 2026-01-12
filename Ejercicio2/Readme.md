Descripción: Supongamos que disponemos de un archivo CSV con datos de ventas de una tienda, con columnas como “fecha”, “producto”, “cantidad vendida”, “precio”. El objetivo es analizar estos datos para obtener:

Ventas totales por mes.
Producto más vendido (en cantidad) y producto con mayores ingresos.
Visualizaciones: gráfico de ventas por mes, gráfico de ventas por producto (top 5).
Utilizaremos pandas para manipular los datos y matplotlib (o seaborn) para gráficas. Este ejercicio refleja tareas comunes de analítica de datos.

Pasos de desarrollo:
---
Preparar entorno y datos 
Crea un nuevo proyecto analisis_ventas. Obtén un CSV de muestra. Si no tienes uno, puedes fabricarlo: Pide a Cursor: "Genéra datos sintéticos de ventas con columnas fecha, producto, cantidad, precio". Es posible que la IA cree un pequeño DataFrame con pandas y lo exporte a CSV. O bien, manualmente haz un CSV como:

fecha,producto,cantidad,precio

2025-01-05,A,3,10.0

2025-01-20,B,1,20.0

2025-02-13,A,2,10.0

...

(Ten suficientes filas en varios meses para que el análisis sea interesante). Guárdalo como ventas.csv en el proyecto.

---
Instalar librerías y esqueleto de script 
Asegúrate de instalar pandas y matplotlib:

pip install pandas matplotlib
Crea un archivo analisis.py. Planifiquemos el script usando comentarios y subsecciones:

# 1. Cargar datos del CSV

# 2. Calcular ventas totales por mes

# 3. Determinar producto más vendido y con mayor ingresos

# 4. Graficar ventas por mes

# 5. Graficar top 5 productos por ingresos

Esta lista de tareas nos guiará. Procedemos paso por paso.

---
Cargar datos con pandas

import pandas as pd

df = pd.read_csv('ventas.csv')
Quizás las fechas no se parsean automáticamente. Puedes indicar parse_dates=['fecha'] en read_csv. Asegúrate también de que los tipos son correctos: cantidad y precio deben ser numéricos (ints/floats). Puedes verificar con df.dtypes. Si la IA sugiere algo diferente, como usar pd.to_datetime, también vale.
---
Ventas totales por mes

Una forma es agregar por mes. Primero, crear una columna de mes:

df['mes'] = df['fecha'].dt.to_period('M')

ventas_por_mes = df.groupby('mes').apply(lambda d: (d['cantidad'] * d['precio']).sum())

ventas_por_mes = ventas_por_mes.sort_index()

print("Ventas por mes:")

print(ventas_por_mes)
Aquí usamos dt.to_period('M') para obtener año-mes. Luego agrupamos por mes y sumamos cantidad * precio para obtener el monto vendido. El resultado ventas_por_mes es un Series con índice de period (ej "2025-01", "2025-02",...). Se podría convertir a string o DateTime index según prefieras para graficar. Comprueba el resultado imprimiéndolo o usando print(ventas_por_mes.to_frame()) si quieres formato tabla.

----
Producto más vendido vs. producto con mayor ingresos
Son dos criterios:

Más vendido en cantidad total.
Mayor ingresos (cantidad * precio total). Podemos obtener ambos con groupby:
ventas_por_producto = df.groupby('producto').agg({

    'cantidad': 'sum',

    'precio': 'sum',  # esto sumaría precios unitarios, no es correcto

})
Lo anterior no calcula ingresos. Mejor calcular ingresos primero:

df['ingreso'] = df['cantidad'] * df['precio']

ventas_prod = df.groupby('producto').agg({

    'cantidad': 'sum',

    'ingreso': 'sum'

})

mas_vendido = ventas_prod['cantidad'].idxmax()

mayor_ingreso = ventas_prod['ingreso'].idxmax()

print(f"Producto más vendido en unidades: {mas_vendido} (total {ventas_prod.loc[mas_vendido, 'cantidad']})")

print(f"Producto con mayores ingresos: {mayor_ingreso} (total {ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f} €)")
Aquí .idxmax() da el índice (producto) del máximo valor. Imprimimos también los valores. Revisa que tenga sentido (por ejemplo, un producto barato pudo tener más unidades pero menos dinero).

---

Graficar ventas por mes
Utilicemos matplotlib:

import matplotlib.pyplot as plt
# Si ventas_por_mes es index Period, convertir a str para mejor manejo

ventas_por_mes.index = ventas_por_mes.index.astype(str)

plt.figure(figsize=(6,4))

ventas_por_mes.plot(kind='bar')

plt.title("Ventas por Mes")

plt.xlabel("Mes")

plt.ylabel("Ventas (€)")
plt.tight_layout()

plt.savefig("ventas_por_mes.png")

plt.show()
Aquí guardamos el gráfico a un PNG y lo mostramos. En Cursor, ejecutar este script abrirá la gráfica en una ventana (o en la pestaña de plots si se usa el modo interactivo de VSCode). La IA podría sugerir directamente usar plt.bar(ventas_por_mes.index, ventas_por_mes.values) en lugar de Series.plot. Cualquiera vale.

---
Graficar top 5 productos por ingresos
top5 = ventas_prod.nlargest(5, 'ingreso')

plt.figure(figsize=(6,4))

plt.bar(top5.index, top5['ingreso'])

plt.title("Top 5 Productos por Ingresos")

plt.ylabel("Ingresos (€)")

plt.xlabel("Producto")

plt.tight_layout()

plt.savefig("top5_productos.png")

plt.show()
Esto toma los 5 productos con mayor ingreso (método nlargest es conveniente). Usamos plt.bar manual porque es straightforward. Nuevamente, verifica que los nombres de productos se vean (si son largas, quizás rotar labels con plt.xticks(rotation=45)).top5 = ventas_prod.nlargest(5, 'ingreso')

plt.figure(figsize=(6,4))

plt.bar(top5.index, top5['ingreso'])

plt.title("Top 5 Productos por Ingresos")

plt.ylabel("Ingresos (€)")

plt.xlabel("Producto")

plt.tight_layout()

plt.savefig("top5_productos.png")

plt.show()
Esto toma los 5 productos con mayor ingreso (método nlargest es conveniente). Usamos plt.bar manual porque es straightforward. Nuevamente, verifica que los nombres de productos se vean (si son largas, quizás rotar labels con plt.xticks(rotation=45)).


--- 
Ejecución y análisis de resultados 
Corre el script (python analisis.py). Debe imprimir:

Tabla de ventas por mes.
Líneas con producto top en unidades e ingresos.
Mostrar dos gráficas. Observa los gráficos: ¿tienen sentido los resultados con tus datos? Por ejemplo, ¿suben las ventas en algún mes específico? ¿Coincide el producto top ingresos con el más vendido? Si usaste datos sintéticos, tal vez ajusta los datos para ver casos interesantes (p.ej., un producto muy caro que se vendió poco pero superó en ingresos a uno muy popular).
Cualquier error (typos, etc.) que surja, arréglalo apoyándote en los mensajes de error o consultando a Cursor. Si los gráficos no aparecen, asegúrate de tener plt.show() (en entornos no interactivos es necesario).
---
Este proyecto muestra cómo combinar múltiples herramientas:

Usamos pandas para análisis: en un par de líneas agrupamos y calculamos valores, lo que sería mucho más tedioso manualmente.
Usamos matplotlib para visualizar resultados, algo crucial en data science.
Cursor nos habrá ayudado, quizás sugiriendo la fórmula de ingresos, la forma de agrupar, etc. Si le preguntaste "¿Cómo agrupo las ventas por mes en pandas?" es probable que haya dado justo la pista de dt.to_period('M') o groupby(pd.Grouper(freq='M')). Así, aprendiste truquillos de la librería integrados en el flujo de trabajo.

---
Como siguiente paso, podrías generar un informe en formato texto/HTML de estos resultados. Por ejemplo, usar Python para crear un archivo informe.txt con las conclusiones, incluso embebiendo la imagen. O más avanzado, usar Jupyter Notebook para combinar código, texto y gráficos en un solo documento. Cursor es útil allí también, ya que en VS Code (o en JupyterLab) puede guiarte en Markdown y código.

Otra extensión: si tuvieras datos diarios más largos, podrías hacer pronósticos (forecast) con modelos sencillos (media móvil). Nuevamente, la IA puede introducirte a esos conceptos si se los consultas.