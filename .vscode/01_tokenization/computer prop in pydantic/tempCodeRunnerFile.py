from pydantic import BaseModel, field_validator
import re


class Person(BaseModel):
    first_name: str
    last_name: str

    @field_validator('first_name', 'last_name')
    def names_must_be_capitalized(cls, v):
        if not v.istitle():
            raise ValueError("Names must be capitalized")
        return v


class User(BaseModel):
    email: str

    @field_validator('email')
    def normalize_email(cls, v):
        return v.strip().lower()


class Product(BaseModel):
    price: float

    @field_validator('price', mode='before')
    def parse_price(cls, v):
        if isinstance(v, str):
            v = re.sub(r'[$,]', '', v)
        return float(v)


# Testing
person = Person(first_name="John", last_name="Doe")
print(person)

user = User(email="  TEST@EXAMPLE.COM  ")
print(user.email)   # test@example.com

product = Product(price="$4,999.99")
print(product.price)   # 4999.99