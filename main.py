import pandas as pd
import json


try:
    employees = pd.read_csv("data/employees.csv")
    departments = pd.read_csv("data/departments.csv")
except FileNotFoundError:
    print("CSV file not found.")
except Exception as e:
    print("Error:", e)

# # print(employees.head()) #first 5 rows of the employees 
# print(employees.tail())   #first 5 rows of the employees 
# print(employees.info())   
# print(employees.describe())


# print(employees.isnull().sum()) # print the number of null values in each column


employees = employees.dropna(subset=['salary']) # to delete the columns with null values in the salary column

employees['salary'] = employees['salary'].astype(int) #convert the salary column to integer type

high_salary = employees[employees['salary'] > 70000]

employees['bonus'] = employees['salary'] * 0.1  #adding a new column called bonus which is 10% of the salary

employees['bonus'] = employees['bonus'].astype(int)


merged = pd.merge(employees, departments, on='department_id') #merging the employees and departments dataframes on the department_id column


avg_sal = merged.groupby('department_name')['salary'].mean()    #the average salary of each department

total_salry = merged.groupby('department_name')['salary'].sum() # the total salary of each department

employee_count = merged.groupby(
    "department_name"
).size()    ## the number of employees in each department

sorted_data = merged.sort_values(
    by="salary",
    ascending=False
)

merged.to_csv("output/cleaned_employees.csv", index=False) #saving the merged dataframe to a csv file

summary = {
    "total_employees": len(merged),
    "average_salary": merged["salary"].mean(),
    "max_salary": int(merged["salary"].max()),
    "min_salary": int(merged["salary"].min())
}


with open("output/summary.json", "w") as file:
    json.dump(summary, file, indent=4)  #saving the summary dictionary to a json file