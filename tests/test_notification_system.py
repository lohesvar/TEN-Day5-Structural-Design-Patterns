import unittest
from src.notification_system import EventHub, NotificationConfig, NotifierFactory, NotificationService
class Recorder:
    def __init__(self): self.events=[]
    def update(self,event): self.events.append(event)
class NotificationTests(unittest.TestCase):
    def test_configuration_is_singleton(self): self.assertIs(NotificationConfig(),NotificationConfig("ignored"))
    def test_factory_builds_channels_and_rejects_unknown(self):
        self.assertEqual("console:a:b",NotifierFactory.create("console").send("a","b"))
        self.assertEqual("email:a:b",NotifierFactory.create("email").send("a","b"))
        with self.assertRaises(ValueError): NotifierFactory.create("sms")
    def test_observer_receives_event(self):
        hub=EventHub(); recorder=Recorder(); hub.subscribe(recorder)
        self.assertEqual("email:m:ok",NotificationService(hub).notify("email","m","ok"))
        self.assertEqual("email:m:ok",recorder.events[0]["result"])
    def test_unsubscribed_observer_receives_nothing(self):
        hub=EventHub(); recorder=Recorder(); hub.subscribe(recorder); hub.unsubscribe(recorder)
        hub.publish({"result":"ignored"}); self.assertEqual([],recorder.events)
if __name__ == "__main__": unittest.main()
