class ConsoleNotifier:
    def send(self, recipient, message): return "console:{}:{}".format(recipient,message)
class EmailNotifier:
    def send(self, recipient, message): return "email:{}:{}".format(recipient,message)
class NotifierFactory:
    _types={"console":ConsoleNotifier,"email":EmailNotifier}
    @classmethod
    def create(cls, channel):
        try: return cls._types[channel]()
        except KeyError as exc: raise ValueError("unsupported notification channel: {}".format(channel)) from exc
