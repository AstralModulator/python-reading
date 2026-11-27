from os import listdir
from os.path import join, isfile
from collections import deque

def breadth_first_traversal(dir: str):
    """Prints the name of the files in the said directory"""
    search_queue = deque([dir])
    while search_queue:
        searching = search_queue.popleft()
        for files in sorted(listdir(searching)):
            fullpath = join(searching, files)
            if isfile(fullpath):
                print(fullpath)
            else:
                search_queue.append(fullpath)

def depth_first_traversal(dir: str):
    """Prints the name of th files in the said direcotry"""
    search_queue = deque([dir])
    while search_queue:
        searching = search_queue.popleft()
        for files in sorted(listdir(searching)):
            fullpath = join(searching, files)
            if isfile(fullpath):
                print(fullpath)
            else:
                depth_first_traversal(fullpath)



