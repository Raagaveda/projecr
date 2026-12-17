import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

NAVY, TEAL, ORANGE, GREY, LIGHT, WHITE = "#12263f", "#0f9d8a", "#e8833a", "#5b6b7c", "#eef3f7", "#ffffff"
OUT = "/Users/raae/Desktop/slides/"
FOOT = "Replication of Pesl, Mathew, Mecella, Aiello - RAG for Service Discovery (IEEE TSC 2026)"


def new(title, n):
    fig = plt.figure(figsize=(16, 9), dpi=120)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")
    fig.patch.set_facecolor(WHITE)
    ax.add_patch(plt.Rectangle((0, 7.9), 16, 1.1, color=NAVY))
    ax.text(0.7, 8.45, title, color=WHITE, fontsize=30, fontweight="bold", va="center")
    ax.text(0.7, 0.3, FOOT, color=GREY, fontsize=11, va="center")
    ax.text(15.3, 0.3, str(n), color=GREY, fontsize=12, va="center", ha="right")
    return fig, ax


def box(ax, x, y, w, h, text, fc=LIGHT, ec=TEAL, fs=17, tc=NAVY, bold=False, wrap=None, lw=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=lw))
    if wrap:
        text = "\n".join(textwrap.fill(p, wrap) for p in text.split("\n"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", linespacing=1.4)


def arrow(ax, x1, y1, x2, y2, color=GREY):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=28, lw=3, color=color))


def bullets(ax, x, y, items, fs=20, gap=0.85, wrap=70, color=NAVY):
    for it in items:
        lines = textwrap.fill(it, wrap).split("\n")
        ax.text(x, y, "•", fontsize=fs, color=TEAL, va="top", fontweight="bold")
        ax.text(x + 0.4, y, "\n".join(lines), fontsize=fs, color=color, va="top", linespacing=1.35)
        y -= gap + 0.5 * (len(lines) - 1)


def save(fig, name):
    fig.savefig(OUT + name, dpi=120, facecolor=WHITE); plt.close(fig)


# 1 ---- title
fig = plt.figure(figsize=(16, 9), dpi=120)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")
fig.patch.set_facecolor(NAVY)
ax.add_patch(plt.Rectangle((0.8, 4.35), 1.6, 0.12, color=TEAL))
ax.text(0.8, 6.3, "Retrieval-Augmented Generation\nfor Service Discovery", color=WHITE, fontsize=44, fontweight="bold", va="center", linespacing=1.2)
ax.text(0.8, 3.7, "Chunking strategies and benchmarking - a replication", color="#b8c7d6", fontsize=24, va="center")
ax.text(0.8, 2.3, "Based on: Pesl, Mathew, Mecella, Aiello  |  IEEE Transactions on Services Computing, 2026", color="#8ea3b8", fontsize=16)
ax.text(0.8, 1.5, "Presented by: ______________________        Course: ______________________", color="#8ea3b8", fontsize=16)
fig.savefig(OUT + "slide1_title.png", dpi=120, facecolor=NAVY); plt.close(fig)

# 2 ---- problem
fig, ax = new("The problem: too many endpoints for an AI to read", 2)
bullets(ax, 0.8, 7.2, [
    "Services describe their API endpoints in an OpenAPI file.",
    "One service can have hundreds of endpoints; a system can have thousands.",
    "LLMs can only read a limited amount of text, and every token costs money.",
    "Question: given a task, how do we find only the few endpoints that matter?",
], fs=22, gap=1.15, wrap=44)
box(ax, 10.2, 3.2, 5.0, 3.6, "Task:\n\"Get energy usage\nand set an alert\"\n\n→ which 3 of 500\nendpoints?", fc="#fff4ea", ec=ORANGE, fs=20, wrap=None, bold=False)
save(fig, "slide2_problem.png")

# 3 ---- RAG pipeline
fig, ax = new("The idea: RAG for endpoint discovery", 3)
ax.text(0.8, 7.35, "Preparation (once)", fontsize=20, color=TEAL, fontweight="bold")
steps = ["OpenAPI\nspecifications", "Chunking\nstrategy", "Embedding\nmodel", "Chunk\ndatabase (FAISS)"]
for i, s in enumerate(steps):
    box(ax, 0.8 + i * 3.8, 5.7, 3.0, 1.3, s, fs=17)
    if i < 3: arrow(ax, 3.85 + i * 3.8, 6.35, 4.55 + i * 3.8, 6.35)
ax.text(0.8, 4.75, "Answering a question (every query)", fontsize=20, color=ORANGE, fontweight="bold")
steps2 = ["Natural-language\nquery", "Same embedding\nmodel", "Top-k most\nsimilar chunks", "Endpoints for\nthe LLM prompt"]
for i, s in enumerate(steps2):
    box(ax, 0.8 + i * 3.8, 3.1, 3.0, 1.3, s, fc="#fff4ea", ec=ORANGE, fs=17)
    if i < 3: arrow(ax, 3.85 + i * 3.8, 3.75, 4.55 + i * 3.8, 3.75, ORANGE)
bullets(ax, 0.8, 2.3, [
    "Only the most relevant endpoints go into the prompt: fewer tokens, lower cost.",
    "k controls how many results come back (the paper tests k = 5, 10, 20).",
], fs=19, gap=0.8, wrap=95)
save(fig, "slide3_rag.png")

# 4 ---- chunking strategies
fig, ax = new("How to cut the specification: 9 chunking strategies", 4)
cols = [
    ("Whole-document / JSON", ["Cut the entire file into fixed token windows", "100 / 150 / 200 tokens, overlap 0 or 20", "One chunk may hold several endpoints"], GREY),
    ("Endpoint-based (token)", ["One chunk per endpoint", "Plain, remove-examples, relevant-fields, JSON-split variants", "Exactly one endpoint per chunk"], TEAL),
    ("Endpoint-based (LLM)", ["Summary: an LLM describes each endpoint", "Query: an LLM writes a likely user question", "CRAFT: combines 3 views; keep endpoints found in at least 2"], ORANGE),
]
for i, (h, items, c) in enumerate(cols):
    x = 0.7 + i * 5.1
    box(ax, x, 6.3, 4.7, 1.0, h, fc=c, ec=c, tc=WHITE, fs=19, bold=True)
    ax.add_patch(FancyBboxPatch((x, 2.0), 4.7, 4.1, boxstyle="round,pad=0.02,rounding_size=0.15", fc=LIGHT, ec=c, lw=2))
    y = 5.65
    for it in items:
        t = textwrap.fill(it, 30)
        ax.text(x + 0.25, y, "• " + t.replace("\n", "\n   "), fontsize=16.5, color=NAVY, va="top", linespacing=1.35)
        y -= 0.55 + 0.38 * (t.count("\n") + 1)
ax.text(0.8, 1.2, "For LLM strategies the embedding comes from the LLM text, but the chunk returned is still the original endpoint.", fontsize=16, color=GREY)
save(fig, "slide4_chunking.png")

# 5 ---- benchmarks
fig, ax = new("Benchmarks used for evaluation", 5)
box(ax, 0.8, 2.2, 6.9, 5.2, "", ec=TEAL)
ax.text(1.1, 7.0, "SOCBench-D (generated)", fontsize=24, fontweight="bold", color=TEAL, va="top")
bullets(ax, 1.1, 6.2, ["11 industry sectors (GICS)", "5 services x 10 endpoints per sector", "10 queries per sector, 5 instances", "= 550 queries in total", "Queries checked by LLM judges"], fs=19, gap=0.78, wrap=36)
box(ax, 8.3, 2.2, 6.9, 5.2, "", ec=ORANGE)
ax.text(8.6, 7.0, "RestBench (real-world)", fontsize=24, fontweight="bold", color=ORANGE, va="top")
bullets(ax, 8.6, 6.2, ["Spotify: 40 endpoints, 57 queries", "TMDB: 54 endpoints, 100 queries", "Vaguer, human-written queries", "Only one domain (communication)", "Used to check real-world validity"], fs=19, gap=0.78, wrap=36)
ax.text(0.8, 1.2, "Metrics: recall = correct endpoints found / correct endpoints.   precision = correct endpoints / endpoints returned.", fontsize=16, color=GREY)
save(fig, "slide5_benchmarks.png")

# 6 ---- what I built
fig, ax = new("What was built (runs on free local models)", 6)
rows = [("Chunking strategies (Table I)", "chunking.py"), ("Vector index + top-k + CRAFT retrieval", "index.py"), ("Discovery Agent (2 tools)", "agent.py"),
        ("SOCBench-D benchmark generator", "benchgen.py"), ("Experiments: recall, precision, tokens", "evaluate.py"),
        ("Pareto, stability, Friedman test", "analysis.py"), ("HTML report with charts", "report.py"), ("Local models via Ollama", "models.py")]
for i, (a, b) in enumerate(rows):
    y = 6.7 - i * 0.78
    box(ax, 0.8, y, 9.0, 0.62, a, fs=17, fc=LIGHT)
    box(ax, 10.0, y, 3.2, 0.62, b, fs=16, fc=NAVY, ec=NAVY, tc=WHITE)
ax.text(0.8, 0.85, "Data and prompts from the authors' public repo (MIT). Code written from scratch. 8 automated tests pass.", fontsize=16, color=GREY)
save(fig, "slide6_built.png")

# 7 ---- results: trend with k (real data, 11 domains)
import json
R = json.load(open(OUT + "real_results.json"))
def get(strategy, k, field):
    return [d for d in R if d["strategy"] == strategy and d["k"] == str(k)][0][field]
fig, ax0 = new("Results: more results (k) = more recall, less precision", 7)
ax = fig.add_axes([0.07, 0.24, 0.4, 0.5]); ax2 = fig.add_axes([0.53, 0.24, 0.4, 0.5])
ks = [5, 10, 20]
series = [("endpoint_split_thin", "Endpoint split (thin)", TEAL), ("summary", "Summary (LLM)", ORANGE),
          ("craft", "CRAFT", "#7a4fd6"), ("whole_document_100_0", "Whole document (100 tok.)", GREY)]
for key, lab, c in series:
    ax.plot(ks, [get(key, k, "recall") for k in ks], marker="o", lw=3, ms=9, color=c, label=lab)
    ax2.plot(ks, [get(key, k, "precision") for k in ks], marker="o", lw=3, ms=9, color=c)
ax.set_title("Recall", fontsize=18, color=NAVY); ax2.set_title("Precision", fontsize=18, color=NAVY)
for a_ in (ax, ax2):
    a_.set_xticks(ks); a_.set_xlabel("k (results returned)"); a_.set_ylim(0, 1); a_.grid(alpha=.3)
    for sp in ("top", "right"): a_.spines[sp].set_visible(False)
ax.legend(fontsize=12, loc="lower right")
ax0.text(0.8, 7.45, "Recall rises 0.42 \u2192 0.81 as k goes 5 \u2192 20, while precision falls 0.41 \u2192 0.20 (CRAFT / endpoint split).", fontsize=18, color=NAVY)
ax0.text(0.8, 1.0, "SOCBench-D, instance 1: all 11 domains, 110 queries. llama3.2 + nomic-embed-text. Average over domains.", fontsize=14, color=GREY)
save(fig, "slide7_results.png")

# 8 ---- results: strategies at k=20
fig, ax0 = new("Results at k = 20: endpoint-based chunking wins", 8)
names = [("endpoint_split_1024_0", "Endpoint split"), ("endpoint_json", "Endpoint JSON"), ("endpoint_split_thin", "Endpoint thin"),
         ("craft", "CRAFT"), ("summary", "Summary"), ("json_200_0", "JSON 200"), ("whole_document_200_0", "Whole doc 200"), ("whole_document_100_0", "Whole doc 100")]
cols = [TEAL] * 5 + [GREY] * 3
ax = fig.add_axes([0.14, 0.26, 0.34, 0.5]); ax2 = fig.add_axes([0.58, 0.26, 0.34, 0.5])
labels = [n for _, n in names]
ax.barh(labels[::-1], [get(k, 20, "recall") for k, _ in names][::-1], color=cols[::-1])
ax2.barh(labels[::-1], [get(k, 20, "precision") for k, _ in names][::-1], color=cols[::-1])
for a_, f in ((ax, "recall"), (ax2, "precision")):
    for i, (k, _) in enumerate(names[::-1]):
        v = get(k, 20, f); a_.text(v + 0.01, i, f"{v:.2f}", va="center", fontsize=12, color=NAVY)
    a_.set_xlim(0, 1); a_.grid(axis="x", alpha=.3)
    for sp in ("top", "right"): a_.spines[sp].set_visible(False)
ax.set_title("Recall", fontsize=18, color=NAVY); ax2.set_title("Precision", fontsize=18, color=NAVY)
ax2.set_yticklabels([])
ax0.text(0.8, 7.45, "Teal = endpoint-based, grey = whole-document / JSON. Endpoint-based strategies are within about 0.03 of each other.", fontsize=17, color=NAVY)
ax0.text(0.8, 1.0, "JSON 200 reaches high recall (0.80) but packs many endpoints per chunk, so precision is low (0.16). Same pattern as the paper.", fontsize=14, color=GREY)
save(fig, "slide8_strategies.png")

# 8 ---- agent
fig, ax = new("Discovery Agent: an LLM that searches, then filters", 9)
box(ax, 0.8, 5.4, 3.0, 1.3, "User query", fs=18)
box(ax, 4.6, 5.4, 3.4, 1.3, "Agent (LLM)\nsplits into sub-tasks", fs=17, fc="#fff4ea", ec=ORANGE)
box(ax, 8.8, 6.3, 3.4, 1.0, "Tool 1: summary RAG", fs=16)
box(ax, 8.8, 4.7, 3.4, 1.0, "Tool 2: endpoint details", fs=16)
box(ax, 12.7, 5.4, 2.6, 1.3, "Filtered\nendpoints", fs=17)
arrow(ax, 3.85, 6.05, 4.55, 6.05); arrow(ax, 8.05, 6.3, 8.75, 6.7); arrow(ax, 8.05, 5.8, 8.75, 5.2); arrow(ax, 12.25, 6.0, 12.65, 6.05)
bullets(ax, 0.8, 3.7, [
    "Paper: the agent raises precision but can lower recall (it filters too strictly).",
    "Ours (k=20, small 3B model): agent recall 0.745, precision 0.192 vs summary RAG 0.788 / 0.194, so precision did not improve.",
    "Lesson: the agent needs a stronger reasoning model.",
], fs=19, gap=0.95, wrap=92)
save(fig, "slide9_agent.png")

# 9 ---- conclusion
fig, ax = new("Conclusions and limitations", 10)
ax.text(0.8, 7.4, "Findings", fontsize=24, fontweight="bold", color=TEAL)
bullets(ax, 0.8, 6.8, [
    "RAG cuts the endpoint text sent to the LLM to a small set of chunks.",
    "k matters most: higher k raises recall and lowers precision.",
    "Endpoint-based chunking: recall about 0.81 at k=20 vs 0.49-0.66 for whole-document.",
    "Among endpoint-based strategies, differences are small: choose the simplest.",
], fs=19, gap=0.85, wrap=48)
ax.text(8.6, 7.4, "Limitations (honest)", fontsize=24, fontweight="bold", color=ORANGE)
bullets(ax, 8.6, 6.8, [
    "Small local model (llama3.2) instead of GPT-4o, so scores are lower.",
    "Only 1 of 5 SOCBench-D instances run (110 of 550 queries): limited time and hardware.",
    "Agent needs a stronger model to match the paper.",
    "Generated benchmark: services are LLM-written.",
], fs=19, gap=0.85, wrap=44)
ax.text(0.8, 1.2, "Thank you - questions?", fontsize=26, fontweight="bold", color=NAVY)
save(fig, "slide10_conclusion.png")
print("ok")
