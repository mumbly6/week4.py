# File Read & Write Challenge

try:
    # Open the input file for reading
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Modify the content (e.g., uppercase)
    modified_content = content.upper()

    # Write to a new output file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("✅ File has been read, modified, and written to 'output.txt'")

except FileNotFoundError:
    print("⚠️ The file 'input.txt' was not found.")
# Error Handling Lab

filename = input("Enter the filename: ")

try:
    with open(filename, "r") as f:
        content = f.read()
        print("\n📖 File content:\n")
        print(content)

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"❌ Error: You don’t have permission to read '{filename}'.")
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")
