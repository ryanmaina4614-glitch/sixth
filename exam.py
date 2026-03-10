
from utils import unzip_with_7z
import string

zip_file_path = 'congrats.7z' # keep as is
dest_path = '.' # keep as is

find_me = '' # 2 letters are missing!
secret_password = find_me + 'bcmpda' 

print('starting brute in exam.py')
# WRITE YOUR CODE BELOW
# ----------------------------------------

# try letters, digits and punctuation only (skip whitespace which can hang 7z)
letters = string.ascii_letters + string.digits + string.punctuation

for a in letters:
    for b in letters:
        find_me = a + b
        secret_password = find_me + 'bcmpda'
        
        if unzip_with_7z(zip_file_path, dest_path, secret_password):
            print("Password found:", secret_password)
            exit()