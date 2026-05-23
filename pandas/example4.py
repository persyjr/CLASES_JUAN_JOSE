import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('pandas/datajj.csv')

explode = (0, 0.1)  # only "explode" the 2nd slice (i.e. 'Hogs')
serie3=df.How_many_times_do_you_eat.value_counts()
#serie3.plot.pie(autopct='%1.1f%%')
labels =  '3 or less','5 or more'
#labels = df.How_many_times_do_you_eat.label_counts()
#sizes = [15, 30, 45, 10]
count = serie3
fig, ax = plt.subplots()
ax.pie(count, explode=explode, labels=labels, autopct='%1.1f%%',
       shadow=True, startangle=90)
plt.show()