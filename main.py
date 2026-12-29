while True:
    print("====expense tracker====")
    print("1. Add an expense")
    print("2. List expenses")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice=="1":
        print("Adding an expense...")
    elif choice=="2":
        print("Listing expenses...")
    elif choice=="3":
        print("good bye")
        break
    else:
        print("Invalid choice. Please try again")

    