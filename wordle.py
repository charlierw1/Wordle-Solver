
# Init Variables
first_slot_letters = []
second_slot_letters = []
third_slot_letters = []
fourth_slot_letters = []
fifth_slot_letters = []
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
    while True:
                letter = input(message)
                if letter.lower () == "done" and (len(list) > 0 or ignore_empty):
                    break
                elif len(letter) == 1 and letter.isalpha() and letter not in list:
                    list.append(letter.lower())
                    print(stringifyList(list))
                else:
                    print("That is not a valid letter or it is already in the list!")
    return list

try:
  while True:
    command = input("Enter a command: ")
    match command.lower():
        case "help":
            print(cmds)
        case "letters":
            enterLetters(letter_message % "first", first_slot_letters)
            enterLetters(letter_message % "second", second_slot_letters)
            enterLetters(letter_message % "third", third_slot_letters)
            enterLetters(letter_message % "fourth", fourth_slot_letters)
            enterLetters(letter_message % "fifth", fifth_slot_letters)
        case "required":
            required = []
            enterLetters("Enter any required letters (Green or Amber): ", required, True)
        case "solve":
            generated_words = []
            if len(first_slot_letters) > 0 and len(second_slot_letters) > 0 and len(third_slot_letters) > 0 and len(fourth_slot_letters) > 0 and len(fifth_slot_letters) > 0:
                for l1 in first_slot_letters:
                    for l2 in second_slot_letters:
                        for l3 in third_slot_letters:
                            for l4 in fourth_slot_letters:
                                for l5 in fifth_slot_letters:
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
