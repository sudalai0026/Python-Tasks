#Collections & Data Structures 
#6. List Example 
#Description: Stores and prints list of elements. 
#Input: ["A", "B", "C"] 


x=["A", "B", "C"]
print(" ".join(x))

#Output: A B C 

#7. Sort List Using sorted() 
#Description: Sorts integers or strings. 
#Input: [4, 1, 3, 2] 


x= [4, 1, 3, 2] 
y=sorted(x)
print(y)

#Output: [1, 2, 3, 4]


#8. Word Frequency using Dictionary 
#Description: Counts how many times each word appears. 
#Input:"Python is fun and Python is powerful" 


x="Python is fun and Python is powerful"

y={}

for i in x.split():
    if i in y:
        y[i]+=1
    else:
        y[i]=1
print(y)

#Output: {'Python': 2, 'is': 2, 'fun': 1, 'powerful': 1} 

#9. Remove Duplicates using Set 
#Description: Removes duplicates from a list. 
#Input: [2, 3, 2, 4, 3] 


x=[2, 3, 2, 4, 3]
u=set(x)
print(u)

#Output: [2, 3, 4] (order may vary) 

