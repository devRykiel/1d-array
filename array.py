# 1D - ARRAY (generic variable names + double quotes)

#1 Ask the user to enter the values of N items and store them in a 1D array.
count = int(input("Enter how many items: "))
arr = []

for i in range(count):
    val = int(input(f"Enter value for item {i+1}: "))
    arr.append(val)

#2 Display all values.
print("\nAll values:", arr)

#3 Count how many items are ≥ 75.
ctr = 0
for v in arr:
    if v >= 75:
        ctr += 1
print("Count ≥ 75:", ctr)

#4 Display the highest and lowest value.
print("Highest value:", max(arr))
print("Lowest value:", min(arr))

#5 Search for a specific value.
target = int(input("\nEnter a value to search: "))
if target in arr:
    print("Value found")
else:
    print("Value not found")

#6 Insert a new value at a specific position.
new_val = int(input("\nEnter a new value to insert: "))
pos = int(input(f"Enter position (1 to {len(arr)}): ")) - 1

if 0 <= pos <= len(arr):
    arr.insert(pos, new_val)
else:
    print("Invalid position! Value not inserted.")

#7 Delete a specific value if it exists.
del_val = int(input("\nEnter a value to delete: "))
if del_val in arr:
    arr.remove(del_val)
    print("Value deleted")
else:
    print("Value not found")

#8 Display the updated list.
print("\nUpdated values:", arr)
