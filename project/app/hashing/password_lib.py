from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)

my_password = "herminetincture"

is_valid = password_hash.verify(my_password, hash)
print(is_valid)