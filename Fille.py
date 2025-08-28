# File Read & Write Challenge

def file_read_write():
    try:
        # Open and read the original file
        with open("input.txt", "r") as infile:
            content = infile.read()

        # Modify the content (example: uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("✅ File has been read and modified successfully. Check 'output.txt'.")

    except FileNotFoundError:
        print("❌ The file 'input.txt' does not exist.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")

file_read_write()
# Error Handling Lab

def error_handling_lab():
    filename = input("Enter the filename you want to read: ")

    try:
        with open(filename, "r") as file:
            print("\n--- File Content ---")
            print(file.read())

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"🚫 Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

error_handling_lab()
