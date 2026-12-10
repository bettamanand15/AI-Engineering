""" from collections import defaultdict
import re

def extract_keywords(text):
    words = re.findall(r'\b[A-Za-z]{4,}\b', text.lower())
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    keywords = [w[0] for w in sorted_words[:12]]

    return keywords


def generate_mindmap(text):
    keywords = extract_keywords(text)

    mindmap = defaultdict(list)

    for word in keywords:
        category = word[0].upper()
        mindmap[category].append(word)

    return dict(mindmap) """

""" from graphviz import Digraph
import re

def extract_keywords(text):
    words = re.findall(r'\b[A-Za-z]{4,}\b', text.lower())
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [w[0] for w in sorted_words[:10]]


def generate_mindmap(text, output_path="static/mindmap"):
    keywords = extract_keywords(text)

    dot = Digraph(format="png")

    # Center node
    dot.node("MAIN", "MAIN TOPIC", shape="ellipse", style="filled", color="lightblue")

    for i, word in enumerate(keywords):
        dot.node(str(i), word, shape="box", style="filled", color="lightgreen")
        dot.edge("MAIN", str(i))

    file_path = dot.render(output_path, cleanup=True)
    return file_path """


from graphviz import Graph
import re
from collections import Counter, defaultdict

def extract_keywords(text):
    words = re.findall(r'\b[A-Za-z]{4,}\b', text.lower())

    stopwords = {
        "this", "that", "with", "from", "have", "will",
        "their", "there", "about", "which", "when", "what",
        "where", "while", "into", "also", "been", "were",
        "they", "them", "than", "then", "some", "such",
        "more", "most", "only", "other", "using", "used"
    }

    words = [w for w in words if w not in stopwords]
    return Counter(words).most_common(15)


def generate_mindmap(text, output_path="static/mindmap"):
    keywords = extract_keywords(text)

    dot = Graph(format="png")
    dot.attr(
        rankdir="LR",
        bgcolor="white",
        label="DOCUMENT MIND MAP",
        labelloc="t",
        fontsize="20"
    )

    dot.attr("node", fontname="Arial", style="filled")

    # Central topic
    dot.node(
        "MAIN",
        "DOCUMENT\nOVERVIEW",
        shape="ellipse",
        fillcolor="lightblue"
    )

    groups = defaultdict(list)

    for word, count in keywords:
        category = word[0].upper()
        groups[category].append((word, count))

    for i, (category, items) in enumerate(groups.items()):
        group_id = f"group{i}"

        dot.node(
            group_id,
            f"Category {category}",
            shape="box",
            fillcolor="lightyellow"
        )

        dot.edge("MAIN", group_id)

        for j, (word, count) in enumerate(items):
            word_id = f"word{i}_{j}"

            dot.node(
                word_id,
                f"{word}\n({count})",
                shape="ellipse",
                fillcolor="lightgreen"
            )

            dot.edge(group_id, word_id)

    return dot.render(output_path, cleanup=True)
