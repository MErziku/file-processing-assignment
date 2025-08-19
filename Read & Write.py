def process_file(input_filename, output_filename):
    """
    Reads input file, counts words, converts to uppercase,
    and writes to output file with word count.
    """
    try:
        # Read the input file
        with open(input_filename, 'r') as input_file:
            content = input_file.read()
        
        # Process the content
        word_count = len(content.split())
        uppercase_content = content.upper()
        
        # Write to output file
        with open(output_filename, 'w') as output_file:
            output_file.write(uppercase_content)
            output_file.write(f"\n\nWORD COUNT: {word_count}")
        
        print(f"\nSuccess! Processed content written to {output_filename}")
        print(f"Total words: {word_count}")
    
    except FileNotFoundError:
        print(f"\nError: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"\nError: Permission denied when accessing '{input_filename}'.")
    except IOError as e:
        print(f"\nError: An I/O error occurred - {e}")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

def get_valid_filename(prompt):
    """
    Prompt user for filename with validation
    """
    while True:
        filename = input(prompt)
        if filename.strip():
            return filename.strip()
        print("Error: Please enter a valid filename.")

def main():
    print("=== File Processing Program ===")
    print("This program will read a file, process its contents,")
    print("and write a modified version to a new file.\n")
    
    # Get filenames from user
    input_file = get_valid_filename("Enter the input filename: ")
    output_file = get_valid_filename("Enter the output filename: ")
    
    # Process the files
    process_file(input_file, output_file)

if __name__ == "__main__":
    main()