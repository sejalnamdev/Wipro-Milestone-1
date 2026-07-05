#1. Print the 4th element from first and 4th element from last in a tuple
t = (10, 20, 30, 40, 50, 60, 70, 80)

print("4th element from first:", t[3])
print("4th element from last:", t[-4])

#2. Check whether an element exists in a tuple or not
t = (10, 20, 30, 40, 50)

item = int(input("Enter element: "))

if item in t:
    print("Element exists")
else:
    print("Element does not exist")

#3. Convert a list into a tuple
lst = [10, 20, 30, 40, 50]

t = tuple(lst)

print(t)

#4. Find the index of an item in a tuple
t = (10, 20, 30, 40, 50)

item = int(input("Enter element: "))

print("Index:", t.index(item))

#5. Replace the last value of tuples in a list with 100
lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

result = []

for t in lst:
    result.append(t[:-1] + (100,))

print(result)

