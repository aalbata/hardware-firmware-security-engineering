"""Typeset the same pages to Markdown, accessible HTML, EPUB and vector PDF."""
from course import ROOT, TITLE, SUBTITLE, LABS, CHAPTERS, compare, lines
from xml.etree import ElementTree as ET
from html import escape
from pathlib import Path
import json,re,zipfile,base64
import casebook, museum
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor

BOOK=ROOT/"textbook"
REF=json.loads(lines("references/validation.json"))
CITE=re.compile(r"(?<!\w)\[([1-9]\d?)\]")


def reading_page(number,pages):
    start=next(i for i,(tag,_,_) in enumerate(pages,1) if tag=="Reading guide")
    return start+(int(number)-1)//4


MATH={
2:[("unsigned place value","V = 4a + 2b + c","V is the value of a three-bit word. The bits a, b and c, from high to low, each take zero or one. The coefficients are their binary weights. For 101 the value is five.")],
3:[("remaining stack capacity","R = K - jBf","R is remaining capacity in bytes, K is total capacity in bytes, j counts frames and Bf is bytes per frame. The product jBf assumes equal frame sizes. A negative result predicts excess demand.")],
6:[("Hamming distance","D = weight(A XOR B)","D counts differing bits. A and B are equal-width words. XOR sets exactly the differing positions and weight counts ones. For 101 and 110 the result is two.")],
8:[("serial frame duration","T = N / L","T is time in seconds, N counts all frame bits and L is the positive bit rate in bits per second. Division converts a count to elapsed time. Ten bits at 9600 bits per second occupy about 0.001042 seconds.")],
16:[("sample spacing","h = 1 / f","h is seconds between samples and f is the positive sampling rate in hertz. The reciprocal of eight hertz is 0.125 seconds."),
("signal-to-noise ratio","S = 10 log10(P / Q)","S is the power ratio in decibels. P and Q are positive signal and noise mean squares in the same units. The function log10 is the base-ten logarithm. Four times the noise power gives about 6.02 decibels.")],
17:[("arithmetic mean","m = sum(y[i]) / n","m is the sample mean and y[i] is observation i in the original units. The sum includes indices i from one to n, the positive number of observations."),
("sample variance","v = sum((y[i] - m)^2) / (n - 1)","v is variance in squared units, y[i] is observation i, m is the sample mean and n exceeds one. The sum covers i from one to n. The exponent two squares each difference."),
("Pearson correlation","r = sum(u[i] w[i]) / sqrt(sum(u[i]^2) sum(w[i]^2))","r is dimensionless. The values u[i] and w[i] are paired deviations from their respective column means. Each sum covers every pair i. Adjacent terms multiply, ^2 denotes squaring, and sqrt takes a square root. Both columns need positive spread."),
("standard error of a difference","s = sqrt(v1 / n1 + v0 / n0)","s estimates the standard deviation of a difference in independent sample means. The sample variances v1 and v0 and counts n1 and n0 refer to groups one and zero. Each count exceeds one. The square root restores the original units."),
("Welch statistic","t = (m1 - m0) / s","t is a dimensionless statistic under the equal-means null. The numbers m1 and m0 are sample means for groups one and zero, and s is their positive estimated standard error of the difference."),
("approximate 95 percent interval","I = [d - 1.96s, d + 1.96s]","I is the interval in observation units, d is the group-one mean minus the group-zero mean, s is its standard error and 1.96 is the approximate standard normal critical value. Brackets include both endpoints. Use a suitable t quantile for a Welch interval.")],
22:[("conditional miss probability","p = U / M","p is the probability of missing an error under uniform sampling over nonzero error masks. U counts undetected nonzero masks and M counts all nonzero masks. M must be positive. For three bits, three of seven masks escape even parity checking.")],
24:[("fault detection coverage","C = 100 H / F","C is coverage in percent. H counts detected faults in the defined campaign and F counts all evaluated faults, with F positive. Count each fault once. Use a separate denominator for the percentage of inputs exercised.")]}
EXTRA={
1:"At the bench, try masks 7, 3, 5 and 6 in that order. The first demands every check. Each subsequent mask omits exactly one. Write down the input that becomes unsafe and identify which condition it lacks.",
4:"In the optimized build, trace r0 for input 7. The mask retains 7, the subtraction gives 0, the count of leading zeros gives 32 and the shift by five gives 1. Now compute the same sequence for input 0. Check both in Lab 27.",
5:"After running the board extension, read the nine words from address 0x20000000. Seven zeros followed by one and the completion marker are the expected record. Change the permission model in Lab 1 and predict which mailbox word would disagree first.",
7:"A raw file does not carry a starting address. Open the image viewer, click byte zero, then click byte four. These are the low bytes of two different words. Compare them with the decoded values in Lab 17.",
9:"Draw the address transfer to 0x4A. The first eight sampled bits form 0x94 because the write direction contributes the last zero. Keep the ninth sample outside that byte. Use Lab 22 to check it.",
10:"Follow the virtual state sequence with the trace cursor. When you reach ShiftDR, find the TMS input that exits to Exit1DR. Pause there and decide which transition would reach UpdateDR.",
11:"Compare Lab 16 with Lab 27. Count instructions in accept separately from bytes in the complete text section. A smaller function can live in a larger program. Check whether the caller still contains a loop.",
12:"Ask a partner to review the proposed input check using a buffer of capacity four. Test claims for lengths three, four and five. Require the destination and status to agree about failure.",
13:"Give the display task data access alone. Which single-bit change grants write access to settings? Try that mask in Lab 31 and check every address in the newly writable page.",
14:"Ask which bytes are authenticated. Try Lab 34 with a bit change at each extreme of a byte. The tampered inputs should be refused in both cases. The experiment checks the receiver's use of the library.",
15:"Use Lab 37 to investigate three separate decisions. Which row first contains a complete candidate? Which row records the successful check? Which row first changes what will start after a reset?",
17:"For samples 2, 4 and 6, the mean is four and the squared deviations sum to eight. Dividing by two gives a sample variance of four. Try the calculation again after adding ten to every value. The mean moves while the variance stays fixed.",
18:"Pair the samples by trial index. Subtract each early path from its longer counterpart. Compare the resulting list with the widths of the two observed ranges.",
19:"In the edge model, double the coupling setting by changing x from zero to one. Check the positive and negative extrema separately. Do not attach a field unit to the resulting numbers.",
20:"Flip bit three of the value eight. The output becomes zero. Removing the same bit permanently also gives zero for that input. Use a sequence of reads to separate a one-time change from a persistent condition.",
21:"The clocked pulse observer and the voter share one module. The vote responds to the current channels. The pulse depends on history. Compare them at two adjacent ticks in the recorded HDL table.",
23:"Design two assertions. Require publication to stay low during reset. Then require publication when valid and ready are high with reset low. A constant zero satisfies only the first.",
25:"Pick one failed check and draft its disposition. Identify the original case, the observed value, its consequence and the condition that would close the finding. Give one reason that another decision would require more evidence."}


PRACTICE={
2:("A word with two jobs","A service message contains 101. Treat the same pattern first as a quantity and then as three permissions. In the first interpretation the word means five. In the second, the sender has service authority and the logger is idle. The value is outside the approved range.",
   "The engineer who wrote the test checked that the word was greater than zero. Would the test detect this failure? List every pattern it permits, then compare that list with the required all-one pattern.",
   "Every word from one through seven passes the numerical check. Only seven satisfies all three conditions. The six extra grants show why a numerical comparison is a poor substitute for independent checks. Verify the list by writing each number with exactly three binary digits."),
3:("A call arrives at the worst time","Three normal calls consume eight bytes each. An interrupt needs twelve bytes of saved state. Work out the peak demand with and without the interrupt. Decide whether a reserve of 32 bytes still works.",
   "A colleague suggests using the average interrupt rate in the calculation. Would an interrupt that arrives only once a minute change the amount of space needed at the deepest call?",
   "The three calls consume 24 bytes and leave eight. The interrupt needs twelve. Peak demand is 36 bytes and the shortfall is four. Frequency affects how often this occurs. It does not reduce the capacity needed if the overlap is possible. A real estimate must include alignment and the actual saved registers."),
6:("Find the differing positions","The saved word reads 10110100. A second copy reads 10100101. Cover the identical columns and count the remaining ones before calculating XOR.",
   "The exclusive OR is 00010001. Positions four and zero differ when numbered from the right starting at zero. The Hamming distance is two. The numerical values, 180 and 165, differ by fifteen. These two measures answer different questions.",
   "Now ask whether either copy is the right one. Comparing the two tells you where they disagree. A trusted record or a suitable error-correcting code is needed to decide what to restore. A parity check alone would miss this pair of changes."),
8:("Will a report fit between samples?","Each report occupies 24 characters. The logger sends 50 reports per second. Assume eight data bits, no parity and one stop bit in addition to the start bit. The link runs at 9600 bits per second.",
   "One character occupies ten bits. The report therefore needs 240 bits, or 0.025 seconds. The source produces a report every 0.020 seconds. A queue grows even when no frame is damaged.",
   "The source offers 1200 characters per second to a link that can carry 960. After one second 240 characters remain in the queue. A bigger queue postpones the problem. Shortening the report to 18 characters reduces the offered load to 900 characters per second. That leaves little room for retransmission."),
16:("Count periods on the sampling grid","Take the first four sample times at eight samples per second. They are zero, 0.125, 0.250 and 0.375 seconds. At those instants, compare a one-hertz tone with a nine-hertz tone.",
    "By the second observation the higher tone has made exactly one more complete turn. By the third it has made two more. Equal sampled phase persists even though the unsampled curves differ. Record which claim about frequency you could support if the generator were hidden.",
    "Try a second experiment with a different sampling interval. A new grid may separate the two candidates. An independent bound on the frequency range is still needed before drawing a unique conclusion about an arbitrary source."),
22:("Change the probability model","For a three-bit word, list the nonzero masks. The odd-weight masks are 001, 010, 100 and 111. Even parity detects each one. The even-weight masks are 011, 101 and 110. Each passes undetected.",
    "Now suppose a process always changes exactly one bit. How does the result change? Keep the same detector and the same word length. Change only which masks can occur.",
    "The three legal masks all have weight one. Detection is certain within this restricted model. The earlier ratio of three misses in seven was conditional on uniform sampling of every nonzero mask. Record the distribution whenever you quote a probability."),
24:("One campaign, two denominators","A test bench exercises all eight voter patterns. A separate campaign introduces each of seven nonzero channel fault masks exactly once. The disagreement alarm fires for six of those masks.",
    "A summary claims complete coverage. Decide which sentence you can defend. Draw one column for the input space and a second for the fault campaign. Enter the numerator and denominator in each column.",
    "The input fraction is eight of eight. Detection is six of seven, about 85.7 percent. The mask that changes every channel keeps them unanimous. A report that gives only the first fraction would hide the most informative failure.")
}


import ast, io, tokenize
from guided import LINKS, IDENTITY, AUTHOR
from course import source
from comparisons import exercise, write_pairs, PAIRS
import decisions
import opening
import study


def code_sample(n):
    """Break long lines only inside open groups and preserve the syntax tree."""
    original=source(n).rstrip()
    output=[]
    for line in original.splitlines():
        while len(line)>83:
            tokens=tokenize.generate_tokens(io.StringIO(line).readline)
            options=[]
            depth=0
            try:
                for item in tokens:
                    if item.type!=tokenize.OP:continue
                    if item.string in "([{":depth+=1
                    if item.string in ")]}":depth-=1
                    if item.string in (",","(","[","+","/","*") and depth and item.end[1]<=83:
                        options.append(item.end[1])
            except (tokenize.TokenError,IndentationError):
                pass
            if not options:
                options=[m.end() for m in re.finditer(r',',line) if 12<m.end()<=83]
            if not options:break
            cut=options[-1]
            output.append(line[:cut])
            line="            "+line[cut:].lstrip()
        output.append(line)
    result="\n".join(output)
    assert ast.dump(ast.parse(result))==ast.dump(ast.parse(original)),n
    return result


def sweep_line(data):
    return "   ".join(f"{r['x']} -> {r['summary']}" for r in data[:4])+"\n"+"   ".join(f"{r['x']} -> {r['summary']}" for r in data[4:])


def glossary():
    for block in ("\n"+lines("modules/glossary.txt")).split("\n# ")[1:]:
        title,*rest=block.strip().splitlines()
        yield title,rest


UNIT_CHECKS={
    2:"The bits carry no unit by themselves. A stored 101 can mean a count of five or three independent answers. Attach a field definition before converting it into a measurement.",
    3:"For a 48-byte stack and five equal eight-byte frames, eight bytes remain. A twelve-byte interrupt frame would exceed this reserve by four bytes. Keep the sign of the result until you decide whether the request fits.",
    6:"Keep the same width on both sides of XOR. For 0001 and 1000 the numerical gap is seven, but only the outer two positions differ. Hamming distance is symmetric, so reversing the two inputs must leave it at two.",
    8:"At 9600 bits per second a frame with one added parity cell takes 11 divided by 9600 seconds, about 1.146 milliseconds. A report of 24 such characters occupies 27.5 milliseconds before any pause between frames.",
    16:"Sample spacing is in seconds. Frequency is in cycles per second. Their product gives cycles per sample. For a two-hertz tone on the eight-hertz grid the result is one quarter of a cycle per sample.",
    17:"Shifting every reading by one unit changes the two means but preserves their difference. Rescaling by a positive factor multiplies the difference and standard error by that factor. Their ratio is unchanged.",
    22:"The numerator counts missed masks and the denominator counts eligible masks. Both are counts of the same kind of object. Three divided by seven is about 0.429, or 42.9 percent under that distribution.",
    24:"Add one duplicate observation of the same detected fault. The set of distinct faults has not grown. Keep the distinct-fault count at seven and report repeated executions separately."
}


def pages():
    P=[]
    def add(tag,title,*parts):
        P.append((tag,title,parts))
    from guided import IDENTITY, walk, observe, trial, records
    problems=study.problems()
    opening.opening(add)
    add("Getting started","Your First Session",
        "You can start without programming experience or equipment. The logger is fictional. Every investigation uses supplied examples. No external device or account is involved.",
        "## 1. Open the course",
        "Save the course ZIP. On Windows right-click it, choose Extract All and open the extracted folder. On a Mac double-click the ZIP and open the resulting folder. Look for Start Here.html beside README.md, textbook and webapp. If you see another folder with the course name, open that folder first.",
        "Double-click Start Here.html. If asked to choose an application, select a web browser. Leave the companion folders in place. The words Offline replay identify saved observations. The live route on page x calculates the same experiments locally using Python. A virtual environment keeps its packages separate by default [14].",
        "## 2. Read one decision",
        "Choose Chapter 01 and the first investigation. Select Field guide for instructions, then return to Experiment. The first control, x, sets the device rule. The lower slider selects a record from the result. Choose x = 3 and press Run experiment. Look for Unsafe writes = 1.",
        "Expand Raw observations. Find case 3 in the first column, even if the record counter says 4 / 8. Case labels start at zero. Required is 0 and accepted is 1. The device did something the rule forbids. Press CSV to save these rows.",
        "## 3. Make and check a change",
        "Select Compare x = 7. The result should now be zero unsafe writes. Find case 3 again and check that accepted fell to 0. In case 7 it must stay 1. Save a second CSV. Under Make the decision, write what changed and why case 7 matters. Choose Save notes.",
        "If you see no graph, reopen the extracted folder and check that webapp is present. Read the printed trace for Lab 01 while you resolve a browser restriction. Closing a replay tab stops the activity. No installation needs to be removed.")
    add("Getting started    /    Optional live route","Run the Models Yourself",
        "Use this route to compute new results, inspect the program or run tests. The first setup requires 64-bit Python 3.12 and an internet connection for packages. For a classroom with no Internet, use the replay or the wheel instructions in docs/installation.md.",
        "## Windows",
        "In File Explorer open the extracted folder containing start.py and lab.py. Click the address bar, type powershell and press Enter. In the new window type each line below and press Enter. Wait for the prompt to return after each of the first two commands.",
        "% python --version\npython start.py --check\npython start.py",
        "The first line should report Python 3.12. If the Store opens, close it and try py -3.12 --version. If that works, replace python with py -3.12 on the other two lines. If neither works, install 64-bit Python 3.12 from python.org or use the offline page. Leave system security settings unchanged.",
        "The second command prepares .venv and checks the packages. Look for ready set to true. The third opens the live workbench. Leave that window running. If no tab opens, copy the complete address beginning with http://127.0.0.1 from the terminal into your browser. Press Ctrl+C in the terminal when finished.",
        "## macOS or Linux",
        "Open Terminal. Type cd followed by a space, drag the extracted course folder into the window and press Enter. Run python3.12 --version, then python3.12 start.py. Use .venv/bin/python for later commands. The tested build used Windows.",
        "## Check a result outside the browser",
        "After stopping the server, run these lines in the Windows window. The first displays a record and writes work/01-3.json. The second should report one passing test. If Python cannot open lab.py, check the folder. If an import fails, repeat setup and check the interpreter path.",
        "% .\\.venv\\Scripts\\python.exe lab.py run --lab 01 --x 3\n.\\.venv\\Scripts\\python.exe lab.py test --lab 01")
    add("Getting started    /    Reading records","How to Read an Investigation",
        "Each lab asks you to predict a result, operate two settings and explain the evidence. Use the next page of that lab to check the trace. The third page takes you through the program and an additional setting. A chapter closes with the design questions and worked answers.",
        "## Three numbers that look alike",
        "Lab 01 names the experiment. The setting x selects a rule to test. The first trace column identifies an input, moment or location within that experiment. Changing the record slider moves a cursor. Changing x and pressing Run experiment selects another result. Play trace animates the records in order and says nothing about real speed.",
        "Read across a record to connect cause and effect. Read down one column to follow a signal. Each strip has its own vertical scale. A high point on one strip need not exceed a low point on another. Horizontal spacing shows record order even when successive addresses are unequally spaced. A step between cases has no physical duration.",
        "## Keep a useful notebook",
        "Before running, write the lab, setting, expected result and a row that would disprove it. Save a CSV, a file of values separated by commas, for each setting. JSON includes the settings, column names, numbered rows and extra details. SVG saves a scalable picture. Browser downloads normally appear in Downloads. Export notes before changing computers or clearing browser storage.",
        "For example, a short entry might read as follows. I expected case 3 to be refused. At mask 3 the required value was 0 but accepted was 1. At mask 7 both were 0. Case 7 still succeeded. This supports adding the service check under the supplied role assumption.",
        "## When the answer seems different",
        "Check the result heading for the last setting actually run. Check the lab number, scenario and column labels. A zero can mean no fault, a refused request or a valid low level. Use the named quantity. If a graph is crowded, use Raw observations or the JSON. Keep a copy of any unexplained discrepancy.")
    add("Getting started    /    Source guide","How to Read the Python Examples",
        "No typing is required to follow the code pages. Each shows the function used by the model. A function is a named set of instructions. Its input x is the control you selected. Its output is a record containing the column names, rows, summary and sometimes extra details. Supporting functions live in models.py.",
        "## Read from top to bottom",
        "The word def begins a definition. Lines indented beneath it belong to that function. A line beginning with a hash is a note. The equals sign assigns a value to a name. Two equals signs ask whether two values agree. An exclamation mark followed by an equals sign tests for inequality.",
        "A for loop repeats work. range(3) supplies 0, 1 and 2. The upper endpoint is excluded. An if condition decides whether to perform the indented work. A list keeps values in order. The operation append adds one entry at the end. Square brackets select a position, starting at zero. Position -1 selects the last entry.",
        "## Rehearse a tiny function",
        "% def count_high(values):\n    total = 0\n    for value in values:\n        if value == 1:\n            total = total + 1\n    return total",
        "Use the values 1, 0 and 1. Write the running total after each turn. It becomes one, stays one, then becomes two. The return line gives that answer back to the caller. A sum of flags makes the same calculation when each flag is zero or one.",
        "## Keep a symbol key beside you",
        "An ampersand compares bits with AND. A vertical bar applies OR and a caret applies XOR. A tilde complements the bits. Two less-than signs shift left and two greater-than signs shift right. A percent sign gives a remainder. Two slashes mean floor division. Two asterisks raise a number to a power.",
        "Look for the return line in a lab. In trace, the first argument names the columns, the second supplies the rows and the third gives the headline value. Work backward from the third argument whenever the graph seems surprising.")
    for i,c in CHAPTERS.items():
        labs=[LABS[j] for j in c["labs"]]
        refs={
              1:"For the distinction between protecting firmware, detecting a change and recovering from it, see [1]. The three flags here are a classroom policy.",
              2:"Build gates with a hardware description language and simulator in [2].",
              3:"Check the fixed zero register in [3]. The Cortex-M3 board map belongs to a different processor model [21].",
              4:"Use [19] to read the disassembly options and [22] for the argument, return value and link register in the Arm example.",
              5:"Check board selection in QEMU [5], loading a program in Renode [6] and the memory mapping for the chosen QEMU board [21].",
              6:"Compare the recovery objective in [1] with the storage choices here. The wear model uses classroom assumptions.",
              7:"Check the meanings of file offsets and section addresses in [7]. Use [19] for the command that lists section headers.",
              9:"For the ninth clock and the acknowledgment level on the two-wire bus, see [8].",
              10:"See [9] for how a test access port and its instruction register length are described.",
              11:"Use [7] to tell section addresses from offsets and [19] to check which sections the disassembler selects.",
              12:"Consult [4] for compiler instrumentation and [18] for the distinct roles of source review and executable testing.",
              13:"Compare the recovery goals in [1] with the verification practices in [18]. The two-slot rule is one example.",
              14:"For signature operations see [10] and for standard test inputs see [20]. Check the separate nonce and associated-data rules for authenticated encryption in [23].",
              15:"See [1] for firmware resilience, [10] for verification and [20] for test vectors. The trial and commit sequence belongs to this model.",
              17:"Check the independent-sample statistic and estimated degrees of freedom in [11]. The normal multiplier in this exercise is an approximation.",
              21:"Compare the Python test bench in [12] with the compiled simulation approach in [13].",
              24:"Use [5] for board selection, [12] for signal checks, [15] for repeating tests with different arguments and [18] for software verification practices.",
              25:"Compare recovery guidance [1] with the review and test activities in [18]. The classroom findings do not constitute product approval.",
              8:"For comparison, see the acknowledgment clock on a different bus in [8].",
              16:"For statistical comparisons in the next chapter, see [11].",
              18:"For a comparison of independent samples, see [11]. The paired example here uses a different design.",
              19:"For comparing two independent group means, see [11].",
              23:"Compare gate tests [2] and compiled simulation [13] with the finite search here.",
              20:"For writing a digital test bench to exercise faults, see [12].",
              22:"For driving a simulated hardware monitor, see [12]."}[i]
        assert list(map(int,CITE.findall(refs)))==c["refs"]
        tag=f"Chapter {i:02}"
        ex = c["example"]
        record = records(ex)[c["setting"]]
        table = [record["columns"],*[record["rows"][k] for k in c["indices"]]]
        add(tag,c["title"],"## Before you start",c["prepare"],"## Learning objectives",c["goal"],
            f"Use Table {i} to {c['purpose']}.",
            (i,f"Table {i}. Lab {ex:02} at x = {c['setting']}. "+LABS[ex]["title"]+("" if LABS[ex]["title"].endswith("?") else "."),table),
            c["reading"],"## Decide from the evidence",c["task"],"## Worked answer",c["solution"])
        add(tag+"    /    Principles",study.PRINCIPLES[i-1],*c["lesson"].splitlines(),
            *(["## Try it on paper",EXTRA[i]] if i in EXTRA else []),"## Review",c["question"],refs)
        add(tag+"    /    Worked tutorial",c["topic"],*c["tutorial"].splitlines(),
            "## At the bench",*[f"Lab {l['id']:02}. {l['title']}" for l in labs])
        if i in MATH:
            parts=[]
            for j,(name,formula,defs) in enumerate(MATH[i],1):
                parts.extend([f"Use Equation ({i}.{j}) to calculate the {name},",f"= {formula}     ({i}.{j})","where "+defs])
            if i in PRACTICE:
                head,*work=PRACTICE[i]
                parts.extend(["## "+head,*work])
            add(tag+"    /    Calculations","Work through the numbers",*parts,
                "## Check your units",UNIT_CHECKS[i])
        for l in labs:
            n=l["id"]
            a,b=l["pair"]
            data=records(n)
            left,right=data[a],data[b]
            x=l["extra"]
            name=f"Lab {n:02}"
            label=f"{name}    /    {l['kind']}"
            add(label,l["title"],l["problem"],"## Predict before opening the trace",l["predict"],l["method"],
                "## Follow the two settings",*walk(l),
                "## If the result looks wrong",l["help"],
                f"## Try a third setting, x = {x}",l["trial"],
                "## What to keep",
                f"Keep your prediction and the two rows that support your answer. Run x = {x} and record the value labeled {l['metric']} before checking the worked example.")
            add(name+"    /    Evidence",f"Read the trace for Lab {n:02}",
                f"Figure {n} shows the first setting. The bottom axis is labeled {left['columns'][0]}. Follow the last strip, labeled {left['columns'][-1]}. Each strip has its own scale. The heading compares the two summaries.",
                n,f"~ Figure {n}. {l['title']}{'' if l['title'].endswith('?') else '.'} {l['kind']}. The traces show x = {a}.",
                "## Check two records",*observe(l,data),
                "## Account for the result",l["calculation"],compare(n),l["limit"])
            add(name+"    /    Implementation",f"How Lab {n:02} works",
                l["code_note"],"% "+code_sample(n),
                "## Check every setting",
                f"Each pair gives the setting followed by the result for {l['metric'].lower()}. Check both rows against Compare all eight settings.",
                "% "+sweep_line(data),
                f"## Your third setting",trial(l,data),
                "## Extend the investigation",l["exercise"],
                f"## Optional live check",
                f"Use the Windows terminal described in Run the Models Yourself. The first line saves work/{n:02}-{a}.json. The second compares the model against the recorded sweep. See labs/{n:02}.md for the full command sequence.",
                f"% .\\.venv\\Scripts\\python.exe lab.py run --lab {n:02} --x {a}\n.\\.venv\\Scripts\\python.exe lab.py test --lab {n:02}")
        add(tag+"    /    Discussion","Check your reasoning",
            *sum(([f"## Lab {l['id']:02}. "+l["title"],l["question"],l["answer"],l["exercise"],l["worked"]] for l in labs),[]),
            "## Chapter review",c["question"],c["answer"],"## What to remember",c["summary"])
        decisions.practice(add,i)
        study.exercise_pages(add,i,problems)
    exercise(add)
    for block in lines("capstone/README.md").split("\n## ")[1:]:
        heading,body=block.strip().split("\n",1)
        index,title=heading.split(". ",1)
        parts=body.strip().replace(chr(96),"").replace("### ","## ").split("\n\n")
        add(f"Project {index}    /    Integration",title,
            "Use the interpreter described in Run the Models Yourself for the commands below, or use the recorded solution in capstone/"+index+".json. Write your own decision before reading the worked one.",
            *parts)
    casebook.add_cases(add)
    study.directory(add,P)
    for title,entries in glossary():
        add("Reference    /    Glossary",title,*entries)
    for i in range(0,len(REF),4):
        parts=[]
        for r in REF[i:i+4]:
            parts+=[f"## [{r['id']}] {r['title']}",r["author"]+" ("+r["year"]+"). "+r["claim"],r["location"]+(" DOI "+r["doi"] if r["doi"] else ""),
                    "> "+r["url"]]
        add("Reading guide","Sources and evidence",*parts)
    study.index(add,P)
    opening.author(add)
    opening.contents(P)
    return P



def graph(c,n,top):
    g=ET.parse(ROOT/f"figures/{n:02}.svg")
    height=int(g.getroot().get("height"))
    scale=488/740
    c.saveState()
    c.translate(53,top-height*scale)
    c.scale(scale,scale)
    for e in g.iter():
        kind=e.tag.split("}")[-1]
        if kind=="text":
            c.setFont("Times-Roman",int(e.get("font-size","15")))
            x,y=float(e.get("x")),height-float(e.get("y"))
            draw={"middle":c.drawCentredString,"end":c.drawRightString}.get(e.get("text-anchor"),c.drawString)
            draw(x,y,e.text)
        elif kind=="polyline":
            pts=[tuple(map(float,t.split(","))) for t in e.get("points").split()]
            path=c.beginPath()
            path.moveTo(pts[0][0],height-pts[0][1])
            for x,y in pts[1:]:
                path.lineTo(x,height-y)
            c.setLineWidth(1.65)
            c.setStrokeColor(HexColor(e.get("stroke")))
            c.drawPath(path)
        elif kind=="path":
            c.setStrokeColor(HexColor("#c0ceca"))
            c.setLineWidth(.65)
            for x,y,w in re.findall(r"M(\d+) (\d+)h(\d+)",e.get("d")):
                c.line(int(x),height-int(y),int(x)+int(w),height-int(y))
    c.restoreState()


def pdf(P):
    c=Canvas(str(BOOK/"book.pdf"),pagesize=(595,842),invariant=1,pageCompression=1)
    links=opening.contents(P)
    lab_links,subject_links=study.destinations(P)
    lab_links.update(casebook.labels(P))
    pointers=study.pointers(P)
    problems={int(t.split()[1]):i for i,(t,_,_) in enumerate(P,1) if t.endswith("Design problem")}
    c.addPageLabel(0,style="ROMAN_LOWER",start=1)
    c.addPageLabel(opening.FRONT,style="ARABIC",start=1)
    c.setTitle(TITLE)
    c.setAuthor(AUTHOR)
    c.setSubject(SUBTITLE)
    c.setKeywords("embedded systems, defensive engineering, firmware, laboratory")
    c.setCreator("ReportLab")
    starts={int(t.split()[1]):i for i,(t,_,_) in enumerate(P,1) if t.startswith("Chapter") and "/" not in t}
    for number,(tag,title,parts) in enumerate(P,1):
        c.bookmarkPage(str(number))
        if study.register(tag) or study.is_exercise(tag):
            label=(tag.split("    /")[0]+". "+title) if study.register(tag) else title
            c.addOutlineEntry(label,str(number),int(tag.endswith("Design problem")))
        elif number<=opening.FRONT or number==len(P) or number in starts.values() or tag.startswith(("Project","Reference","Comparative","Case studies")) or casebook.linked(tag) or tag.startswith("Lab ") and isinstance(parts[0],str) and not tag.endswith(("Evidence","Implementation")) or tag.startswith("Reading") and P[number-2][0]!=tag:
            prefix=tag.split("    /")[0]+"  " if tag.startswith(("Chapter","Lab ","Project")) else ""
            c.addOutlineEntry(prefix+title,str(number),1 if tag.startswith("Lab ") else 0)
        if number==1:
            opening.title_page(c,title,parts)
            c.showPage()
            continue
        c.setFont("Helvetica",9)
        c.drawString(54,803,tag.upper())
        c.drawRightString(541,803,opening.folio(number))
        c.setLineWidth(.55)
        c.line(54,794,541,794)
        c.setFont("Times-Italic",9)
        c.drawString(54,32,TITLE)
        if number!=3:
            c.drawRightString(541,32,"Contents")
            c.linkRect("", "3",(487,25,545,45),relative=0,thickness=0)
        if tag.startswith("Chapter ") and not study.is_exercise(tag):
            problem=problems[int(tag.split()[1])]
            c.drawRightString(392,32,"Design problem")
            c.linkRect("",str(problem),(319,25,395,44),relative=0,thickness=0)
        if not tag.startswith("Lab ") and number not in (3,4):
            c.drawRightString(437,32,"Labs")
            c.linkRect("",str(pointers["Laboratory directory"]),(411,25,442,44),relative=0,thickness=0)
        if number not in (3,4):
            c.drawRightString(479,32,"Index")
            c.linkRect("",str(pointers["Subject index"]),(450,25,484,44),relative=0,thickness=0)
        def layout(size,draw=False):
            y=772
            for j,part in enumerate([title,*parts]):
                if isinstance(part,tuple):
                    _,caption,rows=part
                    pt=10.5
                    widths=[max(c.stringWidth(str(v),"Times-Roman",pt) for v in col)+12 for col in zip(*rows)]
                    assert sum(widths)<488,(number,widths)
                    factor=487/sum(widths)
                    if draw:
                        c.setFont("Times-Italic",11)
                        c.drawString(54,y-12,caption)
                        c.setLineWidth(.75)
                        c.line(54,y-19,541,y-19)
                    y-=19
                    for k,row in enumerate(rows):
                        if draw:
                            x=54
                            c.setFont("Times-Roman",pt)
                            for v,width in zip(row,widths):
                                c.drawCentredString(x+width*factor/2,y-12,str(v))
                                x+=width*factor
                            if k in (0,len(rows)-1):
                                c.setLineWidth(.35 if k==0 else .75)
                                c.line(54,y-17,541,y-17)
                        y-=17
                    y-=10
                    continue
                if isinstance(part,dict):
                    scale=488/740
                    if draw:
                        c.saveState()
                        c.translate(53,y-decisions.HEIGHT*scale)
                        c.scale(scale,scale)
                        decisions.render(part["chapter"],c)
                        c.restoreState()
                    y-=decisions.HEIGHT*scale+8
                    continue
                if isinstance(part,int):
                    if draw:
                        graph(c,part,y+1)
                    y-=int(ET.parse(ROOT/f"figures/{part:02}.svg").getroot().get("height"))*488/740+8
                    continue
                if part.startswith("% "):
                    code=part[2:].splitlines()
                    largest=max(len(line) for line in code)
                    pts=min(10.3,475/(max(1,largest)*.6))
                    leading=pts*1.25
                    if draw:
                        c.setFillColor(HexColor("#f4f5f5"))
                        c.rect(54,y-leading*len(code)-10,487,leading*len(code)+10,fill=1,stroke=0)
                        c.setFillColor(HexColor("#000000"))
                        c.setFont("Courier",pts)
                    y-=5
                    for line in code:
                        if draw:
                            assert c.stringWidth(line,"Courier",pts)<477
                            c.drawString(60,y-pts,line)
                        y-=leading
                    y-=12
                    continue
                font,pt,leading,after="Times-Roman",size,size*1.31,size*.53
                target=None
                if j==0:
                    font,pt,leading,after="Times-Roman",25,30,15
                elif study.register(tag):
                    target=subject_links.get(part) or lab_links[part]
                    pt,leading,after=12.5,17,8 if part in subject_links else 12
                    assert c.stringWidth(part,font,pt)<440
                elif number in (3,4):
                    if part.startswith("## "):
                        y-=8
                        part=part[3:]
                        font,pt,leading,after="Helvetica-Bold",12,16,4
                    else:
                        pt,leading,after=12.5,15.5,3.5
                        target=links[part]
                        assert c.stringWidth(part,font,pt)<442
                elif part in lab_links:
                    target=lab_links[part]
                elif tag=="About the author" and part in IDENTITY:
                    font,pt,leading,after=("Times-Bold",18,24,5) if part==AUTHOR else ("Times-Roman",13,17,5)
                    if part==IDENTITY[3]:after=25
                elif part.startswith("## "):
                    y-=6
                    part=part[3:]
                    font,pt,leading,after="Helvetica-Bold",size+1,size*1.25,6
                elif part.startswith("~ "):
                    part=part[2:]
                    font,pt,leading="Times-Italic",10,12
                elif part.startswith("= "):
                    part=part[2:]
                    font,pt,leading="Courier",11,14
                elif part.startswith("> "):
                    part=part[2:]
                    font,pt,leading="Helvetica",9,12
                if draw:
                    c.setFont(font,pt)
                display=part
                for line in simpleSplit(display,font,pt,483):
                    if draw:
                        assert c.stringWidth(line,font,pt)<=488,(number,line)
                        if font=="Courier":
                            c.drawCentredString(297.5,y-pt,line)
                        else:
                            c.drawString(54,y-pt,line)
                        if part in LINKS:
                            c.linkURL(LINKS[part],(54,y-leading,54+c.stringWidth(line,font,pt),y),relative=0)
                        if target:
                            c.drawRightString(540,y-pt,opening.folio(target))
                            c.linkRect("",str(target),(52,y-leading,542,y),relative=0,thickness=0)
                        if tag!="Reading guide" and font=="Times-Roman":
                            for hit in CITE.finditer(line):
                                left=54+c.stringWidth(line[:hit.start()],font,pt)
                                right=left+c.stringWidth(hit.group(0),font,pt)
                                c.linkRect("",str(reading_page(hit[1],P)),(left,y-leading,right,y),relative=0,thickness=0)
                        if line.startswith("https://"):
                            c.linkURL(line,(54,y-leading,54+c.stringWidth(line,font,pt),y),relative=0)
                    y-=leading
                y-=after
            return y
        size=12.5 if number>opening.FRONT else 13.25
        while size>9 and layout(size)<49:
            size-=.25
        bottom=layout(size,True)
        assert size>=10.5,(number,size)
        assert bottom>42,(number,size,bottom)
        if number==3:
            c.setFont("Helvetica",10)
            c.drawRightString(541,67,"Continue to Parts IV and V, projects and references     iv")
            c.linkRect("","4",(270,60,542,81),relative=0,thickness=0)
        if tag.startswith("Lab "):
            first=number-(2 if tag.endswith("Implementation") else 1 if tag.endswith("Evidence") else 0)
            c.setFont("Helvetica",8.5)
            for j,caption in enumerate(("Procedure","Evidence","Code")):
                x=300+62*j
                c.drawString(x,32,caption)
                c.linkRect("",str(first+j),(x-1,25,x+54,44),relative=0,thickness=0)
        c.showPage()
    c.save()


CSS="""#s1{text-align:center;padding-block:5rem}#s1 h1{font-size:clamp(2.2rem,6vw,3.5rem);max-width:18em;margin:1em auto .5em}#s1 p:first-of-type{font-style:italic;font-size:1.35em;max-width:24em;margin:1em auto 3em}#s1 h3{font-weight:600}#s1 nav{margin-top:5rem}#s1 p:nth-last-child(2){margin-top:4rem}#s3 .entry,#s4 .entry{display:flex;gap:1rem;justify-content:space-between;align-items:baseline;margin:.35em 0;font-variant-numeric:tabular-nums}.entry a{flex:1}.entry span{font-size:.87em}.entry{display:flex;justify-content:space-between;gap:1rem;align-items:baseline;font-variant-numeric:tabular-nums}.entry span{font-size:.9em}.worked{margin:1.2em 0;border-block:1px solid;padding:1rem 0}.worked summary{font-weight:bold;cursor:pointer}.worked summary:focus-visible{outline:3px solid #bf752a}.worked summary span{font-size:.9em;font-weight:400}.worked[open] summary span{display:none}.table{overflow-x:auto}.math{text-align:center}table{width:100%;font:1rem/1.5 Georgia,serif;border-collapse:collapse;text-align:right;border-block:1.4px solid}th,td{padding:.3rem .6rem}th{border-bottom:1px solid}caption{font-style:italic;text-align:left;margin:.6rem 0}figure img{display:block}body{font:1.16rem/1.65 Georgia,serif;color:#101814;background:#fafaf7;margin:0 auto;max-width:46rem;padding:1.6rem}section{padding:1rem 0 3rem;border-bottom:1px solid #111}h1,h2,h3{font-weight:normal;line-height:1.15;color:black}h1{font-size:2.5rem}h2{font-size:2rem}h3{font-size:1.38rem}a{color:#075853}svg,img{max-width:100%;height:auto}small{font:600 .78rem Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase}figcaption{font-style:italic;font-size:.95rem}a,code{overflow-wrap:anywhere}figure{margin:1rem 0}nav{display:flex;justify-content:space-between;flex-wrap:wrap}p{margin:.75rem 0}code{font-size:.92rem}pre{font:1rem/1.55 monospace;white-space:pre-wrap;overflow-wrap:anywhere;background:#f0f2f2;padding:1rem}pre code{font-size:inherit}nav{gap:1rem}p{font-variant-numeric:lining-nums}ol{padding-left:1.3rem}section{overflow-wrap:anywhere}.reader{position:sticky;top:0;z-index:1;padding:.7rem;background:inherit;border-bottom:1px solid;font:600 .94rem Arial,sans-serif}section{scroll-margin-top:4rem}a:focus-visible{outline:3px solid #bf752a}@media(max-width:640px){.reader{font-size:.87rem;gap:.3rem;padding:.65rem .2rem}body{padding:.9rem;font-size:1.08rem}h1,h2{font-size:1.85rem}figure{overflow:auto}figure img{min-width:620px}}@media(prefers-color-scheme:dark){body{color:#e9efec;background:#142221}h1,h2,h3{color:white}a{color:#87e4da}pre{background:#213634}}@media print{section{break-after:page}nav{display:none}details.worked::details-content{content-visibility:visible}.worked summary span{display:none}}"""


def publish():
    BOOK.mkdir(exist_ok=True)
    write_pairs()
    decisions.write_diagrams()
    P=pages()
    links=opening.contents(P)
    lab_links,subject_links=study.destinations(P)
    lab_links.update(casebook.labels(P))
    pointers=study.pointers(P)
    problems={int(t.split()[1]):i for i,(t,_,_) in enumerate(P,1) if t.endswith("Design problem")}
    pdf(P)
    import workbook
    workbook.publish(P)
    museum.publish()
    import teaching
    teaching.publish(P)
    md=[]
    html=[]
    epub=[]
    toc=[]
    for number,(tag,title,parts) in enumerate(P,1):
        md += [f'<a id="s{number}"></a>']
        if tag.startswith("Lab ") and not tag.endswith(("Evidence","Implementation")):
            md += [f'<a id="lesson-{tag[4:6]}"></a>']
        standalone=number==1 or title.casefold()==tag.casefold()
        md.append(f"# {title}" if standalone else f"# {tag}\n\n## {title}")
        for name,anchor in (("Subject index","subject-index"),("Laboratory directory","lab-directory")):
            if number==pointers[name]:
                md.append(f'<a id="{anchor}"></a>')
        level="h1" if number==1 else "h2"
        heading="" if standalone else f"<small>{escape(tag)}</small>"
        body=[f'<section id="s{number}">{heading}<{level}>{escape(title)}</{level}>']
        if study.register(tag) or study.is_exercise(tag) or tag.startswith(("Project","Reference","Comparative","Case studies")) or casebook.linked(tag) or tag.startswith("Chapter") and "/" not in tag or number<=opening.FRONT or number==len(P) or (tag=="Reading guide" and P[number-2][0]!=tag):
            toc.append(f'<li><a href="book.xhtml#s{number}">{escape(title)}</a></li>')
        for j,part in enumerate(parts,1):
            if isinstance(part,tuple):
                _,caption,rows=part
                md.append(caption)
                table=["| "+" | ".join(map(str,row))+" |" for row in rows]
                table.insert(1,"| "+" | ".join(["---:"]*len(rows[0]))+" |")
                md.append("\n".join(table))
                cells=lambda row,t:"<tr>"+"".join("<"+t+">"+escape(str(v))+"</"+t.split()[0]+">" for v in row)+"</tr>"
                body.append('<div class="table" tabindex="0"><table><caption>'+escape(caption)+'</caption><thead>'+cells(rows[0],'th scope="col"')+'</thead><tbody>'+"".join(cells(r,"td") for r in rows[1:])+"</tbody></table></div>")
                continue
            if isinstance(part,dict):
                k=part["diagram"]
                alt=decisions.alternative(part["chapter"])
                md.append(f"![Diagram {k}. {alt}](../figures/decision-{k}.svg)")
                body.append(f'<figure><img src="figures/decision-{k}.svg" alt="{escape(alt)}" />')
                continue
            if isinstance(part,int):
                md.append(f"![Figure {part}](../figures/{part:02}.svg)")
                body.append(f'<figure><img src="figures/{part:02}.svg" alt="{escape(PAIRS[part][3] if part in PAIRS else LABS[part]['title']+' '+LABS[part]['interpretation'])}" />')
                continue
            value=escape(part)
            if part in IDENTITY:
                if part in LINKS:
                    url=LINKS[part]
                    body.append(f'<p><a href="{url}">{value}</a></p>')
                    md.append(f'[{part}]({url})')
                else:
                    body.append('<h3>'+value+'</h3>' if part==AUTHOR else '<p>'+value+'</p>')
                    md.append(("### " if part==AUTHOR else "")+part)
            elif part.startswith("% "):
                body.append("<pre><code>"+value[2:]+"</code></pre>")
                fence=chr(96)*3
                md.append(fence+("python" if part.startswith("% def ") else "")+"\n"+part[2:]+"\n"+fence)
            elif part.startswith("## "):
                body.append("<h3>"+value[3:]+"</h3>")
                md.append("#"+part)
            elif part.startswith("~ "):
                body.append("<figcaption>"+value[2:]+"</figcaption></figure>")
                md.append(part[2:])
            elif part.startswith("= "):
                body.append("<p class=\"math\"><code>"+value[2:]+"</code></p>")
                md.append("    "+part[2:])
            elif part.startswith("> "):
                url=escape(part[2:])
                body.append(f'<p><a href="{url}">{url}</a></p>')
                md.append(part[2:])
            elif number in (3,4) or study.register(tag) or part in lab_links:
                k=links[part] if number in (3,4) else subject_links.get(part) or lab_links[part]
                body.append(f'<p class="entry"><a href="#s{k}">{value}</a><span>{opening.folio(k)}</span></p>')
                md.append(f"[{part}](#s{k})    {opening.folio(k)}")
            else:
                if tag!="Reading guide":
                    value=CITE.sub(lambda m:f'<a href="#s{reading_page(m[1],P)}">{m[0]}</a>',value)
                    part=CITE.sub(lambda m:f'[{m[0]}](#s{reading_page(m[1],P)})',part)
                body.append("<p>"+value+"</p>")
                md.append(part)
        if number==3:
            body.append('<nav><a href="#s4">Contents continued</a><a href="#s5">Preface</a></nav>')
            md.append("[Contents continued](#s4) · [Preface](#s5)")
        if tag.startswith("Chapter") and "/" not in tag:
            destination=problems[int(tag.split()[1])]
            label="Design problem. "+P[destination-1][1]
            body.append(f'<p><a href="#s{destination}">{escape(label)}</a></p>')
            md.append(f"[{label}](#s{destination})")
            for n in CHAPTERS[int(tag.split()[1])]["labs"]:
                k=next(i for i,(t,_,_) in enumerate(P,1) if t.startswith(f"Lab {n:02} "))
                label=f"Lab {n:02}. {LABS[n]['title']}"
                body.append(f'<p><a href="#s{k}">{escape(label)}</a></p>')
                md.append(f"[{label}](#s{k})")
        if number!=3:
            body.append('<nav><a href="#s3">Contents</a>'+(f'<a href="#s{number-1}">Previous</a>' if number>1 else "")+ (f'<a href="#s{number+1}">Continue</a>' if number<len(P) else "")+"</nav>")
        body.append("</section>")
        page="".join(body)
        epub.append(page)
        page=page.replace("<section ",f'<section data-folio="{opening.folio(number)}" ',1)
        if study.is_exercise(tag):
            key = tag.split()[1] if tag.startswith("Chapter") else "R"+tag.split()[1]
            sheet = f'<p><a href="workbook.html#item-{key}" target="_blank" rel="noopener">Try this worksheet in a new tab ↗</a></p>'
            page=page.replace('<h3>Worked solution</h3>',sheet+'<details class="worked"><summary>Worked solution <span> · Open after you have tried the problem</span></summary>',1)
            page=page.replace('<h3>Records for this problem','</details><h3>Records for this problem',1)
        visual={chapter:name for chapter,name in casebook.TOPICS}
        visual.update({1:"gates",3:"cpu",4:"cpu",8:"edge",11:"memory",17:"clip",22:"vote",25:"vote"})
        topic=None
        if tag.startswith("Field case "):
            topic=casebook.TOPICS[int(tag.split()[2])-1][1]
        elif tag.startswith("Chapter ") and "/" not in tag:
            topic=visual.get(int(tag.split()[1]))
        if topic:
            page=page.replace("</h2>",f'</h2><p><a href="../experiments.html#{topic}">Open the visual experiment</a></p>',1)
        if tag.startswith("Museum ") and tag.endswith("Exercise"):
            page=page.replace("</h2>",'</h2><p><a href="museum-worksheets.pdf">Print the five museum worksheets</a></p>',1)
        if tag.startswith("Lab ") and not tag.endswith(("Evidence","Implementation")):
            page=page.replace("</h2>",f'</h2><p><a href="../Start%20Here.html#lab-{tag[4:6]}">Open this investigation</a></p>',1)
        html.append(re.sub(r'figures/((?:decision-)?\d+)\.svg',lambda m:"data:image/svg+xml;base64,"+base64.b64encode((ROOT/m.group(0)).read_bytes()).decode(),page))
    (BOOK/"book.md").write_bytes(("\n\n".join(md)+"\n").encode())
    def document(content):
        return '<html xmlns="http://www.w3.org/1999/xhtml" lang="en" xml:lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="author" content="'+AUTHOR+'"/><title>'+TITLE+'</title><style>'+CSS+'</style></head><body>'+content+'</body></html>'
    # Add navigation to the web reader only. The print and EPUB editions share the original pages.
    case_page=next(i for i,(t,_,_) in enumerate(P,1) if t=="Case studies")
    tools=f"""<a class="skip-reading" href="#reading">Skip to the text</a>
<nav class="reader" aria-label="Book navigation">
<div class="destinations"><a href="../index.html">Course home</a><a href="#s3">Contents</a>
<a href="#s{pointers['Laboratory directory']}">Labs</a><a href="#s{pointers['Subject index']}">Index</a>
<a href="book.pdf">PDF</a><a href="workbook.html">Workbook</a><a href="#s{case_page}">Cases</a></div>
<div class="reading-controls" hidden><button id="browse" aria-haspopup="dialog">Find in book</button>
<button id="display" aria-haspopup="dialog">Display</button>
<button id="bookmark" aria-pressed="false">Bookmark</button>
<span id="folio" aria-label="Printed page"></span></div>
<div class="meter" aria-hidden="true" hidden><span></span></div></nav>
<div id="reading-status" role="status"></div>
<dialog id="library" aria-labelledby="library-title"><div class="dialog-title"><h2 id="library-title">Find in book</h2>
<button type="button" data-close="">Close</button></div>
<form id="book-search" role="search"><label for="phrase">Search text or enter a printed page number</label>
<div class="search-box"><input type="search" id="phrase" autocomplete="off" placeholder="Try Lab 7, parity or 144" autofocus=""/><button>Go</button></div></form>
<a id="saved-page" hidden="" href="#s1">My bookmark</a>
<div class="book-shortcuts"><a href="#s3">Contents</a><a href="#s{pointers['Laboratory directory']}">Labs</a><a href="#s{pointers['Subject index']}">Index</a>
<a href="#s{case_page}">Cases</a><a href="workbook.html">Workbook</a><a href="book.pdf">PDF</a><a href="volume-two.html">Volume II</a><a href="../studio.html">Study desk</a><button id="marks">Highlights</button><button id="passages">Passages</button></div>
<p id="match-count" role="status"></p><div id="matches" tabindex="0" role="region" aria-label="Book results"></div></dialog>
<dialog id="settings" aria-labelledby="settings-title"><div class="dialog-title"><h2 id="settings-title">Reading display</h2><button data-close="">Close</button></div>
<div class="size-control"><button id="smaller" aria-label="Decrease text size">A−</button><output id="size"></output><button id="larger" aria-label="Increase text size">A+</button></div>
<div class="choices"><button id="theme" hidden="" aria-pressed="false">Dark mode</button><button id="plain" aria-pressed="false">Sans serif</button><button id="spacing" aria-pressed="false">More line spacing</button></div>
<p><label>Column width <select id="width"><option value="34">Narrow</option><option value="43">Standard</option><option value="52">Wide</option></select></label></p><div class="choices"><button id="contrast">High contrast</button><button id="speak">Read page aloud</button><button id="mark-page">Toggle page highlight</button></div><p id="sample">A valid setting can still come from the wrong person.</p>
<p class="fine-print">The display settings and a single bookmark are saved in this browser when local storage is available.</p>
<button id="defaults">Reset text style</button></dialog>
<dialog id="diagram" aria-labelledby="diagram-title"><div class="dialog-title"><h2 id="diagram-title">Figure</h2><button data-close="">Close</button></div>
<div class="zoom" tabindex="0" role="region" aria-label="Enlarged figure. Scroll to inspect details."></div></dialog>"""
    # Keep book.html portable when it is read outside the course folder.
    style=lines("webapp/reader.css")
    scripts=lines("webapp/display.js")+"\n"+lines("webapp/reader.js")+"\n"+lines("webapp/passages.js")
    webpage=document(tools+'<main id="reading" tabindex="-1">'+"".join(html)+'</main><script>'+scripts+'</script>')
    webpage=webpage.replace('</style>',style+'</style><link rel="icon" href="data:,"/>',1)
    (BOOK/"book.html").write_bytes(("<!DOCTYPE html>"+webpage).encode())
    with zipfile.ZipFile(BOOK/"book.epub","w") as z:
        def put(path,data):
            if path.endswith((".xml",".opf",".xhtml")):
                ET.fromstring(data)
            z.writestr(zipfile.ZipInfo(path),data,compress_type=zipfile.ZIP_STORED if path=="mimetype" else zipfile.ZIP_DEFLATED)
        put("mimetype","application/epub+zip")
        put("META-INF/container.xml",'<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="course.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        put("book.xhtml",document("".join(epub)))
        put("nav.xhtml",document('<nav xmlns:epub="http://www.idpf.org/2007/ops" epub:type="toc"><h1>Contents</h1><ol>'+"".join(toc)+"</ol></nav>"))
        manifest=""
        for n in [*LABS,*PAIRS]:
            path=f"figures/{n:02}.svg"
            put(path,(ROOT/path).read_bytes())
            manifest+=f'<item id="f{n}" href="{path}" media-type="image/svg+xml"/>'
        for n in range(1,len(decisions.PATHS)+1):
            path=f"figures/decision-{n}.svg"
            put(path,(ROOT/path).read_bytes())
            manifest+=f'<item id="d{n}" href="{path}" media-type="image/svg+xml"/>'
        put("course.opf",'<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:uuid:4fb26628-2b22-49c9-b4b6-c60d5ba48c82</dc:identifier><dc:title>'+TITLE+'</dc:title><dc:creator>'+AUTHOR+'</dc:creator><dc:language>en</dc:language><meta property="dcterms:modified">2026-12-25T00:00:00Z</meta></metadata><manifest><item id="book" href="book.xhtml" media-type="application/xhtml+xml"/><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>'+manifest+'</manifest><spine><itemref idref="book"/></spine></package>')
    print(f"Book generated with {len(P)} print pages and {len(LABS)+len(PAIRS)} figures and {len(decisions.PATHS)} diagrams.")


if __name__=="__main__":
    publish()
    from campus import publish_site
    publish_site()
