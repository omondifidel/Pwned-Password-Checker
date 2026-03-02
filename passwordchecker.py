import sys
import hashlib
import requests

password = sys.argv[1]

#function to hash the password
def hash_password(password):
    # 1. Encode the password to utf-8 (hashlib requires bytes)
    # 2. Generate the SHA-1 hash
    sha1password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    #split the hash into two parts
    first5_char , last = sha1password[:5] ,sha1password[5:]
    return first5_char , last

my_prefix , my_rest = hash_password(password)
#function to check the password in the server through the API
def check_password(my_prefix):
    url = 'https://api.pwnedpasswords.com/range/' + my_prefix
    res = requests.get(url)
    if res.status_code!= 200 :
        raise RuntimeError (f'(Error Fetching:{res.status_code}), Check the API and try again')
    return res.text
hashes=check_password(my_prefix)#list of hashed pashwords 
def get_password_leaks_count(hashes, my_rest):
    hashes = (line.split(":")for line in hashes.splitlines())#turning the block of text into a list of lines
    for h ,count in hashes:
        if h == my_rest:
            return count
    else:
        return 0
        
count = get_password_leaks_count(hashes, my_rest)
if count:
    print(f"Bummer!🚨 Your password was found {count} times. You should change it!")
else:
    print("😊 Your password was not found. Carry on!")