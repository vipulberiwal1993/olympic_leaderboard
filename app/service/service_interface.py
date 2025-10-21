from abc import ABC, abstractmethod

class ServiceInterface(ABC):
    @abstractmethod
    def start_service(self):
        pass
    
    @abstractmethod
    def stop_service(self):
        pass