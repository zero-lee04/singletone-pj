class CounterSingleton:
    _instance = None

    def __new__(cls):
        raise TypeError("Use CounterSingleton.get_instance()")

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            instance = object.__new__(cls)
            instance._count = 0
            cls._instance = instance
        return cls._instance

    def increment(self):
        self._count += 1

    @property
    def count(self):
        return self._count
