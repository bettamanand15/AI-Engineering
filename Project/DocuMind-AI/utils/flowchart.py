""" from graphviz import Digraph
import re
import os

def extract_steps(text):
    sentences = re.split(r'\.|\n', text)
    steps = [s.strip() for s in sentences if len(s.strip()) > 25]

    return steps[:5]


def generate_flowchart(text, output_path="static/flowchart"):
    steps = extract_steps(text)

    dot = Digraph(format="png")

    for i, step in enumerate(steps):
        dot.node(str(i), step)

        if i > 0:
            dot.edge(str(i-1), str(i))

    file_path = dot.render(output_path, cleanup=True)
    return file_path """

from graphviz import Digraph
import re

def extract_steps(text):
    sentences = re.split(r'\.|\n', text)
    steps = [s.strip() for s in sentences if len(s.strip()) > 30]
    return steps[:6]


def generate_flowchart(text, output_path="static/flowchart"):
    steps = extract_steps(text)

    dot = Digraph(format="png")

    # Start
    dot.node("start", "Start", shape="oval", style="filled", color="lightblue")

    prev = "start"

    for i, step in enumerate(steps):
        node_id = f"step{i}"
        dot.node(node_id, step, shape="box", style="rounded,filled", color="lightyellow")
        dot.edge(prev, node_id)
        prev = node_id

    # End
    dot.node("end", "End", shape="oval", style="filled", color="lightblue")
    dot.edge(prev, "end")

    file_path = dot.render(output_path, cleanup=True)
    return file_path