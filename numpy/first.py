# numbers = [10, 20, 30, 40, 50]

# print(numbers + 5)

# for i in range(0, 5):
#     numbers[i] = numbers[i] + 5

# print(numbers)

# print(numbers * 2)

# for i in range(0, 5):
#     numbers[i] = numbers[i] * 2

# print(numbers)

# a = [10, 20, 30]
# b = [1, 2, 3]

# print(a + b)

# list1 = [1, 3.14, "String", True]
# [[[],[],[]],[[],[],[]]]
"""
Python lists are general-purpose data structures. 
They are designed to store collections of data, 
not specifically to perform numerical computations.

This is where NumPy comes into the picture.

________

What is NumPy?
NumPy stands for Numerical Python.

NumPy is an open-source, third-party Python library 
used to perform 
    numerical computations, 
    mathematical operations, 
    statistical calculations and 
    multidimensional array processing efficiently.

It provides a special data structure known as the ndarray, which stands for N-dimensional array.

NumPy was created by Travis Oliphant in 2005.

NumPy is one of the foundational libraries of scientific computing in Python. 
Many popular Python libraries use NumPy internally or support NumPy arrays.

These include:
- Pandas – Data analysis
- Matplotlib – Data visualization
- SciPy – Scientific computing
- Scikit-learn – Machine learning
- OpenCV – Image processing
- TensorFlow – Deep learning

What can we do using NumPy?
- Store large collections of numerical data.
- Perform calculations on multiple values simultaneously.
- Perform statistical calculations such as mean, median and standard deviation.
- Work with matrices and multidimensional arrays.
- Process scientific and experimental data.
- Perform calculations without explicitly writing loops.
"""



"""
How to use numpy?

First Install : Open Terminal/CMD using windows search bar
and type `pip install numpy`

Then write this in your file to use the numpy library
import numpy as np
"""
import numpy as np

# numbers = [10, 20, 30, 40, 50]

# How to create numpy array
# we have to use np.array() function

# numbers_numpy = np.array([10, 20, 30, 40, 50])

# for i in range(0, 5):
#     numbers[i] = numbers[i] + 5
# print(numbers)


# print(numbers_numpy)
# print(numbers_numpy + 5)
# print(numbers_numpy * 2)




"""
# Testing Numpy
import numpy as np
import time

# Python List
a = list(range(10000000))

start = time.perf_counter()

result = [i * 2 for i in a]

end = time.perf_counter()

print("List Time:", end - start)


# NumPy Array
b = np.arange(10000000)


result = b * 2

end = time.perf_counter()

print("NumPy Time:", end - start)"""


"""
Why NumPy is used in Pharmaceutical Sciences
Pharmaceutical sciences involve collecting, processing and analyzing large amounts of numerical data.

Examples include:
- Medicine prices and quantities
- Laboratory test results
- Drug concentrations
- Pharmacokinetic experimental measurements
- Tablet weight measurements
- Medicine inventory records
- Clinical research datasets
- Pharmaceutical quality control

"""

