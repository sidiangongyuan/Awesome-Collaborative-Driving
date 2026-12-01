#!/usr/bin/env python3
"""Build README.md from the tables in data/.

    python scripts/build_readme.py

data/repo.json holds the repository owner and name and the arXiv identifier of
the survey. data/papers.csv, data/datasets.csv and data/surveys.csv hold the
entries. To add a paper, add one row to data/papers.csv and run this script.
"""
import csv
import json
import os
import re
from collections import OrderedDict
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLE = "Closing Information Gaps in Autonomous Driving"
SUBTITLE = "A Survey of Collaborative Perception, Prediction, and Planning"
AUTHORS = [("Kang Yang", 1), ("Yuxuan Liu", 2), ("Tianci Bu", 3), ("Yongcai Wang", 1)]
AFFILIATIONS = ["Renmin University of China", "Xidian University",
                "The Hong Kong University of Science and Technology"]
CONTACT = ("Kang Yang", "y1127238112@gmail.com")
# chapter number: (emoji, short title, question, anchor, figure, figure caption)
CHAPTERS = OrderedDict([
    ("3", ("🔌", "Interface", "What is shared?", "interface", "interface_overview.png",
           "The families of message media (Figure 4 of the survey).")),
    ("4", ("📡", "Delivery", "How is it selected and sent?", "delivery", "tree_delivery.png",
           "Taxonomy of delivery designs (Figure 5 of the survey).")),
    ("5", ("🧮", "Fusion", "Can the receiver use it?", "fusion", "tree_fusion.png",
           "Taxonomy of fusion designs (Figure 9 of the survey).")),
    ("6", ("🧭", "Decision", "Does the decision change?", "decision", "tree_decision.png",
           "Taxonomy of decision designs (Figure 11 of the survey).")),
    ("7", ("🌍", "Generalization", "Does what is learned hold in deployment?", "generalization",
           "tree_generalization.png",
           "Taxonomy of generalization designs (Figure 14 of the survey).")),
    ("8", ("🔬", "Evidence", "How deep does the test go?", "evidence", "", "")),
])
GAPS = [
    ("C", "Coverage", "The target is not observed at all.",
     "the motorcycle hidden by the bus", "a participant with a different viewpoint"),
    ("F", "Fidelity", "The target is observed, but too sparsely or too noisily for the task.",
     "the pedestrian half hidden by the van, seen in a few LiDAR points",
     "observations from a closer or complementary sensor"),
    ("H", "History",
     "The past observations or timely updates needed to estimate the current state are missing.",
     "the pedestrian's walk behind the van, which the ego vehicle did not see",
     "a participant that has tracked the target"),
    ("I", "Intent", "The needed quantity cannot be observed by any sensor.",
     "whether the bus is about to start its turn", "the participant that holds the plan"),
]
LEVELS = ["Perception", "Perception and prediction",
          "Open-loop planning and question answering", "Closed-loop driving"]


def read(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def esc(text):
    """Keep table cells and emphasis marks in titles from breaking the Markdown."""
    return text.replace("|", "\\|").replace("*", "\\*").replace("_", "\\_")


def badge(label, message, color, link="", logo=""):
    url = f"https://img.shields.io/badge/{quote(label.replace('-', '--'))}-" \
          f"{quote(message.replace('-', '--'))}-{color}" + (f"?logo={logo}" if logo else "")
    return f"[![{label}]({url})]({link})" if link else f"![{label}]({url})"


def entry(p):
    """One line of the paper list."""
    venue = f"{p['venue']} {p['year']}" if p["venue"] else p["year"]
    name, title = p["name"], p["title"]
    head = re.match(re.escape(name) + r"\s*[:–-]\s*", title, flags=re.I)
    if head:
        text = f"**{esc(name)}**: {esc(title[head.end():])}"
    elif title.lower().startswith(name.lower()):
        text = f"**{esc(name)}**{esc(title[len(name):])}"
    else:
        text = f"**{esc(name)}** — {esc(title)}"
    text = text.rstrip(".") + ("" if text.rstrip(".").endswith(("?", "!")) else ".")
    tags = " ".join(f"`{g}`" for g in p["gaps"])
    links = f"[[paper]({p['paper']})]" + (f" [[code]({p['code']})]" if p["code"] else "")
    return f"- **`{venue}`** {text} {tags + ' ' if tags else ''}{links}"


def main():
    cfg = json.load(open(os.path.join(ROOT, "data", "repo.json"), encoding="utf-8"))
    papers, datasets, surveys = read("papers.csv"), read("datasets.csv"), read("surveys.csv")
    repo_url = f"https://github.com/{cfg['owner']}/{cfg['repo']}" if cfg.get("owner") else ""
    arxiv = cfg.get("arxiv", "")
    arxiv_url = f"https://arxiv.org/abs/{arxiv}" if arxiv else ""
    n_sim = sum(d["kind"] in ("Simulator", "Co-simulator") for d in datasets)
    out = []
    add = out.append

    add(f'<h1 align="center">\n  <strong>{TITLE}</strong>\n</h1>\n')
    add(f'<h3 align="center">{SUBTITLE}</h3>\n')
    people = " &nbsp;·&nbsp; ".join(f"{n}<sup>{a}</sup>" for n, a in AUTHORS)
    places = " &nbsp;·&nbsp; ".join(f"<sup>{i}</sup>{a}" for i, a in enumerate(AFFILIATIONS, 1))
    add(f'<p align="center">\n  {people}<br>\n  {places}\n</p>\n')
    badges = []
    if repo_url:
        badges.append(badge("GitHub", cfg["repo"], "181717", repo_url, "github"))
    badges.append(badge("arXiv", arxiv or "coming soon", "b31b1b", arxiv_url, "arXiv"))
    badges.append(badge("Papers", str(len(papers)), "6C5CE7", "#paper-list"))
    badges.append(badge("Datasets and simulators", str(len(datasets)), "2E9DE0", "#datasets"))
    if repo_url:
        badges.append(f"[![GitHub stars](https://img.shields.io/github/stars/{cfg['owner']}/"
                      f"{cfg['repo']}?style=social)]({repo_url}/stargazers)")
    badges.append(badge("Contributions", "welcome", "brightgreen", "#contributing"))
    badges.append(badge("License", "MIT", "yellow", "LICENSE"))
    add('<div align="center">\n\n' + "\n".join(badges) + "\n\n</div>\n")

    add("## 📢 News\n")
    for line in cfg.get("news", []):
        add(f"- {line}")
    add("")

    add("## 📜 Overview\n")
    add('<div align="center">\n  <img src="assets/overview.png" alt="Overview of the survey: four '
        'information gaps, the chain from sensing to decision, and the chapters." width="100%" />\n'
        "  <p><em>Overview of the survey. The axis on the left lists the four information gaps. "
        "The box at the bottom holds the chain that shared information follows: sensed, message, "
        "send or request, fuse, decide. Each chapter grows from its step of the chain, and each "
        "tag is one representative work.</em></p>\n</div>\n")
    add("[Introduction](#introduction) | [Information Gaps](#information-gaps) | "
        "[Paper List](#paper-list) | [Datasets, Benchmarks, and Simulators](#datasets) | "
        "[Related Surveys](#related-surveys) | [Contributing](#contributing) | "
        "[Citation](#citation) | [Contact](#contact)\n")

    add('<a name="introduction"></a>\n## 👋 Introduction\n')
    add(f"This repository accompanies the survey **_{TITLE}: {SUBTITLE}_**. It lists the "
        f"{len(papers)} works and the {len(datasets)} datasets, benchmarks, and simulators that "
        "the survey reviews, in the order of its chapters.\n")
    add("An autonomous vehicle must often decide before its own sensors can supply what the "
        "decision needs: a motorcycle hidden behind a bus, a pedestrian seen as a few points, the "
        "motion that led to the present, or the plan of another driver. Other vehicles and "
        "roadside units may hold this information. The survey reviews collaborative perception, "
        "prediction, and planning in terms of **information gaps**: task-relevant information "
        "that the ego vehicle cannot recover from its own sensing and history by the time a "
        "decision must be made. A shared message has cooperation value when it closes such a gap "
        "before the decision and thereby improves the output.\n")
    add("The survey follows shared information along one chain, in which every message carries "
        "the time its content was acquired and a decision uses only the messages that have "
        "arrived. Each chapter answers one question:\n")
    add("| Chapter | Question | Works |\n|---|---|---:|")
    for no, (emo, name, question, anchor, _, _) in CHAPTERS.items():
        n = sum(p["chapter_no"] == no for p in papers)
        add(f"| [§{no} {name}](#{anchor}) | {question} | {n} |")
    add("")

    add('<a name="information-gaps"></a>\n## 🧩 Four Information Gaps\n')
    add('<div align="center">\n  <img src="assets/running_example.png" alt="Running example: an '
        'unprotected left turn at an occluded intersection." width="85%" />\n'
        "  <p><em>The running example of the survey: an unprotected left turn at an occluded "
        "intersection. The ego vehicle E senses the bus, the van, and a few points on the "
        "pedestrian. The roadside unit R senses the motorcycle, the whole pedestrian, and the "
        "pedestrian's track. Only the bus knows its plan.</em></p>\n</div>\n")
    add("The survey distinguishes four kinds of information gaps by what the ego vehicle lacks at "
        "a decision time:\n")
    add("| Tag | Gap | What the ego vehicle lacks | In the running example | Who can close it |\n"
        "|:---:|---|---|---|---|")
    for tag, name, lack, example, closer in GAPS:
        add(f"| `{tag}` | **{name}** | {lack} | {example} | {closer} |")
    add("\nThe four types are not exclusive: one scene usually contains several gaps, and one "
        "message can address more than one of them. Each entry of the paper list carries the tags "
        "of the gaps that the work states it addresses or tests in its experiments, as recorded "
        "in the survey.\n")

    add('<a name="paper-list"></a>\n## 📂 Paper List\n')
    add("**Chapters:** " + " | ".join(f"[{name}](#{anchor})"
                                      for _, name, _, anchor, _, _ in CHAPTERS.values()) + "\n")
    add("Each entry gives the venue and year, the method name and title, the gap tags "
        "(`C` coverage, `F` fidelity, `H` history, `I` intent), and links to the paper and the "
        "code. A work appears once, under the section that discusses its main contribution. "
        "Within a section, newer works come first.\n")
    add("<!-- PAPERS:START -->")
    for no, (emo, name, question, anchor, fig, caption) in CHAPTERS.items():
        rows = [p for p in papers if p["chapter_no"] == no]
        add(f'\n<a name="{anchor}"></a>\n### {emo} §{no} {name}: {question}\n')
        if fig:
            add(f"<details>\n<summary>{caption}</summary>\n\n"
                f'<div align="center">\n  <img src="assets/{fig}" alt="{caption}" width="85%" />\n'
                "</div>\n\n</details>\n")
        sections = OrderedDict()
        for p in rows:
            sections.setdefault((p["section_no"], p["section"]), []).append(p)
        for (sno, stitle), items in sections.items():
            add(f"#### {sno} {stitle}\n")
            for p in items:
                add(entry(p))
            add("")
    add("<!-- PAPERS:END -->\n")

    add('<a name="datasets"></a>\n## 🗃️ Datasets, Benchmarks, and Simulators\n')
    add('<div align="center">\n  <img src="assets/dataset_timeline.png" alt="Cooperative datasets '
        'and benchmarks by year and by the highest task level they support." width="80%" />\n'
        "  <p><em>Cooperative datasets and benchmarks by year of first public description and by "
        "the highest task level they support (Figure 16 of the survey).</em></p>\n</div>\n")
    add("Rows are grouped by the highest task level a resource supports and ordered by year. "
        "**Link**: V2V vehicle to vehicle, V2I vehicle to infrastructure, V2X both, I2I between "
        "roadside units, UAV with aerial vehicles. **Sensors**: C camera, L LiDAR, R radar, "
        "O other. **Access** is the state recorded in the survey.\n")
    add("<!-- DATASETS:START -->")
    head = "| Year | Name | Type | Data | Link | Sensors | Tasks | Access | Paper |\n" \
           "|:---:|---|---|---|---|:---:|---|---|---|"

    def table(rows):
        add(head)
        for d in rows:
            add(f"| {d['year']} | **{esc(d['name'])}** | {d['kind']} | {d['data']} | "
                f"{d['link'].replace('+', ', ')} | {d['sensors']} | {d['tasks']} | {d['access']} | "
                f"[{d['venue'] or 'paper'}]({d['paper']}) |")
        add("")

    sims = [d for d in datasets if d["kind"] in ("Simulator", "Co-simulator")]
    for level in LEVELS:
        rows = [d for d in datasets if d["level"] == level and d not in sims]
        if rows:
            add(f"\n### {level}\n")
            table(rows)
    add("\n### Simulators\n")
    table(sims)
    add("<!-- DATASETS:END -->\n")

    add('<a name="related-surveys"></a>\n## 📚 Related Surveys\n')
    for s in surveys:
        add(f"- **`{s['venue']} {s['year']}`** {esc(s['title']).rstrip('.')}. "
            f"[[paper]({s['paper']})]")
    add("")

    add('<a name="contributing"></a>\n## 🤝 Contributing\n')
    add("Suggestions and corrections are welcome. To add a paper, open an issue with its link, or "
        "open a pull request that adds one row to `data/papers.csv` and then runs "
        "`python scripts/build_readme.py`, which rebuilds this page. Please keep to the scope of "
        "the survey: cooperation among vehicles, roadside units, and aerial vehicles for "
        "perception, prediction, and planning.\n")

    add('<a name="citation"></a>\n## 🏷️ Citation\n')
    add("If this repository helps your research, please cite the survey:\n")
    journal = f"arXiv preprint arXiv:{arxiv}" if arxiv else "arXiv preprint"
    add("```bibtex\n@article{yang2026closing,\n"
        f"  title={{{TITLE}: {SUBTITLE}}},\n"
        "  author={Yang, Kang and Liu, Yuxuan and Bu, Tianci and Wang, Yongcai},\n"
        f"  journal={{{journal}}},\n  year={{2026}}\n}}\n```\n")

    add('<a name="contact"></a>\n## 📬 Contact\n')
    where = "open a GitHub issue" if repo_url else "open an issue"
    add(f"For questions about the survey or the paper list, please {where} or contact "
        f"[{CONTACT[0]}](mailto:{CONTACT[1]}).\n")
    if repo_url:
        add("## 🌟 Star History\n")
        add(f"[![Star History Chart](https://api.star-history.com/svg?repos={cfg['owner']}/"
            f"{cfg['repo']}&type=date&legend=top-left)](https://www.star-history.com/#"
            f"{cfg['owner']}/{cfg['repo']}&type=date&legend=top-left)\n")
    add("## 🔰 License\n")
    add("The repository is released under the [MIT License](LICENSE). The figures come from the "
        "survey.\n")

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"README.md: {len(papers)} papers, {len(datasets) - n_sim} datasets and benchmarks, "
          f"{n_sim} simulators, {len(surveys)} surveys")


if __name__ == "__main__":
    main()
