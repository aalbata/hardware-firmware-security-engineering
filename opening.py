"""Front matter, contents and end matter shared by the four reading editions."""
from guided import AUTHOR,IDENTITY,ROLE,CHAIR,HCT
from course import TITLE,SUBTITLE,CHAPTERS

ROMAN="i ii iii iv v vi vii viii ix x xi xii".split()
PARTS=("I. Decisions, logic and processors",
       "II. Storage, firmware files and communication",
       "III. Program behavior, protection and recovery",
       "IV. Signals, measurements and faults",
       "V. Digital safeguards and engineering verification")
FRONT=len(ROMAN)


def folio(page):
    return ROMAN[page-1] if page<=FRONT else str(page-FRONT)


def opening(add):
    add("Title page",TITLE,SUBTITLE,AUTHOR,HCT,"2026")
    add("Publication details","Copyright and citation",
        "Copyright © 2026 Ali Al Bataineh",
        "December 2026",
        "## Suggested citation",
        "A. Al Bataineh, Hardware and Firmware Security Engineering: From Digital Logic to Advanced Embedded Security Through Virtual Laboratories, 2026.",
        "## Reuse and attribution",
        "The original course software and accompanying documentation are distributed under the MIT License. The complete terms appear in the LICENSE file supplied with the course. Retain the copyright and permission notices when sharing copies or substantial portions.",
        "The publications in the reading guide and the external software tools retain their own terms. Links identify the sources used for particular statements and activities.",
        "## The companion materials",
        "The textbook is available in PDF, HTML, EPUB and Markdown. The companion folder contains the virtual laboratory, student guides, source programs, recorded examples, practice questions and worked solutions. Preserve the folder structure when copying the course.",
        "## Scope",
        "The logger and its operating conditions are teaching examples. All practical work uses the supplied models and images. The results do not certify a product or establish how a physical device would behave.")
    add("Contents","Contents")
    add("Contents    /    Continued","Contents continued")
    add("Preface","Preface",
        "A shipment of medicine arrives with a temperature record. The alarm never sounded. Can the receiving team conclude that the shipment remained cold?",
        "One detail changes the question. The instrument allows a technician to adjust the alarm threshold. During the journey, a visitor entered a different value. The value was within the permitted range. What evidence would show whether the instrument should have accepted the change?",
        "This book begins with that decision. A temperature logger is small enough to follow from one bit to a complete program. It is also complicated enough to expose the distance between a plausible explanation and a defensible engineering conclusion.",
        "## Why follow one device?",
        "At first, the decision fits in a table of eight rows. Later, the same decision appears in compiled instructions and in a memory record left by a running program. Each view answers a different question. A table states what should happen. A program describes one way of making it happen. A recorded run shows what happened for particular inputs.",
        "The distinction becomes important when a result looks reassuring. A program that refuses every request would stop the visitor. It would also prevent a technician from doing necessary work. A useful test must preserve that difference.",
        "## What the laboratories contribute",
        "The virtual laboratory makes it possible to stop, repeat and compare a decision without a physical board. Some investigations enumerate every case allowed by a small model. Others use a compiled image, an emulator or synthetic observations. Their conclusions have different limits.",
        "By the last project, the task is to recommend whether a class should use the logger and to defend that recommendation. A good answer names the tested conditions, the observations that matter and the further evidence needed before making a stronger claim.")
    add("Preface    /    Readers","Who This Book Is For",
        "This book is for readers who want to understand how a small computer makes a decision and how to check that decision when a mistake could matter. An embedded system is a computer built into another device. Firmware is the program that directs its operation.",
        "## If this is your first technical book",
        "You need no prior programming, electronics or cybersecurity course. Begin with the worked examples and a sheet of paper. A bit records one of two possibilities. In the first investigation, a bit tells you whether the person requesting a change has a service role.",
        "You should be comfortable adding small numbers and reading a table across a row. The later chapters introduce fractions, averages and variation through numerical examples. Work through the small groups in Chapter 17 before interpreting the larger data records.",
        "## If you already write programs",
        "Start with the distinction between a required rule and an implemented rule in Chapter 1. Then follow one value through a register, a memory address and an executable file in Chapters 3, 4 and 7. The laboratory asks which observations support your interpretation of the source code.",
        "## If you work with circuits",
        "Use the timing examples in Chapter 2 to establish how the book numbers clock edges. In Chapters 21 and 22, compare a logic rule with a hardware description and a simulated waveform. A waveform in this book represents an ordered record. Its appearance alone cannot establish electrical behavior.",
        "## If you teach a course",
        "The chapter objectives, laboratory guides and five projects support either a complete course or a shorter sequence. The companion file docs/pathways.md includes a suggested semester plan. The worked answers are public. For graded work, ask students to justify a new case and defend a retest.")
    add("Preface    /    Study method","How to Use This Book",
        "Read the opening case in each chapter before looking at its worked answer. The ideas that follow explain why the answer holds. The tutorial then shows how to use those ideas in the laboratory. Use the laboratory directory to look up a number and the subject index to look up a term.",
        "## 1. Predict a result",
        "Write down what you expect to happen and one observation that would change your mind. In Chapter 1, a visitor asks to change a setting. Predict whether the logger will accept the request. Separately record whether it should.",
        "## 2. Follow the evidence",
        "Each laboratory occupies three pages in the print edition. The first gives the procedure and a question to investigate. The second shows a trace, an ordered record of observations. The third connects the record with the program and lists the result for every setting.",
        "Use the recorded laboratory in your browser or follow the printed records with a pencil. The Python route lets you calculate new results locally. The first session on page ix needs only the extracted course folder and a browser.",
        "## 3. Change one condition",
        "Keep the same request and change one rule. Compare the same row before and after the change. Then check a second row where the correct behavior should remain possible. Keep both observations in your notebook.",
        "## 4. Explain what the result permits you to say",
        "Write a short conclusion naming the setting, the evidence and one limitation. Use the chapter discussion to check your reasoning. Then try the design problem. In the HTML book, select Worked solution when you are ready. The records listed below it link back to the relevant labs.",
        "## 5. Return to the design",
        "At the end of each part, try its museum exercise and design challenge. The case studies after the projects also connect six real systems to the chapters. Use the roadmap to choose a project. Draw the path of the decision, identify where it can fail and propose a test of the change. A useful notebook lets another reader repeat that test.")
    add("Book outline","Roadmap Through the Book",
        "The five parts follow the logger from a single permission check to a decision about its use. Each chapter ends with a design problem. At the end of each part, a review brings together evidence from several investigations.",
        "## "+PARTS[0],
        "Chapters 1–5 begin with an eight-row rule and follow it through logic, memory and a running program. By Lab 12 you can explain what an emulator run demonstrates. Nand2Tetris offers a gate-building exercise [2]. MIT connects logic and processor design in its laboratory course [16].",
        "## "+PARTS[1],
        "Chapters 6–10 follow a stored value into a firmware file and along a wire. Read a byte in memory, then reconstruct it from a serial trace. For a separate browser environment for microcontrollers and peripherals, see [17].",
        "## "+PARTS[2],
        "Chapters 11–15 connect instructions to input checks, access rules and restart decisions. Use Project 1 to assess the request path and Project 2 to explain which copy starts after a power cut.",
        "## "+PARTS[3],
        "Chapters 16–20 ask what a set of observations can reveal. Separate sampling effects from changes in the signal. Use Project 3 to compare groups, count false alarms and describe uncertainty.",
        "## "+PARTS[4],
        "Chapters 21–25 examine digital protection, finite tests and the limits of coverage. Project 4 asks when a voter can fail. Project 5 combines the evidence in an acceptance review.",
        "## A shorter reading route",
        "For a first encounter with recovery, read Chapters 1, 6, 7 and 12–15 in order. For a first encounter with measurement, work through Chapter 2 and Chapters 16–19. Return to the prerequisites on each opening page before skipping ahead.")


def author(add):
    add("About the author","About the Author",
        AUTHOR,ROLE,CHAIR,HCT,
        "In this textbook, Dr. Ali Al Bataineh uses a temperature logger to connect digital logic, embedded programming and the evaluation of security decisions. The accompanying laboratories allow readers to compare a requirement with a program and its observed behavior.",
        "## Academic correspondence",
        IDENTITY[-1],IDENTITY[-2],
        "When reporting a correction, please identify the publication date, chapter and laboratory number. For a numerical discrepancy, include the selected setting, the row you inspected and the result you expected.")


def contents(P):
    """Derive entry destinations from the completed book so that insertions move all links."""
    assert P[FRONT][0]=="Chapter 01"
    def find(tag):
        return next(j for j,(t,_,_) in enumerate(P,1) if t.startswith(tag))
    links={}
    def entry(label,n):
        assert 1<=n<=len(P) and label not in links
        links[label]=n
        return label
    def part(i):
        start=5*i+1
        items=["## Part "+PARTS[i]]
        for n in range(start,start+5):
            c=CHAPTERS[n]
            name=f"{n:02}. {c['title']}"
            items.append(entry(name,find(f"Chapter {n:02}")))
        return items
    first=["## Before Chapter 1"]+[entry(P[n-1][1],n) for n in range(5,13)]
    first+=part(0)+part(1)+part(2)
    second=part(3)+part(4)+["## Reviews across chapters"]
    for i in range(5):
        num=find(f"Part {i+1} ")
        second.append(entry(f"{i+1}. {P[num-1][1]}",num))
    second.append("## Comparative reading and projects")
    second.append(entry("Comparing laboratory traces",find("Comparative")))
    for i in range(1,6):
        j=find(f"Project {i} ")
        second.append(entry(f"Project {i}. {P[j-1][1]}",j))
    second.append(entry("Field cases, museum exercises and challenges",find("Case studies")))
    second+=["## Reference material",entry("Directory of laboratories",find("Laboratory directory")),entry("Glossary",find("Reference")),entry("Sources and evidence",find("Reading guide")),entry("Subject index",find("Subject index")),entry("About the Author",find("About the author"))]
    for n,data in [(3,first),(4,second)]:
        P[n-1]=(*P[n-1][:2],tuple(data))
    return links


def title_page(c,title,parts):
    from reportlab.lib.colors import HexColor
    from guided import LINKS
    subtitle,author_name,affiliation,year=parts
    c.saveState()
    def centered(y,font,pt,txt):
        c.setFont(font,pt)
        width=c.stringWidth(txt,font,pt)
        assert width<=486
        c.drawCentredString(297.5,y,txt)
        if txt in LINKS:
            c.linkURL(LINKS[txt],((595-width)/2,y-3,(595+width)/2,y+pt),relative=0)
    c.setFillColor(HexColor("#124747"))
    c.setStrokeColor(HexColor("#124747"))
    c.setLineWidth(.8)
    c.line(228,698,367,698)
    c.setFillColor(HexColor("#121817"))
    centered(627,"Times-Roman",39,title.split(" Security")[0])
    centered(580,"Times-Roman",39,"Security"+title.split(" Security")[1])
    centered(520,"Times-Italic",19,subtitle.split(" Through")[0])
    centered(493,"Times-Italic",19,"Through"+subtitle.split(" Through")[1])
    centered(343,"Times-Bold",21,author_name)
    centered(308,"Times-Roman",13,affiliation)
    c.line(263,128,332,128)
    centered(92,"Times-Roman",14,year)
    c.restoreState()
