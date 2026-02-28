Reverse a string 
name = "arjun"
result =  ""
# for i in name:
#     result = i + result  #
# print(result)

i = len(name) - 1  
output = ""
while i >=0:
  output = output + name[i]
  i -= 1
    
print(output)

vowel and consonants 
vowel = ['a', 'e', 'i', 'o', 'u']
word = "arjun"
count = 0 
for character in word: 
    if character not in  vowel:
        count += 1
        
print(count)

repeating character in the word 
a = "namannan"
count = 0

for i in range(len(a)):
    for j in range(i+1, len(a)):
        if a[i] == a[j]:
            count += 1
            break
            
print(count)

for i in range(8):
    print(i)
    
print("$$$$$$$$$$")
row = 5  
for i in range(1, row):
    for j in range(i):
        print("*", end = "")
    print(end = "\n")
    
    
print("*************")

Fibanacci 
n1 , n2 = 0 , 1 
nterms = int(input("How many terms?: \n"))

count = 0 

if nterms <= 0:
  print("Please enter a positive number")
elif nterms == 1:
  print(f"The sequence is:"+ n1)
else: 
  print("Fibanacci Series is:", end = "\n") 
  while count < nterms:
   
    print(n1)
    nth = n1 + n2
    n1 = n2 
    n2 = nth 
    count += 1
    
Max number in the list
num  = [100,200,1000,20]

maxno = num[0]

for i in num:
    if i > num:
      maxno = i 
    
print(maxno)

Min number in the list
num  = [100,200,1000,20]

min = num[0]

for i in num:
    if min > i:
      min = i 
    
print(min)

Finding the middle element in the list
 
li = [1,3,5,6,7,7,7]
middle = len(li)//2
print(li[middle])

Converting List into a string

li = ["a", "r", "j", "u", "n"]
string = ''.join(li)
print(string)

Adding two list elements together

l1 = [1,10,5]
l2 = [4,6,7]
result = []
for i in range(len(l1)):
    result.append(l1[i] + l2[i])
    
print(result)


Chek if two strings are anagram 
s1 = "silent"
s2 = "Listenf"

s1 = list(s1.upper())
s2 = list(s2.upper())
# print(s1)

s1.sort() , s2.sort()

if s1 == s2:
    print("The given two string are Anagram")
else: 
    print("The given two numbers are not anagram")
    
Optimize Code 

from collections import Counter

str1 = "Listen"
str2 = "Silent"

# Convert both strings to uppercase and count character frequency
if Counter(str1.upper()) == Counter(str2.upper()):
    print("True")
else:
    print("False")

Palindrome with slicing and without slicing
s1 = "kayak"
reverse = ""
for i in s1:
    reverse = i + reverse
    
if reverse.upper() == s1.upper(): 
    print("True")
else:
    print("False")


s1 = "naman"
if s1 == s1[::-1]:
    print("True")
else: 
    print("False")


Count the number of spaces in the string 
a = "The ma in tun c s"
print(a.count(' '))

counting digits letters spaces in a string     
import re 

name = "My name is arjun and age is \n 23"

digits = re.sub("[^0-9]", "", name)
letters = re.sub("[^a-zA-Z]", "", name)
spaces = re.findall("[ \n]", name)

print(f"Digits : {len(digits)} \n")
print(f"Letters : {len(letters)} \n")
print(f"Spaces/Newlines : {len(spaces)} \n")

Removing all spaces in  a string 
import re
name = "Hi arjun"
nospaces = re.sub("[\\s+]", "", name)
print(nospaces)

Count of special characters 
import re 
name  = "!@#$#$#$#U%$$%*&%&$%)"

remove = re.sub("[\\w+]", '', name)
print(len(remove))

Factorial
def factorial(n):
    if  n == 0:
        return 1 
    else:
        return n * factorial(n-1)
    
print(factorial(4))

n = 1
for i in range(1,n):
    n = n * i
print(n)


Merge two list 
def mergedlit(list1,list2):
    return list(set(list1 + list2))

print(mergedlit([1,3,5], [3,4,5]))


First non repeating character maeans first character from left to Right with only one one occurance

def repeating(s):
    for i in s:
        if s.count(i) == 1:
            return i
        
    return none 

print(repeating("arjuaaan"))

Singleton pattern
class Singleton(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]

class MyClass(metaclass=Singleton):
    pass


Multithreading

from threading import Thread 

def print_numbers():
    for i in range(10):
        print(i)
        
thread = Thread(target=print_numbers)
thread.start()
thread.join()

Constructor and String Representation 

class person:
    def __init__(self, amount,age):
        self.amount = amount
        self.age = age 
    
    def _Str__(self):
        return f"My amount is {self.amount} and my age is {self.age}"
    
p = person("30444", "Arjun")
print(p)

__add_ magic method
class debt:
    def __init__(self,amount):
        self.amount = amount
    
    def __add__(self,amount2):
        return debt(self.amount + amount2.amount)
    
    def __str__(self):
        return f"{self.amount}"
    
d1 = debt(100)
d2 = debt(200)
m = d1 + d2

print(m)


Asyncio -> coroutine functions     
Coroutines are a type of function that can pause and resume their execution. They are defined with async def and use await to yield control back to the event loop.

import asyncio

async def sayhello():
    await asyncio.sleep(5)
    print("HAHA")
    
asyncio.run(sayhello())

print(type(max(34,54,5)))

49. Find the Longest Consecutive Sequence in an Unsorted List

def long_sq(list):
    a = set(list)
    longest = 0
    for i in a:
        if i - 1 not in a:
            length = 1 
            while i + length in a:
                length += 1
            longest = max(longest, length)
        
    return longest

print(long_sq([1,2,3,45,5,4]))

def longest_consecutive_sequence(list): 
    num_set  = set(list)
    longest = 0 
    sequ = []
    
    for i in num_set :
       if i - 1 not in num_set:
            current = i 
            current_sequence = [current]
            
            while current + 1 in num_set:
                current += 1
                current_sequence.append(current)
                
            if len(current_sequence) > longest:
                longest = len(current_sequence)
                sequ  = current_sequence
                
    return longest, sequ

print(longest_consecutive_sequence([3,34,5,65,6,1,2,4]))
(6, [1, 2, 3, 4, 5, 6])



for i in range(1,11):
    print(10 * i, end = "\n")


Fibanacci 

nterms = int(input("How mnay number of terms"))

n1, n2 = 0, 1 

if nterms <= 0:
    print("Please enter positive numbers")
elif nterms == 1:
    print(n1)
else: 
    count = 0
    print("Fibanacci Sequence is \n")
    while count < nterms:
         print(n1)
         nth = n1 + n2
         n1 = n2
         n2 = nth 
         count += 1
    
def fibanacci(n):
    if n == 1:
        print("0")
    else: 
        return n + fibanacci(n-1)

print(fibanacci(3))

Zero Division Exception 
try:
    result = x / y
except ZeroDivisionError as e:
    print(f"Error: {e}. Cannot divide by zero.")

The subprocess module can be used to execute shell commands.
Example: subprocess.run(["ls", "-l"]).
Explain


Be familiar with basic networking tools like ping, traceroute, etc.
Have a basic understanding of scripting languages like Bash or Python
bash script and python like file handling and stuff tomm we'll learn this -> learn find xargs 




for i in 1,3,4,5; do 
    echo "Number: $i"
done;

count=1
while [$count -le 10]; do 
    echo "Count; $count"
    ((count++))
done; 

fruits = ("Apple", "banana", "Cherry")

echo "${fruits[0]}"

for i in ${fruits[@]}; do 
    echo "Fruites are: $i"
done;

#!/bin/bash
free -h 
if [ $? -ne 0]; then 
    echo "Command free -h failed"
    exit 1
fi
if [ $? -eq 0]; then 
    echo "Command successfully executed"
fi

10. Rename all .txt files to .log in a path
ls | cut -d. -f1 | xargs -i mv {}.txt {}.log

ls | cut -d. -f1 | xargs -i mv {}.txt {}.log 

ls *.txt | xargs rm



