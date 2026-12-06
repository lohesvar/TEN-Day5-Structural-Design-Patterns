class EventHub:
    def __init__(self): self._observers=[]
    def subscribe(self, observer):
        if observer not in self._observers: self._observers.append(observer)
    def unsubscribe(self, observer): self._observers.remove(observer)
    def publish(self, event):
        for observer in tuple(self._observers): observer.update(event)
