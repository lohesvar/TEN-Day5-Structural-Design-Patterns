from .observers import EventHub
from .service import NotificationService
class ConsoleAudit:
    def update(self, event): print("Notification sent:",event["result"])
def main():
    hub=EventHub(); hub.subscribe(ConsoleAudit())
    print(NotificationService(hub).notify("console","member-42","Room booking confirmed"))
if __name__ == "__main__": main()
