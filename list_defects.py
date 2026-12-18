from create_defect import table


def list_defects():
    response = table.scan()
    defects = response["Items"]

    while "LastEvaluatedKey" in response:
        response = table.scan(
            ExclusiveStartKey=response["LastEvaluatedKey"]
        )
        defects.extend(response["Items"])

    return defects


if __name__ == "__main__":
    defects = list_defects()

    print(f"\nTotal defects: {len(defects)}")

    for defect in defects:
        print("-" * 50)
        print("Defect ID:", defect["defect_id"])
        print("Title:", defect["title"])
        print("Severity:", defect["severity"])
        print("Status:", defect["status"])