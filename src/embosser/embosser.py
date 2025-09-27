import os
import ast
import sys
import inspect

from graffito import graffiti

def emboss(elem: callable, name: str = "", checksum: str = ""):
    if os.path.exists(elem):
        src = open(elem, "r").read()
    else:
        src = inspect.getsource(elem)
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) or isinstance(node, ast.ClassDef):
            if name == node.name:
                node.decorator_list.append(ast.Name(checksum))
    mod = ast.unparse(tree)
