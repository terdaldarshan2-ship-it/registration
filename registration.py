def calculate_fee(category, count):
    if category == "student":
        fee = 100
    elif category == "faculty":
        fee = 200
    elif category == "industry":
        fee = 500
    else:
        return 0

    return fee * count


if __name__ == "__main__":
    name = input("Enter name: ")
    category = input("Enter category: ")
    count = int(input("Enter participants: "))

    total = calculate_fee(category, count)

    print("Name:", name)
    print("Category:", category)
    print("Total Fee:", total)