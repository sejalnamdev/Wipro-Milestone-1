#1. Check if a number is Positive, Negative, or Zero
num = int(input())

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

#2.Check if a number is Odd or Even
num = int(input())

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

#3. Check if two numbers have the same last digit
a = int(input())
b = int(input())

if a % 10 == b % 10:
    print(True)
else:
    print(False)

#4. Print numbers from 1 to 10 in a single row with one tab space
for i in range(1, 11):
    print(i, end="\t")

#5. Print even numbers between 23 and 57
for i in range(23, 58):
    if i % 2 == 0:
        print(i)

#6. Check if a number is prime
num = int(input())

if num < 2:
    print("Not Prime")
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

#7. Print prime numbers between 10 and 99
for num in range(10, 100):
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num)

#8. Print the sum of all digits of a given number
num = int(input())

total = 0
while num > 0:
    total += num % 10
    num //= 10

print(total)

#9. Reverse a given number
num = int(input())

rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

print(rev)

#10. Check if a number is a palindrome
num = int(input())

temp = num
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

if num == rev:
    print(num, "is a palindrome.")
else:
    print(num, "is not a palindrome.")
