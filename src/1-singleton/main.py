# три варианта реализации синглтона

# с помощью метаклассов
class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class SingletonByMeta(metaclass=SingletonMeta):
    def __init__(self, value):
        self.value = value


a = SingletonByMeta(100)
b = SingletonByMeta(200)
print(a is b)


# с помощью метода __new__ класса
class SingletonNew:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value):
        if not hasattr(self, "_initialized"):
            self.value = value
            self._initialized = True


x = SingletonNew(100)
y = SingletonNew(200)
print(x is y)

# через механизм импортов
from singleton import singleton

a = singleton
b = singleton
print(a is b)
