numbers = [4, 7, 16, 33, 20, 61]

squared_nums = map(lambda num: num + num, numbers)

print(list(squared_nums))

###################################

lambda num : num % 2 != 0

odd_nums = filter(lambda num: num % 2 != 0, numbers)

print(list(odd_nums))


###############################

