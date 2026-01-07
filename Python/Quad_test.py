import numpy as np
from scipy.integrate import quad

# This code is a test code to test the quad function with complex variables

def complex_f(x, y):
    return x + 1j*y

n = np.linspace(-1,1, 100)
integral = np.zeros((len(n)), dtype=complex)


for i in range(len(n)):
    for j in n:
        print(j)
        integral[i] = quad(complex_f, -1, 1, args=(j), complex_func=True)
    

print(integral)
