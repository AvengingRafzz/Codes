# File Handling System

"""
    File handling is an important part of any web application. Python has several functions for creating, reading, updating, and deleting files.
"""


"""
    File Detection
"""

# import os

# path = "D:\\Coding Languages\\Python\\Notes\\A Practical Introduction to Python Programming.pdf"

# if os.path.exists(path):
#     print("File location exists")
#     if os.path.isfile(path):
#         print("It's a file")
#     elif os.path.isdir:
#         print("It is a directory")
#     else:
#         print("It's not a file")
# else:
#     print("File location does not exist")

"""
    Reading a file
"""

# try:
#     with open("Documents\\text.txt") as file:
#         print(file.read())
# except Exception as e:
#     print(e)

# print(file.closed)  # when file is opened using 'with open' method it does not need to be closed manually

"""
    Writing in a file
"""

# text = "This text will be written in the file using python\nLet us see what happens!!!\n"

# with open("Documents\\text.txt", 'a') as file:  # the second argument is by default 'r' for read permission. Set it to 'w' for write permission (Overwrites on existing file) . Set it to 'a' for append permission (Joins it to existing file). Set it to 'x' for creating specified file (Creates specified file)
#     file.write(text)

"""
    Copy a file

    There are three methods in the shutil module to copy a file:
    copyfile(): copies contents of a file
    copy():     copyfile() + permission mode + set destination
    copy2():    copy() + copies metadata (file's creation and modification times)
"""

# import shutil

# shutil.copyfile("Documents\\text.txt", "Documents\\copied.txt")  # two args accepted src, and dest

"""
    Move a file
"""

# import os

# src = "Documents\\text.txt"
# dest = "test.txt"

# try:
#     if os.path.exists(dest):
#         print("File already present")
#     else:
#         os.replace(src,dest)
#         print("File was moved")
# except Exception as e:
#     print(e)

"""
    Delete a file
"""

# import os
# import shutil

# path = "Documents\\text.txt"

# try:
#     os.remove(path)  # to delete files only
#     os.rmdir(path)  # to delete empty folders only
#     shutil.rmtree(path)  # to delete non-empty folders only
# except Exception as e:
#     print(e)