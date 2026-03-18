names = ["Trupti", "Rahul", "Sneha"]
message = "Hello {name},\nWelcome to our program.\n"
for name in names:
    print(message.replace("{name}", name))
    print()