from collections import defaultdict, deque
from typing import Dict, Tuple

INF = 10**9  


class LogisticsNetwork:
    def __init__(self):
        self.graph = defaultdict(dict)
        self.nodes = set()

    def add_edge(self, from_node: str, to_node: str, capacity: int):
        """Adds a directed edge with capacity"""
        self.graph[from_node][to_node] = int(capacity)
        self.nodes.add(from_node)
        self.nodes.add(to_node)

    def bfs(self, source: str, sink: str, parent: Dict[str, str], residual: Dict[str, Dict[str, int]]) -> bool:
        """BFS on residual graph to find augmenting path"""
        visited = {source}
        queue = deque([source])
        parent.clear()

        while queue:
            u = queue.popleft()
            for v, cap in residual[u].items():
                if v not in visited and cap > 0:
                    visited.add(v)
                    parent[v] = u
                    if v == sink:
                        return True
                    queue.append(v)
        return False

    def edmonds_karp(self, source: str, sink: str) -> Tuple[int, Dict]:
        """Returns (max_flow, flow_graph)"""
        # Build residual graph with reverse edges
        residual = defaultdict(lambda: defaultdict(int))
        for u in self.graph:
            for v, cap in self.graph[u].items():
                residual[u][v] += cap
                residual[v][u] += 0  # ensure reverse edge exists

        flow_graph = defaultdict(lambda: defaultdict(int))
        parent: Dict[str, str] = {}
        max_flow = 0
        iteration = 0

        while self.bfs(source, sink, parent, residual):
            iteration += 1

            # Find bottleneck on path
            path_flow = INF
            v = sink
            path_nodes = [sink]
            while v != source:
                u = parent[v]
                path_flow = min(path_flow, residual[u][v])
                v = u
                path_nodes.append(v)
            path_nodes.reverse()

            print(f"\nIteration {iteration}:")
            print(f"Found path: {' -> '.join(path_nodes)}")
            print(f"Flow on path: {path_flow}")

            # Augment flow + update residual
            v = sink
            while v != source:
                u = parent[v]
                residual[u][v] -= path_flow
                residual[v][u] += path_flow
                flow_graph[u][v] += path_flow
                v = u

            max_flow += path_flow

        return max_flow, flow_graph


def build_logistics_network() -> LogisticsNetwork:
    network = LogisticsNetwork()

    network.add_edge("SuperSource", "Terminal 1", INF)
    network.add_edge("SuperSource", "Terminal 2", INF)

    network.add_edge("Terminal 1", "Warehouse 1", 25)
    network.add_edge("Terminal 1", "Warehouse 2", 20)
    network.add_edge("Terminal 1", "Warehouse 3", 15)

    network.add_edge("Terminal 2", "Warehouse 3", 15)
    network.add_edge("Terminal 2", "Warehouse 4", 30)
    network.add_edge("Terminal 2", "Warehouse 2", 10)

    network.add_edge("Warehouse 1", "Store 1", 15)
    network.add_edge("Warehouse 1", "Store 2", 10)
    network.add_edge("Warehouse 1", "Store 3", 10)   

    network.add_edge("Warehouse 2", "Store 4", 15)
    network.add_edge("Warehouse 2", "Store 5", 10)
    network.add_edge("Warehouse 2", "Store 6", 25)

    network.add_edge("Warehouse 3", "Store 7", 20)
    network.add_edge("Warehouse 3", "Store 8", 15)
    network.add_edge("Warehouse 3", "Store 9", 10)

    network.add_edge("Warehouse 4", "Store 10", 20)
    network.add_edge("Warehouse 4", "Store 11", 10)
    network.add_edge("Warehouse 4", "Store 12", 15)
    network.add_edge("Warehouse 4", "Store 13", 5)
    network.add_edge("Warehouse 4", "Store 14", 10)

    for i in range(1, 15):
        network.add_edge(f"Store {i}", "SuperSink", INF)

    return network


def analyze_flows(flow_graph: Dict, network: LogisticsNetwork) -> Dict:
    """
    Approximate terminal -> store flows via proportional distribution at each warehouse.
    (Keeps floats to avoid losing flow; you can round for printing.)
    """
    terminal_to_store = defaultdict(lambda: defaultdict(float))
    terminals = ["Terminal 1", "Terminal 2"]
    warehouses = ["Warehouse 1", "Warehouse 2", "Warehouse 3", "Warehouse 4"]
    stores = [f"Store {i}" for i in range(1, 15)]

    for terminal in terminals:
        for wh in warehouses:
            wh_in = flow_graph[terminal].get(wh, 0)
            if wh_in <= 0:
                continue

            wh_out_total = sum(flow_graph[wh].get(s, 0) for s in stores)
            if wh_out_total <= 0:
                continue

            for s in stores:
                wh_to_s = flow_graph[wh].get(s, 0)
                if wh_to_s > 0:
                    terminal_to_store[terminal][s] += wh_in * (wh_to_s / wh_out_total)

    return terminal_to_store


def print_results(max_flow: int, flow_graph: Dict, terminal_to_store: Dict):
    print("\n" + "=" * 80)
    print("RESULTS OF LOGISTICS NETWORK ANALYSIS")
    print("=" * 80)
    print(f"\nMaximum network flow: {max_flow} units\n")

    print("TABLE OF FLOWS BETWEEN TERMINALS AND STORES (approx):")
    print("-" * 80)
    print(f"{'Terminal':<15} {'Store':<10} {'Flow':>10}")
    print("-" * 80)

    for terminal in sorted(terminal_to_store.keys()):
        for store in sorted(terminal_to_store[terminal].keys(), key=lambda x: int(x.split()[1])):
            flow = terminal_to_store[terminal][store]
            if flow > 0:
                print(f"{terminal:<15} {store:<10} {flow:>10.2f}")
    print("-" * 80)

    print("\nFLOWS THROUGH WAREHOUSES:")
    print("-" * 80)
    warehouses = ["Warehouse 1", "Warehouse 2", "Warehouse 3", "Warehouse 4"]
    terminals = ["Terminal 1", "Terminal 2"]

    for wh in warehouses:
        print(f"\n{wh}:")
        print(" Incoming flows:")
        incoming = False
        for t in terminals:
            f = flow_graph[t].get(wh, 0)
            if f > 0:
                print(f"  {t} -> {wh}: {f} units")
                incoming = True
        if not incoming:
            print("  No incoming flows")

        print(" Outgoing flows:")
        outgoing = False
        for dest, f in sorted(flow_graph[wh].items()):
            if f > 0 and dest.startswith("Store "):
                print(f"  {wh} -> {dest}: {f} units")
                outgoing = True
        if not outgoing:
            print("  No outgoing flows")

    print("\n" + "=" * 80)


def answer_questions(flow_graph: Dict, network: LogisticsNetwork):
    print("\nANSWERS TO ANALYSIS QUESTIONS:")
    print("=" * 80)

    # Q1
    terminal_flows = {t: sum(flow_graph[t].values()) for t in ["Terminal 1", "Terminal 2"]}
    print("\nWhich terminals provide the largest flow of goods to stores?")
    for t, f in sorted(terminal_flows.items(), key=lambda x: x[1], reverse=True):
        print(f" {t}: {f} units")
    best = max(terminal_flows, key=terminal_flows.get)
    print(f" Answer: {best} ({terminal_flows[best]} units)")

    # Q2
    print("\nWhich routes have the lowest capacity?")
    edges = []
    for u in network.graph:
        for v, cap in network.graph[u].items():
            if cap != INF and "Super" not in u and "Super" not in v:
                edges.append((u, v, cap))
    edges.sort(key=lambda x: x[2])

    for i, (u, v, cap) in enumerate(edges[:5], 1):
        print(f" {i}. {u} -> {v}: {cap} units")

    if edges:
        print(f" Answer: smallest capacity is {edges[0][2]} units on {edges[0][0]} -> {edges[0][1]} (potential bottleneck).")

    # Q3
    print("\nWhich stores received the least goods?")
    store_flows = defaultdict(int)
    for u in flow_graph:
        for v, f in flow_graph[u].items():
            if v.startswith("Store "):
                store_flows[v] += f

    for i in range(1, 15):
        store_flows.setdefault(f"Store {i}", 0)

    sorted_stores = sorted(store_flows.items(), key=lambda x: x[1])
    for i, (s, f) in enumerate(sorted_stores[:5], 1):
        print(f" {i}. {s}: {f} units")

    non_zero = [(s, f) for s, f in sorted_stores if f > 0]
    if non_zero:
        print(f" Answer: {non_zero[0][0]} received the least among delivered stores: {non_zero[0][1]} units")

    zeros = [s for s, f in sorted_stores if f == 0]
    if zeros:
        print(f" Stores without delivery: {', '.join(zeros)}")

    # Q4 bottlenecks (edges saturated)
    print("\nAre there any bottlenecks in the network?")
    bottlenecks = []
    for u in flow_graph:
        for v, f in flow_graph[u].items():
            cap = network.graph.get(u, {}).get(v, None)
            if cap is not None and cap != INF and f == cap:
                bottlenecks.append((u, v, cap))

    if bottlenecks:
        print(f" Answer: Yes. Found {len(bottlenecks)} saturated edges:")
        for i, (u, v, cap) in enumerate(bottlenecks, 1):
            print(f"  {i}. {u} -> {v}: {cap}/{cap} units (100%)")
        print(" Recommendations: increase these capacities or add alternative routes.")
    else:
        print(" Answer: No saturated edges found.")


    print("\n" + "=" * 80)


def main():
    print("BEGINNING OF LOGISTICS NETWORK ANALYSIS")
    print("=" * 80)

    network = build_logistics_network()
    print("Logistics network built")
    print(f" Number of nodes: {len(network.nodes)}")
    print(f" Number of edges: {sum(len(edges) for edges in network.graph.values())}")

    print("\nRunning the Edmonds-Karp algorithm...")
    max_flow, flow_graph = network.edmonds_karp("SuperSource", "SuperSink")

    terminal_to_store = analyze_flows(flow_graph, network)
    print_results(max_flow, flow_graph, terminal_to_store)
    answer_questions(flow_graph, network)


if __name__ == "__main__":
    main()
