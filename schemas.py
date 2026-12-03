# Day - 2
# Type Hints in python are nothing but giving types for variables and methods however these cannot caught during intial phase and inorder to get that caught we should use package called mypy which we can install via yesterday learned uv or pip

from dataclasses import dataclass, field

# Variable and method type hints
age: int = 25


def greet(name: str) -> str:
    return f"Your name is : {name} and age:{age}"


print(greet)


def get_user(age: int) -> str | None:
    return None if age == 0 else "Helloo!"


def summ(nums: list[int]) -> int:
    return nums[0]


# Dataclasses are similar to records in java which helps in easing the process of init class creation, printing out in structured as in java no constructors needed along with no getmethods needed
# There is also these things called as frozen annotation which is helpful when we don't want any variable to modified further,


# @dataclass(frozen=True) which prevent class variables from being modified
@dataclass
class Users:
    name: str
    age: int
    salary: float


user = Users("Ash", 30, 1000.0)
print(user)
user.name = "Bash"
print(user.name)


# fields in dataclass for handling mutability meaning for every object created a new list will be created without just using mutability rule of list
@dataclass
class Summation:
    values: list[int] = field(default_factory=list)


# hashable
@dataclass(frozen=True)
class Request:
    prompt: str


req1 = Request("hello")
req2 = Request("hello")

requests = {req1, req2}

print(len(requests))  # 1
