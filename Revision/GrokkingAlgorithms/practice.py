from collections import deque
from os import listdir, path


def print_tree(project_path: str) -> None:
    """
    Prints the Tree of the given project_path.
    """
    to_search = deque()
    to_search += [project_path]
    while to_search:
        searching = to_search.popleft()
        for x in sorted(listdir(searching)):
            new_path = path.join(searching, x)
            if path.isfile(new_path):
                print(x)
            else:
                to_search.append(new_path)


def print_tree_dfs(project_path) -> None:
    """
    Prints the Tree of the given project using DFS.
    """
    for x in sorted(listdir(project_path)):
        new_path = path.join(project_path, x)
        if path.isfile(new_path):
            print(x)
        else:
            print_tree_dfs(new_path)


if __name__ == "__main__":
    print("dfs")
    print_tree_dfs("/home/arch-btw/Downloads/traversal_test/")
    print("bfs")
    print_tree("/home/arch-btw/Downloads/traversal_test/")
