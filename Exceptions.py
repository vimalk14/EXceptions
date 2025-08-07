#Task 1

try:
    with open('sample.txt', 'r+') as file1:
        reading_file = file1.read()
        print(reading_file)
except FileNotFoundError:
    print("The file 'sample.txt' was not found.")

# Task 2

first_input = input("Enter text to write to the file: ")
print('Data successfully written to output.txt.')
with open("output.txt", "w") as file:
    file.write(first_input + "\n")

additional_input = input("Enter additional text to append : ")
print('Data successfully appended')
with open("output.txt", "a") as file:
    file.write(additional_input + "\n")

print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    content = file.read()
    print(content)


