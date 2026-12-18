from create_defect import table
from pprint import pprint


def retrieve_defect(defect_id):
    if not isinstance(defect_id, str) or not defect_id.strip():
        raise ValueError("Defect ID is required.")

    response = table.get_item(
        Key={"defect_id": defect_id.strip()},
        ConsistentRead=True
    )

    return response.get("Item")


if __name__ == "__main__":
    defect_id = input("Enter defect ID: ").strip()

    try:
        result = retrieve_defect(defect_id)

        if result:
            print("PASS: Defect found.")
            pprint(result)
        else:
            print("Defect not found.")

    except ValueError as error:
        print(f"Error: {error}")
        raise SystemExit(1)