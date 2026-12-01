#Arrays / Lists 

#1. Sum and Average of List 
#Description: Finds the sum and average of elements. 
#Input: [5, 10, 15] 


num=[5,10,15]
length=len(num)
result=sum(num)
avarage=result/length
print(result)
print(avarage)
#Output: Sum = 30, Average = 10 

#2. Max and Min in List 
#Description: Finds largest and smallest element. 
#Input: [12, 7, 22, 3] 



n=[12,7,22,3]

re=max(n)
res=min(n)
print( "max=",re)
print("min=", res)

#Output: Max = 22, Min = 3


#3. Reverse a List 
#Description: Displays list elements in reverse order. 
#Input: [1, 2, 3, 4] 


numbers=[1, 2, 3, 4] 

numbers.reverse()

print(numbers)

#Output: [4, 3, 2, 1]

#4. Second Largest Element 
#Description: Finds the second largest number. 
#Input: [5, 10, 20, 15] 


numm= [5, 10, 20, 15] 
numm.sort()
print("second largest number=",numm[-2])

#Output: Second Largest = 15

#5. Merge Two Lists 
#Description: Combines two lists. 
#Input: [1, 2] and [3, 4] 


x=[1,2]
y=[3,4]

x.extend(y)
print(x)

#Output: [1, 2, 3, 4] 


