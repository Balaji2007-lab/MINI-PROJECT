# -----------------------------------------------------------
# WORD LADDER PUZZLE SOLVER USING BREADTH-FIRST SEARCH (BFS)
# -----------------------------------------------------------
# Author : <Your Name>
# Institution : Rajalakshmi Institute of Technology
# Department : Artificial Intelligence and Data Science
# -----------------------------------------------------------

from collections import deque
import time


def is_one_letter_diff(word1, word2):
    """Check if two words differ by exactly one letter."""
    if len(word1) != len(word2):
        return False
    count = sum(a != b for a, b in zip(word1, word2))
    return count == 1


def build_graph(word_list):
    """Build an adjacency list for all words differing by one letter."""
    graph = {word: [] for word in word_list}
    for word in word_list:
        for other in word_list:
            if word != other and is_one_letter_diff(word, other):
                graph[word].append(other)
    return graph


def bfs_shortest_path(start, end, graph):
    """Find the shortest transformation path using BFS on the graph."""
    start_time = time.time()

    if end not in graph:
        print(f"❌ The target word '{end}' is not in the dictionary!")
        return None

    if start not in graph:
        print(f"❌ The start word '{start}' is not in the dictionary!")
        return None

    queue = deque([[start]])
    visited = set([start])

    print("\n🔍 BFS Traversal Starting...\n")

    while queue:
        path = queue.popleft()
        word = path[-1]
        print(f"Exploring path: {path}")

        if word == end:
            print("\n✅ Target word found!")
            print(f"Time taken: {round(time.time() - start_time, 4)} seconds")
            print(f"Total words explored: {len(visited)}\n")
            return path

        for neighbor in graph[word]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    print("\n❌ No transformation found!")
    return None


def display_graph(graph):
    """Display the adjacency list of the graph."""
    print("\n📊 GRAPH REPRESENTATION (Adjacency List)")
    print("-------------------------------------------------------")
    for word, neighbors in graph.items():
        print(f"{word} → {', '.join(neighbors) if neighbors else 'No connections'}")
    print("-------------------------------------------------------\n")


def main():
    print("-------------------------------------------------------")
    print("         WORD LADDER PUZZLE SOLVER USING BFS")
    print("-------------------------------------------------------")

    word_list = [
        "hit", "hot", "dot", "dog", "cog", "lot", "log",
        "lit", "lie", "pie", "pig", "fig", "fog", "bag", "bog"
    ]

    start = input("Enter the start word: ").strip().lower()
    end = input("Enter the end word: ").strip().lower()

    # Ensure same length
    if len(start) != len(end):
        print("\n❌ Error: Start and end words must be of the same length!")
        return

    print("\nBuilding graph...")
    graph = build_graph(word_list)
    print("✅ Graph built successfully!")
    print(f"Total words in dictionary: {len(word_list)}")

    # Display the graph structure
    display_graph(graph)

    # Perform BFS
    path = bfs_shortest_path(start, end, graph)

    if path:
        print("-------------------------------------------------------")
        print("🎯 SHORTEST TRANSFORMATION FOUND")
        print("-------------------------------------------------------")
        print(" → ".join(path))
        print(f"\nTotal steps (including start & end): {len(path)}")
        print("-------------------------------------------------------")
    else:
        print("No valid transformation found.")


if __name__ == "__main__":
    main()
