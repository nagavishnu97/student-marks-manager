import operations
def main():

    while True:

        print("\n===== STUDENT MARKS MANAGEMENT =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Calculate Average")
        print("6. Find Topper")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                operations.add_student()

            elif choice == "2":
                operations.search_student()

            elif choice == "3":
                operations.update_student()

            elif choice == "4":
                operations.delete_student()

            elif choice == "5":
                operations.calculate_average()

            elif choice == "6":
                operations.find_topper()

            elif choice == "7":
                print("Exiting application. Goodbye!")
                break

            else:
                print("Invalid choice. Try again.")

        except(OSError,ValueError) as error:
            print(f"operation failed:{error}")

if __name__=="__main__":
    main()
