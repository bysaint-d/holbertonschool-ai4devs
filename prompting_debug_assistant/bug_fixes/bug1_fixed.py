#!/usr/bin/python3

def greet_user(name):
    message = "Hello, " + name
    print(message)
    return message


def main():
    user = "Alex"
    print("Starting program")
    greet_user(user)


if __name__ == "__main__":
    main()
