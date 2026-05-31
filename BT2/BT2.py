


student_name = 'NguyEn vAn a'
student_code = 'PYTHON-01'
price = 15000000
status = 'paid'

student_name =" ".join(student_name.split())
student_name = student_name.strip() 
student_name = student_name.title()

price = f'{price:,}'

status = status.upper() 

print(student_name)
print(student_code)
print(price)
print(status)