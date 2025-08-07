# Open (or create) a file in write mode
file = open("sample.txt", "w")

# Write content to the file
file.write("Hello! This is a sample text file.\n")
file.write("Python makes file handling easy.\n")

# Close the file
file.close()

print("File written successfully.")
