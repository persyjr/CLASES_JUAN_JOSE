import matplotlib.pyplot as plt
import pandas as pd

#1 PRIMER IMAGEN
#IMAGEN GRAFICO TORTA
df = pd.read_csv('pandas/datajj.csv')
excercise=df['exercise']
serie1=df.exercise.value_counts()
serie1.plot.pie(autopct='%1.1f%%')
plt.title("Do you exercise?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio1=plt.figure()
plt.plot(serie1, color="green")
plt.ylabel("personas")
graficoEjercicio1.savefig("grafico1_1.png")
plt.show()

#2 SEGUNDA IMAGEN
#IMAGEN GRAFICO TORTA
excercise=df['How_many_times_you_do_exercise']
serie2=df.How_many_times_you_do_exercise.value_counts()
serie2.plot.pie(autopct='%1.1f%%')
plt.title("How many times you do exercise?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio2=plt.figure()
plt.plot(serie2, color="blue")
plt.ylabel("PEOPLE")
graficoEjercicio2.savefig("grafico2.png")
plt.show()

#3 TERCERA IMAGEN
#IMAGEN GRAFICO TORTA
excercise=df['What_is_your_diet_like']
serie3=df.What_is_your_diet_like.value_counts()
serie3.plot.pie(autopct='%1.1f%%')
plt.title("What is your diet like?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio3=plt.figure()
plt.plot(serie3, color="red")
plt.ylabel("PEOPLE")
graficoEjercicio3.savefig("grafico3.png")
plt.show()

#4 CUARTA IMAGEN
#IMAGEN GRAFICO BARRAS
excercise=df['What_type_of_food_do_you_frequently_eat']
serie4=df.What_type_of_food_do_you_frequently_eat.value_counts()
serie4.plot.bar()
plt.title("What type of food do you frequently eat?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio4=plt.figure()
plt.plot(serie4, color="gray")
plt.ylabel("PEOPLE")
graficoEjercicio4.savefig("grafico4.png")
plt.show()

#5 QUINTA IMAGEN
#IMAGEN GRAFICO BARRAS
excercise=df['How_is_your_body_condition']
serie5=df.How_is_your_body_condition.value_counts()
serie5.plot.bar()
plt.title("How is your body condition?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio5=plt.figure()
plt.plot(serie5, color="green")
plt.ylabel("PEOPLE")
graficoEjercicio5.savefig("grafico5.png")
plt.show()  

#6 SEXTA IMAGEN
#IMAGEN GRAFICO TORTA
excercise=df['How_long_have_you_been_exercising']
serie6=df.How_long_have_you_been_exercising.value_counts()
serie6.plot.pie(autopct='%1.1f%%')
plt.title("How long have you been exercising?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio6=plt.figure()
plt.plot(serie6, color="red")
plt.ylabel("PEOPLE")
graficoEjercicio6.savefig("grafico6.png")
plt.show()

#7 SEPTIMA IMAGEN
#IMAGEN GRAFICO TORTA
excercise=df['How_much_time_do_you_exercise_in_a_day']
serie7=df.How_much_time_do_you_exercise_in_a_day.value_counts()
serie7.plot.pie(autopct='%1.1f%%')
plt.title("How much time do you exercise in a day?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio7=plt.figure()
plt.plot(serie7, color="red")
plt.ylabel("PEOPLE")
graficoEjercicio7.savefig("grafico7.png")
plt.show()

#8 OCTAVA IMAGEN
#IMAGEN GRAFICO BARRAS
excercise=df['How_often_do_you_practice_and_sport']
serie8=df.How_often_do_you_practice_and_sport.value_counts()
serie8.plot.bar()
plt.title("How often do you practice and sport?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio8=plt.figure()
plt.plot(serie8, color="red")
plt.ylabel("PEOPLE")
graficoEjercicio8.savefig("grafico8.png")
plt.show()

#9 NOVENA IMAGEN
#IMAGEN GRAFICO BARRAS
excercise=df['Did_you_practice_any_sport']
serie9=df.Did_you_practice_any_sport.value_counts()
serie9.plot.pie(autopct='%1.1f%%')
plt.title("Did you practice any sport?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio9=plt.figure()
plt.plot(serie9, color="blue")
plt.ylabel("PEOPLE")
graficoEjercicio9.savefig("grafico9.png")
plt.show()

#10 DECIMA IMAGEN
#IMAGEN GRAFICO TORTA
excercise=df['How_is_the_relationship_like_nutrition_exercise_in_your_life']
serie10=df.How_is_the_relationship_like_nutrition_exercise_in_your_life.value_counts()
serie10.plot.pie(autopct='%1.1f%%')
plt.title("How is the relationship like nutrition exercise in your life?")
plt.show()
#IMAGEN GRAFICO LINEA
graficoEjercicio10=plt.figure()
plt.plot(serie10, color="red")
plt.ylabel("PEOPLE")
graficoEjercicio10.savefig("grafico10.png")
plt.show()