import datetime
import time

class TimestampMeta(type):
    def __new__(mcs, name, bases, namespace):
        created_at = datetime.datetime.now()
        def _get_created_at(self):
            return created_at

        namespace["created_at"] = property(_get_created_at)
        return super().__new__(mcs, name, bases, namespace)


class MyClass(metaclass=TimestampMeta):
    pass


class MyClass1(metaclass=TimestampMeta):
    pass

obj = MyClass()
obj1= MyClass1()
print(obj.created_at)
print(obj1.created_at)
