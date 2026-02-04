#Temperature conversion
def convert_temp(temp, unit):
  """This function converts temperature from celsius to fahrenheit"""
  if unit=='C':
    return temp * 9/5 + 32 #Celcius to fahrenheit
  elif unit=='F':
    return (temp-32)*5/9  #Fahrenhiet to Celcius
  else:
    return None

print(convert_temp(100, 'C'))
print(convert_temp(212, 'F'))

#Password Strength Checker
def is_strong_password(Password):
  if len(Password)<8:
    return False
  if not any(char.isdigit() for char in Password):
    return False
  if not any(char.isupper() for char in Password):
    return False
  if not any(char.islower() for char in Password):
    return False
  if not any(char in "!@#$%^&*()_+-=[]{}|;':\",./<>?" for char in Password):
    return False
  return True

print(is_strong_password("Ameen@123"))
print(is_strong_password("Ameen123"))
