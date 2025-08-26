# Combined File Read, Modify & Error Handling Program

# Ask the user for a filename
filename = input("Enter the filename to read: ")

try:
    # Try opening the file
    with open(filename, "r") as infile:
        content = infile.read()
        print("\n📖 Original file content:\n")
        print(content)

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Create a new filename for the output
    output_file = "modified_" + filename

    # Write modified content into the new file
    with open(output_file, "w") as outfile:
        outfile.write(modified_content)

    print(f"\n✅ Modified content written to '{output_file}'")

# Handle errors
except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"❌ Error: You don’t have permission to read '{filename}'.")
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")


