'''# 🐍 10 Essential Python Rules Every Beginner Should Know

Python is beginner-friendly, but there are some important rules every programmer should understand before moving towards advanced programming.

Here are 10 fundamental Python rules with simple examples.

---

## 1. Python is Case-Sensitive

Python treats uppercase and lowercase letters differently.

**Example:**

```python'''

name = "Hamza"
Name = "Ali"

print(name)  # Hamza
print(Name)  # Ali


# **Remember:** `name` and `Name` are two different variables.



'''## 2. Indentation is Important'''

# Python uses indentation to define blocks of code. Usually, 4 spaces are recommended.

# **Correct Example:**


if 10 > 5:
    print("10 is greater than 5")


'''**Incorrect Example:**'''


if 10 > 5:
 print("Hello")

# **Remember:** Incorrect indentation can cause an `IndentationError`.


'''3. Variable Names Cannot Start With Numbers'''

# Variable names can contain letters, numbers and underscores, but cannot begin with a number.

# **Correct Examples:**

name = "Hamza"
age1 = 20
student = "Ali"
'''
**Incorrect Example:'''


name = "Hamza"


# Remember:** Always start variable names with a letter or underscore.
## 4. Use Underscores Instead of Spaces in Variable Names

'''Python does not allow spaces inside variable names.'''

student_name = "Hamza"
total_marks = 95

'''**Incorrect Example:**'''


student_name = "Hamza"


'''**Remember:** Use snake_case for readable variable names.'''
## 5. Strings Must Be Written Inside Quotes

# Strings represent text in Python. You can use single or double quotation marks.

# **Example:**

name = "Hamza"
city = 'Sargodha'

print(name)
print(city)


'''**Remember:** Both single and double quotes are valid for strings.'''

## 6. Comments Start With #

# Comments help programmers understand their code. Python ignores comments during execution.

# **Example:**
# This is my first Python comment

name = "Hamza"

print(name)

'''**Remember:** Use comments to explain important parts of your code.
'''

## 7. Use a Colon (:) After Block Statements

# Python requires a colon after statements that introduce a code block.

# Common examples include `if`, `else`, `for`, `while`, `def` and `class`.

# **Example:**

# python
age = 20

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")


'''**Remember:** Missing colons can cause a `SyntaxError`.'''


## 8. Understand the Difference Between = and ==

# These two operators have different purposes.

# - `=` assigns a value.
# - `==` compares two values.

#Example:
age = 20

if age == 20:
    print("Age is 20")
#*Remember:** Never confuse assignment with comparison.
## 9. Python Keywords Cannot Be Used as Variable Names

#Python has reserved keywords that have special meanings.
#Examples: `if`, `else`, `for`, `while`, `class`, `def`, `return`, `True`, `False` and `None`.

#**Incorrect Example:**


#if = 10 

#Correct Example:


my_if = 10

print(my_if)
#Remember:** Avoid using reserved keywords as variable names.
## 10. Python Uses Different Types of Brackets

#Python uses three main types of brackets for different purposes.

# | Bracket | Purpose | Example |
# |---|---|---|
# | `()` | Functions and tuples | `print("Hello")` |
# | `[]` | Lists and indexing | `numbers = [1, 2, 3]` |
# | `{}` | Dictionaries and sets | `student = {"name": "Hamza"}` |

#Example:**

# List
numbers = [10, 20, 30]

# Tuple
coordinates = (10, 20)

# Dictionary
student = {"name": "Hamza", "age": 20}

print(numbers)
print(coordinates)
print(student)
#*Remember:** Understand where and when to use each type of bracket.
##  Final Advice

#Learning these basic rules will help you write cleaner Python code and avoid common programming errors.

#Practice every example yourself instead of just reading the code.**
#Keep Learning. Keep Coding. Keep Growing! 
#Author:** Hamza Akram  
#Repository:** For Beginner to Advance  
#Language:** Python