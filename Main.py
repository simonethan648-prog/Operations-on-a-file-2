#using write function along with with() function
with open("sample_doc.txt", "w") as f:
    f.write("Hello World!")
# close the file
f.close()