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
The MST successfully distills the 190 complex market connections down to the 19 most critical structural links for each year.
* **Temporal Evolution & Hubs:** The analysis reveals how the most central companies shift between 2022 and 2023. The exact edges, weights, and top 5 most central companies for each year are documented in `results/solution_output.txt`.
* A visual representation directly comparing the 2022 MST against the 2023 MST—where larger nodes indicate higher systemic centrality—can be found in `results/network_visualization.png`.

# 9. Managerial Interpretation
* **Hangi şirketler birlikte hareket ediyor (Market Structure):** The MST clearly groups companies into identifiable clusters. Companies with high Betweenness Centrality represent the "glue" holding different sectors of the market together.
* **Risk nasıl minimize edilir (Portfolio Diversification):** Portfolio managers must pay special attention to high-centrality stocks. If a "hub" stock suffers a severe shock, the impact is likely to propagate quickly through the portfolio. To build a resilient portfolio, a manager should select assets that are structurally distant within the MST and avoid over-allocating to central hubs.
* **Zaman Boyutu (Regime Shifts):** The comparison between 2022 and 2023 shows that market structures are dynamic. A diversification strategy that worked in a Bear market may need recalibration in a Bull market as the central hubs shift.

# 10. How to Run the Code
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

# 11. References
Detailed references for the libraries and methodology used can be found in `references/references.md`.
