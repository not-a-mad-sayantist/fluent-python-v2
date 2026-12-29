class TestNew:
    def __new__(cls, *args, **kwargs):
        print(f"Creating a new instance of {cls.__name__} with args: {args}, kwargs: {kwargs}")
        instance = super().__new__(cls)
        print(f"Instance created: {instance}")
        return instance

    def __init__(self, value):
        print(f"Initializing instance with value: {value}")
        self.value = value


new_instance = TestNew(42)
