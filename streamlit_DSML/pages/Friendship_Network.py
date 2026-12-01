
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

st.title("Friendship Network Analysis")

st.write("""
This project analyzes friendship connections among
10 college students using network analysis.
""")

# Create nodes
nodes = [
    "Alice", "Bob", "Charlie", "Diana", "Eve",
    "Frank", "Grace", "Hannah", "Ian", "Jack"
]

# Create friendship connections
edges = [
    ("Alice", "Bob"),
    ("Alice", "Charlie"),
    ("Bob", "Charlie"),
    ("Charlie", "Diana"),
    ("Diana", "Eve"),
    ("Bob", "Diana"),
    ("Frank", "Eve"),
    ("Eve", "Ian"),
    ("Diana", "Ian"),
    ("Ian", "Grace"),
    ("Grace", "Hannah"),
    ("Hannah", "Jack"),
    ("Grace", "Jack"),
    ("Charlie", "Frank"),
    ("Alice", "Eve"),
    ("Bob", "Jack")
]

# Create the network
G = nx.Graph()
G.add_nodes_from(nodes)
G.add_edges_from(edges)

# Calculate centrality measures
degree = dict(G.degree())
betweenness = nx.betweenness_centrality(G)
closeness = nx.closeness_centrality(G)

influential = max(betweenness, key=betweenness.get)

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Students", G.number_of_nodes())
col2.metric("Friendships", G.number_of_edges())
col3.metric("Most Influential", influential)

# 1. Network visualization
st.header("1. Friendship Network")

pos = nx.spring_layout(G, seed=42)

colors = [
    "tomato" if node == influential else "skyblue"
    for node in G.nodes()
]

fig, ax = plt.subplots(figsize=(10, 7))

nx.draw_networkx(
    G,
    pos,
    ax=ax,
    node_color=colors,
    node_size=1800,
    font_size=10,
    font_weight="bold",
    edge_color="gray"
)

ax.set_axis_off()
st.pyplot(fig)
plt.close(fig)

st.write(
    f"**Finding:** {influential} is highlighted in red "
    "because this student has the highest "
    "betweenness centrality."
)

# 2. Degree analysis
st.header("2. Degree Analysis")

degree_df = pd.DataFrame({
    "Student": list(degree.keys()),
    "Degree": list(degree.values())
}).sort_values("Degree", ascending=False)

st.bar_chart(degree_df.set_index("Student"))

highest_degree = max(degree.values())

most_connected = [
    node for node in nodes
    if degree[node] == highest_degree
]

st.write(
    f"**Most connected:** {', '.join(most_connected)}"
)

st.write(
    f"**Finding:** These students each have "
    f"{highest_degree} direct friendship connections."
)

# 3. Centrality measures
st.header("3. Centrality Measures")

centrality_df = pd.DataFrame({
    "Student": nodes,
    "Degree": [degree[n] for n in nodes],
    "Betweenness": [betweenness[n] for n in nodes],
    "Closeness": [closeness[n] for n in nodes]
})

centrality_df = centrality_df.sort_values(
    "Betweenness", ascending=False
)

st.dataframe(
    centrality_df.round(4),
    hide_index=True,
    use_container_width=True
)

st.bar_chart(
    centrality_df.set_index("Student")[
        ["Betweenness", "Closeness"]
    ]
)

closest = max(closeness, key=closeness.get)

st.write(
    f"**Finding:** {influential} has the highest "
    f"betweenness centrality, while {closest} "
    "has the highest closeness centrality."
)

st.write("""
Betweenness measures how often a student connects
others through shortest paths. Closeness measures
how efficiently a student can reach other students.
""")

# 4. Community detection
st.header("4. Community Detection")

communities = list(
    nx.community.greedy_modularity_communities(G)
)

palette = [
    "skyblue", "lightgreen", "orange",
    "violet", "pink"
]

community_colors = {}

for i, community in enumerate(communities):
    for node in community:
        community_colors[node] = palette[
            i % len(palette)
        ]

fig2, ax2 = plt.subplots(figsize=(10, 7))

nx.draw_networkx(
    G,
    pos,
    ax=ax2,
    node_color=[
        community_colors[n] for n in G.nodes()
    ],
    node_size=1800,
    font_size=10,
    font_weight="bold",
    edge_color="gray"
)

ax2.set_axis_off()
st.pyplot(fig2)
plt.close(fig2)

st.write(
    f"**Communities detected:** {len(communities)}"
)

for i, community in enumerate(communities):
    st.write(
        f"**Community {i + 1}:** "
        + ", ".join(sorted(community))
    )

st.write("""
**Finding:** The greedy modularity algorithm
identifies friendship groups based on how closely
students are connected within the network.
Each color represents a different community.
""")

# 5. Influence analysis
st.header("5. Most Influential Person")

st.success(f"Most influential student: {influential}")

col1, col2, col3 = st.columns(3)

col1.metric("Degree", degree[influential])

col2.metric(
    "Betweenness",
    round(betweenness[influential], 4)
)

col3.metric(
    "Closeness",
    round(closeness[influential], 4)
)

st.write(
    f"**Conclusion:** {influential} is the strongest "
    "candidate for spreading information between "
    "friendship groups based on betweenness centrality. "
    "This student's position allows them to act as "
    "a bridge between other students."
)

st.caption(
    "Influence is estimated from network structure. "
    "The dataset contains 10 students and 16 listed "
    "friendship connections."
)

