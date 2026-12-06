class NotificationConfig:
    _instance = None
    def __new__(cls, sender_name="TEN notifications"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.sender_name = sender_name
        return cls._instance
