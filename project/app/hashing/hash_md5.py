import hashlib

data = 'a'
encoded_data = data.encode()
print(encoded_data)

hash_md5 = hashlib.md5(encoded_data).hexdigest()
print(hash_md5)

hash_md5 = hashlib.md5(encoded_data).hexdigest()
print(hash_md5)

hash_md5 = hashlib.md5(encoded_data).hexdigest()
print(hash_md5)

hash_md5 = hashlib.md5(encoded_data).hexdigest()
print(hash_md5)