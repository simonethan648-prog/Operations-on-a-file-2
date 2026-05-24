# check if a file existed or not
import os
if os.path.exists("demofile.txt"):
    print("file exists!")
else:
    print("the file does not exist")