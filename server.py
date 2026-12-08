from dataclasses import dataclass, field


@dataclass
class Server:

    # ID and state dataclass fields
    server_id: int
    is_online : bool = True

    # dataclass fields for requests
    active_connections: int = 0
    total_requests: int = 0
    completed_requests: int = 0

    # method to receive requests
    def receive_requests(self):
        if(not self.is_online):
            return False

        # update request and connection counts
        self.active_connections += 1
        self.total_requests += 1
        
        return True

    # complete request method
    def complete_request(self):
        if (self.active_connections > 0):
            self.active_connections -=1
            self.completed_requests +=1

    # turns off the server is_online set to 0
    def fail(self):
        self.is_online = False

    # turns is_online state to True
    def recover(self):
        self.is_online = True

    # display server status
    def display_status(self):
        status = "Offline"

        if (self.is_online ):
            status = "Online"
        else:
            status = "Offline"

        print( f"Server {self.server_id} | Status: {status} | Active Connections: {self.active_connections} | Recieved Requests: {self.total_requests} | Completed Requests: {self.completed_requests}" )



