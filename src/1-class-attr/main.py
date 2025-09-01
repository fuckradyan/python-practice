import datetime


class TimestampMeta(type):
    def __new__(mcs, name, bases, namespace):
        namespace["created_at"] = datetime.datetime.now()
        return super().__new__(mcs, name, bases, namespace)


class MyClass(metaclass=TimestampMeta):
    pass


class MyClass1(metaclass=TimestampMeta):
    pass


print(MyClass.created_at)
print(MyClass1.created_at)
