import os

# r = Read
# a = Append
# r = Write
# x = Create

# Read - error if it doesn't exist

f = open("names.txt", "r")
print(f.read())
print(f.read(3))

# to read the fourth letter
print(f.readline())
print(f.readline())

# to read lines
for line in f:
    print(line)
# to close file
    f.close()  

    try:
        f = open("name_list.txt")
        print(f.read())
    except:
        print(" the file you are trying to read does not exists")
    finally:
        f.close()

# How to append/create files if it doesn't exist 

f = open("names.txt", "a")
f.write("Neil\n")
f.close()

f = open("names.txt",)
print(f.read())
f.close()

# Write (overwrite)
f = open("context.text", "w")
f.write(" I deleted all of the context")
f.close()


f = open("context.txt",)
print(f.read())
f.close()


# Two ways to create a file

# opens a file for writing , create a file if it deos not exits

f = open("name_list.txt", "w")
f.close()

# Create the specified file, but returns error if the file exists

if not os.path.exists("mark.txt"):
    f = open("mark.txt", "x")
    f.close()


#  How to Delete a file
# avoid an error if it does not exist

if os.path.exists("mark.txt"):
    os.remove("mark.txt")
else:
    print(" The file path you want to open does not exist, or has been deleted")

    with open("more_names.txt") as f:
        content = f.read()

        with open("names.txt", "w") as f:
            f.write(content)
