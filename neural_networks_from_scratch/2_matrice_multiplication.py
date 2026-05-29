inputs = [1, 2, 3, 2.5]

weights = [[0.2, 0.8, -0.5, 1.0],
           [0.5, -0.91, 0.26, -0.5],
           [-0.26, -0.27, 0.17, 0.87]]

biases = [2, 3, 0.5]


'''
The following(commented out) code represents the dot product calculation
between a vector and a matrice of vectors and adding biases in raw python.

# layer_outputs = []

# for neuron_weights, neuron_bias in zip(weights, biases):
#     output = 0
#     for input, weight in zip(inputs, neuron_weights):
#         output += input * weight
    
#     layer_outputs.append(output + neuron_bias)

# print(layer_outputs)
'''

import numpy as np

'''
following code does the same calculation using numpy
'''
output = np.dot(weights, inputs) + biases
print(output)
