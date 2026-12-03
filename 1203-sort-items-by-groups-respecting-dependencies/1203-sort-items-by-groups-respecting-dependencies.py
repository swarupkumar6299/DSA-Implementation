from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * m

        # Build graphs
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        def topo_sort(nodes, graph, indegree):
            q = deque()

            for node in nodes:
                if indegree[node] == 0:
                    q.append(node)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == len(nodes) else []

        group_order = topo_sort(range(m), group_graph, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(range(n), item_graph, item_indegree)
        if not item_order:
            return []

        group_to_items = defaultdict(list)

        for item in item_order:
            group_to_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(group_to_items[g])

        return result