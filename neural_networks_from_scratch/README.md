# Building and Learning Neural Networks from scratch in Python

Here, I am following the [Neural Network from Scratch in Python](https://www.youtube.com/playlist?list=PLQVvvaa0QuDcjD5BAw2DxE6OF2tius3V3) YT course by [Harrison](https://github.com/Sentdex) & [Daniel](https://github.com/daniel-kukiela).

The course explains deep learning and neural networks by breaking them down to their most basic component: a single neuron, starting from (input x weight + bias) and building on top of it.

[Github repo for nnfs in python](https://github.com/Sentdex/NNfSiX/tree/master/Python)

## What is covered so far:

- `0_single_neuron` shows a single neuron getting 4 inputs. each input is coupled with its weights, + bias is the output

- `1_layer_of_neurons` shows a layer of those neurons where same 4 inputs are passed to 3 diff neurons, each neuron has its own weights and biases. and the output from each neron is shown in an array. the code is repetitive to visually seperate neurons.

- `2_matrice_multiplication` here we are simplifying the code from prev tutorial and also introducing the dot product. we transform the 3 sets(list) of weights(1 per neuron) into a 2d array(list of lists) and uses numpy to get the dot product of the matrice(weights) and vector(inputs), then the resulting vector is added with the biases(also vector). raw python code without numpy is also given for understanding the operations.
