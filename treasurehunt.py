print("Welcome to the Treasure Hunt!")
print("You are in a small starting room.")
print("You can explore the forest, enter the cave, or try the treasure door.")

forest_key = False
cave_key = False
while True:
    print("\nWhere do you want to go?")
    print("1. Forest")
    print("2 Cave")
    print("3. Treasure Door")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nYou enter the forest.")
        print("A number-guessing challenge is waiting for you!")

        secret_number = 7
        guess = input("Guess a number from 1 to 10: ")

        if guess.isdigit():
            guess = int(guess)

            if guess == secret_number:
                print("Correct! You found the forest key!")
                forest_key = True
            else:
                print("Wrong! The number was 7.")
        else:
            print("Invalid input. Please enter a number.")
    elif choice == "2":
        print("\nYou enter a dark cave.")
        print("A mysterious riddle is written on the wall.")
        print("I have hands but cannot clap. What am I?")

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
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")