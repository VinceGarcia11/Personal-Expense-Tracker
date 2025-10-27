# Vince Garcia
# 4 March 2025
# Personal Expense Tracker
# Version 1

#imports
import math
import csv

#Main driving function
def main():
    #Loading a sheet
    SavedSheet = "Expenses.csv"
    #resetting to zero 
    expenseBook = [] #Declare an empty list
    #loading the sheet and adding it in
    load_expenses(SavedSheet,expenseBook)
    #display a menu
    DisplayMenu();
    #Boolean Flag
    running = True;
    while running:
        select = input("Select an Option:\t")
        #Match statement, similar to switch in C++/Java
        match select:
            case "Add Expense" | "1":
                storeexpense(expenseBook)
            case "View Expenses" | "2":
                view_expenditures(expenseBook)
            case "Track Budget" | "3":
                track_budget(expenseBook)
            case "Save Expenses" | "4":
                save_expenses(expenseBook)
            case "Exit" | "exit" | "5":
                save_expenses(expenseBook)
                running = False #exit the loop

#Display a Menu
def DisplayMenu():
    print("Hello, welcome to your Personal Expense Tracker.\n",
          "Please choose from the following options:\n",
          "[1]: Add Expense\n",
          "[2]: View Expenses\n",
          "[3]: Track Budget\n",
          "[4]: Save Expenses\n",
          "[5]: Save and Exit\n")
#Function to display all the expenses
def view_expenditures(expenseBook):
    #Looping through each element
    for expense in expenseBook:
        print(f"Checking expenditure: {expense}")
        for key,value in expense.items():
            if not value: #if the element is empty
                print(f" = {key} is empty. Please fix it now:\n")
                key = input();
            else:
                print(f" - {key} has a value: {value}\n")
        #printing each expense
      
        
def track_budget(expenseBook):
    MonthlyExpense = 0.00;
    MonthlyBudget = round(float(input("What is your monthly budget?\n")),2)
    # Loop through the list of dictionaries
    for expense in expenseBook:
        MonthlyExpense += expense["Amount"];  # Add the value of each amount to MonthlyExpense
    difference = round(float(MonthlyBudget - MonthlyExpense),2);
    MonthlyExpense = round(MonthlyExpense,0)
    if MonthlyExpense > MonthlyBudget:
        print("Warning: You have exceeded your monthly budget.")
    else: 
        print("You are within Budget.\n",
                f"Total Monthly Expense: ${MonthlyExpense}\n",
             f"Budget: ${MonthlyBudget}\n",
             f"Remaining Budget: ${difference}\n")
# Function to load data from the CSV file into a list of dictionaries
def load_expenses(SavedSheet, expenseBook):
    try:
        with open(SavedSheet, mode="r", newline="") as file:
            reader = csv.DictReader(file)  # Read the file as dictionaries
            for row in reader:
                row["Amount"] = round(float(row["Amount"]),2)  # Convert cost to a currency amount
                expenseBook.append(row)  # Append to list
        print("Loaded expenses from file.")
    except FileNotFoundError:
        print("No existing file found, starting with an empty list.")
    return expenseBook
#Save Expenses to a CSV file
def save_expenses(expenseBook):
    ExpenseSheet = "Expenses.csv";

    # Open the file for writing
    with open(ExpenseSheet, mode="w", newline="") as file:
        # Create a CSV writer object
        writer = csv.DictWriter(file, fieldnames=["Date", "Category", "Amount", "Description"])

        # Write the header 
        writer.writeheader()

        # Write each dictionary, expense as a row in the CSV file
        writer.writerows(expenseBook)

    print(f"Data has been saved to {ExpenseSheet}")
   

#Function for making a list of each expense    
def storeexpense(expenseBook):
    #Using a loop to add these dynamically...
    i = int(input("How many expenditures are you adding?\n"))
    for num in range(i):
        #getting that expense
        expense = getexpense();
        expenseBook.append(expense) #adding the latest expense
    return expenseBook
    
#Function for each expense
def getexpense():
    expense = {}
    #gets the date
    expense["Date"] = input("What is the date of this expense? (Use format: YYYY-MM-DD) \n");
    #gets the category
    expense["Category"] = input("What category does this expense fall under?\n");
    #gets the amount
    expense["Amount"] = round(float(input("What was the amount spent?")),2);
    #describe the expense
    expense["Description"] = input("Briefly describe this expense");
    #Combine the attributes of each inidividual expense
    return expense;
main()