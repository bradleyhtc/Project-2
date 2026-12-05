# Lost and Found Management System

## 1. Project Title

**Project Name:** Lost and Found Management System
**Course:** CNS1001 – Contemporary Programming
**Assessment:** Project 2
**Group Number:**
**Programming Language:** Python 3
**Python Version:** 3.14.5

## 2. Student Information

### Group Members

1. Bradley Hutchinson
2. John-Micheal Powell
3. Adriano Smithson
4. Shauna-Kay Yates

## 3. Problem Statement

Losing personal belongings in places such as schools, colleges, libraries, and other public areas can be frustrating. Similarly, when someone finds an item that does not belong to them, it can be difficult to identify its rightful owner. Without an organized system for recording and tracking lost and found belongings, items may remain unclaimed or become difficult to locate.

The Lost and Found Management System was developed to provide a simple and organized way to manage these situations. It allows users to report lost items, register found items, search for recorded items, view all item records, and update item statuses.

The system aims to make the process of reporting, locating, and tracking lost and found belongings more convenient and efficient.

## 4. Program Description

The Lost and Found Management System is a menu-driven Python application designed to help users manage lost and found belongings.

The program provides five main features:

1. **Report a Lost Item:** Allows users to enter information about an item they have misplaced, including its name, category, description, possible location, and date reported.

2. **Register a Found Item:** Allows users to record information about items they have found.

3. **Search for an Item:** Allows users to search for recorded items using the item name or category.

4. **View All Item Records:** Displays all recorded lost and found items and their relevant information.

5. **Update Item Status:** Allows users to change the status of an existing item, such as Lost, Found, Claimed, or Recovered.

The system uses a main menu to allow users to select the feature they wish to access. It also provides input validation to help prevent invalid entries.

## 5. Programming Concepts Used

The project uses several fundamental Python programming concepts, including:

- **Variables:** Used to store information such as item names, categories, descriptions, locations, and dates.

- **Data Types:** Strings, integers, lists, and dictionaries are used to organize and manage information.

- **Conditional Statements:** If, elif, and else statements are used to control program decisions based on user selections.

- **Loops:** While loops allow the main menu to continue running until the user chooses to exit. They also allow users to re-enter invalid information.

- **Functions:** Functions are used to organize the program into smaller sections, making the code easier to understand and maintain.

- **Lists and Dictionaries:** Lists store multiple item records, while dictionaries organize the individual details of each item.

- **Input Validation:** The program checks user input to prevent invalid selections and incorrect information.

- **Exception Handling:** Try and except statements handle certain errors, such as invalid numerical input and incorrect date entries.

- **Modules and Imports:** The project is divided into separate Python files, allowing functions to be imported and used by the main program.

## 6. How to Run the Program

### Requirements

- Python 3.14.5
- PyCharm or Visual Studio Code
- All project Python files stored in the same project folder.

### Instructions

1. Download or clone the project from the group's GitHub repository.
2. Open the project folder using PyCharm or Visual Studio Code.
3. Ensure that all supporting Python files are present.
4. Open the main project file.
5. Run the program.
6. Select an option from the main menu by entering its corresponding number.
7. Follow the instructions displayed by the program.

### Main Menu Options

1. Report a Lost Item
2. Register a Found Item
3. Search for an Item
4. View All Item Records
5. Update Item Status
6. Exit

## 7. Required Libraries

The project uses Python's built-in modules and does not require any external Python libraries.

The following standard library modules are used:

- **datetime:** Used to handle and validate dates entered when reporting lost items and registering found items.

No additional library installations are required.

## 8. Sample Inputs and Outputs

### Sample Input: Reporting a Lost Item

Item Name: Samsung Phone
Category: Electronics
Description: Black Samsung Galaxy phone with a cracked screen
Possible Location: College Library
Date Reported: 2026-12-02

### Sample Output

Lost item reported successfully!

Item ID: 1
Item Name: Samsung Phone
Status: Lost

### Sample Input: Registering a Found Item

Item Name: Black Wallet
Category: Accessories
Description: Black leather wallet
Location Found: College Cafeteria

### Sample Output

Found item recorded successfully!

### Sample Input: Updating Item Status

Item ID: 1
New Status: Recovered

### Sample Output

Status updated! Item ID 1 is now 'Recovered'.

## 9. Manual Testing and Validation

The program was manually tested to ensure that its features operated correctly.

The following tests were performed:

| Test                           | Expected Result                 | Outcome |
| ------------------------------ | ------------------------------- | ------- |
| Report a lost item             | Item recorded successfully      | Passed  |
| Register a found item          | Item recorded successfully      | Passed  |
| Search by item name            | Matching records displayed      | Passed  |
| Search by category             | Matching records displayed      | Passed  |
| Search for a non-existing item | No matching records displayed   | Passed  |
| View all item records          | All available records displayed | Passed  |
| Update item status             | Status changed successfully     | Passed  |
| Enter an invalid menu option   | Error message displayed         | Passed  |
| Enter an invalid item ID       | No item found message displayed | Passed  |
| Exit the program               | Program closes correctly        | Passed  |

The testing process confirmed that the five main features operated correctly during the testing sessions.

## 10. Challenges and Lessons Learned

During the development of the project, the group encountered several challenges.

One challenge involved integrating separate Python files created by different group members. This required ensuring that the correct file names, function names, and imports were used.

Another challenge involved correcting indentation errors and ensuring that conditional statements and loops operated as expected.

The group also learned how to use functions, lists, dictionaries, and exception handling to organize information and manage user input.

Through developing and testing the system, the group gained practical experience in Python programming, debugging, teamwork, and using GitHub to collaborate on a shared project.

## 11. AI Assistance Disclosure and References

ChatGPT was used as an educational support tool during the development of this project.

It assisted with explaining Python programming concepts, understanding code structure, identifying and correcting errors, and providing guidance during testing and integration.

The group members reviewed, implemented, tested, and modified the program as part of the development process.

**Reference:**

OpenAI. (2026). *ChatGPT* [Large language model]. [https://chatgpt.com/](https://chatgpt.com/)

## 12. Declaration of Authorship

We declare that this project represents the collaborative work of the four group members. Each member contributed to the development, testing, and completion of the Lost and Found Management System.

Any external assistance used during the project has been acknowledged in this README file.

## 13. Member Contribution Report

| Group Member        | Assigned Contribution                         |
| ------------------- | --------------------------------------------- |
| Bradley Hutchinson  | Main menu development and program integration |
| John-Micheal Powell | Report Lost Item section                      |
| Adriano Smithson    | Register Found Item and Search functionality  |
| Shauna-Kay Yates    | Update Item Status section                    |
