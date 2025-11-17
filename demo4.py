class FieldNameMeta(type):
    def __getattribute__(cls, name: str) -> str:
        return name


class Book(metaclass=FieldNameMeta):
    author: str
    title: str
    age: list[int]


# %%
print(Book.author)
print({Book.age: 5})
