from .config import NotificationConfig
from .factory import NotifierFactory
class NotificationService:
    def __init__(self, hub, factory=NotifierFactory, config=None):
        self.hub=hub; self.factory=factory; self.config=config or NotificationConfig()
    def notify(self, channel, recipient, message):
        result=self.factory.create(channel).send(recipient,message)
        self.hub.publish({"sender":self.config.sender_name,"result":result})
        return result
