from create_defect import create_defect
from list_defects import list_defects

from retrieve_defect import retrieve_defect
from update_defect import update_defect
from delete_defect import delete_defect
from pprint import pprint

def main():
    while True:
        print("\n=== CloudQA Defect Management ===")
        print("1. Create defect")
        print("2. List defects")
        print("3. Retrieve defect")
        print("4. Update defect")
        print("5. Delete defect")
        print("0. Exit")

        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                title = input("Title: ")
                description = input("Description: ")
                severity = input("Severity: ").strip().capitalize()

                defect = create_defect(title, description, severity)

                print("Defect created successfully!")
                print(f"Defect ID: {defect['defect_id']}")

            elif choice == "2":
                defects = list_defects()

                print(f"\nTotal defects: {len(defects)}")

                for defect in defects:
                    print("-" * 40)
                    print(f"Defect ID: {defect['defect_id']}")
                    print(f"Title: {defect['title']}")
                    print(f"Severity: {defect['severity']}")
                    print(f"Status: {defect['status']}")

            elif choice == "3":
                defect_id = input("Enter defect ID: ").strip()
                defect = retrieve_defect(defect_id)

                if defect:
                    pprint(defect)
                else:
                    print("Defect not found.")

            elif choice == "4":
                defect_id = input("Enter defect ID: ").strip()
                print("Valid statuses: Open, In Progress, Resolved")
                status = input("New status: ").strip().title()

                defect = update_defect(defect_id, status)

                if defect:
                    print("Defect updated successfully!")
                    pprint(defect)
                else:
                    print("Defect not found.")

            elif choice == "5":
                defect_id = input("Enter defect ID: ").strip()
                confirm = input("Confirm deletion (yes/no): ").strip().lower()

                if confirm == "yes":
                    defect = delete_defect(defect_id)

                    if defect:
                        print("Defect deleted successfully!")
                    else:
                        print("Defect not found.")
                else:
                    print("Deletion canceled.")
            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid option. Please try again.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()