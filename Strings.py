#Strings 


#6. Count Vowels, Consonants, Digits, Spaces 
#Description: Counts character types. 
#Input: "Java 8 is cool" 


letter= "Java 8 is cool";

Vowels = 0
Consonants = 0 
Digits = 0 
Spaces = 0 

for i in letter:
    if i.lower() in "aeiou":
        Vowels+=1

    elif i.isalpha():
        Consonants+=1
    elif i.isdigit():
        Digits+=1
    elif i.isspace():
        Spaces+=1

print("Vowels=",Vowels,
       "Consonants=",Consonants,
       "Digits =",Digits,
       "Spaces=",Spaces)   

#Output: 
#Vowels = 4 
#Consonants = 5 
#Digits = 1 
#Spaces = 3      

#7. String Palindrome Checker 
#Description: Checks if string reads same backward. 
#Input: "madam" 


text="madam"
re=text[::-1]

if text==re:
    print(" Palindrome ")
else:
    print("not palindrom")

#Output: Palindrome 


#8. Character Frequency 
#Description: Shows how many times each character appears. 
#Input: "hello" 

 
text="hello hi"

count = {}

for i in text:
    if i in count:

        count [i]+=1

    else:
        count[i]=1
print(count)

#Output: h=1, e=1, l=2, o=1

#9. Anagram Checker 
#Description: Checks if two strings have same characters. 
#Input: "listen", "silent" 


text1="lisent"
text2="silent"

if sorted(text1)==sorted(text2):
    print("Anagrams")
else:
    print("not Anagrams")


    #Output: Anagrams