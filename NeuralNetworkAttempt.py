
import math

points = [
(1,3),
(3,2),
(4,4)
]

newpoints = [

(1,5),
(2,4),
(3,5),
(5,6),
(6,2),
(7,1)

]


def equation(X,Y,B,M)->list:
	
	return (
	-2*(Y-((M*X)+B)),
	-2*X*(Y-((M*X)+B))
	)




def SoftPlus(X,Y,B,M)->list:
	#SoftPlus activation function
	#interchangeable with y=mx+b
	#direction
	#e^Xi for right
	#e^(-Xi+5) for left
	SP = 1+(math.e**((M*X)+B))

	return(
	-2*(Y-math.log(SP))*( (math.e**((M*X)+B)) /SP),
	-2*X*(Y-math.log(SP))*( (math.e**((M*X)+B)) /SP),
	)
	#the Sample Territory is avg of all * 2
	pass

def SPr(X,Y,B,M,o)->list:
	print(o)
	SP = 1+(math.e**((M*X)+B))


	
	return(
	-2*(Y-math.log(SP))*( (math.e**((M*X)+B)) /SP),
	-2*X*(Y-math.log(SP))*( (math.e**((M*X)+B)) /SP),
	-2*(Y-math.log(SP))*( (math.e**((M*-X)+B+(o/2))) /SP),
	-2*X*(Y-math.log(SP))*( (math.e**((M*-X)+B+(o/2))) /SP)
	)
	#I will leave it as is for decision later.


	#SP stands for 1+e^MX+B


def equationpass(NSig1,NSig2,Y)->list:  

	#I only need the residuals.

	return (Y-NSig1 + NSig2)


	#interchangeable with equation of the line . . .

	#I only need the residuals. dont think terms 3d.

	#it means that each neuron must complete full communication in each frame. Something incomprehensible
	#Lets try it. 

	


	



#the formula goes as: sgm -2xi (yi - logSP)(e^mxi+b /SP)


class Neuron:
	
	def __init__(self,signal,datapoints):
		self.signal = signal
		self.data=datapoints
		self.equation="linear_mode"
		self.update()
		
		
	def GradientDescent(self,signal,signal2)->list[int]:
		
		self.res_int = 0
		self.res_slp = 0


		self.B = signal
		self.M= signal2
		
		self.pair = (self.B,self.M)
		
		for point in self.data:
			
			self.X= point[0]
			self.Y= point[1]
			
			
			if self.equation=="linear_mode":
				self.res_int += equation(self.X,self.Y,self.B,self.M)[0]
				self.res_slp += equation(self.X,self.Y,self.B,self.M)[1]
			elif self.equation=="softplus_mode":
				self.res_int+= SoftPlus(self.X,self.Y,self.B,self.M)[0]
				self.res_slp+=SoftPlus(self.X,self.Y,self.B,self.M)[1]
			elif self.equation=="SP":
				self.res_int+=SoftPlus(self.X,self.Y,self.B,self.M)[0]
				self.res_slp+=SoftPlus(self.X,self.Y,self.B,self.M)[1]
			elif self.equation=="SPr":
				self.res_int+=SPr(self.X,self.Y,self.B,self.M,self.bounds)[2]
				self.res_slp+=SPr(self.X,self.Y,self.B,self.M,self.bounds)[3]
				#WIP reverse softplus
			elif self.equation == "neuronpass":
				self.res_int+=equationpass(self.X,self.Y,self.B,self.M,self.bounds)[0]
				self.res_slp+=equationpass(self.X,self.Y,self.B,self.M,self.bounds)[1]

			#gets called 6 times.
			
			print(self.pair)
			
			if (point==self.data[len(self.data)-1]):
				
				self.B -= self.res_int*0.0001
				self.M -= self.res_slp*0.0001
				
				print(self.B,self.M)
				
				return((self.B,self.M))
				
	def T_ChangeTable(self,data_table):
			#change the reference table, Neurons must be retrained with new data.
		self.original_data = data_table
		self.data = self.original_data

		self.update()

		
			
		
	def Train_AddValue(self, val:tuple):
			#adds a new value to table, does not change original table but makes a composite one using original.
			
		
		self.data.append(tuple(val))
		self.update()
		pass


	def update(self):
		self._val = 0
		for i in self.data:

			self._val += i[0]
			if (i==self.data[len(self.data)-1]):
				self.bounds = self._val/len(self.data)




Node2 = Neuron(30,points)

steps_I_want = 200

sig=(1,(7/30))

Node2.T_ChangeTable(newpoints)
Node2.Train_AddValue( tuple((5,7)) )



while steps_I_want!=0:
	
	sig = Node2.GradientDescent(sig[0],sig[1])
	
	print(sig)
	steps_I_want-=1



print(Node2.data[1])

