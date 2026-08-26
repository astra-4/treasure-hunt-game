print("Welcome to the Treasure Hunt!")
player_name = input("What is your name, treasure hunter? ")
print("Welcome, " + player_name + "!")



print("You are in a small starting room.")
print("You can explore the forest, enter the cave, or try the treasure door.")

forest_key = False
cave_key = False

forest_attempts = 0
cave_attempts = 0
total_moves = 0

while True:
    print("\nWhere do you want to go?")
    print("1. Forest")
    print("2 Cave")
    print("3. Treasure Door")
    print("4. Check Inventory")
    print("5. Quit")

    choice = input("Enter your choice: ")
    total_moves += 1

    if choice == "1":
        if forest_key:
            print("\nYou have already found the forest key.")
            print("There is nothing else to find here.")
            continue

        print("\nYou enter the forest.")
        print("A number-guessing challenge is waiting for you!")

        secret_number = 7
        forest_attempts += 1

        guess = input("Guess a number from 1 to 10: ")

        if guess.isdigit():
            guess = int(guess)

            if guess == secret_number:
                print("Correct! You found the forest key!")
                forest_key = True
            elif guess < secret_number:
                print("Too low! The forest key remains hidden.")
            else:
                print("Too high! The forest key remains hidden.")
        else:
            print("Invalid input. Please enter a number.")

        if forest_key:
            print("\nYou notice a strange symbol carved into a tree.")
            print("The symbol says: 2 + 3 * 2")
            print("What is the answer?")

            puzzle_answer = input("Your answer: ")

            if puzzle_answer.isdigit() and int(puzzle_answer) == 8:
                print("You solved the forest puzzle!")
                print("The path to the treasure becomes visible.")
            else:
                print("That answer is incorrect.")
    elif choice == "2":
        if cave_key:
            print("\nYou have already found the cave key.")
            print("The cave has already been solved.")
            continue

        print("\nYou enter a dark cave.")
        print("A mysterious riddle is written on the wall.")
        print("I have hands but cannot clap. What am I?")

        cave_attempts += 1

        answer = input("Your answer: ").lower()

        if answer == "clock" or answer == "a clock":
            print("Correct! You found the cave key!")
            cave_key = True
        else: print("That's not correct. Try again later!")

    elif choice == "3":
            print("\nYou stand in front of the locked treasure door.")

            if forest_key and cave_key:
                print("You use both keys to unlock the door!")
                print("Congratulations! You found the treausre! You win!")
                break
            elif forest_key:
                print("This door needs another key. You still need the cave key.")
            elif cave_key:
                print("This door needs another key. You still need the forest key.")
            else:
                print("The door is locked. You need both keys!")

    elif choice == "4":
        print("\n--- INVENTORY ---")

        if forest_key:
            print("✓ Forest Key")
        else:
            print("✗ Forest Key")

        if cave_key:
            print("✓ Cave Key")
        else:
            print("✗ Cave Key")

        print("\n--- GAME STATS ---")
        print("Moves:", total_moves)
        print("Forest attempts:", forest_attempts)
        print("Cave attempts:", cave_attempts)

    elif choice == "5":
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")