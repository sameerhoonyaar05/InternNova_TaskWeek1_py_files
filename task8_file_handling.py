# Task 8: File Handling

# Create the file and write introduction
with open("introduction.txt", "w") as file:
    file.write("Hello, my name is Sameer.\n")
    file.write("I am a B.Tech student of Electronics and Communication Engineering.\n")
    file.write("I am learning Python for Data Analytics.\n")

print("File created successfully.\n")

# Read and display the file
with open("introduction.txt", "r") as file:
    print(file.read())
