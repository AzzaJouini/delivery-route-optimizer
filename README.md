# Delivery Route Optimizer – Germany Logistics AI Assistant

A command-line logistics assistant for an e-commerce company delivering across Germany. It models 11 hub cities as a weighted graph and finds the shortest delivery route with **Dijkstra's algorithm**. It also checks **live highway closures** from the German Autobahn API and reroutes around them, then estimates an **ETA** and a **delivery risk level** with a small Random Forest model. Users talk to it in plain English through a chatbot.

**Context:** Graph Theory & Operations Research course, Semester 4 (2025–2026), Licence Business Computing (BI track), Esprit School of Business. Team project (5 students).

**My role:** I led the project and wrote, tested and presented all of the code myself, including the final validation session.

**Stack:** Python · NetworkX · Matplotlib · Requests (REST API) · scikit-learn

![Germany delivery network](docs/network.png)

---

## Features

| Feature | How it works |
|---|---|
| **Network model** | 11 cities (Berlin, Hamburg, Munich, Frankfurt…) and 17 roads, weighted by distance in km, drawn with NetworkX |
| **Shortest path** | Dijkstra's algorithm (`nx.dijkstra_path`) between any two hubs |
| **Live highway check** | Calls the public Autobahn API (`verkehr.autobahn.de`) for the motorway behind each road (A1, A2, A5, A7, A9…). Closed roads are removed from a copy of the network and the route is recalculated. |
| **Fault tolerance** | If the API can't be reached, the program warns and continues with the static network instead of crashing |
| **Chatbot** | Understands commands (`route`, `list`, `exit`) and sentences like *"I want to go from Berlin to Munich"*, extracting the two cities |
| **ETA** | Distance ÷ average speed (80 km/h), slowed down when heavy traffic is reported |
| **Risk prediction** | Random Forest on distance, number of stops, departure hour and traffic: Low / Medium / High |
| **Unreachable destinations** | Detects when closures cut a city off from the network and explains why |

## Example session

```
[YOU]: I want to go from Berlin to Munich
[Bot]: Syncing with BundesAPI for real-time highway closures...
[BOT]: Departure hour at Berlin? 8am
[BOT]: Heavy traffic reported? (yes/no): yes

[BOT]: ROUTE ANALYSIS COMPLETE:
  ▶ Standard Path: Berlin -> Leipzig -> Nuremberg -> Munich (590 km)
  ✅ VERIFIED: Standard path is currently clear.
  ▶ Calculated ETA: 12.29 hours
  ▶ Safety Risk:   HIGH 🚨
```

## How to run

```bash
pip install -r requirements.txt
python route_optimizer.py
```

Close the network window to start the chatbot.

## Limitations and next steps

- The risk model is a **demonstration**: it is trained on 5 hand-made examples to show how a prediction step fits into the routing flow. A real version would need historical delivery data.
- The ETA uses a fixed average speed; live traffic data would make it more realistic.
- Next steps: compare Dijkstra with Bellman-Ford, BFS and DFS, and add more cities and real road distances.

## Team

Azza Jouini (lead developer), Hanna Hmouda, Firas Ben Salem, Salsabil Belhadj, Wajdi Riahi.
