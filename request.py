from dataclasses import dataclass


@dataclass
class Request:
    # dataclass fields
    request_id: int 
    arrival_time: float
    processing_time: float

    assigned_server: int = None
    completed: bool = False
    failed: bool = False

    #display method
    def display(self):
        print(f"Request ID: {self.request_id} | Arrival Time: {self.arrival_time} | Duration: {self.processing_time} | Server: {self.assigned_server}")

