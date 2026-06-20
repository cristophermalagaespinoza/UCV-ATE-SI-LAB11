from src.game_tree import sample_tree, medium_tree, ordered_tree_for_pruning

def classic(node, maximizing=True):
    if isinstance(node, int):
        return node
    results = [classic(child, not maximizing) for child in node]
    return max(results) if maximizing else min(results)

def no_toggle_first(node, maximizing=True):
    if isinstance(node, int):
        return node
    results = [no_toggle_first(child, maximizing) for child in node]
    return max(results) if maximizing else min(results)

def bottom_up(node, bottom_is_max=True):
    def depth(n):
        if isinstance(n, int):
            return 0
        return 1 + max(depth(c) for c in n)
    d = depth(node)
    def eval_n(n, depth_from_root):
        if isinstance(n, int):
            return n
        depth_from_leaf = d - depth_from_root
        is_max = (depth_from_leaf % 2 == 1) == bottom_is_max
        results = [eval_n(c, depth_from_root+1) for c in n]
        return max(results) if is_max else min(results)
    return eval_n(node, 0)

for name, fn in [('classic', classic), ('no_toggle_first', no_toggle_first), ('bottom_max', lambda n: bottom_up(n, True)),('bottom_min', lambda n: bottom_up(n, False))]:
    print(name, 'sample', fn(sample_tree()), 'medium', fn(medium_tree()), 'ordered', fn(ordered_tree_for_pruning()))
