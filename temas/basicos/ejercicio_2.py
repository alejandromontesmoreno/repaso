import math

def ejercicio_2():
    n = int(input('n='))

    factorial = math.sqrt(2*math.pi)*math.e**-n*n**(n+1/2)

    print("n! =", factorial)