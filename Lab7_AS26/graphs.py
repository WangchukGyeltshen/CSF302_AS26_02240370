"""
CSF302 Lab 7 - Q3: Shortest Paths and Minimum Spanning Trees
Student: Wangchuk Gyeltshen (02240370)

Usage:
    python graphs.py                         everything (Dijkstra on graph.txt from s)
    python graphs.py dijkstra FILE SOURCE    only Dijkstra on your own graph file
Graph file format: one directed edge per line "u v weight"; # starts a comment.
"""
import heapq
import random
import sys
import time

STUDENT_ID_370 = "02240370"


# ---------------------------------------------------------------
# Q3.1 Dijkstra with a binary heap
# ---------------------------------------------------------------
def read_graph_370(path_370):
    """Returns adjacency list {u: [(v, w), ...]} for a directed graph."""
    adj_370 = {}
    with open(path_370, encoding="utf-8") as f_370:
        for line_370 in f_370:
            line_370 = line_370.split("#")[0].strip()
            if not line_370:
                continue
            u_370, v_370, w_370 = line_370.split()
            adj_370.setdefault(u_370, []).append((v_370, float(w_370)))
            adj_370.setdefault(v_370, [])
    return adj_370


def dijkstra_370(adj_370, source_370):
    """Binary-heap Dijkstra. Each vertex is finished (made final) once, the first
    time it is popped. Later, outdated heap entries are skipped."""
    dist_370 = {v_370: float("inf") for v_370 in adj_370}
    prev_370 = {v_370: None for v_370 in adj_370}
    dist_370[source_370] = 0
    done_370 = set()
    heap_370 = [(0, source_370)]
    while heap_370:
        d_370, u_370 = heapq.heappop(heap_370)
        if u_370 in done_370:
            continue                            # stale entry
        done_370.add(u_370)
        for v_370, w_370 in adj_370[u_370]:
            if v_370 in done_370:
                continue                        # finished vertices are never changed
            if d_370 + w_370 < dist_370[v_370]:
                dist_370[v_370] = d_370 + w_370
                prev_370[v_370] = u_370
                heapq.heappush(heap_370, (dist_370[v_370], v_370))
    return dist_370, prev_370


def path_to_370(prev_370, target_370):
    path_370 = []
    while target_370 is not None:
        path_370.append(target_370)
        target_370 = prev_370[target_370]
    return list(reversed(path_370))


def print_shortest_paths_370(adj_370, source_370, dist_370, prev_370):
    print(f"{'vertex':>8} {'distance':>9}  path")
    for v_370 in sorted(adj_370):
        if dist_370[v_370] == float("inf"):
            print(f"{v_370:>8} {'inf':>9}  unreachable")
        else:
            print(f"{v_370:>8} {dist_370[v_370]:>9g}  "
                  f"{' -> '.join(path_to_370(prev_370, v_370))}")


def bellman_ford_370(adj_370, source_370):
    """Correct with negative edges (no negative cycles). Used only as a check."""
    dist_370 = {v_370: float("inf") for v_370 in adj_370}
    prev_370 = {v_370: None for v_370 in adj_370}
    dist_370[source_370] = 0
    for _ in range(len(adj_370) - 1):
        for u_370 in adj_370:
            for v_370, w_370 in adj_370[u_370]:
                if dist_370[u_370] + w_370 < dist_370[v_370]:
                    dist_370[v_370] = dist_370[u_370] + w_370
                    prev_370[v_370] = u_370
    return dist_370, prev_370


# ---------------------------------------------------------------
# Q3.2 Kruskal (union-find) and Prim (heap)
# ---------------------------------------------------------------
class UnionFind370:
    """Disjoint sets with path compression and union by rank."""
    def __init__(self, n_370):
        self.parent_370 = list(range(n_370))
        self.rank_370 = [0] * n_370

    def find_370(self, x_370):
        root_370 = x_370
        while self.parent_370[root_370] != root_370:
            root_370 = self.parent_370[root_370]
        while self.parent_370[x_370] != root_370:          # path compression
            self.parent_370[x_370], x_370 = root_370, self.parent_370[x_370]
        return root_370

    def union_370(self, a_370, b_370):
        ra_370, rb_370 = self.find_370(a_370), self.find_370(b_370)
        if ra_370 == rb_370:
            return False                                    # already connected
        if self.rank_370[ra_370] < self.rank_370[rb_370]:   # union by rank
            ra_370, rb_370 = rb_370, ra_370
        self.parent_370[rb_370] = ra_370
        if self.rank_370[ra_370] == self.rank_370[rb_370]:
            self.rank_370[ra_370] += 1
        return True


def kruskal_370(n_370, edges_370):
    """edges = [(w, u, v)]. Add edges from lightest to heaviest, skipping any edge
    that would make a cycle. Stops as soon as n-1 edges are chosen."""
    uf_370 = UnionFind370(n_370)
    total_370, tree_370 = 0, []
    for w_370, u_370, v_370 in sorted(edges_370):
        if uf_370.union_370(u_370, v_370):
            total_370 += w_370
            tree_370.append((u_370, v_370, w_370))
            if len(tree_370) == n_370 - 1:
                break
    return total_370, tree_370


def build_adjacency_370(n_370, edges_370):
    adj_370 = [[] for _ in range(n_370)]
    for w_370, u_370, v_370 in edges_370:
        adj_370[u_370].append((w_370, v_370))
        adj_370[v_370].append((w_370, u_370))
    return adj_370


def prim_370(n_370, adj_370, start_370=0):
    """Grow one tree from start. The heap holds (edge weight, vertex);
    entries for vertices already in the tree are skipped (lazy deletion)."""
    in_tree_370 = [False] * n_370
    heap_370 = [(0, start_370)]
    total_370, count_370 = 0, 0
    while heap_370 and count_370 < n_370:
        w_370, v_370 = heapq.heappop(heap_370)
        if in_tree_370[v_370]:
            continue
        in_tree_370[v_370] = True
        total_370 += w_370
        count_370 += 1
        for w2_370, x_370 in adj_370[v_370]:
            if not in_tree_370[x_370]:
                heapq.heappush(heap_370, (w2_370, x_370))
    return total_370


def random_connected_graph_370(n_370, m_370, max_w_370=1000):
    """A random spanning tree (so it is connected) plus extra random edges,
    no repeated pairs. Returns [(w, u, v)]."""
    pairs_370 = set()
    order_370 = list(range(n_370))
    random.shuffle(order_370)
    for i_370 in range(1, n_370):
        a_370, b_370 = order_370[i_370], order_370[random.randrange(i_370)]
        pairs_370.add((min(a_370, b_370), max(a_370, b_370)))
    m_370 = min(m_370, n_370 * (n_370 - 1) // 2)
    while len(pairs_370) < m_370:
        a_370, b_370 = random.sample(range(n_370), 2)
        pairs_370.add((min(a_370, b_370), max(a_370, b_370)))
    return [(random.randint(1, max_w_370), a_370, b_370) for a_370, b_370 in pairs_370]


# ---------------------------------------------------------------
# Demos
# ---------------------------------------------------------------
def dijkstra_demo_370(path_370, source_370):
    print("=" * 78)
    print(f"Q3.1 Dijkstra on {path_370} from source {source_370}")
    print("=" * 78)
    adj_370 = read_graph_370(path_370)
    for u_370 in sorted(adj_370):
        print(f"  {u_370}: " + ", ".join(f"{v}({w:g})" for v, w in adj_370[u_370]))
    print()
    dist_370, prev_370 = dijkstra_370(adj_370, source_370)
    print_shortest_paths_370(adj_370, source_370, dist_370, prev_370)
    print()


def mst_check_370():
    print("=" * 78)
    print("Q3.3 Kruskal vs Prim total weight on random connected graphs")
    print("=" * 78)
    random.seed(370)
    print(f"{'V':>5} {'E':>6} | {'Kruskal':>9} {'Prim':>9} | same")
    all_same_370 = True
    for n_370, m_370 in [(5, 7), (10, 20), (20, 50), (50, 100), (100, 400),
                         (200, 1000), (500, 5000), (1000, 3000)]:
        for trial_370 in range(3):
            edges_370 = random_connected_graph_370(n_370, m_370)
            k_370, tree_370 = kruskal_370(n_370, edges_370)
            p_370 = prim_370(n_370, build_adjacency_370(n_370, edges_370))
            same_370 = k_370 == p_370 and len(tree_370) == n_370 - 1
            all_same_370 &= same_370
            if trial_370 == 0:
                print(f"{n_370:>5} {len(edges_370):>6} | {k_370:>9,} {p_370:>9,} | "
                      f"{'YES' if same_370 else 'NO'}")
    print(f"\n24 random graphs (3 per size): all totals equal = {all_same_370}\n")


def mst_timing_370():
    print("=" * 78)
    print("Q3.4 Kruskal vs Prim timing, V = 1,000 (average of 5 runs, seconds)")
    print("=" * 78)
    random.seed(370)
    n_370 = 1000
    print(f"{'graph':<8} {'E':>8} | {'Kruskal':>9} | {'Prim':>9} {'(+ adj list)':>13} | "
          f"same total")
    for label_370, m_370 in [("sparse", 3 * n_370), ("dense", n_370 * n_370 // 4)]:
        edges_370 = random_connected_graph_370(n_370, m_370, max_w_370=10**6)
        t_k_370 = t_p_370 = t_adj_370 = 0.0
        for _ in range(5):
            t0_370 = time.perf_counter()
            k_370, _ = kruskal_370(n_370, edges_370)
            t_k_370 += time.perf_counter() - t0_370
            t0_370 = time.perf_counter()
            adj_370 = build_adjacency_370(n_370, edges_370)
            t_adj_370 += time.perf_counter() - t0_370
            t0_370 = time.perf_counter()
            p_370 = prim_370(n_370, adj_370)
            t_p_370 += time.perf_counter() - t0_370
        print(f"{label_370:<8} {len(edges_370):>8,} | {t_k_370 / 5:>9.4f} | "
              f"{t_p_370 / 5:>9.4f} {(t_p_370 + t_adj_370) / 5:>13.4f} | "
              f"{'YES' if k_370 == p_370 else 'NO'}")
        # how far down the sorted list Kruskal had to go
        uf_370, used_370 = UnionFind370(n_370), 0
        for i_370, (w_370, u_370, v_370) in enumerate(sorted(edges_370), start=1):
            if uf_370.union_370(u_370, v_370):
                used_370 += 1
                if used_370 == n_370 - 1:
                    print(f"{'':<8} Kruskal stopped after checking {i_370:,} of "
                          f"{len(edges_370):,} sorted edges ({i_370 / len(edges_370):.1%})")
                    break
    print()


def negative_edge_demo_370():
    print("=" * 78)
    print("Q3.5 Dijkstra with one negative edge (negative_graph.txt, source A)")
    print("=" * 78)
    adj_370 = read_graph_370("negative_graph.txt")
    for u_370 in sorted(adj_370):
        print(f"  {u_370}: " + ", ".join(f"{v}({w:g})" for v, w in adj_370[u_370]))
    print("\nDijkstra:")
    d_370, p_370 = dijkstra_370(adj_370, "A")
    print_shortest_paths_370(adj_370, "A", d_370, p_370)
    print("\nBellman-Ford (correct answer):")
    bd_370, bp_370 = bellman_ford_370(adj_370, "A")
    print_shortest_paths_370(adj_370, "A", bd_370, bp_370)
    wrong_370 = [v for v in adj_370 if d_370[v] != bd_370[v]]
    print(f"\nVertices where Dijkstra is wrong: {', '.join(sorted(wrong_370))}\n")


if __name__ == "__main__":
    print(f"CSF302 Lab 7 Q3 - Student {STUDENT_ID_370}\n")
    if len(sys.argv) == 4 and sys.argv[1] == "dijkstra":
        dijkstra_demo_370(sys.argv[2], sys.argv[3])
    else:
        dijkstra_demo_370("graph.txt", "s")
        mst_check_370()
        mst_timing_370()
        negative_edge_demo_370()
