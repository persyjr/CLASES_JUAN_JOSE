import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('pandas/datajj.csv')

marca_temporal=df['Marca_temporal']
excercise=df['exercise']

replace_values = {'5 or more' : 5, '3 or less' : 3} 
times_eat=df['How_many_times_do_you_eat'].replace(['5 or more','3 or less'], [5,3])
print(marca_temporal)
print(excercise)
print(times_eat)
#exercise_time=excercise
#labels=times_eat
#fig, ax = plt.subplots()
#ax.pie(exercise_time, labels=labels)

serie1=df.exercise.value_counts()
serie1.plot.pie(autopct='%1.1f%%')
serie2=df.How_often_do_you_practice_and_sport.value_counts()
#serie2.plot.bar()
#serie.plot.bar()
plt.show()
serie2.plot.bar()
plt.show()
serie3=df.How_many_times_do_you_eat.value_counts()
serie3.plot.pie(autopct='%1.1f%%')
plt.show()
graficoprueba=plt.figure()
graficoprueba.savefig("graficoEjemplo6.pdf")

