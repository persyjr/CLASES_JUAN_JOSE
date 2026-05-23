import pandas as pd
#import matplotlib.pyplot as plt
#df=pd.read_excel('pandas/data.xlsx')
df = pd.read_csv("https://docs.google.com/spreadsheets/d/1BA8IP2VsCZAQ2MMxq1twrindVGMU7JHe4Qrdn-8N9Oc/export?format=csv&gid=2056133412")
#df = pd.read_csv("https://docs.google.com/spreadsheets/d/1FRacc_yzVinQ7Zpn8IrOAjg2ZwYe33aSjVbw6hbpCQc/edit#gid=1871188831")
print(df.sample(10))
#print(df.describe())
#df.plot(x='Nombre',y='Peso')
#df.plot.scatter(x='Altura',y='Peso')

#plt.show()