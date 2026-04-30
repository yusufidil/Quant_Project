# 1. Project Title
Stock Market Network Optimization: Minimizing Systemic Risk via Minimum Spanning Trees (Temporal & Centrality Analysis)

# 2. Real-World Problem Context
In modern financial markets, stocks do not move in isolation. Strong correlation relationships between different assets introduce systemic risk into investment portfolios. When highly correlated assets are grouped together, an adverse economic event impacting one asset can cascade through the network, affecting others and significantly increasing the overall portfolio's vulnerability. Identifying the underlying, risk-minimized structure of these assets—and understanding how that structure evolves during different market regimes (e.g., Bear vs. Bull markets)—is critical for true diversification and financial stability.

# 3. Problem Definition
The primary goal of this project is to minimize total correlation risk across a selection of the 20 largest US companies. By analyzing their historical daily price movements across two distinct years (2022 and 2023), we seek to:
1. Identify the most robust, lowest-risk subset of connections that links all the selected stocks together (the "skeleton" of the market).
2. Observe how this structural skeleton evolves between different market regimes.
3. Identify the most influential "hub" companies in the network using centrality analysis.

# 4. Network Model
The problem is modeled as an undirected, weighted graph where we map the financial relationships between companies based on their price returns.
* **Node:** Represents a company (e.g., AAPL, MSFT, JPM).
* **Edge:** Represents the correlation relationship between two companies.
* **Weight:** Calculated as `1 - correlation`. A higher correlation results in a lower weight, assigning a lower "distance" or "cost" to highly correlated assets.

# 5. Nodes and Edges
* **Nodes (20):** AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, BRK-B, LLY, V, JPM, UNH, AVGO, JNJ, WMT, PG, MA, HD, CVX, MRK.
* **Edges (190 per year in the full network):** The full network is a completely connected graph where every node is connected to every other node, yielding `(20 * 19) / 2 = 190` edges. The optimized network (MST) will contain `N - 1 = 19` edges.

# 6. Selected Algorithm & Analysis
**Minimum Spanning Tree (MST)**
The MST algorithm is applied to the network to find the spanning tree with the minimum possible total edge weight. This effectively groups the most highly correlated assets into the core of the tree, mathematically isolating the strongest structural pathways.

**Betweenness Centrality Analysis**
After calculating the MST, we compute the Betweenness Centrality of each node. This identifies the "bridge" nodes that act as structural bottlenecks or major hubs in the flow of market correlation.

# 7. Python Implementation
The project is implemented entirely in Python.
* **Data Retrieval:** `yfinance` is used to pull the historical closing prices.
* **Data Processing:** `pandas` calculates the daily percentage returns and generates the pairwise correlation matrix.
* **Network Optimization:** `networkx` is used to build the complete graph, assign weights, compute the Minimum Spanning Tree (`nx.minimum_spanning_tree()`), and calculate Betweenness Centrality (`nx.betweenness_centrality()`).
* **Visualization:** `matplotlib.pyplot` visualizes the two MSTs side-by-side, with node sizes dynamically scaled based on their Centrality scores.

# 8. Results

## Full vs MST Comparison & Metrics Summary
The analysis distills the complex market connections from a fully connected graph down to the critical structural links (MST).

**2022 Summary:**
- **Full Graph:** 190 Edges | Total Weight: 106.26 | Avg Weight: 0.56
- **MST:** 19 Edges | Total Weight: 6.14 | Avg Weight: 0.32
- **Reduction:** 90.00% fewer edges

**2023 Summary:**
- **Full Graph:** 190 Edges | Total Weight: 145.25 | Avg Weight: 0.76
- **MST:** 19 Edges | Total Weight: 9.44 | Avg Weight: 0.50
- **Reduction:** 90.00% fewer edges

These metrics clearly demonstrate the efficiency of using an MST to filter out less significant correlations while retaining the most dominant market pathways. Detailed outputs can be found in `results/metrics.txt`, `results/centrality.txt`, and `results/year_comparison.txt`.

# 9. Managerial Interpretation

1. The MST significantly reduces network complexity by eliminating redundant connections (a reduction of 90.0% in edges). This isolates the fundamental structure of the market.
2. The total weight of the MST is substantially lower than the full graph (e.g. 9.44 vs 145.25 in 2023), indicating an extraction of the most highly correlated (lowest risk/distance) paths.
3. In 2022, MSFT emerged as one of the most central nodes, indicating it acted as a major hub and strong structural influencer across the market during that period.
4. By 2023, the top nodes shifted to include BRK-B, AAPL, MA, pointing toward a change in the central forces driving the market correlation structure.
5. Overall, this temporal shift demonstrates evolving market dynamics, showing that portfolio managers must adapt their diversification strategies as new central players emerge.

# 10. Visualization

Visual representations comparing the Full Network and the Minimum Spanning Tree for both years can be found in the results directory:

- **Full Network:** `results/full_network.png`
- **MST Network:** `results/mst_network.png`

*(Nodes in the MST are dynamically scaled based on their Centrality scores to highlight systemic hubs.)*

# 11. How to Run the Code
1. Ensure you have Python 3 installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the solution script:
   ```bash
   python src/solution.py
   ```
   *The script will automatically download the required data, generate the CSVs, calculate the MST and Centrality scores, and create the visualizations.*

# 12. References
Detailed references for the libraries and methodology used can be found in `references/references.md`.
