def add(a,b):
  """this function returns addition of two numbers"""
  result = a+b
  return result
def multiply(a,b):
  """this function returns product of two numbers"""
  result = a*b
  return result
def student_details(name,marks):
  """this function returns student details"""
  print("student name:",name)
  print("student marks:",marks)
x = add(10,20)
print("addition:",x)
y = multiply(5,2)
print("multiplication:",y)
student_details("sruchika",90)
print("doc strings")
print(add.__doc__)
print(multiply.__doc__)
print(student_details.__doc__)
