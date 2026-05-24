#using write function along with with() function
with open("Codingal.txt", "w") as file:
    file.write("Hi! I am a penguin and I am 1 yr old.")
file.close()
# using split() function in file handling
with open("Codingal.txt", "r") as file:
    data = file.readlines()
    print("Words in this file are.....")
    for line in data:
        word = line.split()
        print(word)
file.close()