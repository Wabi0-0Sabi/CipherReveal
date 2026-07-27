import hashlib

print("================================")
print("       CipherReveal")
print("     MD5 Dictionary Tester")
print("================================")


target_hash = input("\nEnter MD5 hash: ")

file = open("passwords.txt", "r")


found = False


for password in file:

    password = password.strip()

    hashed_password = hashlib.md5(
        password.encode()
    ).hexdigest()


    print("Testing:", password)


    if hashed_password == target_hash:

        print("\nPassword found!")
        print("The password is:", password)

        found = True
        break


if found == False:

    print("\nPassword not found.")


file.close()