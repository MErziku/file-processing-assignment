# Step 1: Create input.txt and write five lines of text
with open('input.txt', 'w') as input_file:
    input_file.write("In the modern era of engineering, advanced computational tools like Python have become indispensable for research, design, and project management. Python’s versatility in data analysis, simulation, automation, and machine learning makes it a powerful tool for enhancing research capabilities. .\n")
    
# Step 2: Process the file
try:
    # Read input.txt
    with open('input.txt', 'r') as file:
        content = file.read()
    
    # Count words (split by whitespace)
    word_count = len(content.split())
    
    # Convert to uppercase
    uppercase_content = content.upper()
    
    # Write to output.txt
    with open('output.txt', 'w') as output_file:
        output_file.write(f"WORD COUNT: {word_count}\n\n")
        output_file.write(uppercase_content)
    
    print("Success! Processed text saved to output.txt")
    print(f"Total words processed: {word_count}")

except FileNotFoundError:
    print("Error: input.txt not found")
except Exception as e:
    print(f"An error occurred: {str(e)}")