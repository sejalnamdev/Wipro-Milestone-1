#. Remove a given item from the set
s = {10, 20, 30, 40, 50}

item = int(input("Enter element to remove: "))

s.remove(item)

print(s)

#2. Create an intersection of sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

result = set1.intersection(set2)

print(result)

#3. Create a union of sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

result = set1.union(set2)

print(result)

#4. Find the maximum and minimum value in a set
s = {15, 8, 25, 3, 18}

print("Maximum:", max(s))
print("Minimum:", min(s))

Maximum: 25
Minimum: 3

