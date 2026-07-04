print("===== SMART NOTES ORGANIZER =====\n")

notes_file = "notes.txt"
filtered_file = "important_notes.txt"

file = open(notes_file, "w")
file.write("Math: Learn algebra basics\n")
file.write("English: Read comprehension passage\n")
file.write("CS: Practice Python loops\n")
file.write("Math: Solve quadratic equations\n")
file.write("CS: Build small projects\n")
file.close()

print("Preview first 20 characters using read(n):\n")

file = open(notes_file, "r")
print(file.read(20))
file.close()

print("\nReading all lines using readlines():\n")

file = open(notes_file, "r")
lines = file.readlines()
file.close()

for line in lines:
    print(line.strip())

file = open(filtered_file, "w")

print("\nFiltering important notes (only CS and Math):\n")

for line in lines:
    if "CS" in line or "Math" in line:
        print(line.strip())
        file.write(line)

file.close()

print("\nFiltered notes copied into important_notes.txt successfully!")
