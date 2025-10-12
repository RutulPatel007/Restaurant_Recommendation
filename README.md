This response provides a highly detailed explanation of the proofs and theorems contained within your notes, focusing on conceptual understanding and comprehensive citation.

I must adhere strictly to the information provided in the sources you gave me. If I need to provide extra context or depth that goes beyond the text (as per your request to "look up at google and other sites"), I will clearly mark that information with a **(Note: This is external explanatory detail)** tag, emphasizing that you should verify it independently, but the core response remains bound by the provided sources.

## Part 1: Detailed Explanation of Matchings Theorems

### 1. Tutte’s Theorem (The Perfect Matching Condition)

Tutte’s theorem provides the necessary and sufficient condition for a **perfect matching** (or 1-factor) to exist in a general graph $G$.

**Notation Review:**
*   $G = (V, E)$ is a general graph.
*   $S \subseteq V$ is any subset of vertices.
*   $o(G \setminus S)$ is the **number of odd components** (components with an odd number of vertices) remaining after removing $S$ from $G$.
*   A set $S$ is **"good"** if $o(G \setminus S) \leq |S|$, and **"bad"** otherwise.

**Theorem 1.1 (Tutte):** A graph $G$ has a perfect matching **if and only if** for every subset $S \subseteq V$, $o(G \setminus S) \leq |S|$.

#### Proof of Necessity ($\Rightarrow$): If $G$ has a perfect matching, then $o(G \setminus S) \leq |S|$

This direction is described as "easy to see".

1.  **Assumption:** Assume $G$ has a perfect matching $M$ (a set of edges that saturates every vertex).
2.  **Consider $G \setminus S$:** When $S$ is removed, the remaining graph $G \setminus S$ breaks down into components. Let $C$ be one such component.
3.  **Odd Components:** If $C$ is an **odd component** (has an odd number of vertices), it is impossible for all vertices in $C$ to be matched internally within $C$ by $M$, because a matching pairs vertices ($|V(C)|$ is odd, so $2k+1$).
4.  **Matching Requirement:** Therefore, the perfect matching $M$ must use at least one edge to connect **at least one vertex** in $C$ to a distinct vertex in $S$.
5.  **Conclusion:** Since every one of the $o(G \setminus S)$ odd components requires at least one unique vertex in $S$ for its matching edge, the total number of odd components cannot exceed the size of $S$. Thus, $o(G \setminus S) \leq |S|$.

#### Proof of Sufficiency ($\Leftarrow$): If $o(G \setminus S) \leq |S|$ for all $S$, then $G$ has a perfect matching

This direction is proven by contradiction, working with an **edge maximal graph** $G'$.

1.  **Edge Maximal Graph $G'$:** Start with $G$. If $G$ has no perfect matching, create an edge maximal graph $G'$ by adding any edge $(u, v) \notin G$ such that $G + (u, v)$ still does not admit a perfect matching. This process is repeated until adding *any* missing edge introduces a perfect matching.
2.  **Properties of $G'$:**
    *   $G'$ itself does not have a perfect matching.
    *   $G$ satisfies the Tutte condition (all sets $S$ are "good"). Critically, **every "good set" in $G$ is also "good" in $G'$**.
    *   It suffices to prove the sufficiency on $G'$ because if a set $S$ is "bad" in $G'$, it is also "bad" in $G$ (Property 4).
3.  **Contradiction Strategy:** We assume $G'$ satisfies the Tutte condition (all sets are "good") but lacks a perfect matching. We aim to show that a perfect matching *must* exist, achieving a contradiction.

**Case 1: $G'$ has Universal Vertices $U$**
*   A universal vertex has degree $n-1$.
*   Assume $G' \setminus U$ decomposes into components that are all **cliques** (complete subgraphs).
*   The set $U$ is "good," meaning $o(G \setminus U) \leq |U|$.
*   **Matching Construction:**
    *   Vertices in **even components** of $G' \setminus U$ are matched among themselves (since they are cliques).
    *   For every **odd component**, one vertex is matched to a distinct vertex in $U$.
    *   The total number of vertices left unmatched in $U$ must be even (this follows from the total number of vertices $n$ being even). These remaining vertices in $U$ are then paired off among themselves (since $U$ consists of universal vertices, they are all adjacent).
    *   This construction exhibits a perfect matching, contradicting the assumption that $G'$ had no perfect matching.

**Case 2: The General Case (No Universal Vertices, or $G \setminus U$ isn't all cliques)**
*   We identify four specific vertices $x, y, u, v$ such that $(x, y) \notin E(G')$ and $(u, v) \notin E(G')$.
*   By the edge maximality of $G'$, $G' + (x, y)$ has a perfect matching $N$ (red matching) and $G' + (u, v)$ has a perfect matching $N'$ (blue matching).
*   The original graph $G'$ thus contains a **near perfect matching** $M$ (of size $n/2 - 1$) leaving $x$ and $y$ unmatched, and another near perfect matching $M'$ leaving $u$ and $v$ unmatched.
*   The final step involves using the near-perfect matchings $N$ and $N'$ to find an **augmenting path** starting at $x$ and ending in $y$ (by looking at the graph induced by the symmetric difference of $M$ and $N$), which would complete a perfect matching. (The details of finding this path are omitted in the notes, but the concept is key).

### 2. Tutte-Berge Formula (Maximum Matching Size)

The Tutte-Berge Formula generalizes Tutte’s theorem by quantifying the maximum size of a matching $M$.

**Definition:** The **deficiency** of a set $S$ is defined as $d(S) = o(G \setminus S) - |S|$.

**Key Observation:** The deficiency $d(S)$ must have the same parity as $n$ (the total number of vertices). Thus, $d(S)$ is even if $n$ is even.

**Lemma 2.1 (Tutte-Berge Formula):**
$$\max M = \frac{1}{2} \min_{S \subseteq V} \{n - d(S)\}$$
The maximum is over all matchings $M$, and the minimum is over all possible vertex sets $S$.

#### Proof Sketch of Inequality $\leq$ (Easy Direction)

1.  **Goal:** Prove that $2 \cdot \max M \leq n - d(S)$ for any set $S$.
2.  **Deficiency Implication:** If $d(S) > 0$ (meaning $S$ is a "bad set"), a maximum matching $M$ must leave at least $d(S)$ vertices unmatched. This is because the $d(S)$ "excess" odd components must contribute at least $d(S)$ unmatched vertices overall.
3.  **Bound:** The total number of vertices $n$ must be greater than or equal to the number of matched vertices ($2 \cdot \max M$) plus the number of unmatched vertices ($d(S)$).
4.  $n \geq 2 \cdot \max M + d(S)$.
5.  Rearranging gives $2 \cdot \max M \leq n - d(S)$.

#### Proof Sketch of Inequality $\geq$ (Hard Direction)

1.  **Goal:** Show that $\max M \geq \frac{1}{2} \min_{S \subseteq V} \{n - d(S)\}$.
2.  **Maximum Deficiency:** Let $S^*$ be the set that maximizes $d(S)$, and let $d = n - d(S^*)$. We want to show $\max M \geq d/2$.
3.  **Construct $G'$:** Construct a new graph $G'$ by taking $G$ and connecting a clique $K_d$ (of size $d$) to $G$.
4.  **Plan:** Prove that $G'$ admits a perfect matching. If $G'$ has a perfect matching, this implies that $G$ admits a matching that saturates $n - d$ vertices, because at most $d$ vertices of $G$ can be matched to the vertices in $K_d$.
5.  **Checking Tutte's Condition on $G'$:** We must show every set $S' \subseteq V(G')$ is "good" in $G'$.
    *   **Case 1: $S' = \emptyset$:** Since the number of vertices in $G'$ (which is $n + d$) is even (recall $n$ and $d(S)$ have the same parity, so $n$ and $d$ must have the same parity, thus $n+d$ is even), $o(V(G') \setminus S') \leq |S'|$, so $S' = \emptyset$ is good.
    *   **Case 2: $S'$ does not contain all of $V(K_d)$:** In this case, $G' \setminus S'$ has only one connected component (since the remaining vertices of $K_d$ keep everything connected). Since there is only one component, $o(G' \setminus S')$ is either 0 or 1. Thus $o(G' \setminus S') \leq 1 \leq |S'|$ (unless $|S'|=0$, covered in Case 1), so $S'$ is good.
    *   **Case 3: $S'$ contains all of $V(K_d)$:** Let $S' = S \cup V(K_d)$, where $S \subseteq V(G)$. $G' \setminus S'$ is simply $G \setminus S$. The number of odd components is $o(G' \setminus S') = o(G \setminus S)$.
        *   We need $o(G \setminus S) \leq |S'| = |S| + d$.
        *   Recall $d = n - d(S^*) \geq n - d(S) = n - (o(G \setminus S) - |S|)$ (since $d(S^*)$ is the *maximum* deficiency).
        *   We need $o(G \setminus S) \leq |S| + d$.
        *   Substituting the definition of deficiency: $o(G \setminus S) = d(S) + |S|$.
        *   We need $d(S) + |S| \leq |S| + d$.
        *   This simplifies to $d(S) \leq d$. Since $d = d(S^*)$, and $d(S^*)$ is the *maximum* deficiency, this inequality holds. Thus, $S'$ is good.
6.  **Conclusion:** Since $G'$ has a perfect matching, $G$ must have a matching of size $\geq n - d$, confirming the formula.

***

## Part 2: Connectivity, Cuts, and Paths

### 1. Definitions and Fundamental Bounds

| Concept | Definition | Source |
| :--- | :--- | :--- |
| **Connectivity $\kappa(G)$** | Minimum size of a **vertex cut** (separating set $S$) such that $G \setminus S$ is disconnected or has only one vertex. | |
| **Edge-Connectivity $\kappa'(G)$** | Minimum size of a **disconnecting set of edges**. | |
| **Edge Cut** | An edge set $[S, \bar{S}]$, where $S$ is a non-empty proper subset of $V(G)$. (Every minimal disconnecting set of edges is an edge cut). | |
| **Degree Minimum $\delta(G)$** | The minimum degree in $G$. | |

**Theorem: Connectivity Bounds**
If $G$ is a simple graph, then $\kappa(G) \leq \kappa'(G) \leq \delta(G)$.
*   **Proof Sketch for $\kappa'(G) \leq \delta(G)$:** Deleting all edges incident to a vertex $v$ with minimum degree $\delta(G)$ will certainly disconnect $v$ (or leave it isolated), forming a disconnecting set of size $\delta(G)$. Thus, the minimum size of a disconnecting set $\kappa'(G)$ must be less than or equal to $\delta(G)$.

### 2. Menger’s Theorem (Relationship between Cuts and Paths)

Menger’s Theorem links vertex cuts with the number of internally disjoint paths between two vertices.

**Definitions:**
*   An $x, y$-cut $S$ is a set of vertices such that $G \setminus S$ has no $x, y$-path.
*   $x, y$-paths are **internally disjoint** if they share no common internal vertices.
*   $\kappa(x, y)$ is the minimum size of an $x, y$-cut.
*   $\lambda(x, y)$ is the maximum size of a set of pairwise internally disjoint $x, y$-paths.

**Theorem (Menger):** If $x$ and $y$ are vertices of a graph $G$ and $xy \notin E(G)$, then the minimum size of an $x, y$-cut equals the maximum number of pairwise internally disjoint $x, y$-paths ($\kappa(x, y) = \lambda(x, y)$). The analogue also holds for edge-disjoint paths.

### 3. Characterization of 2-Connected Graphs

For a graph $G$ with at least three vertices, the following four conditions are equivalent and characterize 2-connected graphs:

1.  $G$ is connected and has no **cut-vertex**. (A cut-vertex increases the number of components upon deletion).
2.  For all $x, y \in V(G)$, there are **internally disjoint $x, y$-paths**.
3.  For all $x, y \in V(G)$, there is a **cycle through $x$ and $y$**.
4.  $\delta(G) \geq 1$, and **every pair of edges in $G$ lies on a common cycle**.

***

## Part 3: Trees, Cycles, and Degree Theorems

### 1. Tree Characterizations (Most Important for Trees)

A tree is defined as a connected acyclic graph (no cycles).

**Theorem: Equivalent Characterizations of a Tree**
For an $n$-vertex graph $G$ ($n \geq 1$), the following conditions are equivalent (and characterize trees with $n$ vertices):

*   (A) $G$ is connected and has no cycles.
*   (B) $G$ is connected and has $n - 1$ edges.
*   (C) $G$ has $n - 1$ edges and no cycles.
*   (D) For any $u, v \in V(G)$, $G$ has **exactly one** $u, v$-path.

**Corollaries derived from these characteristics:**
*   Every edge of a tree is a **cut-edge**.
*   Adding one edge to a tree forms exactly one cycle.
*   Every connected graph contains a **spanning tree**.

**Proof of Tree Leaf Property:**
**Theorem:** Every tree with maximum degree $\Delta > 1$ has at least $\Delta$ vertices of degree 1 (leaves).

### 2. Cycle and Bipartite Characterizations

**Theorem (Bipartite Graph Characterization):** A graph $G$ is bipartite **if and only if** it has no odd cycle.

*   This theorem relies on the lemma that **every closed odd walk contains an odd cycle**.
*   **Proof of Cycle Existence:** If every vertex of a graph $G$ has degree at least 2, then $G$ must contain a cycle.

**Theorem (Cut-Edge Characterization):** An edge is a **cut-edge** (its deletion increases the number of components) **if and only if** it belongs to no cycle.

### 3. Degree-Sum Formula and Consequences

**Proposition (Degree-Sum Formula):** For a graph $G$, the sum of the degrees of all vertices equals twice the number of edges:
$$\sum_{v \in V(G)} d(v) = 2e(G)$$

**Corollaries:**
*   Every graph has an **even number of vertices of odd degree**.
*   No graph of odd order ($n$ is odd) is regular with odd degree.
*   A $k$-regular graph with $n$ vertices has $nk/2$ edges.

### 4. Counting Trees

**Cayley’s Formula:** For a labeled set $S$ of size $n$, there are **$n^{n-2}$** trees with vertex set $S$.
*   This is related to the **Prüfer code**, which is a sequence of length $n-2$ that uniquely determines a tree on a labeled vertex set.

**Matrix Tree Theorem:** Provides a method for counting the number of spanning trees, $\tau(G)$.
*   Let $Q$ be the matrix where $Q_{i, j}$ is $-a_{i, j}$ (negative of the number of edges between $v_i$ and $v_j$) when $i \neq j$, and $d(v_i)$ when $i = j$.
*   If $Q^*$ is obtained by deleting row $s$ and column $t$ of $Q$, then $\tau(G) = (-1)^{s+t} \text{det } Q^*$.

***

## Part 4: Matchings, Covers, and Independent Sets

### 1. Optimal Value Relationships

| Notation | Definition | Source |
| :--- | :--- | :--- |
| $\alpha(G)$ | Maximum size of an **independent set** (independence number). | |
| $\beta(G)$ | Minimum size of a **vertex cover**. | |
| $\alpha'(G)$ | Maximum size of a **matching**. | |
| $\beta'(G)$ | Minimum size of an **edge cover**. | |
| $n(G)$ | Number of vertices. | |

**Fundamental Lemma (Independent Set / Vertex Cover Duality):**
$S \subseteq V(G)$ is an independent set **if and only if** $\bar{S}$ (the complement of $S$) is a vertex cover.
**Result:** $\alpha(G) + \beta(G) = n(G)$.

**Theorem (König, Egerváry — Bipartite Graphs):**
If $G$ is a **bipartite graph**, then the maximum size of a matching equals the minimum size of a vertex cover:
$$\alpha'(G) = \beta(G)$$

**Theorem (Gallai — General Graphs):**
If $G$ is a graph without isolated vertices, then the maximum matching size plus the minimum edge cover size equals the number of vertices:
$$\alpha'(G) + \beta'(G) = n(G)$$

### 2. Augmenting Paths and Symmetric Difference

*   An **$M$-alternating path** alternates between edges in matching $M$ and edges not in $M$.
*   An **$M$-augmenting path** is an $M$-alternating path whose endpoints are unsaturated by $M$.

**Theorem (Augmenting Path):** A matching $M$ in $G$ is a maximum matching **if and only if** $G$ has no $M$-augmenting path.

**Lemma (Symmetric Difference):** Every component of the symmetric difference of two matchings, $M \triangle M'$, is either a **path** or an **even cycle**.

***

## Part 5: Potential Exam Questions

These questions are structured based on the essential proofs, definitions, and application problems mentioned in your notes.

### I. Proofs and Detailed Derivations (High Priority)

1.  **Tutte’s Theorem Necessity Proof:** Prove that if a graph $G$ has a perfect matching $M$, then for any $S \subseteq V$, $o(G \setminus S) \leq |S|$. (This is the most fully detailed proof provided in the sources).
2.  **Degree Sum Formula:** Prove $\sum_{v \in V(G)} d(v) = 2e(G)$ and derive the corollary that every graph has an even number of vertices of odd degree.
3.  **Connectivity Inequality:** Prove that for a simple graph $G$, $\kappa(G) \leq \kappa'(G) \leq \delta(G)$.
4.  **Tree Leaves:** Prove that every tree with maximum degree $\Delta > 1$ has at least $\Delta$ vertices of degree 1.
5.  **Cycle Decomposition:** Let $C$ and $C'$ be cycles in a graph $G$. Prove that the symmetric difference $C \triangle C'$ decomposes into cycles.
6.  **Independent Set/Vertex Cover Duality:** Prove that $S \subseteq V(G)$ is an independent set iff $\bar{S}$ is a vertex cover, leading to $\alpha(G) + \beta(G) = n(G)$.

### II. Definitions and Equivalences (Crucial Concepts)

7.  **Tree Characterization:** State and prove the equivalence of two characteristics of a tree (e.g., $G$ is connected and acyclic **iff** $G$ is connected and has $n-1$ edges).
8.  **2-Connected Graph Characterization:** State the four equivalent conditions characterizing 2-connected graphs.
9.  **Bipartite Characterization:** Prove that a graph $G$ is bipartite if and only if it has no odd cycle.
10. **Menger's Theorem Application:** State Menger's Theorem relating the minimum size of an $x, y$-cut to the maximum number of internally disjoint $x, y$-paths.

### III. Application and Computation

11. **Tutte-Berge Application:** Given a general graph $G$, identify a set $S$ that maximizes the deficiency $d(S)$ and calculate the maximum size of a matching using the formula $\max M = \frac{1}{2} \min_{S \subseteq V} \{n - d(S)\}$.
12. **Bipartite Matching/Cover:** Given a bipartite graph, find a maximum matching. Use **König's theorem** to confirm its maximality by identifying a minimum vertex cover, explaining the correlation.
13. **Diameter and Radius:** Compute the diameter and radius of the bi-clique $K_{m,n}$.
14. **Cycle Structure:** Describe the structure of the graph $H = (V(G), M \triangle N)$, where $M$ and $N$ are two maximum matchings.
15. **Graph Construction:** Draw a graph of even order that does not have a perfect matching. Justify why it fails Tutte's condition.
16. **Cayley's Formula:** Apply Cayley's Formula to count the number of distinct labeled trees on $n$ vertices.
17. **Graph Components:** Prove that every graph with $n$ vertices and $k$ edges has at least $n - k$ components.
