# Python Programming Practical Record

**Name:** Sonam Chauhan  
**ERP ID / Roll Number:** RU-25-11444  
**Subject:** Python Programming

> Each practical below has its complete source code in the corresponding `Unit_X` folder. Run the program to view the complete output. The examples below are illustrative sample runs.

---

## Unit 1: Python Fundamentals, Strings & Tuples

### Practical 1.1 – Menu-Driven Number Theory & Pattern Suite
**Aim:** To create a menu-driven Python program using loops, conditional statements, type casting, operators and jump statements to perform prime checking, prime factorization, Armstrong and palindrome checking, GCD/LCM calculation and numeric pattern printing.

**Theory:** A menu-driven program allows users to select an operation. Loops repeat instructions, conditional statements make decisions, and `break`, `continue` and `pass` control program flow. Prime factorization expresses a number as a product of prime numbers.

**Concepts used:** `while`, `for`, nested loops, `if-elif-else`, type casting, operators, `math.gcd()`, `break`, `continue`, `pass`.

**Sample run:**
```text
Enter your choice: 1
Enter a positive integer: 12
Prime number: No
Prime factors: [2, 2, 3]
```

**Result:** The program performs the selected number-theory operation and prints the required pattern when selected.

### Practical 1.2 – Text Forensics & Password Policy Auditor
**Aim:** To analyze a paragraph using string methods and slicing, and evaluate a candidate password using five security rules.

**Theory:** Python strings provide methods to inspect characters and split text into words. Slicing can reverse strings and create masked previews. A password score is calculated by counting the security rules satisfied.

**Concepts used:** String slicing, `split()`, `isupper()`, `islower()`, `isdigit()`, palindrome checking, list comprehension and conditional statements.

**Sample run:**
```text
Enter a candidate password: Python@1234
Length at least 10: Passed
Mixed uppercase and lowercase: Passed
Contains a digit: Passed
Contains a symbol: Passed
Contains no spaces: Passed
Password strength score: 5/5
Strength: Strong
```

**Result:** The program generates a text-analysis report and a password-strength score out of five.

---

## Unit 2: Python Collections, Modules & Functions

### Practical 2.2 – Functional Data Pipeline & Recursive Toolkit
**Aim:** To implement recursive functions and demonstrate function arguments, scope, lambda expressions, `filter()` and `map()` through a menu-driven program.

**Theory:** Recursion occurs when a function calls itself and must contain a base condition. Lambda creates a small anonymous function. `filter()` selects values that satisfy a condition, while `map()` transforms values.

**Concepts used:** Recursion, Fibonacci series, factorial, recursive list sum, recursive binary search, default and keyword arguments, global scope, lambda, `filter()` and `map()`.

**Sample run:**
```text
Enter choice: 5
Enter numbers separated by spaces: -2 3 4 6 7
Non-negative values: [3.0, 4.0, 6.0, 7.0]
Even values: [4.0, 6.0]
Values after 10% discount: [3.6, 5.4]
Squares of even values: [16.0, 36.0]
```

**Result:** The program demonstrates recursive calculations and a functional data-transformation pipeline.

### Practical 2.3 – Fault-Tolerant Scientific Calculator & Logger
**Aim:** To develop a scientific calculator using the `math` module and exception handling, while maintaining a history of valid calculations.

**Theory:** Exception handling prevents abnormal program termination. The `try` block contains risky operations, `except` handles errors, `else` runs after successful execution, and `finally` runs whether an error occurs or not.

**Concepts used:** Functions, `math` module, `try-except-else-finally`, `ValueError`, `ZeroDivisionError`, `OverflowError`, custom exception and list of dictionaries.

**Sample run:**
```text
Enter operation: sqrt
Enter first value: 25
Result: 5.0
Audit status: Calculation attempt completed.
```

**Result:** The calculator performs scientific operations, handles invalid calculations and displays valid calculation history.

---

## Unit 3: Object-Oriented Programming in Python

### Practical 3.1 – Multi-Account Banking Application
**Aim:** To create a banking application using a `BankAccount` class with encapsulation, class variables, instance methods, class methods and static methods.

**Theory:** A class is a blueprint for objects. Encapsulation combines data and methods and restricts direct access to private data. Class variables are shared by objects. A class method works with class-level data, while a static method provides a utility operation.

**Concepts used:** Classes, objects, constructors, private and protected attributes, deposit, withdrawal, transfer, `@classmethod`, `@staticmethod` and transaction history.

**Sample run:**
```text
Enter choice: 1
Enter 6-12 digit account number: 123456
Enter account holder name: Aman
Enter opening balance: 5000
Account created successfully.
```

**Result:** The application creates and manages multiple accounts and protects account balances from overdrafts.

### Practical 3.2 – University Employee & Payroll System
**Aim:** To implement inheritance and polymorphism using a base `Employee` class and three derived employee classes.

**Theory:** Inheritance allows a derived class to reuse properties and methods of a base class. Method overriding provides a specialized implementation in a child class. Polymorphism allows the same method name to behave differently for different objects.

**Concepts used:** Base class, subclasses, constructor, `super()`, method overriding, polymorphism, list of objects and salary calculation.

**Sample output:**
```text
===== MONTHLY PAYROLL REPORT =====
ID: E101, Name: Aarav, Department: IT
Monthly salary: Rs. 41000.00

ID: E102, Name: Riya, Department: Library
Monthly salary: Rs. 12000.00

ID: E103, Name: Kabir, Department: HR
Monthly salary: Rs. 9000.00

Total monthly expenditure: Rs. 62000.00
```

**Result:** The program calculates monthly salaries for full-time employees, part-time employees and interns using polymorphism.

---

## Unit 4: File Handling & Introduction to NumPy

### Practical 4.1 – Multi-File Log Analyzer & Report Generator
**Aim:** To create and analyze a server log file, count lines, words, characters and severity levels, find frequent words, and save a report and audit log.

**Theory:** File handling allows a program to store and retrieve information. The `with` statement automatically closes a file. Write mode creates or overwrites a file, read mode reads data, and append mode adds new data.

**Concepts used:** `open()`, `with`, read/write/append modes, file objects, `Counter`, string operations and `datetime`.

**Files generated:** `server.log`, `report.txt`, `audit.txt`.

**Sample report:**
```text
SERVER LOG ANALYSIS REPORT
==========================
Total lines: 20
Severity counts:
INFO: 12
WARNING: 4
ERROR: 4
```

**Result:** The program analyzes the log file and creates a formatted report and timestamped audit file.

### Practical 4.3 – NumPy Numerical Weather/Sales Matrix Analyzer
**Aim:** To create and analyze a NumPy array representing 30 days of data for four stores/cities using reshaping, indexing, statistics, boolean indexing and broadcasting.

**Theory:** NumPy provides efficient numerical arrays. Reshaping changes an array's dimensions without changing its data. Broadcasting performs operations between compatible array shapes. Boolean indexing selects values based on conditions.

**Concepts used:** `array`, `reshape()`, `sum()`, `mean()`, `std()`, `argmax()`, slicing, boolean indexing, percentile, broadcasting and median replacement.

**Files generated:** `sales_matrix.csv`.

**Sample output:**
```text
Matrix shape: (30, 4)
Weekly view shape: (3, 10, 4)
90th percentile threshold: (calculated by program)
Saved matrix to sales_matrix.csv
```

**Result:** The program calculates matrix statistics, identifies high values, calculates percentage shares and saves the matrix as a CSV file.

---

## Unit 5: Data Manipulation & Visualization using Pandas & Matplotlib

### Practical 5.1 – End-to-End Sales Data Cleaning & Aggregation
**Aim:** To create a Pandas DataFrame, remove duplicate rows, handle missing values, calculate total sales and generate grouped summaries.

**Theory:** Pandas is a Python library for data manipulation. A DataFrame stores tabular data. Missing values can be filled using median or mode. `groupby()` groups rows for summary calculations, while `describe()` provides descriptive statistics.

**Concepts used:** Series, DataFrame, `drop_duplicates()`, `fillna()`, median, mode, Series arithmetic, `loc`, `iloc`, `groupby()`, `agg()` and `describe()`.

**Files generated:** `sales_data.csv`, `cleaned_sales.csv`.

**Sample output:**
```text
===== REGION SUMMARY =====
        sum       mean  count
Region
East      ...        ...      ...
North     ...        ...      ...
South     ...        ...      ...
West      ...        ...      ...
```

**Result:** The program cleans sales data, calculates total sales and displays regional and category-wise summaries.

### Practical 5.2 – Multi-Chart Student Performance Report
**Aim:** To analyze marks of 20 students in five subjects using Pandas and create a bar chart, pie chart and histogram using Matplotlib.

**Theory:** Matplotlib is a visualization library. A bar chart compares categories, a pie chart displays proportions, and a histogram shows the distribution of numerical data. Pandas can calculate totals, percentages and grades.

**Concepts used:** DataFrame, subject averages, total marks, percentage, grade categories, `plt.subplots()`, bar chart, pie chart, histogram, legends, grid, titles and saving figures.

**Files generated:** `student_performance.csv`, `subject_average_bar.png`, `grade_distribution_pie.png`, `percentage_histogram.png`.

**Result:** The program generates a student performance report and saves three high-resolution charts.

### Additional Practical 5.3 – Executive Business Analytics Dashboard (included as extra work)
**Aim:** To analyze a 12-month business dataset and display revenue, expenses, profit, advertising spend, category-wise sales and order-value distribution in one 2 × 2 dashboard.

**Theory:** Matplotlib provides an object-oriented plotting interface through `fig, axes = plt.subplots()`. Multiple axes can be arranged in one figure to compare different aspects of a dataset. Pandas is used to organize the monthly business data, while NumPy generates a reproducible sample of order values.

**Concepts used:** Pandas DataFrame, CSV export, NumPy random number generation, `plt.subplots()`, line plot, scatter plot, bar chart, histogram, legends, grid, axis formatting, `tight_layout()` and high-resolution `savefig()`.

**Files generated:** `business_data.csv`, `dashboard.png`.

**Sample output:**
```text
BUSINESS ANALYTICS DASHBOARD CREATED
Months analyzed: 12
Total revenue: ₹6,306,000.00
Total expenses: ₹4,099,000.00
Total profit: ₹2,207,000.00
Average advertising spend: ₹39,250.00
Saved dataset: business_data.csv
Saved dashboard: dashboard.png
```

**Result:** The program creates a single dashboard containing all four required plots and saves the business dataset and chart image in the Unit_5 folder. This is included as extra work; the two selected Unit 5 questions for the 10-mark assignment remain Q5.1 and Q5.2.

---

## Overall Conclusion

The ten selected practical programs cover the required topics from the five units of the Python Programming syllabus. An additional Unit 5 practical (Q5.3) is also included beyond the two required Unit 5 selections. The programs demonstrate Python fundamentals, functions, recursion, object-oriented programming, file handling, NumPy, Pandas and Matplotlib.
