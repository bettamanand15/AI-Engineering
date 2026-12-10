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

""" from graphviz import Digraph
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
    return file_path """


from graphviz import Digraph
import re

def extract_steps(text):
    sentences = re.split(r'[.!?\n]+', text)

    steps = [
        s.strip()
        for s in sentences
        if len(s.strip()) > 30
    ]

    return steps[:6]


def generate_flowchart(text, output_path="static/flowchart"):
    steps = extract_steps(text)

    dot = Digraph(format="png")

    dot.attr(
        rankdir="TB",
        bgcolor="white",
        label="DOCUMENT PROCESS FLOW",
        labelloc="t",
        fontsize="20"
    )

    dot.attr("node", fontname="Arial")

    # Start
    dot.node(
        "start",
        "START",
        shape="oval",
        style="filled",
        fillcolor="lightblue"
    )

    previous = "start"

    # Process steps
    for i, step in enumerate(steps):
        node_id = f"step{i}"

        dot.node(
            node_id,
            step[:110],
            shape="box",
            style="rounded,filled",
            fillcolor="lightyellow"
        )

        dot.edge(previous, node_id)
        previous = node_id

    # Decision
    dot.node(
        "decision",
        "More information\navailable?",
        shape="diamond",
        style="filled",
        fillcolor="lightpink"
    )

    dot.edge(previous, "decision")

    # End
    dot.node(
        "end",
        "END",
        shape="oval",
        style="filled",
        fillcolor="lightblue"
    )

    dot.edge("decision", "end", label="Yes")

    return dot.render(output_path, cleanup=True)