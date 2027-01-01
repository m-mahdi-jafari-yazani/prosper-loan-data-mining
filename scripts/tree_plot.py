"""Draw a decision tree built with chefboost."""

import re

import matplotlib.pyplot as plt

COLORS = {"Default": "#f9bea0", "Repaid": "#b7d7f5"}


def read_leaves(rules, columns):
    """List every path of the tree as (column, value) pairs with its result."""
    leaves, path = [], []
    for line in rules.splitlines()[1:]:
        level = (len(line) - len(line.lstrip())) // 3 - 1
        condition = re.search(r"obj\[(\d+)\] == '(.*)'", line)
        if condition:
            path[level:] = [(columns[int(condition[1])], condition[2].removesuffix(".0"))]
        elif "else" in line:
            path[level:] = [None]
        elif "return" in line and None not in path:
            leaves.append((list(path), line.split("'")[1]))
    return leaves


def build_branches(leaves, level=0):
    """Return a result, or a column with its branches. Equal branches are combined."""
    if len({result for _, result in leaves}) == 1:
        return leaves[0][1]
    branches = {}
    values = {path[level][1] for path, _ in leaves}
    for value in sorted(values, key=lambda value: (len(value), value) if value.isdigit() else (0, value)):
        child = build_branches([leaf for leaf in leaves if leaf[0][level][1] == value], level + 1)
        same = [key for key in branches if branches[key] == child]
        branches[f"{same[0]}, {value}" if same else value] = branches.pop(same[0]) if same else child
    return leaves[0][0][level][0], branches


def draw_tree(node, ax, level=0, next_x=0):
    """Draw a node and everything below it. Return its position and the next free position."""
    if isinstance(node, str):
        x, text, color = next_x, node, COLORS[node]
        next_x += 1
    else:
        text, color, positions = node[0], "#efefef", []
        for child in node[1].values():
            position, next_x = draw_tree(child, ax, level + 1, next_x)
            positions.append(position)
        x = sum(positions) / len(positions)
        for value, position in zip(node[1], positions):
            ax.plot([x, position], [-level, -level - 1], color="#999999", zorder=1)
            label = value if value.replace(", ", "").isdigit() else value.replace(", ", "\n")
            ax.text(x + 0.6 * (position - x), -level - 0.6, label, ha="center", va="center",
                    fontsize=9, bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    ax.text(x, -level, text, ha="center", va="center", fontsize=10, zorder=2,
            bbox={"facecolor": color, "edgecolor": "#999999", "boxstyle": "round,pad=0.5"})
    return x, next_x


def plot_rules(rules, columns):
    """Draw the tree described by the rules that chefboost writes."""
    leaves = read_leaves(rules, columns)
    depth = max(len(path) for path, _ in leaves)

    fig, ax = plt.subplots()
    _, width = draw_tree(build_branches(leaves), ax)
    fig.set_size_inches(max(7, 2.2 * width), 1.5 * (depth + 1))
    ax.margins(0.12)
    ax.set_axis_off()
    plt.show()
