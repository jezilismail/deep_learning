# Building and Learning Neural Networks from scratch in Python

Here, I am following the [Neural Network from Scratch in Python](https://www.youtube.com/playlist?list=PLQVvvaa0QuDcjD5BAw2DxE6OF2tius3V3) YT course by [Harrison](https://github.com/Sentdex) & [Daniel](https://github.com/daniel-kukiela).

The course explains deep learning and neural networks by breaking them down to their most basic component: a single neuron, starting from (input x weight + bias) and building on top of it.

[Github repo for nnfs in python](https://github.com/Sentdex/NNfSiX/tree/master/Python)

## What is covered so far:

- `0_single_neuron` shows a single neuron getting 4 inputs. each input is coupled with its weights, + bias is the output

- `1_layer_of_neurons` shows a layer of those neurons where same 4 inputs are passed to 3 diff neurons, each neuron has its own weights and biases. and the output from each neron is shown in an array. the code is repetitive to visually seperate neurons.

- `2_matrice_multiplication` here we are simplifying the code from prev tutorial and also introducing the dot product. we transform the 3 sets(list) of weights(1 per neuron) into a 2d array(list of lists) and uses numpy to get the dot product of the matrice(weights) and vector(inputs), then the resulting vector is added with the biases(also vector). raw python code without numpy is also given for understanding the operations.

- `3.0_batches_and_layers` shows how a batch of inputs are processed in a layer, introducing the concept of transpose needed for the dot product. which takes us to outputs from a layer taken as inputs into the next one, introducing the concept of forward pass, passing the initial input through 2 layers.

- `3.1_layer_object` provides an object where we can initialize layers and their weights and biases and perform the forward pass among the layers. we generate the weights as random values within a short range of -1 to +1 and biases as zeros(for now), they are generated based on how many neurons and inputs are needed in each layer.

- `4_activation_functions` adds ReLU activation function object. here we are generating a spiral dataset as an example, provided by nnfs.

- `5.0_softmax_logic` explains the logic behind softmax in code. main 2 steps involved are exponentiation and normalization. exponentiation is needed because we need to process negative values without loosing their meaning and enhance larger values before doing a probability distribution. normalization gives us the probability distribution of the outputs with sum as 1.

- `5.1_softmax_object` implements the softmax activation as an object. now the framework contains: layers, ReLU and softmax objects, which can do a full forward pass. we now have everything uptill calculating loss.
