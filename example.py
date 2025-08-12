def modify_file_content(content):
    """Example modification: Convert text to uppercase."""
    return content.upper()

def main():
    filename = input("Enter the name of the file to read: ")

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return
    except PermissionError:
        print(f"Error: Permission denied for file '{filename}'.")
        return
    except Exception as e:
        print(f"Error: Could not read file '{filename}'. Reason: {e}")
        return

    modified_content = modify_file_content(content)

    new_filename = "modified_" + filename

    try:
        with open(new_filename, 'w', encoding='utf-8') as f:
            f.write(modified_content)
        print(f"Modified file saved as '{new_filename}'.")
    except Exception as e:
        print(f"Error: Could not write to file '{new_filename}'. Reason: {e}")

if __name__ == "__main__":
    main()
