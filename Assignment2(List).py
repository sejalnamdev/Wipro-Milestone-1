#1. Create a list of 5 integers and display the list items. Access individual elements through index.
lst = [10, 20, 30, 40, 50]

print("List:", lst)

for i in range(len(lst)):
    print("Element at index", i, ":", lst[i])

#2. Append a new item to the end of the list.
lst = [10, 20, 30, 40, 50]

item = int(input("Enter new item: "))
lst.append(item)

print(lst)

#3. Reverse the order of the items in the list.
lst = [10, 20, 30, 40, 50]

lst.reverse()

print(lst)

#4. Print the number of occurrences of a specified element in a list.
lst = [10, 20, 10, 30, 10, 40, 20]

item = int(input("Enter element: "))

print("Occurrences:", lst.count(item))

#5. Append the items of list1 to list2 in the front.
list1 = [1, 2, 3]
list2 = [4, 5, 6]

list2 = list1 + list2

print(list2)

#6. Insert a new item before the second element in an existing list.
lst = [10, 20, 30, 40]

item = int(input("Enter new item: "))

lst.insert(1, item)

print(lst)

#7. Remove the item from a specified index in a list.
lst = [10, 20, 30, 40, 50]

index = int(input("Enter index: "))

lst.pop(index)

print(lst)

#8. Remove the first occurrence of a specified element from a list.
lst = [10, 20, 30, 20, 40, 20]

item = int(input("Enter element: "))

lst.remove(item)

print(lst)