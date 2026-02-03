A = int(input("A="))
B = int(input("B="))
C = int(input("C="))

d = B**2 - 4*A*C
#Si d > 0, la gráfica es una hipérbola
if d > 0:
  print('La gráfica es una hipérbola')

#Si d = 0, Si los coeficientes A y C son iguales a cero,la gráfica es una recta, sino, es una parábola.
if d == 0 and A == 0 and C == 0:
  print('La gráfica es una recta')
else:
  print('La gráfica es una parábola')
#Si d < 0, Si los coeficientes A y C son iguales,la gráfica es una cicunferencia, sino, es una elipse.
if d < 0 and A == C:
  print('La gráfica es una circunferencia')
else:
  print('La gráfica es una elipse')