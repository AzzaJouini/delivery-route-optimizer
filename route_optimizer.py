import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import requests
from sklearn.ensemble import RandomForestClassifier

# Graph Modeling (Germany Delivery Network) ---
G = nx.Graph()
G.add_weighted_edges_from([
    ("Berlin", "Hamburg", 289),
    ("Berlin", "Leipzig", 190),
    ("Berlin", "Frankfurt", 600),
    ("Hamburg", "Bremen", 127),
    ("Hamburg", "Hannover", 150),
    ("Hannover", "Kassel", 165),
    ("Hannover", "Berlin", 285),
    ("Leipzig", "Kassel", 250),
    ("Leipzig", "Nuremberg", 230),
    ("Leipzig", "Frankfurt", 396),
    ("Kassel", "Frankfurt", 190),
    ("Frankfurt", "Cologne", 190),
    ("Frankfurt", "Nuremberg", 225),
    ("Cologne", "Bremen", 305),
    ("Nuremberg", "Munich", 170),
    ("Frankfurt", "Stuttgart", 210),
    ("Stuttgart", "Munich", 230)
])

# Visualization of the graph
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", font_size=10)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Germany Delivery Network")
plt.show()


# SIGNATURE: PREDICTIVE ANALYTICS ENGINE (Machine Learning Risk)
# Format per row: [Distance (km), Number of Stops, Departure Hour, Traffic Score (0 to 1)]
X_train = np.array([
    [150, 2, 9, 0.9],  # Example 1: Short trip, morning rush hour, heavy traffic
    [150, 2, 3, 0.1],  # Example 2: Short trip, late night, clear roads
    [600, 5, 12, 0.5], # Example 3: Long haul, midday, moderate traffic
    [300, 3, 17, 0.8], # Example 4: Medium trip, evening rush hour, heavy traffic
    [450, 4, 22, 0.1]  # Example 5: Long trip, late night, clear roads
])
y_train = np.array([2, 0, 1, 2, 0]) # 0:Low, 1:Med, 2:High
rf_model = RandomForestClassifier(n_estimators=10).fit(X_train, y_train)

# SIGNATURE 7: LIVE EDGE-LEVEL API SYNC (The Real-World Bridge)
def sync_live_highway_edges():
  
    # Checks the specific highways connecting cities in the network via BundesAPI.
    # Uses try-except to prevent crashes if the internet/server fails.
    edge_map = {
        ("Berlin", "Hamburg"): "A24", 
        ("Berlin", "Leipzig"): "A9",
        ("Hannover", "Berlin"): "A2", 
        ("Hamburg", "Bremen"): "A1",
        ("Hamburg", "Hannover"): "A7", 
        ("Hannover", "Kassel"): "A7",
        ("Leipzig", "Nuremberg"): "A9", 
        ("Kassel", "Frankfurt"): "A5",
        ("Frankfurt", "Cologne"): "A3", 
        ("Nuremberg", "Munich"): "A9",
        ("Stuttgart", "Munich"): "A8", 
        ("Frankfurt", "Stuttgart"): "A5"
    }
    blocked = []
    print("\n[Bot]: Syncing with BundesAPI for real-time highway closures...")
    
    for (u, v), road_id in edge_map.items():
        url = f"https://verkehr.autobahn.de/o/autobahn/{road_id}/services/closure"
        # THE PROTECTIVE TRY-EXCEPT BLOCK
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                data_string = str(data).lower() 
                if "sperrung" in data_string: 
                    blocked.append((u, v))
                    print(f"  🚨 API ALERT: {u} ↔ {v} ({road_id}) is CLOSED.")
        except:
            # If internet fails, we skip the sync and keep the program running
            print(f"  [!] Warning: Could not reach API for {road_id}. Using static data.")
            continue
    return blocked

# SIGNATURE: requirement input for the Interactive Chatbot Core 
def extract_cities(user_text):
    # Extracts cities from a sentence. 
    found_cities = []
    words = user_text.title().split() 
    # Split the sentence into words and check each city in our network
    for word in words:
        if word in G.nodes():
            found_cities.append(word)
    return found_cities 

#SIGNATURE: requirement input for ETA MODULE
def extract_time(user_time_string):
    text = user_time_string.lower()
    clean_digit = "".join(filter(str.isdigit, text)) 
    
    if not clean_digit: 
        return 12 # default
    
    hour = int(clean_digit)
    if "pm" in text and hour < 12: 
        hour += 12
    elif "am" in text and hour == 12: 
        hour = 0
    
    return hour

# User Interface
print("\n------ GERMANY LOGISTICS AI ASSISTANT ------\n")
print("Available cities in our network:")
print(G.nodes())
print("\nCommands: 'list' | 'route' | 'exit'")


# Our Big Signature: Chatbot loop for user interaction
while True:
    user_input = input("\n[YOU]: ").strip().lower()
    cities = extract_cities(user_input)

    # COMMAND: EXIT
    if user_input == "exit":
        print("[BOT]: Strategic core offline. Goodbye!"); 
        break
    
    # COMMAND: LIST
    elif user_input == "list":
        print(f"[BOT]: Current Hubs in the network: {', '.join(G.nodes())}")

    # COMMAND: ROUTE or a sentence containing cities 
    elif len(cities) == 2 or user_input == "route":
        if len(cities) < 2:
            route_text = input("[BOT]: Please enter origin and destination: ")
            cities = extract_cities(route_text)

        start, end = cities[0], cities[1]
        
        if start == end:
            print(f"[BOT]: Error: Destination cannot be the same as the start ({start}).")

        else:
            # 1. CALCULATE THE "IDEAL" PATH (Before API Sync)
            ideal_path = nx.dijkstra_path(G, start, end)
            ideal_dist = nx.dijkstra_path_length(G, start, end)

            # 2. RUN THE PROTECTED API SYNC
            blocked_edges = sync_live_highway_edges()
        
            # 3. APPLY DISRUPTIONS TO A LOCAL COPY
            active_network = G.copy()
            active_network.remove_edges_from(blocked_edges)

            # Time input for ETA prediction 
            time_input = input(f"[BOT]: Departure hour at {start}? ")
            hour_val = extract_time(time_input)
            
            # Time input for ETA prediction 
            traffic_input = input("[BOT]: Heavy traffic reported? (yes/no): ").lower()
        
            # --- CALCULATIONS ---
            if traffic_input == "yes":
                traffic_score = 0.9
            else:
                traffic_score = 0.2


            if traffic_score > 0.5:
                traffic_factor = 0.6
            else:
                traffic_factor = 1.0

            if nx.has_path(active_network, start, end):
                # CALCULATE THE "REAL-TIME" PATH (After API Sync)
                final_path = nx.dijkstra_path(active_network, start, end)
                final_dist = nx.dijkstra_path_length(active_network, start, end)

                print(f"\n[BOT]: ROUTE ANALYSIS COMPLETE:")
                print(f"  ▶ Standard Path: {' -> '.join(ideal_path)} ({ideal_dist} km)")
            
                if ideal_path != final_path:
                    print(f"  🚨 LIVE REROUTE: Optimal path changed due to BundesAPI data.")
                    print(f"  ▶ Adjusted Path: {' -> '.join(final_path)} ({final_dist} km)")
                else:
                    print(f"  ✅ VERIFIED: Standard path is currently clear.")

                # ML PREDICTION & ETA
                eta = final_dist / (80 * traffic_factor)
                risk = rf_model.predict([[final_dist, len(final_path), hour_val, traffic_score]])[0]
                risk_labels = {0: "LOW ✅", 1: "MEDIUM ⚠️", 2: "HIGH 🚨"}

                print(f"  ▶ Calculated ETA: {eta:.2f} hours")
                print(f"  ▶ Safety Risk:   {risk_labels[risk]}") 

            else:
                print(f"\n[!] NETWORK ISOLATION DETECTED:")
                print(f"❌ The destination '{end}' is currently unreachable from '{start}'.")
                print(f"💡 REASON: Live highway closures have cut off all connecting routes in the network.")
    
    else:
        print("[BOT]: I didn't understand. Try 'route', 'list', or specify two cities.")