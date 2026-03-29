import os

def create_file(fileName):
    try:
        with open(fileName, 'x') as f:
            print(f"{fileName} has been created successfully...")
    except FileExistsError:
        print(f"{fileName} already exists!")
    except Exception as E:
        print("Error Occurred")


def view_all_files():
    files = os.listdir()
    if not files:
        print("Files not found in directory")
    else:
        print("Files found")
        for file in files:
            print(file)

def delete_file(fileName):
    try:
        os.remove(fileName)
        print(f"{fileName} removed successfully...")
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print("Error Occurred!")

def read_file(fileName):
    try:
        with open(fileName, 'r') as f:
            readFile = f.read()
            print(f"{fileName} data: \n{readFile}")
            f.close()
    except FileNotFoundError:
        print(f"{fileName} not found!")
    except Exception as E:
        print("Error Occurred...")

def edit_file(fileName):
    try:
        with open(fileName, 'a') as f:
            editFile = input(f"Add content you would like to add in {fileName}: ")
            f.write(editFile + "\n")
            print(f"Content added in {fileName} successfully.")
    except FileNotFoundError:
        print(f"{fileName} not exist!")

    except Exception as E:
        print("Error Occurred...")


        
def main():
    print("Welcome to the File Management App")
    while True:
        print(f"1: Create File")
        print(f"2: View all Files")
        print(f"3: Delete File")
        print(f"4: Read File")
        print(f"5: Edit File")
        print(f"6: Quit")

        userChoice = int(input("Please enter the option from the above mentioned: "))
        if(userChoice == 1):
            create_file(input("Enter the File Name you want to create: "))
        elif(userChoice == 2):
            view_all_files()
        elif(userChoice == 3):
            delete_file(input("Enter the File Name you want to delete: "))
        elif(userChoice == 4):
            read_file(input("Enter the File Name you want to read: "))
        elif(userChoice == 5):
            edit_file(input("Enter the File Name you want to edit: "))
        else:
            print("File management closing...")
            print("Closed")
            break

main()








