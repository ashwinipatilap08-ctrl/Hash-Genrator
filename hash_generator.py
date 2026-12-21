import hashlib

print("===== HASH GENERATOR =====")

text = input("Enter your text: ")

algorithms = ["md5", "sha1", "sha256", "sha512"]

for algo in algorithms:
    result = hashlib.new(algo, text.encode()).hexdigest()
    print(f"\n{algo.upper()} Hash:")
    print(result)

print("\nHash Generation Completed!")
