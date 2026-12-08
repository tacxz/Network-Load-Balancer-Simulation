class LoadBalancer:
    def __init__(self, servers):

        # obj init
        self.servers = servers
        self.current_index = 0

    # Round Robin
    def round_robin(self,request):

        # condition checks servers availability
        if(not self.servers):
            return None

        attempts = 0
    
        while(attempts < len(self.servers)):
            server = self.servers[self.current_index]

            # assures that once request reaches last serer_id, it goes back to beginning (first server)
            self.current_index = (self.current_index+1)%len(self.servers)

            attempts+=1

            if(server.is_online):
                server.receive_requests()

                request.assigned_server = server.server_id

                print(f"Request ID: {request.request_id} | assigned to server: {server.server_id}")

                return server
        print(f"Request ID: {request.request_id} | rejected: No servers available!")

        return None
    def least_connections(self, request):

        # get available servers
        available_servers = []

        for server in self.servers:
            if(server.is_online):
                available_servers.append(server)

        if(not available_servers):
            print(f"Request ID: {request.request_id} | rejected: No servers available!")

            return None
        # selects server with fewest connection, hence min()
        selected_server = min(available_servers, key=lambda server: server.active_connections)

        selected_server.receive_requests()

        # process the selected server
        request.assigned_server = selected_server.server_id

        print(f"Request ID: {request.request_id} | assigned to server: {selected_server.server_id}")

        return selected_server

    