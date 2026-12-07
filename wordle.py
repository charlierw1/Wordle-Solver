from itertools import product

# Init Variables
letters = [[], [], [], [], []]
required = []
letter_message = "Enter any possible letters for the %s slot: "
ordinal_words = ["first", "second", "third", "fourth", "fifth"]

# Command List
cmds = '''
help - List all commands
exit - Exit the program
letters - Enter the valid letters for the wordle
required - enter the required letters for the wordle
solve - solve the wordle
'''

def stringifyList(list): # Return all items in supplied list in a comma separated string
    string = ""
    for item in list:
        string = f"{string}{item}, "
    return string[:-2]

def enterLetters(message, list): # Prompt user with supplied message and add all unique letters to supplied list in lower case
    list.clear()
    list.extend(
        letter.lower()
        for letter in input(message)
        if letter.isalpha() and letter.lower() not in list
    )
    return stringifyList(list)

try: # Wrapped in try/except statement to support quiting the program from terminal
  while True: # Main program loop
    command = input("Enter a command: ")
    match command.lower():
        case "help":
            print(cmds)
        case "letters": # Add letters to the letter slot lists
            for i, slot in enumerate(letters):
                print(enterLetters(letter_message % ordinal_words[i], letters[i]))
        case "required": # Add letters to the required letters list
            required = []
            enterLetters("Enter any required letters (Green or Amber): ", required)
        case "solve": # Create a combination of all entered letters and check them against the word list
            generated_words = []
            if all(letters): # If there is at least one letter in each slot
                generated_words = ["".join(word) for word in product(*letters)] # Make every combination
                print(stringifyList(generated_words)) if len(generated_words) > 1 else print(generated_words[0]) # Stringify the list if there is more than one entry, if not just print the first
                accepted_words = []
                with open("valid-wordle-words.txt") as f:
                    valid_words = f.read().lower()
                    for word in generated_words:
                        required_in_word = 0
                        for letter in required:
                            if letter in word:
                                required_in_word += 1 # Add one to the count for each required letter in the current word
                            if required_in_word == len(required) and word in valid_words: # If the amount of required letters matches the amount in the word, add it to the accepted words list
                                accepted_words.append(word)
                print(f"The wordle could be {stringifyList(accepted_words)}.") if len(accepted_words) > 0 else print("Solution couldn't be found") # Show solutions comma separated, if there are non inform the user
            else:
                print("All slots require a letter!")
        case "exit": # Exit the program
            exit()
        case unknown_command: # Catch unknown commands and prompt user to use "help"
            print("Command not recognised, try 'help'")
except KeyboardInterrupt:
    exit()
