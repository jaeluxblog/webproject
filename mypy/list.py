# Use to hold multiple values in a single variable
# List is a collection which is ordered and changeable. Allows duplicate members.

users = ['John', 'James', 'Jill', 'Jane', 'Jail']
data = ['John', 25, True, ]
        

emptylist = []

print( "James" in users)

print("james" in emptylist)
print(users.index("James"))
print(users[-1])
print(users[1:3])
print(users.index('Jill'))
print(users.append('Jill'))
print(users[1:])
print(users.count('Jill'))
print(users[-3:-1])
print(len(data))

users.append('Mike')
print(users)

users += ['Micheal']
print(users)

users.extend(['Jason', 'Gilbert'])
print(users)
# users.extend(data)
# print(users)

users.insert(0, 'Frank')
print(users)

users[2:2] = ['Jeremiah', 'Jaelux']
print(users)

users[1:3] = ['Robert', 'JPJ']
print(users)

users.remove('Micheal')
print(users)
print(users.pop())
print(users)

del users[2]
print(users)


data.clear()
print(data)

users[1:2] = ['kane']
users.sort()
print(users)

users.sort(key=str.lower)
print(users)

nums = [4,52,86,3,7]
nums.reverse()
print(nums)

# nums.sort(reverse=True)
# print(nums)

print(sorted(nums, reverse=True))
print(nums)

numscopy = nums.copy()
mynums = list(nums)
mycopy = nums[:]

print(numscopy)
print(mynums)
mycopy.sort()
print(mycopy)
print(nums)

print(type(nums))

mylist = list([1,"Neil", True])
print(mylist)


# Tuples

mytuple = tuple(('Bob', 56, True))

anothertuple = (3,4,7,8,9)
print(mytuple)
print(type(mytuple))
print(type(anothertuple))


newlist = list(mytuple)
newlist.append('Neil')
newtuple = tuple(newlist)
print(newtuple)

(one, two, *hey) = anothertuple
print(one)
print(two)
print(hey)

print(anothertuple.count(7))