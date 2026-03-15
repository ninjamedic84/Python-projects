while True:
    try:
        # Prompt the user for input
        user_input = input("Enter a word and a number (or 'quit' to exit): ")

        # Split the input into a list of words
        parts = user_input.split()

        # Check for the exit condition
        if parts[0].lower() == 'quit':
            break

        # Extract the word and convert the number from the list
        word = parts[0]
        number = int(parts[1])

        # Print the formatted sentence using an f-string
        print(f"Eating {number} {word} a day keeps the doctor away.")

    except (ValueError, IndexError):
        # Handle cases where the input is not in the expected format (e.g., "word" or "5")
        print("Invalid input. Please enter a word followed by a number.")
