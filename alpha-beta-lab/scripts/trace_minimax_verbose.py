from src.game_tree import medium_tree, ordered_tree_for_pruning


def trace_minimax(node, maximizing_player, depth=0):
    indent = '  ' * depth
    if isinstance(node, int):
        print(f"{indent}Leaf {node}")
        return node

    print(f"{indent}Node depth {depth}, maximizing={maximizing_player}, children={len(node)}")
    values = []
    for child in node:
        val = trace_minimax(child, not maximizing_player, depth+1)
        values.append(val)
        print(f"{indent}  child returned {val}")

    chosen = max(values) if maximizing_player else min(values)
    print(f"{indent} => chosen {chosen}")
    return chosen


if __name__ == '__main__':
    print('--- medium_tree starting maximizing=True')
    trace_minimax(medium_tree(), True)
    print('\n--- medium_tree starting maximizing=False')
    trace_minimax(medium_tree(), False)

    print('\n--- ordered_tree starting maximizing=True')
    trace_minimax(ordered_tree_for_pruning(), True)
    print('\n--- ordered_tree starting maximizing=False')
    trace_minimax(ordered_tree_for_pruning(), False)
