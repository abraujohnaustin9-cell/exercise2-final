# 1. Write
note = input("write a short note/message: ")

with open("notes.txt", "w") as f:
    f.write(note + "\n")

# 2. Read
print("\nCurrent content of notes.txt:")
try:
    with open("notes.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: notes.txt not found.")

# 3. Append
second_note = input("Write another note to add: ")

with open("notes.txt", "a") as f:
    f.write(second_note + "\n")

print("\nUpdated content of notes.txt:")
try:
    with open("notes.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: notes.txt not found.")