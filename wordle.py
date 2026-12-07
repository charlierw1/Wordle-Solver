
# Init Variables
letters = [[], [], [], [], []]
required = []
letter_message = "Enter any possible letters for the %s slot: "

# Command List
cmds = '''
help - List all commands
exit - Exit the program
letters - Enter the valid letters for the wordle
required - enter the required letters for the wordle
solve - solve the wordle
'''

def stringifyList(list):
    string = ""
    for item in list:
        string += f"{item}, "
    return string[:-2]

def enterLetters(message, list, ignore_empty=False):
    list.clear()
    list.extend(
        letter.lower()
        for letter in input(message)
        if letter.isalpha() and letter.lower() not in list
    )
    return stringifyList(list)

try:
  while True:
    command = input("Enter a command: ")
    match command.lower():
        case "help":
            print(cmds)
        case "letters":
            print(enterLetters(letter_message % "first",  letters[0]))
            print(enterLetters(letter_message % "second",  letters[1]))
            print(enterLetters(letter_message % "third",  letters[2]))
            print(enterLetters(letter_message % "fourth",  letters[3]))
            print(enterLetters(letter_message % "fifth",  letters[4]))
        case "required":
            required = []
            enterLetters("Enter any required letters (Green or Amber): ", required, True)
        case "solve":
            generated_words = []
            if all(letters):
                for l1 in letters[0]:
                    for l2 in letters[1]:
                        for l3 in letters[2]:
                            for l4 in letters[3]:
                                for l5 in letters[4]:
                                    word = f"{l1}{l2}{l3}{l4}{l5}"
                                    print(word.lower())
                                    generated_words.append(word)
                accepted_words = []
                with open("words.txt") as f:
                    words = f.read().lower()
                    for word in generated_words:
                        required_in_word = 0
                        for letter in required:
                            if letter in word:
                                required_in_word += 1
                            if required_in_word == len(required) and word in words:
                                accepted_words.append(word)
                if len(accepted_words) > 0:
                    print(f"The wordle could be {stringifyList(accepted_words)}.")
                else:
                    print("Solution couldn't be found")
            else:
                print("All slots require a letter!")
        case "exit":
            exit()
        case unknown_command:
            print("Command not recognised, try 'help'")
except KeyboardInterrupt:
    exit()
