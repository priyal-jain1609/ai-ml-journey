# AI/ML Journey

Journey Started: 24 Dec 2026

# Day1

- Python, Git and VS code verified 
- GitHub repo created
- Python Question
- OOPS class &object questions
- First python file created and run

# Day2 Pandas

- Read CSV with pd.read_csv, explored with head, info, describe
- Boolean filtering: salary > 70000, city == Pune
- Cleaned missing values with fillna and median
- Groupby department average salary, sort_values
- Saved cleaned data to employees_clean.csv

- Created SQLite database with employees and departments tables
- SELECT, WHERE, ORDER BY, GROUP BY
- INNER JOIN vs LEFT JOIN
- HAVING to filter after grouping
- Subquery to find highest salary


Git Branching and Linux Basics

- Created feature branch, pushed, raised Pull Request, merged into main
- Linux commands in Git Bash: pwd, ls, ls -la, mkdir, cd, touch, echo, cat


### Git commands used
- git status - check current branch and uncommitted changes
- git branch - list all branches (* marks current branch)
- git checkout -b feature/day6-linux-notes - create a new branch and switch to it
- git branch -m feature/day6-linux-notes - rename current branch
- git add . - stage all changed files for commit
- git commit -m "message" - save staged changes with a message
- git push -u origin feature/day6-linux-notes - push new branch to GitHub first time
- git push - push commits to GitHub (after first push)
- git checkout main - switch back to main branch
- git pull - download latest changes from GitHub
- git branch -d feature/day6-linux-notes - delete merged local branch

### Pull Request workflow
- Create branch -> commit -> push branch -> create Pull Request on GitHub
- Merge Pull Request into main -> delete branch on GitHub
- Locally: checkout main -> pull -> delete local branch

### Linux commands used (Git Bash)
- pwd - print working directory (where am I)
- ls - list files in current folder
- ls -la - list all files including hidden, with details
- mkdir day6-practice - create a new folder
- cd day6-practice - go inside a folder
- cd .. - go one folder up
- touch notes.txt - create an empty file
- echo "text" > notes.txt - write text into a file
- cat notes.txt - display file content

Revision
- Rebuilt OOP Employee class, pandas fillna + groupby, SQL JOIN query from memory
- All outputs correct without looking at old files

# Day 3
Modules, venv, pip, requirements.txt
- Created virtual environment: python -m venv .venv
- Activated it: .\.venv\Scripts\Activate.ps1
- Installed libraries inside venv: pip install pandas requests
- Saved exact versions: pip freeze > requirements.txt
- Recreate setup anywhere: pip install -r requirements.txt
- Module: helpers.py functions imported in Day8_modules.py using from helpers import ...
- Added .venv/ and __pycache__/ to .gitignore


Files, JSON, requests, exceptions, logging
- Called REST API using requests.get(url, timeout=10)
- Status code 200 means success, 404 means not found
- response.json() converts JSON into Python list/dictionary
- Extracted nested fields: user["address"]["city"]
- Saved data to users.csv using pandas and users.json using json.dump
- Used try/except to handle API errors without crashing
- Used logging for INFO and ERROR messages with time

NumPy and pandas deeper
- NumPy array: `np.array([...])`, shape, mean, max, min
- Vectorisation: `salaries + 5000` applies to all values without loop
- Boolean filtering: `salaries[salaries > 70000]`
- 2D array shape (3, 3): rows are people, columns are features
- `data[:, 1]` selects all rows, salary column
- pandas merge is like SQL JOIN: `pd.merge(employees, departments, on="dept_id", how="left")`
- `apply` with `lambda` creates new column using a rule

SQL deeper
- Subquery: query inside query, e.g. salary greater than average salary
- CTE: WITH dept_avg AS (...) creates named temporary result, makes long SQL readable
- Window function: RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) ranks employees inside department
- GROUP BY combines rows, window function keeps all rows and adds rank column

# Day4

SQL indexes, keys, normalisation
- Primary key: unique ID for each row, e.g. emp_id
- Foreign key: column connecting to another table, e.g. dept_id
- Index: shortcut to directly find required rows without checking every row
- Normalisation: split data into proper tables to avoid repeated data
- EXPLAIN QUERY PLAN shows SEARCH USING INDEX

# Project API DATA PIPELINE

# day 5

Python deeper
- Removed duplicates with dict.fromkeys and set
- Cleaned text with strip, lower, replace and split
- Counted words with dictionary and get
- Sorted dictionary by value using items and lambda

Functions deeper
- *args takes many values as a tuple
- **kwargs takes name=value pairs as a dictionary
- lambda is a small one-line function
- map applies same work to every item
- filter keeps items where condition is True
- List comprehension makes a list in one line

OOP inheritance and polymorphism
- Inheritance: child class takes parent class code
- super()._init_ calls parent constructor
- Polymorphism: same method name, different work in different class
- Method overriding: child changes parent method
- _init_ has double underscore on both sides

pandas pivot and datetime
- pivot_table: index rows, columns columns, values average/sum
- fill_value=0 fills empty boxes with 0
- pd.to_datetime converts text date to real date
- .dt.year and .dt.month take year and month from date

SQL practice
- GROUP BY city with COUNT and AVG salary
- Highest salary per department using JOIN and subquery
- LEFT JOIN keeps all rows of left table
- COALESCE changes None to 0

Git and Linux revision
- Branch, commit, push, Pull Request, merge
- Linux: pwd, ls, ls -la, mkdir, cd, echo, cat

-----------------------------------------------------------------------------------------------
ML basics
- Feature X is input, label y is answer to predict
- Regression predicts number, classification predicts category
- model.fit learns from old data, model.predict gives prediction on new data
- First model: LinearRegression, study hours to marks

Train test split
- Train data: model learns from it
- Test data: unseen data to check model
- test_size=0.2 means 20 percent test data
- random_state makes split same every run

Regression metrics
- MAE: average error, smaller is better
- RMSE: error with more penalty for big errors, smaller is better
- R2: how much pattern model understood, close to 1 is better

Classification
- Classification predicts category, regression predicts number
- LogisticRegression is a classification model
- Accuracy: how many predictions are correct

Precision and recall
- Precision: predicted 1 me se sach me kitne 1 the
- Recall: sach me 1 walo me se model ne kitne pakde
- Confusion matrix shows all types of mistakes
- Churn me recall zyada important hai

# Day 6

Data cleaning for ML
- isnull().sum() counts missing values
- Number missing fill with median, text missing fill with mode
- get_dummies one-hot encoding: text to 0/1 columns
- drop_first=True makes one less column than categories

Scaling
- Scaling brings all columns to similar range
- StandardScaler: values around average, negative means below average
- MinMaxScaler: values between 0 and 1
- fit_transform: learn first, then change values

Decision Tree
- Decision Tree splits data by questions, class at the end
- Tree learns questions from data, hours <= 4.5
- max_depth stops tree from becoming too deep
- export_text shows tree questions in text

Random Forest
- Many decision trees vote, majority answer is final
- Each tree sees slightly different data
- n_estimators=100 means 100 trees
- feature_importances_ shows which column matters more

Overfitting
- Overfitting: model memorizes train data, weak on new data
- Sign: train accuracy high, test accuracy low
- Deep tree overfits more, max_depth controls it
- Always check model on test data


Data Leakage
- Data leakage: answer information available to model during training
- Sign: test accuracy unrealistically high
- Never keep answer column in input
- Split first, fit scaler only on train data

Model Tuning
- Hyperparameter: setting given before training, like max_depth
- GridSearchCV tries all settings and picks the best
- cv=5: cross-validation, check each setting 5 times
- Tune on train data, test data used once at the end

Statistics Basics
- Mean: average, outliers pull it
- Median: middle value, stable with outliers
- Outlier: value very different from others
- Standard deviation: how spread out values are
- Correlation: 1 strong together, 0 no relation, -1 opposite