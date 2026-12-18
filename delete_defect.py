from create_defect import table


def delete_defect(defect_id):
    if not defect_id.strip():
        raise ValueError("Defect ID is required.")

    response = table.delete_item(
        Key={"defect_id": defect_id.strip()},
        ReturnValues="ALL_OLD"
    )

    return response.get("Attributes")


if __name__ == "__main__":
    defect_id = input("Enter defect ID: ").strip()
    confirm = input("Confirm deletion (yes/no): ").lower()

    if confirm != "yes":
        print("Deletion cancelled.")
    else:
        try:
            result = delete_defect(defect_id)

            if result:
                print("Defect deleted successfully.")
            else:
                print("Defect not found.")

        except ValueError as error:
            print(f"Error: {error}")