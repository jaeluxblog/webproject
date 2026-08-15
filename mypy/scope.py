
name = "John"
count = 1
def another():
    color = "Green"
    global count
    count += 1
    print(count)
    def greeting(name):
        print(color)
        print(name)
    greeting("John")

another()