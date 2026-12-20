import json

def load_elements(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def search_element(elements):
    choice = input("Search by (1) Atomic Number, (2) Symbol, or (3) Name: ")

    if choice == "1":
        num = input("Enter atomic number: ")
        element = elements.get(num)
    elif choice == "2":
        sym = input("Enter symbol: ").capitalize()
        element = next((el for el in elements.values() if el['symbol'] == sym), None)
    elif choice == "3":
        name = input("Enter element name: ").capitalize()
        element = next((el for el in elements.values() if el['name'] == name), None)
    else:
        print("Invalid option.")
        return

    if element:
        print("\n=== Element Info ===")
        for key, value in element.items():
            print(f"{key.capitalize()}: {value}")
    else:
        print("Element not found.")

def main():
    elements = load_elements('elements.json')
    while True:
        print("\n--- Periodic Table Explorer ---")
        print("1. Search for an element")
        print("2. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            search_element(elements)
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

