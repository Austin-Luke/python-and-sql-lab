import psycopg2
connection = psycopg2.connect(
    database="albmac"
)

cursor = connection.cursor()


# _____________________________________________________________________________________
# Employee CRUD

def create_employee(em_id, name, age, co_id):
# pass these identifying parameters to each new employee created below

    cursor.execute(
        "INSERT INTO employees (em_id, name, age, co_id) VALUES (%s, %s, %s, %s)", (em_id, name, age, co_id)
    )
    
    connection.commit()
    print(f"{name} is an employee newly added to the CRM Tool.")
    # place new employee information into the database
    # display this action to the user

def read_employees():

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    print ("Employees currently enrolled in the CRM Tool:")

    for employee in employees:
        print(f"{employee[1]}, aged {employee[2]}, is assigned to ID: {employee[0]}")
        print(f"{employee[1]} is currently working at {employee[3]}.")
    # loop through and display every employee currently stored in the database to the user

def update_employee(em_id, new_name, new_age, new_co_id):

    cursor.execute(
        "UPDATE employees SET name = %s, age = %s, co_id = %s WHERE em_id = %s",
        (new_name, new_age, new_co_id, em_id)
    )

    connection.commit()
    print(f"Employee {em_id} has now been updated to reflect the following changes: ")
    print(f"{new_name}, aged {new_age}, now works at {new_co_id}.")
    # making use of temporary variables to store new info from the user

def delete_employee(em_id):

    cursor.execute("DELETE FROM employees WHERE em_id = %s", (em_id))

    connection.commit()
    print(f"Employee ID {em_id} has been removed from the CRM Tool.")
    # using an employee's ID as an identifier in order to remove them from the CRM Tool


# _____________________________________________________________________________________
# Company CRUD

def create_company(name, address, co_id):

    cursor.execute(
        "INSERT INTO companies (name, address, co_id) VALUES (%s, %s, %s)", (name, address, co_id)
    )

    connection.commit()
    print(f"{name} is a company now recognized by the CRM Tool.")

def read_companies():

    cursor.execute("SELECT * FROM companies")
    companies = cursor.fetchall()

    print("Companies:")
    for company in companies:
        print(f"{company[0]}, with ID: {company[2]}, is located at {company[1]}.")

def update_company(new_name, new_address, co_id):

    cursor.execute(
        "UPDATE companies SET name = %s, address = %s WHERE co_id = %s", 
        (new_name, new_address, co_id)
    )

    connection.commit()

    print(f"Company {co_id} has now been updated to reflect the following changes: ")
    print(f"{new_name}, is now located at {new_address}.")

def delete_company(co_id):

    cursor.execute("DELETE FROM companies WHERE co_id = %s", (co_id))

    connection.commit()

    print(f"Company ID {co_id} has been removed from the CRM Tool.")


# _____________________________________________________________________________________
# CRM Employee Manager

# CRUD terminal-based input gathering/evaluation
def employee_manager():

    print("1. Create a new employee")
    print("2. View a list of existing employees")
    print("3. Update an existing employee")
    print("4. Delete an existing employee")
    print("5. Return to the Main Menu")

    choice = input("Please select a menu option to continue: ")

    if choice == '1':

        name = input("Who shall we employ today?: ")
        age = input("What is their age?: ")
        co_id = input("Enter the ID of the company they will work at: ")

        create_employee(name, age, co_id)
        main_menu()

    elif choice == '2':

        read_employees()
        main_menu()

    elif choice == '3':

        em_id = input("Please enter the ID of the employee you wish to update: ")
        new_name = input("What is the new name of this employee?: ")
        new_age = input("What is the new age of this employee?: ")
        new_co_id = input("Where will this employee work? (ID): ")

        update_employee(em_id, new_name, new_age, new_co_id)
        employee_manager()

    elif choice == '4':

        em_id = input("Which employee would you like to remove from the CRM Tool? (ID): ")
        delete_employee(em_id)
        employee_manager()

    elif choice == '5':

        main_menu()

    else:

        print("You have selected an invalid option. Please choose a number between 1 and 5.")
        employee_manager()


# _____________________________________________________________________________________
# CRM Company Manager

def company_manager():

    print("1. Recognize a new Company")
    print("2. View a list of currently recognized companies")
    print("3. Update an existing company")
    print("4. Delete an existing company")
    print("5. Return to the Main Menu")

    choice = input("Please select a menu option to continue: ")

    if choice == '1':

        name = input("Enter a new company to recognize: ")
        address = input("Where is this company located? (street address): ")

        create_company(name, address)
        main_menu()

    elif choice == '2':

        read_companies()
        main_menu()

    elif choice == '3':

        co_id = input("Please enter the ID of the company you wish to update: ")
        new_name = input("Enter a new company name here: ")
        new_address = input("Enter the company's new address here: ")

        update_company(co_id, new_name, new_address)
        main_menu()

    elif choice == '4':

        company_id = input("Enter the ID of the company you wish to remove from the CRM here: ")

        delete_company(company_id)
        main_menu()

    elif choice == '5':

        main_menu()

    else:

        print("You have selected an invalid option. Please choose a number between 1 and 5.")
        main_menu()

# _____________________________________________________________________________________
# CRM Main Menu

def main_menu():

    print("Welcome to the CRM Tool!")
    print("1. Manage Employees")
    print("2. Manage Companies")
    print("3. Exit the CRM Tool.")

    user_selection = input("Please choose a number: ")

    if user_selection == '1':

        employee_manager()

    elif user_selection == '2':

        company_manager()

    elif user_selection == '3':

        print("You will now exit the CRM Tool. Goodbye!")

        connection.close()

    else: 

        print("This is not a valid option. Please select:")
        print("'1' for the Employee Manager")
        print("'2' for the Company Manager")
        print("'3' to exit the CRM Tool")
        print("Thank you!")
        
# just a few conditional statements and calling our above functions


# _____________________________________________________________________________________
# Call the main_menu() function to kickoff the user's experience

main_menu()


