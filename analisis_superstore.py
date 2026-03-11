
import pandas as pd
import matplotlib.pyplot as plt

# Cargar dataset
df = pd.read_csv('Sample - Superstore.csv', encoding='latin1')

# Resumen del dataset
print("Dimensiones:", df.shape)
print(df[['Sales', 'Profit', 'Quantity', 'Discount']].describe())

# Ventas y ganancias por categoria
print(df.groupby('Category')[['Sales', 'Profit']].sum().sort_values('Sales', ascending=False))

# Ventas con perdida
perdidas = df[df['Profit'] < 0]
print(f"Ventas con perdida: {len(perdidas)}")
print(f"Perdida total: ${perdidas['Profit'].sum():,.2f}")

# Grafica ganancias por categoria
categorias = ['Technology', 'Furniture', 'Office Supplies']
ganancias = [145454, 18451, 122490]
plt.bar(categorias, ganancias, color=['green', 'red', 'blue'])
plt.title('Ganancia por Categoria')
plt.savefig('grafica_categorias.png')

# Grafica descuento vs ganancia
plt.figure()
plt.scatter(df['Discount'], df['Profit'], alpha=0.3, color='blue')
plt.axhline(y=0, color='red', linestyle='--')
plt.title('Relacion entre Descuento y Ganancia')
plt.savefig('grafica_descuento.png')
