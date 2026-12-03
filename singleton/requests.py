class Requests:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            instance = super().__new__(cls)
            instance.count = 0
            instance.last_path = None
            instance.last_seconds = None
            cls._instance = instance

        return cls._instance

    @classmethod
    def get_instance(cls):
        return cls()
