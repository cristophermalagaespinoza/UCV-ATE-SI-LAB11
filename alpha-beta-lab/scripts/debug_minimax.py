from src.minimax import minimax
from src.game_tree import medium_tree, ordered_tree_for_pruning, sample_tree


def trace_tree(tree, name):
    print(f"\nDefault {name} -> minimax result: {minimax(tree)}")
    print(f"Start True {name} -> minimax result: {minimax(tree, True)}")
    print(f"Start False {name} -> minimax result: {minimax(tree, False)}")


if __name__ == '__main__':
    trace_tree(sample_tree(), 'sample_tree')
    trace_tree(medium_tree(), 'medium_tree')
    trace_tree(ordered_tree_for_pruning(), 'ordered_tree_for_pruning')
