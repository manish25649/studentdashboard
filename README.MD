# Simple Student Record Management System

This is a basic command-line application written in Python for managing student records. It utilizes the **pandas** library to store and manipulate data in a persistent CSV file (`studentdata.csv`).

## Features

* **Add Student Records:** Enter new student data (ID, name, gender, DOB, marks, attendance) and save it.
* **Remove Student Record:** Delete a student's record based on their Roll Number (ID).
* **View Data:** Display all current student records in a table format.
* **Search Record:** Find and display a specific student's record using their Roll Number (ID).
* **Calculate Averages:** Compute and display the average marks and average attendance across all students.
* **Persistent Storage:** Data is saved to a CSV file (`studentdata.csv`) and loaded upon startup.

---

## Installation and Setup

### Prerequisites

You need to have **Python 3** installed on your system.

The application requires the **pandas** library. You can install it using pip:

```
pip install pandas
```

### Running the Script

1.  Save the code as a Python file (e.g., `student_manager.py`).
2.  Run the script from your terminal:



```
python student_manager.py
```

-----

## Usage

Once the script is running, you will be presented with a menu of options:

```
1.Enter Records For Students
2.Remove Record for Student
3.View The Data
4.Search Record
5.Calculate Average
6.Quit
enter choice(1/2/3/4/5/6): 
```

### 1\. Enter Records For Students

Choose option `1` to add new student records. The program will first ask for the **number of students** you wish to enter, and then prompt for the following details for each student:

  * **Roll Number (ID)**
  * **Name** (Stored in lowercase)
  * **Gender** (m/f - Stored in lowercase)
  * **Date of Birth** (DD/MM/YYYY)
  * **Marks** (out of 100)
  * **Attendance** (in %)

### 2\. Remove Record for Student

Choose option `2` and enter the **Roll Number (ID)** of the student you wish to remove. The record will be permanently deleted from the `studentdata.csv` file.

### 3\. View The Data

Choose option `3` to display the entire dataset of student records.

### 4\. Search Record

Choose option `4` and enter the **Roll Number (ID)** of the student you want to find. The matching record will be displayed.

### 5\. Calculate Average

Choose option `5` to display the **Average Marks** and **Average Attendance** for all recorded students.

