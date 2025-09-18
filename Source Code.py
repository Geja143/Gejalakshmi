import os
def create_file():
    filename = input("Enter file name to create: ")
    with open(filename, 'w') as file:
        content = input("Enter content to write in the file: ")
        file.write(content)
    print("File created successfully.")
def insert_data():
    filename = input("Enter file name to insert data: ")
    if os.path.exists(filename):
        with open(filename, 'a') as file:
            content = input("Enter content to insert: ")
            file.write("\n" + content)
        print("Data inserted successfully.")
    else:
        print("File not found.")
def replace_data():
    filename = input("Enter file name to replace data: ")
    if os.path.exists(filename):
        with open(filename, 'w') as file:
            content = input("Enter new content: ")
            file.write(content)
        print("File content replaced.")
    else:
        print("File not found.")
def read_file():
    filename = input("Enter file name to read: ")
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            print("\nFile content:\n")
            print(file.read())
    else:
        print("File not found.")
def rename_file():
    old = input("Enter current file name: ")
    new = input("Enter new file name: ")
    if os.path.exists(old):
        os.rename(old, new)
        print("File renamed.")
    else:
        print("File not found.")
def delete_file():
    filename = input("Enter file name to delete: ")
    if os.path.exists(filename):
        os.remove(filename)
        print("File deleted.")
    else:
        print("File not found.")

while True:
    print("\n1. Create\n2. Insert\n3. Replace\n4. Read\n5. Rename\n6. Delete\n7. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        create_file()
    elif choice == '2':
        insert_data()
    elif choice == '3':
        replace_data()
    elif choice == '4':
        read_file()
    elif choice == '5':
        rename_file()
    elif choice == '6':
        delete_file()
    elif choice == '7':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Try again.")