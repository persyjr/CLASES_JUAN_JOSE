import matplotlib.pyplot as plt
import pandas as pd
#df=pd.read_excel('pandas/data.xlsx')
df = pd.read_excel('pandas/data.xlsx')
columna_edad = df["Peso"]
columna_nombre = df["Nombre"]
print(columna_edad )
print(columna_nombre )
#labels = columna_nombre
labels = 'Frogs', 'Hogs', 'Dogs', 'Logs'
#sizes = columna_edad
sizes = [15, 30, 45, 10]
fig, ax = plt.subplots()
ax.pie(sizes, labels=labels)
plt.show()

#segunda grafica 
serie=df.Genero.value_counts()
#serie.plot.pie(autopct='%1.1f%%')
serie.plot.bar()
plt.show()