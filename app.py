from graphlib import TopologicalSorter


def run(deps, agents, budget):
    graph = {name: tuple(inputs) for name, inputs in deps.items()}
    order = tuple(TopologicalSorter(graph).static_order())
    if len(order) > budget or set(order) != set(graph) or set(graph) != set(agents):
        raise ValueError("check dependencies, agents and budget")
    results = {}
    for name in order:
        results[name] = agents[name]({key: results[key] for key in graph[name]})
    return results
