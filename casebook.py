"""Integrate documented records, bounded exercises and independent design challenges."""
from course import lines
import museum

TOPICS = [
    (7,"memory"), (9,"edge"), (15,"restart"), (18,"clock"), (16,"clip"), (14,"versions")
]


def items():
    for i,block in enumerate(lines("modules/field.txt").split("\n\n"),1):
        main,task = block.split("\n---\n")
        for kind,source in (("Record",main), ("Workshop",task)):
            title,*parts = source.splitlines()
            yield f"Field case {i}    /    {kind}",title.removeprefix("# "),parts
    for i,((title,part,labs,intro,info,rows,questions),(solution,answers)) in enumerate(zip(museum.cases,museum.keys,strict=True),1):
        record = ["Requests in the order tested","Caption and dock specifications","Order of events","Playback by route","Results available to the museum"][i-1]
        desc = "This is a fictional museum exercise. Use the stated conditions. The companion worksheets leave space for your reasoning." if i==1 else "Use the conditions of this museum exercise. The numbers are classroom examples."
        parts = [desc,intro,info,f"## Record {i}. {record}","% "+"\n".join(rows),"## Your decision"]
        parts.extend(f"{k}. {s}" for k,s in enumerate(questions,1))
        if i==5:
            parts.insert(1,"Use the results from museum exercises 1, 3 and 4 to interpret the new record.")
        parts.append("After your first attempt, compare the reasoning in Labs "+labs+".")
        yield f"Museum {i}    /    Exercise", title, parts
        yield f"Museum {i}    /    Reasoning",solution,[t for h,b in answers for t in ("## "+h,b)]
    for i,block in enumerate(lines("modules/challenges.txt").split("\n\n"),1):
        title,*parts = block.splitlines()
        yield f"Design challenge {i}    /    Part {i}",title.removeprefix("# "),parts


def linked(tag):
    return tag.startswith(("Field case ","Museum ","Design challenge ")) and not tag.endswith(("Workshop","Reasoning"))


def labels(pages):
    return {t.split("    /")[0]+". "+name:i for i,(t,name,_) in enumerate(pages,1) if linked(t)}


def add_cases(add):
    blocks=list(items())
    assert len(blocks)==27 and len(labels(blocks))==16
    headings=list(labels(blocks))
    add("Case studies","Engineering decisions in the field",
        "Six documented accounts lead to separate classroom calculations. Read the cited account before attempting each workshop. The museum exercises and design challenges use fictional systems.",
        "## Documented cases",*headings[:6],"## A museum audio guide",*headings[6:11],
        "## Independent design challenges",*headings[11:],
        "Open the course homepage and choose Visual experiments to vary the conditions. All questions can also be answered on paper.")
    for tag,title,parts in blocks:
        add(tag,title,*parts)
