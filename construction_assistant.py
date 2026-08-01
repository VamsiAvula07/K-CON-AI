 
def welcome():
    print("Welcome to K-CON AI")
    print()

def get_project():
    project = input("Enter Project Name: ")
    return project

def goodbye():
    print()
    print("Thank you for using K-CON AI")

welcome()

project = get_project()

print()

print("Current Project:", project)

goodbye()