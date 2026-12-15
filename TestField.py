

from refactoring import *

table= [
     (1,5),
     (2,4),
     (3,5),
     (5,6),
     (6,2),
     (7,1),


]

Node1 = Neuron(Equation.ReverseSoftPlus,table)
Node2 = Neuron(Equation.SoftPlus,table)
Node3 = Neuron(Equation.NeuronPass,table)

print(
     Node1.intercept,
     Node1.slope,
     Node1.GradientDescent()
     )


#I will need approx 500 steps to get the optimal value, cus learning rate is low.
value = [1,0,1,0]

n3val = [0,0]

for i in range(1000):
     #print("step : ",i)
     #print(value[2],value[3],"SoftPlus",value[0],value[1],"ReverseSoftPlus")
     value[0],value[1] = Node1.GradientDescent()
     value[2],value[3] = Node2.GradientDescent()

     print(Node3.GradientDescent(),"This is the Node3")

     
     Node1.slope = value[1]
     Node1.intercept = value[0]
     Node2.intercept = value[2]
     Node2.slope = value[3]






     