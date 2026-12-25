"""Design problems, part reviews and navigable back matter for all reading formats."""
from course import LABS, CHAPTERS, lines

PRINCIPLES = (
    "Permission, validity and state", "Logic gates and stored bits",
    "Registers, memory and interrupts", "From a field in C to a machine operation",
    "What an emulator can establish", "Writing, correcting and retaining a value",
    "File positions and memory addresses", "Framing, bit order and parity",
    "Clocked transfers and shared lines", "State transitions and shifting",
    "Evidence for a function boundary", "Capacity, arithmetic and missing data",
    "Permissions and durable changes", "Integrity, authenticity and context",
    "Verification, trial and confirmation", "Sampling rate and signal power",
    "Variation within and between groups", "Work counts and elapsed time",
    "Coupling and the measurement window", "Faults, errors and observed failures",
    "Sequential and combinational logic", "Detection, voting and recovery",
    "Requirements and assumptions", "Coverage and independent expectations",
    "Evidence for an acceptance decision"
)

def problems():
    items={}
    for block in lines("modules/design.txt").split("\n\n"):
        heading,*paras=block.splitlines()
        key,title=heading.removeprefix("# ").split("|")
        if key in items or paras.count("## Worked solution")!=1:
            raise ValueError(heading)
        items[key]=(title,*paras)
    expected={f"{i:02}" for i in CHAPTERS}|{f"R{i}" for i in range(1,6)}
    if items.keys()!=expected:
        raise ValueError("Incomplete chapter problems or part reviews")
    return items


REVIEW_LABS = ((1,2,11),(16,19,20),(28,36,37),(38,42,46),(1,37,54))
PROBLEM_LABS = ((1,), (5,), (8,), (10,), (11,8), (15,), (16,26), (19,20),
                (22,23), (25,), (16,27), (28,29), (31,32), (34,), (36,37),
                (38,), (41,), (44,), (46,), (48,), (50,), (54,), (56,), (57,58), (59,60))


def exercise_pages(add,i,items):
    def problem(tag,key,numbers):
        references=[f"Lab {n:02}. {LABS[n]['title']}" for n in numbers]
        add(tag,*items[key],"## Records for this problem",*references)
    problem(f"Chapter {i:02}    /    Design problem",f"{i:02}",PROBLEM_LABS[i-1])
    if i%5==0:
        problem(f"Part {i//5}    /    Review across chapters",f"R{i//5}",REVIEW_LABS[i//5-1])


def subject_terms():
    pairs=[row.split("|") for row in lines("modules/subjects.txt").splitlines()]
    if len(pairs)!=len(LABS) or any(len(row)!=2 for row in pairs):
        raise ValueError("Each investigation needs two subject entries")
    return pairs


def destinations(P):
    """Link each term to a lab procedure or its plotted evidence."""
    numbers={tag.split()[1]:i for i,(tag,title,body) in enumerate(P,1)
             if tag.startswith("Lab ") and not tag.endswith(("Evidence","Implementation"))}
    labs={f"Lab {i:02}. {l['title']}":numbers[f"{i:02}"] for i,l in LABS.items()}
    terms={term:numbers[f"{i:02}"]+j
           for i,row in enumerate(subject_terms(),1) for j,term in enumerate(row)}
    if len(terms)!=2*len(LABS):
        raise ValueError("A subject occurs more than once")
    return labs,dict(sorted(terms.items(),key=lambda pair:pair[0].casefold()))


def directory(add,P):
    labs,_=destinations(P)
    for start in range(0,len(labs),20):
        group=list(labs)[start:start+20]
        stop=start+len(group)
        add(f"Laboratory directory    /    {start//20+1} of 3",
            f"Laboratories {start+1:02} to {stop:02}",
            *group)


def index(add,P):
    _,terms=destinations(P)
    for start in range(0,len(terms),24):
        group=list(terms)[start:start+24]
        first,last=group[0].split(",")[0],group[-1].split(",")[0]
        add(f"Subject index    /    {start//24+1} of 5",
            f"{first} to {last}",*group)


def register(tag):
    return tag.startswith(("Subject index","Laboratory directory"))


def pointers(P):
    return {prefix:next(i for i,(tag,*_) in enumerate(P,1) if tag.startswith(prefix))
            for prefix in ("Subject index","Laboratory directory","Reference    /    Glossary")}


def is_exercise(tag):
    return tag.endswith(("Design problem","Review across chapters"))
