"""
    Implements Djkistras ALgorithm. First Attempt Brute.
"""
import math

def djkistras(graph: dict[str, dict[str, int]]) -> tuple[dict[str, int], dict[str, str]]:
    """
        Calculates the cost table and parents table for the Djkistras algorithm for the given input graph.

        >>> graph = {
        ...     'start': {'A': 6, 'B': 2},
        ...     'A': {'Fin': 1},
        ...     'B': {'A': 3, 'Fin': 5},
        ...     'Fin': {},
        ... }
        >>> costs, parents = djkistras(graph)
        >>> costs == {'A': 5, 'B': 2, 'Fin': 6}
        True
        >>> parents == {'A': 'B', 'B': 'start', 'Fin': 'A'}
        True

        Single edge:

        >>> costs, parents = djkistras({'start': {'A': 4}, 'A': {}})
        >>> costs
        {'A': 4}
        >>> parents
        {'A': 'start'}

        A direct edge that is more expensive than a detour:

        >>> graph = {
        ...     'start': {'A': 1, 'Fin': 10},
        ...     'A': {'Fin': 2},
        ...     'Fin': {},
        ... }
        >>> costs, parents = djkistras(graph)
        >>> costs['Fin'], parents['Fin']
        (3, 'A')

        Unreachable node:

        >>> graph = {'start': {'A': 1}, 'A': {}, 'C': {}}
        >>> costs, parents = djkistras(graph)
        >>> costs['C'], parents['C']
        (inf, '-')
    """
    cost_table, parent_table = get_cost_parent_table(graph)
    node = find_cheapest_node(cost_table)
    processed = set()
    while node is not None:
        cost = cost_table[node]
        neighbors = graph[node]
        for key, value in neighbors.items():
            new_cost = cost + value
            if new_cost < cost_table[key]:
                cost_table[key] = new_cost
                parent_table[key] = node
        processed.add(node)
        node = find_cheapest_node(cost_table, processed = processed)
    return cost_table, parent_table

def get_cost_parent_table(graph: dict[str, dict[str, int]]) -> tuple[dict[str, int], dict[str, str]]:
    """
        Returns initial cost and parent table for djkistras Algorithm

        >>> graph = {
        ...     'start': {'A': 6, 'B': 2},
        ...     'A': {'Fin': 1},
        ...     'B': {'A': 3, 'Fin': 5},
        ...     'Fin': {},
        ... }
        >>> costs, parents = get_cost_parent_table(graph)
        >>> costs
        {'A': 6, 'B': 2, 'Fin': inf}
        >>> parents
        {'A': 'start', 'B': 'start', 'Fin': '-'}

        A node that start has no edge to:

        >>> costs, parents = get_cost_parent_table({'start': {'A': 1}, 'A': {}, 'C': {}})
        >>> costs
        {'A': 1, 'C': inf}
        >>> parents
        {'A': 'start', 'C': '-'}

        Start with no edges at all:

        >>> costs, parents = get_cost_parent_table({'start': {}, 'A': {}})
        >>> costs
        {'A': inf}
        >>> parents
        {'A': '-'}
    """
    cost_table = {}
    parent_table = {}
    for key, value in graph.items():
        if key == 'start':
            for key_1, value_1 in graph[key].items():
                cost_table[key_1] = value_1
                parent_table[key_1] = 'start'
            continue
        if key in cost_table:
            continue
        cost_table[key] = math.inf
        parent_table[key] = '-'
    return cost_table, parent_table


def find_cheapest_node(cost_table: dict[str, int], processed: set[str] = set()) -> str:
    """
        Returns the node with the chepest cost which has not been processes yet.

        >>> find_cheapest_node({'A': 6, 'B': 2, 'Fin': math.inf})
        'B'

        Cheapest node listed first:

        >>> find_cheapest_node({'B': 2, 'A': 6, 'Fin': math.inf})
        'B'

        Cheapest node listed last:

        >>> find_cheapest_node({'A': 6, 'Fin': 9, 'B': 2})
        'B'

        Processed nodes are skipped:

        >>> find_cheapest_node({'A': 6, 'B': 2, 'Fin': math.inf}, processed={'B'})
        'A'

        Everything processed:

        >>> find_cheapest_node({'A': 1}, processed={'A'}) is None
        True

        Only unreachable nodes left:

        >>> find_cheapest_node({'A': math.inf}) is None
        True
    """
    smallest = math.inf
    node = None
    for key, value in cost_table.items():
        if key in processed:
            continue
        if value < smallest:
            node = key
            smallest = value
    return node

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose = True)
    graph = {}
    graph['start'] = {}
    graph['start']['A'] = 6
    graph['start']['B'] = 2
    graph['A'] = {}
    graph['A']['Fin'] = 1
    graph['B'] = {}
    graph['B']['A'] = 3
    graph['B']['Fin'] = 5
    graph['Fin'] = {}
    cost_table, parent_table = djkistras(graph)
    for key, value in cost_table.items():
        print(key, value)
    for key, value in parent_table.items():
        print(key, value)
    



