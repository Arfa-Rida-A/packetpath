# app.py

import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
from collections import deque
import threading
import time

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Smart Grid Fault Management",
    layout="wide",
    page_icon="⚡"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #38bdf8;
    text-align: center;
    margin-bottom: 10px;
}

.sub-title {
    font-size: 20px;
    color: #cbd5e1;
    text-align: center;
    margin-bottom: 30px;
}

.card {
    background-color: rgba(30,41,59,0.85);
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
    margin-bottom: 20px;
}

.metric {
    font-size: 22px;
    font-weight: bold;
    color: #22c55e;
}

.section-header {
    color: #38bdf8;
    font-size: 28px;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.markdown('<div class="main-title">⚡ Smart Grid Fault Management System</div>',
            unsafe_allow_html=True)

st.markdown('<div class="sub-title">DAA + Operating Systems + Python Project Dashboard</div>',
            unsafe_allow_html=True)

# ---------------- GRAPH CREATION ---------------- #

graph = {
    "S1": ["S2", "S5", "S6"],
    "S2": ["S1", "S3", "S7"],
    "S3": ["S2", "S4"],
    "S4": ["S3", "S8"],
    "S5": ["S1", "S9", "S10"],
    "S6": ["S1", "S11"],
    "S7": ["S2", "S12"],
    "S8": ["S4", "S13"],
    "S9": ["S5", "S14"],
    "S10": ["S5", "S15"],
    "S11": ["S6", "S16"],
    "S12": ["S7", "S17"],
    "S13": ["S8", "S18"],
    "S14": ["S9", "S19"],
    "S15": ["S10", "S20"],
    "S16": ["S11"],
    "S17": ["S12"],
    "S18": ["S13"],
    "S19": ["S14"],
    "S20": ["S15"]
}

# ---------------- BFS ---------------- #

def bfs_shortest_path(graph, start, goal):

    queue = deque([[start]])
    visited = set()

    while queue:

        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:

            visited.add(node)

            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None

# ---------------- DFS ---------------- #

def dfs(graph, node, visited=None):

    if visited is None:
        visited = set()

    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

    return visited

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("⚙️ Fault Control Panel")

depot = st.sidebar.selectbox(
    "Select Repair Depot",
    list(graph.keys())
)

fault = st.sidebar.selectbox(
    "Select Fault Node",
    list(graph.keys()),
    index=17
)

# ---------------- BFS OUTPUT ---------------- #

path = bfs_shortest_path(graph, depot, fault)

st.markdown('<div class="section-header">🚑 BFS Shortest Path</div>',
            unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.write("### Shortest Route")
    st.success(" ➜ ".join(path))

    st.markdown(
        f'<div class="metric">Hop Count: {len(path)-1}</div>',
        unsafe_allow_html=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DFS OUTPUT ---------------- #

affected = dfs(graph, fault)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.write("### Affected Zones (DFS)")
    st.warning(", ".join(affected))

    st.markdown(
        f'<div class="metric">Total Affected: {len(affected)}</div>',
        unsafe_allow_html=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- GRAPH VISUALIZATION ---------------- #

st.markdown('<div class="section-header">🌐 Power Grid Visualization</div>',
            unsafe_allow_html=True)

G = nx.Graph()

for node in graph:
    for neighbor in graph[node]:
        G.add_edge(node, neighbor)

fig, ax = plt.subplots(figsize=(12, 8))

pos = nx.spring_layout(G, seed=42)

node_colors = []

for node in G.nodes():

    if node == fault:
        node_colors.append("red")

    elif node in path:
        node_colors.append("lime")

    else:
        node_colors.append("skyblue")

nx.draw_networkx_nodes(
    G,
    pos,
    node_color=node_colors,
    node_size=1000,
    ax=ax
)

nx.draw_networkx_edges(G, pos, width=2, alpha=0.7, ax=ax)

nx.draw_networkx_labels(
    G,
    pos,
    font_size=10,
    font_weight="bold",
    ax=ax
)

ax.set_facecolor("#111827")

fig.patch.set_facecolor("#111827")

st.pyplot(fig)

# ---------------- ROUND ROBIN ---------------- #

st.markdown('<div class="section-header">🧠 Round Robin Crew Scheduling</div>',
            unsafe_allow_html=True)

crews = pd.DataFrame({
    "Crew": ["Crew A", "Crew B", "Crew C"],
    "Fault": ["S18", "S9", "S15"],
    "Repair Time": [7, 5, 9]
})

st.dataframe(crews, use_container_width=True)

quantum = 3

remaining = crews["Repair Time"].tolist()

time_elapsed = 0
gantt = []

finished = False

while not finished:

    finished = True

    for i in range(len(remaining)):

        if remaining[i] > 0:

            finished = False

            execute = min(quantum, remaining[i])

            gantt.append(
                f"{crews['Crew'][i]} ({time_elapsed}-{time_elapsed+execute})"
            )

            time_elapsed += execute
            remaining[i] -= execute

# ---------------- GANTT ---------------- #

st.markdown('<div class="card">', unsafe_allow_html=True)

st.write("### Gantt Chart")

gantt_output = " ➜ ".join(gantt)

st.info(gantt_output)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- THREAD SIMULATION ---------------- #

st.markdown('<div class="section-header">⚙️ Multi-Crew Thread Simulation</div>',
            unsafe_allow_html=True)

log_area = st.empty()

logs = []

def repair_crew(name, fault_node):

    logs.append(f"🚧 {name} dispatched to {fault_node}")
    time.sleep(2)

    logs.append(f"✅ {name} repaired {fault_node}")

threads = []

faults = ["S18", "S9", "S15"]

for i in range(3):

    t = threading.Thread(
        target=repair_crew,
        args=(f"Crew {chr(65+i)}", faults[i])
    )

    threads.append(t)
    t.start()

for t in threads:
    t.join()

log_area.code("\n".join(logs))

# ---------------- FOOTER ---------------- #

st.markdown("""
<hr style="border:1px solid #334155">

<center>
<h4 style="color:#94a3b8;">
Smart Grid Fault Management Dashboard ⚡
</h4>
</center>
""", unsafe_allow_html=True)