

from enum import Enum

class Equation(Enum):
    Addition = 1
    Subtraction = 2
    Divide = 3
    Multiplication = 4


class Node:

    def __init__(self,Equation):
        self.equation_type = Equation.name
        pass

    def set_type(self,type:Equation):
        self.equation_type = type
        pass

    def resolve(self,a,b)->int:

        match self.equation_type:
            case Equation.Addition.name:
                return a+b
            case Equation.Subtraction.name:
                return a-b
            case Equation.Multiplication.name:
                return a*b
            case Equation.Divide.name:
                return a/b


        

        pass




Newnod = Node(Equation.Subtraction)



Nod1 = Node(Equation.Addition)
Nod2 = Node(Equation.Subtraction)
Nod3 = Node(Equation.Multiplication)



print(Nod3.resolve(Nod1.resolve(1,2),Nod2.resolve(4,2)))
print(Nod2.resolve(4,2))





Node