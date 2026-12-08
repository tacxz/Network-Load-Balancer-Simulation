import heapq
from request import Request
from load_balancer import LoadBalancer
from server import Server

def run_simulation(algorithm_name, request_data, server_events=None):

    #server creation
    servers = [Server(1), Server(2),Server(3), Server(4)]

    #load balancer
    load = LoadBalancer(servers)

    #Requests
    requests = []

    for data in request_data:
        request = Request(data[0], data[1], data[2])
        requests.append(request)


    #requests waiting for completion storage
    completion_events = []

    # server fail and recovery events
    if(server_events == None):
        server_events = []

    server_events = sorted(server_events)

    next_request = 0
    current_time = 0


    print("\n")
    print(f"Simulation for: {algorithm_name}\n")

    # repeat until all requests arrive and finish
    while(next_request < len(requests) or completion_events or server_events):
        if(next_request < len(requests)):
            next_arrival = requests[next_request].arrival_time
        else:
            next_arrival = None

        # get next completion time
        if(completion_events):
            next_completion = completion_events[0][0]
        else:
            next_completion = None

        # gets next server event time
        if(server_events):
            next_server_event = server_events[0][0]
        else:
            next_server_event = None

        events = []

        if(next_completion != None):
            events.append((next_completion, 0, "completion"))

        if(next_server_event != None):
            events.append((next_server_event, 1, "server"))

        if(next_arrival != None):
            events.append((next_arrival, 2, "arrival"))

        current_time, event_priority, event_type = min(events)

        # process requests that are completed first
        if(event_type == "completion"):

            while (completion_events and completion_events[0][0] <= current_time):

                completion_time, request_id, request, server = heapq.heappop(completion_events)

                request.completed = True
                server.complete_request()

                print(f"Time: {current_time} | Request {request.request_id} completed on Server{server.server_id}")

        elif(event_type == "server"):

            event_time, server_id, action = server_events.pop(0)

            for server in servers:
                if(server.server_id == server_id):

                    if(action == "fail"):
                        server.fail()
                        print(f"Time: {current_time} | Server {server_id} FAILED")

                    elif(action == "recover"):
                        server.recover()
                        print(f"Time: {current_time} | Server {server_id} RECOVERED")

                    break

        else:
                current_time = next_arrival

                while(next_request < len(requests) and requests[next_request].arrival_time <= current_time):

                    request = requests[next_request]
                    next_request +=1

                    print(f"Time: {current_time} | Request {request.request_id} arrived")

                    # algo selection

                    if(algorithm_name == "Round Robin" or algorithm_name == "rr"):
                        selected_server = load.round_robin(request)
                    else:
                        selected_server = load.least_connections(request)

                    # request scheduling
                    if(selected_server):
                        completion_time = (current_time + request.processing_time)

                        heapq.heappush(
                        completion_events,(completion_time,request.request_id,request,selected_server))

                    else:
                        request.failed = True


    print("\n *Final Statistics*\n")


    for server in servers:
        server.display_status()

    # Overall stats
    total_requests = len(requests)
    successful_requests = sum(server.total_requests for server in servers)
    failed_requests = sum(1 for request in requests if request.failed)
    completed_requests = sum(server.completed_requests for server in servers)
    active_connections = sum(server.active_connections for server in servers)

    print("\n**Overall**\n")

    print(f"Total Requests: {total_requests}")
    print(f"Successful Requests: {successful_requests}")
    print(f"Failed Requests: {failed_requests}")
    print(f"Completed Requests: {completed_requests}")
    print(f"Active Connections: {active_connections}")
    print(f"Simulation Completion Time: {current_time}")


# request_data (ID, arival time, processing time)

request_data = [(1,0,5),(2,1,3),(3,2,7),(4,3,2),(5,4,4),(6,5,6),(7,6,3),(8,7,2)]

# server_events (time, server ID, action)
server_events = [
    (3, 1, "fail"),
    (3, 2, "fail"),
    (3, 3, "fail"),
    (3, 4, "fail"),
    (6, 1, "recover"),
    (6, 2, "recover"),
    (6, 3, "recover"),
    (6, 4, "recover"),
    (9,3,"fail")
]

# both algorithms

run_simulation("Round Robin", request_data, server_events)

run_simulation("Least Connections", request_data, server_events)


x = input(".")
