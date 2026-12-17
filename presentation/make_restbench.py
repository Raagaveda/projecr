import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY, TEAL, ORANGE, GREY, WHITE = "#12263f", "#0f9d8a", "#e8833a", "#5b6b7c", "#ffffff"
fig = plt.figure(figsize=(16, 9), dpi=120)
ax0 = fig.add_axes([0, 0, 1, 1]); ax0.set_xlim(0, 16); ax0.set_ylim(0, 9); ax0.axis("off")
ax0.add_patch(plt.Rectangle((0, 7.9), 16, 1.1, color=NAVY))
ax0.text(0.7, 8.45, "RestBench (Spotify + TMDB): same pattern", color=WHITE, fontsize=30, fontweight="bold", va="center")
ax0.text(0.7, 0.3, "Replication of Pesl, Mathew, Mecella, Aiello - RAG for Service Discovery (IEEE TSC 2026)", color=GREY, fontsize=11, va="center")
ax0.text(15.3, 0.3, "8b", color=GREY, fontsize=12, va="center", ha="right")
names = [("craft","CRAFT",.825,.097),("endpoint_json","Endpoint JSON",.814,.096),("summary","Summary",.752,.089),
         ("query_extraction","Query extraction",.744,.088),("endpoint_split_thin","Endpoint thin",.720,.085),
         ("endpoint_split_field","Endpoint fields",.709,.084),("json_200_20","JSON 200",.598,.121),("whole_document_150_20","Whole doc 150",.194,.176)]
cols = [TEAL]*6 + [GREY]*2
ax = fig.add_axes([0.14, 0.26, 0.34, 0.5]); ax2 = fig.add_axes([0.58, 0.26, 0.34, 0.5])
lab = [n[1] for n in names][::-1]
for a_, idx, t in ((ax, 2, "Recall"), (ax2, 3, "Precision")):
    vals = [n[idx] for n in names][::-1]
    a_.barh(lab, vals, color=cols[::-1])
    for i, v in enumerate(vals): a_.text(v + .01, i, f"{v:.3f}", va="center", fontsize=12, color=NAVY)
    a_.set_xlim(0, 1 if idx == 2 else .35); a_.grid(axis="x", alpha=.3); a_.set_title(t, fontsize=18, color=NAVY)
    for sp in ("top", "right"): a_.spines[sp].set_visible(False)
ax2.set_yticklabels([])
ax0.text(0.8, 7.45, "k = 20: CRAFT and endpoint JSON reach recall 0.81-0.83; whole-document chunks only 0.14-0.19.", fontsize=18, color=NAVY)
ax0.text(0.8, 1.0, "CRAFT precision by k: 0.227 (k=5), 0.152 (k=10), 0.097 (k=20). Low precision at k=20: few correct endpoints per query. 94 endpoints, 1 run.", fontsize=14, color=GREY)
fig.savefig("slide8b_restbench.png", dpi=120, facecolor=WHITE)
