from typing import Any


def get_name(first_name, last_name):
    full_name = first_name.title() + " " + last_name.title()
    return full_name


name = get_name("rathi", "priya")
print(name)


def get_name_and_phone_num(name: str, phone_num: int):
    return name, phone_num


name_and_phno = get_name_and_phone_num("Rathipriya", 12134567890)
print(name_and_phno)


def get_datum(
    name: str = "Harini", age: int = 22, marks: float = 0.08, is_passed: bool = True
):
    return name, age, marks, is_passed


data = get_datum("rathi")
print(data)

""" bytes example """

with open("image.jpg", "rb") as file:
    byte_data = file.read()
    print(type(byte_data))
    print(byte_data[:10])  # Print the first 10 bytes of the file

# we seen def get_items(item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes):
#    return item_a, item_b, item_c, item_d, item_e with example

""""""

def get_data(data: Any):
    return data


datas = get_data("@")
print(datas)

"""list,tuple,dictionary,set"""


def get_list(data: list) -> list:
    return data


fruits_list = get_list(["apple", "banana", "cherry"])
print(fruits_list)


def get_tuple(data: tuple) -> list:
    return list(data)


fruits_tuple = get_tuple(("apple", "banana", "cherry"))
print(fruits_tuple)


def get_dictionary(data: dict) 
    return list(data.items())


fruits_dict = get_dictionary(
    {"fruit1": "apple", "fruit2": "banana", "fruit3": "cherry"}
)
print(type(fruits_dict))


def get_set(data: set) -> set:
    return data


fruits_set = get_set({"apple", "banana", "cherry"})
print(fruits_set)


def get_mixed_data(data: list[int]) -> list:
    return data


mixed_data = get_mixed_data([1, 2, 3, 4, 5, 6, 7])
print(mixed_data)


def get_list_mixed_data(data: list[float, str]) -> list:
    return data


list_mixed_data = get_list_mixed_data(["Marks", 93.00])
print(f"Harini's Marks in english subject is {list_mixed_data}")


def get_data_dict(data: dict[str, float]) -> list:
    return list(data.items())


data_dict = get_data_dict({"english": 93.00, "maths": 95.00, "science": 98.00})
print(data_dict)

"""normal,  positional,  keyword arguments examples"""


def get_details(name1, name2, *age, company="krylox", **designation) -> list:
    return [name1, name2, age, company, designation]


details = get_details(
    "Rathipriya", "Harini", 22, 20, role1="Software Engineer", role2="Tester"
)
print(details)


class Car:
    def __init__(self, brand):
        self.brand = brand


def get_brand(car: Car):
    return car.brand


c1 = Car("BMW")


print((get_brand(c1)))


class Person:
    def __init__(self, name: str):
        self.name = name

    def get_person_name(one_person):
        return one_person.name


p1 = Person("Rathipriya")
print(Person.get_person_name(p1))
from datetime import datetime

from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None = None
    friends: list[int] = []


external_data = {
    "id": "123",
    "signup_ts": "2026-04-28 12:22",
    "friends": [1, "2", b"3"],
}
user = User(**external_data)
print(user)
# > User id=123 name='John Doe' signup_ts=datetime.datetime(2026, 4, 28, 12, 22) friends=[1, 2, 3]
print(user.id)
# > 123
from typing import Annotated


def say_hello(name: Annotated[str, "this is just metadata"]) -> str:
    return f"Hello {name}"


print(say_hello("Rathipriya"))
