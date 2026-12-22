# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


from collections import defaultdict, deque

class Solution:
    def build_graph(self, node, graph, start, target):
        if node is None:
            return target

        if node.val == start:
            target = node

        if node.left:
            graph[node].append(node.left)
            graph[node.left].append(node)

            target = self.build_graph(
                node.left, graph, start, target
            )

        if node.right:
            graph[node].append(node.right)
            graph[node.right].append(node)

            target = self.build_graph(
                node.right, graph, start, target
            )

        return target

    def amountOfTime(self, root, start):
        if root is None:
            return 0

        graph = defaultdict(list)

        target = self.build_graph(root, graph, start, None)

        if target is None:
            return 0

        nodes_queue = deque([target])
        burned = {target}

        time = 0

        while nodes_queue:
            level_size = len(nodes_queue)
            spread = False

            for _ in range(level_size):
                node = nodes_queue.popleft()

                for neighbor in graph[node]:
                    if neighbor not in burned:
                        burned.add(neighbor)
                        nodes_queue.append(neighbor)
                        spread = True

            if spread:
                time += 1

        return time

