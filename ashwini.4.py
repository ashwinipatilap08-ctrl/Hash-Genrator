import hashlib

def hash_text(text):
    md5_hash = hashlib.md5(text.encode()).hexdigest()
    sha1_hash = hashlib.sha1(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()

    print("\nGenerated Hashes:")
    print("MD5    :", md5_hash)
    print("SHA1   :", sha1_hash)
    print("SHA256 :", sha256_hash)


def hash_file(file_path):
    try:
        with open(file_path, "rb") as file:
            file_data = file.read()

        md5_hash = hashlib.md5(file_data).hexdigest()
        sha1_hash = hashlib.sha1(file_data).hexdigest()
        sha256_hash = hashlib.sha256(file_data).hexdigest()

        print("\nGenerated File Hashes:")
        print("MD5    :", md5_hash)
        print("SHA1   :", sha1_hash)
        print("SHA256 :", sha256_hash)

    except FileNotFoundError:
        print("File not found!")


print("=== Hash Generator ===")
print("1. Hash Text")
print("2. Hash File")

choice = input("Enter choice (1/2): ")

if choice == "1":
    text = input("Enter text: ")
    hash_text(text)

elif choice == "2":
    file_path = input("Enter file path: ")
    hash_file(file_path)

else:
    print("Invalid choice!")
