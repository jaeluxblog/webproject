# Dictionaries in python are used to store data values 

programming = {
    "frontend": "Html, Css, Javascript",
    "Backend": "Python, Nodejs, PHP, Java"
}

programming2 = dict(frontend="Html,Css, Javascript", Backend="Python, Nodejs, PHP, Java")

print(programming)
print(programming2)
print(type(programming))
print(len(programming))

# access item

print(programming["frontend"])
print(programming.get("Backend"))

# list all keys
print(programming.keys())

# list all values
print(programming.values())

# list of key/values as tuples

print(programming.items())

# verify if a key exits
print("frontend" in programming)
print("Swift" in programming)


# Copy dictionaries *How to write it//

# programming2 = programming
# print("bad codes")
# print(programming2)
# print(programming)

# programming2["frontend"] = "Tailwind css"
# print(programming)

programming2 = programming.copy()
programming2["frontend"] = "Tailwind Css"
print("Good codes!")
print(programming)
print(programming2)

# amke the Copy using dictionaries constructor function
programming3 = dict(programming)
print("Good codes!")
print(programming3)

# Nested dictionaries

member1 = {
    "name": "Page",
    "instrument": "Piano"
}
member2 = {
    "name": "Pave",
    "instrument": "Pluck"
}
programming = {
    "member1": member1,
    "member2": member2,
}
print(programming)
print(programming["member1"]["name"])
print(programming["member2"]["instrument"])

# Sets

nums = {1, 2, 3, 4}
nums2 = set((1, 2, 3, 4))

print(nums)
print(nums2)
print(type(nums))
print(len(nums))


# No duplicate allowed
nums = {1, 2,3, 2,3,4}
print(nums)

# True is a dupe of 1, False is a dupe of zero

nums = {1, True, 2, False, 3, 4,0}
print(nums)

# How to check if a value is ina set
print(6 in nums)

# How to Add a new element in a set

nums.add(9)
print(nums)

# How to  Add element from one set to another
morenums = {5, 6, 7,8}
nums.update(morenums)
print(nums)

# How you can use update with lists, tuples, and dictionaries, together.


# How you can merge two sets to create a new set

date = {3, 5, 7}
month = {14,10, 4, 36}

mynewlist = date.union(month)
print(mynewlist)

# Keep only duplicates
date = {3, 5, 7}
month = {14,10, 4, 36}

date.intersection_update(month)

# Keep everything except the duplicates

date = {3, 5, 7}
month = {14,10, 4, 36}

date.symmetric_difference_update(month)
print(date)

