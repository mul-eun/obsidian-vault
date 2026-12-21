#!/usr/bin/env python3
"""Regenerate the note index in README.md from the vault's folders.

Only the part between the AUTO-INDEX markers is rewritten; the rest of the
README can be edited by hand. Run by the git pre-commit hook.
"""
import re
from pathlib import Path
from urllib.parse import quote

VAULT = Path(__file__).resolve().parent.parent
README = VAULT / "README.md"
START_HERE = VAULT / "Core concepts" / "00 Start here.md"
BEGIN, END = "<!-- AUTO-INDEX:START -->", "<!-- AUTO-INDEX:END -->"
SKIP_DIRS = {".obsidian", ".git", ".scripts", ".trash"}
NO_FLOW = {"Tools", "Not having a place yet"}  # left out of the learning-path diagram
LAST = ["Tools", "Not having a place yet"]  # listed after everything else, in this order

# Summaries for notes with no good first line. A `description:` in a note's
# frontmatter, or its line in 00 Start here, wins over these.
DESCRIPTIONS = {
    "NodePort Service": "Expose a port on every node",
    "ClusterIP Service": "Internal-only virtual IP, the default type",
    "LoadBalancer Service": "Cloud load balancer in front",
    "Basics": "`nodeName`, manual scheduling, pending pods",
    "Labels and Selectors": "Tagging and finding objects",
    "Taints and tolerations": "Keeping pods off nodes",
    "Affinity and anti-affinity": "Attract pods to nodes, or keep them apart",
    "k8s cheatsheet": "`kubectl` commands and my aliases",
    "Vim cheatsheet": "Survive editing YAML in the exam terminal",
}

# Emoji and other pictographs, stripped from titles and summaries.
EMOJI = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF\uFE0F\u200D]"
)


def clean(s: str, capitalize: bool = True) -> str:
    s = re.sub(r"\[\[[^\]|]*\|([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]#]+)(#[^\]]*)?\]\]", r"\1", s)
    s = EMOJI.sub("", s).replace("**", "").replace("|", "\\|")
    s = re.sub(r"\s+", " ", s).strip()
    if capitalize:
        s = s[:1].upper() + s[1:]
    return s if len(s) <= 90 else s[:87].rstrip() + "..."


def parse_start_here():
    """Return {note name: (number, description)} and the order notes appear in."""
    info, order = {}, []
    if not START_HERE.exists():
        return info, order
    for line in START_HERE.read_text(encoding="utf-8").splitlines():
        for m in re.finditer(r"\[\[([^\]|#]+)", line):
            if m.group(1) not in order:
                order.append(m.group(1))
        m = re.match(r"\s*- \[.\] (\d+)\. \[\[([^\]|#]+)[^\]]*\]\]\s*:\s*(.+)", line)
        if m:
            info[m.group(2)] = (m.group(1), clean(m.group(3)))
    return info, order


def note_meta(path: Path):
    text = path.read_text(encoding="utf-8")
    desc = None
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if fm:
        d = re.search(r"^description:\s*(.+)$", fm.group(1), re.M)
        desc = d and d.group(1).strip().strip("\"'")
        text = text[fm.end():]
    h1 = re.search(r"^# (.+)$", text, re.M)
    title = clean(h1.group(1), capitalize=False) if h1 else path.stem
    desc = desc or DESCRIPTIONS.get(path.stem)
    if not desc:
        text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
        b = re.search(r"^\s*[-*] (?!\[.\])(.+)$", text, re.M)
        desc = b.group(1) if b else ""
    return title, clean(desc)


def section_title(rel_dir: Path) -> str:
    m = re.match(r"(\d+)\s+(.+)", rel_dir.name)
    return f"{m.group(1)} · {m.group(2)}" if m else rel_dir.name


def tree(paths) -> list:
    """`tree`-style listing of the notes, like the real command prints it."""
    root = {}
    for p in paths:
        node = root
        for part in p.relative_to(VAULT).parts:
            node = node.setdefault(part, {})

    def walk(node, prefix):
        items = sorted(node, key=lambda k: (not node[k], k.lower()))
        for i, name in enumerate(items):
            last = i == len(items) - 1
            yield prefix + ("└── " if last else "├── ") + (name + "/" if node[name] else name)
            yield from walk(node[name], prefix + ("    " if last else "│   "))

    dirs = {a for p in paths for a in p.relative_to(VAULT).parents if a != Path(".")}
    return [".", *walk(root, ""), "", f"{len(dirs)} directories, {len(paths)} files"]


def build() -> str:
    info, order = parse_start_here()
    rank = {n: i for i, n in enumerate(order)}
    groups, all_notes = {}, []
    for p in sorted(VAULT.rglob("*.md")):
        rel = p.relative_to(VAULT)
        if set(rel.parts) & SKIP_DIRS or rel.parent == Path("."):
            continue
        all_notes.append(p)
        if p != START_HERE:
            groups.setdefault(rel.parent, []).append(p)

    def dir_key(d):
        top = d.parts[0]
        return (LAST.index(top) if top in LAST else -1, d.as_posix().lower())

    out, flow = ["## Index", ""], []
    for rel_dir in sorted(groups, key=dir_key):
        label = section_title(rel_dir)
        if rel_dir.parts[0] not in NO_FLOW:
            flow.append(label.split(" · ")[-1])
        notes = sorted(groups[rel_dir], key=lambda p: (rank.get(p.stem, 10**6), p.stem.lower()))
        numbered = any(p.stem in info for p in notes)
        out += [f"### {label}", "", f"`{rel_dir.as_posix()}/`", ""]
        out += ["| # | Note | Summary |", "|--:|---|---|"] if numbered else ["| Note | Summary |", "|---|---|"]
        for p in notes:
            title, desc = note_meta(p)
            num, start_desc = info.get(p.stem, ("", None))
            row = f"[{title}]({quote(p.relative_to(VAULT).as_posix())}) | {start_desc or desc or '-'}"
            out.append(f"| {num} | {row} |" if numbered else f"| {row} |")
        out.append("")

    nodes = [f'    N{i}["{t}"]' for i, t in enumerate(flow)]
    edges = [f"    N{i} --> N{i + 1}" for i in range(len(flow) - 1)]
    lp = ["## Learning path", "", "```mermaid", "flowchart LR", *nodes, *edges, "```", ""]
    tr = ["## Layout", "", "```console", "$ tree --dirsfirst -P '*.md' --prune", *tree(all_notes), "```", ""]
    return "\n".join([BEGIN, "", *lp, *tr, *out, END])


def main():
    readme = README.read_text(encoding="utf-8")
    if BEGIN not in readme or END not in readme:
        raise SystemExit("README.md has no AUTO-INDEX markers; leaving it alone")
    head, rest = readme.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    new = head + build() + tail
    if new != readme:
        README.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
