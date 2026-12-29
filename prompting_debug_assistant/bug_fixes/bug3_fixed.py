#!/usr/bin/python3

def get_item(items):
    if len(items) == 0:
        return None

    print("Getting item from list")
    print("List length:", len(items))
    return items[2]


def main():
    numbers = [10, 20, 30]
    print("Original list:", numbers)
    result = get_item(numbers)
    print("Selected item:", result)


if __name__ == "__main__":
    main()
