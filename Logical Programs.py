#Logical Programs 
#10. Armstrong Number Check 
#Description: Checks if number equals sum of cubes of digits. 
#Input: 153 


num=153
sum=0

temp=num

while temp>0:
    digit=temp % 10
    sum+=digit ** 3
    temp//=10
if num==sum:
    print("armstrong number")
else:   
    print("not armstrong number")   

#Output: Armstrong Number
    
#11. Balanced Parentheses Check 
#Description: Validates correct pairing of brackets using stack. 
#Input: {[()]} 


text="{[()]}"
stack=[]
for i in text:
    if i in "{[(":
        stack.append(i)
    else:
        if not stack:
            print("not balanced")
            break
      
        top=stack.pop()
      
        if i=="}" and top!="{" or i=="]" and top!="[" or i==")" and top!="(":
            print("not balanced")
            break
else:
    if not stack:
        print("balanced") 
    else:
        print("not balanced")    

#Output: Balanced

#12. Binary Search 
#Description: Finds index of target in sorted list. 
#Input: Array = [1, 3, 5, 7, 9], Key = 5 


arr = [1, 3, 5, 7, 9]

key=5
low=0
high=len(arr)-1

while low<=high:

    mid=(low+high)//2
    if arr[mid]==key:
        print("element found at index",mid)
        break
    elif arr[mid]<key:
        low=mid+1
    elif arr[mid]>key:
        high=mid-1
else:
    print("element not found")

#Output: Element found at index 2 


#13. Bubble Sort 
#Description: Sorts values by swapping adjacent items. 
#Input: [5, 1, 4, 2] 


arr=[5, 1, 4, 2]
n=len(arr)
for i in range(n):
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j];

print(arr)

#Output: [1, 2, 4, 5]