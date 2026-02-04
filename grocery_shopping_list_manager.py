# Grocery/Shopping List Manager

print("Welcome to Grocery List Manager 🛒")

# Empty list to store items
grocery_list = []

while True:
    print("\nOptions:")
    print("1. Add item")
    print("2. Remove item")
    print("3. Show list")
    print("4. Save & Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        item = input("Enter item to add: ")
        grocery_list.append(item)
        print(f"'{item}' added to your list ✅")

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in grocery_list:
            grocery_list.remove(item)
            print(f"'{item}' removed from your list ✅")
        else:
            print(f"'{item}' not found in your list ❌")

    elif choice == "3":
        if grocery_list:
            print("Your Grocery List:")
            for i, item in enumerate(grocery_list, start=1):
                print(f"{i}. {item}")
        else:
            print("Your list is empty 📝")

    elif choice == "4":
        # Save final list as a tuple
        final_list = tuple(grocery_list)
        print("\nFinal Grocery List (immutable):")
        print(final_list)
        print("Thanks for using Grocery List Manager! 👋")
        break

    else:
        print("Invalid choice, try again ❌")
