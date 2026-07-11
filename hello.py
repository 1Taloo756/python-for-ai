

'''
import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code) # Should print 200
'''
#print("Hello world!")
""" 
This is me

"""
"""
5+4
4*6
5/5
"""
# my_name = """
# My name is Talha 
# ur Rahman
# """
"""
print(my_name)
len(my_name)

age = 18
has_license = True
can_drive = age>=18 and has_license
list_names = ["ali", "car","bus"]
list_names.pop(0)
print(list_names)
del list_names[1]
print(list_names)
"""
# person = {
#     "name": "Alice",
#     "age": 30,
#     "city": "New York"
# }
# person["name"]

# import os
# current_dir = os.getcwd()
# print(current_dir)
# import json
# data = {"name": "Alice", "age": 30}
# json_string = json.dumps(data)

# import requests

# def get_weather(latitude, longitude):
#     response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
#     data = response.json()
#     return data['current']['temperature_2m']


# paris_temp = get_weather(48.85, 2.35)
# london_temp = get_weather(51.50, -0.12)
# tokyo_temp = get_weather(35.68, 139.69)

# print(f"Paris: {paris_temp}°C")
# print(f"London: {london_temp}°C")
# print(f"Tokyo: {tokyo_temp}°C")

# try:
#     result = 100/0
# except:
#     print("some thing wrong")

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

dog1 = Dog("tim","none")
print(dog1.name)

class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"


dev_config = APIConfig("sk-dev-key", max_tokens=50)


prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)


print(dev_config.model)       
print(prod_config.model)       
print(prod_config.max_tokens) 


class DataValidator:
    def __init__(self):
        self.errors = []
    
    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True
    
    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self):
        return self.errors

validator = DataValidator()

print(validator)
validator.validate_email(email="bad-email")
validator.validate_age(age=200)


validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())



class Animal:
    def __init__(self, name):
        self.name = name
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"


class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

my_dog = Dog("Buddy")

my_dog2 = Dog(name="Max")

print(my_dog.eat())    
print(my_dog.sleep()) 

print(my_dog.bark())  


class TextProcessor:
    def __init__(self, text):
        self.text = text
    
    def clean(self):
        self.text = self.text.strip().lower()
        return self
    
    def remove_punctuation(self):
        self.text = self.text.replace(".", "").replace(",", "")
        return self

processor = TextProcessor(text="  Hello, World.  ")
result = processor.clean().remove_punctuation().text
print(result)

import os
from dotenv import load_dotenv

load_dotenv()
# Read from environment
api_key = os.environ.get('API_KEY')
database = os.environ.get('DATABASE_NAME', 'default.db')

print(f"Using database: {database}")