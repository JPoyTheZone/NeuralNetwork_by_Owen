

from enum import Enum
import math

epsilon = 1e-6 #0.0000001


#Had to come up with better terms
class DataPoints(Enum):
    point = 1
    dynamicnumbers = 2


class Equation(Enum):
    Linear = 1
    SoftPlus = 2
    ReverseSoftPlus = 3
    RelU = 4
    ReverseRelU = 5
    NeuronPass = 6


class NeuralNetwork:
    def __init__(self):
        self.o = 100 #bounds
        self.data = [

        ]
        self.intercept = 1
        self.slope = 0

    def LQuation(self,X,Y,B,M)->list:
        
        return (
		-2*(Y-((M*X)+B)),
		-2*X*(Y-((M*X)+B))
		)
    def SPlus(self,X,Y,B,M)->list:
        SP = 1+(math.e**((M*X)+B))
        return(
		-2*(Y-math.log(SP))*( (math.e**((M*X)+B)) /SP),
		-2*X*(Y-math.log(SP))*( (math.e**((M*X)+B)) /SP),
		)
    def SPr(self,X,Y,B,M,o)->list:
        
        SP = 1+(math.e**((M*X)+B))

        return(
        -2*(Y-math.log(SP))*( (math.e**((M*-X)+B+(o/2))) /SP),
        -2*X*(Y-math.log(SP))*( (math.e**((M*-X)+B+(o/2))) /SP)
        )
    
    def Add(self,a,b)->list:
        return [a+b,0]

    def Residual(self,a,M,B)->list:
        #returns the residual of the slope and intercept
        print([M-a[0],B-a[0]])
        return [M-a[0],B-a[0]]
    



class Neuron(NeuralNetwork):

    def __init__(self,Equation,data_points=None):
        super().__init__()
        self.equation_type = Equation.name
        self.data = data_points
        self.intercept = self.intercept
        self.slope = self.slope
        self.connected_neurons = []
        pass

    def set_type(self,type:Equation):
        self.equation_type = type
        pass

    def resolve(self,x,y)->list:
        match self.equation_type:
            case Equation.Linear.name:
                return self.LQuation(x,y,self.intercept,self.slope)
            case Equation.SoftPlus.name:
                return self.SPlus(x,y,self.intercept,self.slope)
            case Equation.ReverseSoftPlus.name:
                self.bounds = sum(point[0] for point in self.data)/len(self.data)
                return self.SPr(x,y,self.intercept,self.slope,self.bounds)
            case Equation.NeuronPass.name:
                #I want to add 2 values, then after adding two values I want to get the residual of slope and intercept


                #for nr in self.connected_neurons:
                #    print(nr)
                #    self.Z = self.Add(x,y)
                #    return self.Residual(self.Z[0],self.intercept,self.slope)

                return self.LQuation(x,y,self.intercept,self.slope)


                # what neuron pass does, two Neurons are passed into it simultaneously.
                pass

    def GradientDescent(self,Neuronlist = None)->list:

        self.result = [0,0]
        for points in self.data:

            if Neuronlist == None:
                #if abs(self.resolve(points[0],points[1])[0])>epsilon:
                self.result[0] += self.resolve(points[0],points[1])[0]
                
                #if abs(self.resolve(points[0],points[1])[1])>epsilon:
                self.result[1] += self.resolve(points[0],points[1])[1]

                
                if points == self.data[len(self.data)-1]:
                    self.result[0] = self.result[0]/len(self.data)
                    self.result[1] = self.result[1]/len(self.data)
                    
                    
                    return ((self.intercept - self.result[0]*0.001),(self.slope - self.result[1]*0.0001))
            #-------------------------------------------------------Clean This later--------------------------------------------------------------------
            elif Neuronlist != None:



                if self.equation_type == Equation.NeuronPass:


        
            



    def Train_AddValue(self,val):
        

        self.data.append(val)
        #Trains The data, self.data is a composite table.
    
    def Train_ChangeTable(self,table):

        if table == None:
            self.data = self.original_data
        else:
            self.original_data = table
            self.data = self.original_data

    def connectNeurons(self,Neuron):
        self.connected_neurons.append(Neuron)

        




#This is a design choice. we ought to make it run, it's far cleaner than the previous one.


#print(Nod1.resolve(Nod1.data[0],Nod1.data[1]))






