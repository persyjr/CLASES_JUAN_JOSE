import matplotlib.pyplot as plt

graficoprueba=plt.figure()
plt.plot([1,2,3,0], color="green")
plt.ylabel("Y label")
graficoprueba.savefig("grafico3.png")
graficoprueba.savefig("grafico3.pdf")

plt.show()