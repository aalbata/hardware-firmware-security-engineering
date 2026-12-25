"""Vector decision diagrams and short reasoning exercises for five investigations."""
from html import escape
from course import ROOT

# Each branch ends in a distinct recorded outcome or reason for the outcome.
PATHS = {
 1:(1, "Which condition prevents a write?",
    "Read the three flags", "Service role?", "Valid and idle?", "Refuse the visitor", "Refuse the request", "Allow the change",
    "Use Diagram 1 to read the required policy in Lab 01. Start at the top, follow one answer at each diamond and stop at a rounded box. An idle device is available to accept a request. A valid value is within its allowed range.",
    "The required policy for one logger setting.",
    "At case 3 the three flags are 0, 1 and 1. A visitor fails the first decision. Changing only the service flag gives case 7, which passes both decisions. The actual model evaluates the same conditions when the guard mask is 7. Mask 3 skips the first test.",
    "A service technician asks for a valid change while the logger is busy. Does granting the technician access suffice? Which case tests just this distinction against case 7?",
    "Case 6 has flags 1, 1 and 0. Follow Yes and then No. The request fails because the device is busy. Comparing cases 6 and 7 holds the role and value constant. Cases 3 and 7 isolate a different condition, the role."),
 4:(9, "When is it safe to read the next byte?",
    "Select a start offset", "First byte fits?", "Second byte fits?", "Invalid start", "Bounds error", "Decode both bytes",
    "Diagram 2 separates two checks for the eight-byte object in Lab 09. Count offsets from zero. A byte fits if its offset lies between 0 and 7 inclusive. The course control supplies only legal starts, so the first No branch describes what the input restriction prevents.",
    "The two positions needed for a little-endian read.",
    "At offset 6 the low byte is 54 and the next byte is 55. The next byte counts groups of 256. The product of 55 and 256 is 14,080. Adding 54 gives 14,134. Starting at offset 7 would need a byte at offset 8. The model reports -1 as an error indicator and never substitutes a zero byte.",
    "A reader reports 55 at offset 7. Could this be a valid value calculated from the supplied two-byte field? Explain why checking only the start does not detect this mistake.",
    "The start is valid in both examples. At 7 there is only one byte left. Its value is 55. Returning that value silently changes the field width. The correct test requires at least two remaining bytes before decoding."),
 12:(28, "Does the destination change on refusal?",
    "Select an offset", "Length at most 4?", "Offset requested?", "No bytes copied", "Leave this byte", "Copy this byte",
    "Read Diagram 3 once for each offset in the trace. The first decision concerns the whole request. The second asks whether this particular offset belongs to that request. The requested length is one more than the setting in Lab 28.",
    "An all-or-nothing copy into a four-byte destination.",
    "With setting 2, the request is for three bytes. The first test passes at every offset. Offsets 0, 1 and 2 are selected. Offset 3 still belongs to the destination but lies outside the request. The model sets the safe copy flag to 0 there.",
    "At setting 4 the excess is one byte. A student concludes that the first four bytes were copied. Which trace columns settle the question?",
    "The request is for five bytes. The first decision fails before any per-byte selection can authorize a write. The requested column contains five ones, the in buffer column contains four and the safe copy column contains none. The excess counts the size mismatch. It does not count writes."),
 15:(37, "Which slot supplies the next restart?",
    "Read the saved state", "Checks passed?", "Switch complete?", "Keep version 3", "Keep version 3", "Start version 4",
    "Use Diagram 4 to reconstruct the restart decision from the durable state in Lab 37. Checks passed means that the candidate is complete and the signature and version tests have succeeded. The switch requires a successful trial and a completed commit. The diagram summarizes the saved flags. It does not rerun verification at restart.",
    "Restart selection after an interruption in the two-slot model.",
    "A changed candidate fails verification at step 4. The healthy and failed-trial candidates both reach step 5 with the trial flag set. Only the healthy one can complete the switch at step 6. After step 5, both follow Yes and then No. Both restart version 3.",
    "Two runs both restart version 3 at step 7. In one, the checked flag is zero. In the other, checked and trial are one. Can the version alone distinguish the failures?",
    "No. The first run follows the left branch. The second passes the checks but has no confirmation. Inspect checked, trial and confirmed together. The conclusion depends on the assumption that a commit cannot be partly durable."),
 22:(54, "Can unanimous channels be wrong?",
    "Compare three bits", "Any disagreement?", "Two bits inverted?", "No alarm", "Right vote, alarm", "Wrong vote, alarm",
    "Diagram 5 classifies Lab 54 with a known correct input. The alarm sees whether the three channels agree. Only the experimenter knows which channels were inverted. The second decision is an analysis of the fault mask and is unavailable to the voter itself.",
    "Alarm and vote outcomes for a known three-channel test.",
    "Start with a correct bit of 0. Mask 1 changes just A, giving 1, 0, 0. The majority stays 0. Mask 3 gives 1, 1, 0 and the majority becomes 1. The alarm is identical in both cases. The number of changed channels determines whether the vote survives.",
    "The alarm is quiet. Name two possible masks and explain how a test can distinguish them. Would a second trial using a correct bit of 1 remove the ambiguity if only the alarm were recorded?",
    "Masks 0 and 7 both give unanimity. Mask 0 preserves the correct bit and mask 7 complements it. Changing the stimulus keeps the alarm quiet for both. Record the known input and vote as well as the alarm to reveal the difference.")
}
COLORS={"input":("#FFF2B3","#FFD54F","#D6B03A"),"check":("#C3E3A8","#7DB84E","#5E9A35"),
        "end":("#F8D5E6","#E07BAE","#C0558E")}
HEIGHT=358


def alternative(ch):
    _,_,start,q1,q2,no1,no2,yes,*_=PATHS[ch]
    return (f"{start}. {q1} If no, {no1.lower()}. If yes, continue. "
            f"{q2} If no, {no2.lower()}. If yes, {yes.lower()}.")


def practice(add,ch):
    if ch in PATHS:
        n=list(PATHS).index(ch)+1
        lab,title,*other=PATHS[ch]
        intro,caption,explanation,problem,solution=other[-5:]
        add(f"Chapter {ch:02}    /    Decision diagram",title,
            intro,{"chapter":ch,"diagram":n},f"~ Diagram {n}. {caption}",explanation,
            "## Test a different case",problem,"## Check your reasoning",solution)


def render(ch,c=None):
    """Use one set of coordinates for SVG and the vector print edition."""
    if c:
        from reportlab.lib.colors import HexColor
        c.translate(57,0)
    _,title,start,q1,q2,no1,no2,yes,*_=PATHS[ch]
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="740" height="358" viewBox="0 0 740 358">',
         f'<title>{escape(title)}</title><desc>{escape(alternative(ch))}</desc><defs>']
    for role,(a,b,_) in COLORS.items():
        out.append(f'<linearGradient id="{role}" x1="0" x2="0" y1="0%" y2="100%"><stop stop-color="{a}" offset="0%"/><stop stop-color="{b}" offset="100%"/></linearGradient>')
    out.append('</defs><rect width="740" height="358" fill="white"/><g transform="translate(57 0)">')
    def shape(role,x,y,label):
        pts={"input":[(-98,-25),(110,-25),(98,25),(-110,25)],
             "check":[(0,-62),(138,0),(0,62),(-138,0)]}.get(role)
        top,bottom,stroke=COLORS[role]
        if pts:
            points=" ".join(f"{x+i},{y+j}" for i,j in pts)
            elem=f'<polygon points="{points}"'
        else:
            elem=f'<rect x="{x-105}" y="{y-25}" width="210" height="50" rx="13"'
        out.append(elem+f' stroke="{stroke}" stroke-width="1.4" fill="url(#{role})"/>')
        if c:
            c.saveState()
            path=c.beginPath()
            if pts:
                for k,(i,j) in enumerate(pts):
                    (path.lineTo if k else path.moveTo)(x+i,HEIGHT-y-j)
                path.close()
            else:
                path.roundRect(x-105,HEIGHT-y-25,210,50,13)
            c.saveState()
            c.clipPath(path,stroke=0)
            v=62 if role=="check" else 25
            c.linearGradient(x,HEIGHT-y+v,x,HEIGHT-y-v,(HexColor(top),HexColor(bottom)))
            c.restoreState()
            c.setStrokeColor(HexColor(stroke))
            c.setLineWidth(1.4)
            c.drawPath(path)
            c.restoreState()
        word(x,y+6,label)
    def word(x,y,label):
        out.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="black" font-family="Times New Roman,serif" font-size="20">{escape(label)}</text>')
        if c:
            c.setFillColor(HexColor("#000000"))
            c.setFont("Times-Roman",20)
            c.drawCentredString(x,HEIGHT-y,label)
    def arrow(x,y,x2,y2):
        tip=[(x2,y2),(x2-5,y2-10),(x2+5,y2-10)] if x==x2 else [(x2,y2),(x2-10,y2-5),(x2-10,y2+5)]
        if y2<y:
            tip=[(x2,y2),(x2-5,y2+10),(x2+5,y2+10)]
        out.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#212529" stroke-width="1.6"/>')
        out.append('<polygon fill="#212529" points="'+" ".join(f"{a},{b}" for a,b in tip)+'"/>')
        if c:
            ink=HexColor("#212529")
            c.setStrokeColor(ink)
            c.setFillColor(ink)
            c.setLineWidth(1.6)
            c.line(x,HEIGHT-y,x2,HEIGHT-y2)
            p=c.beginPath()
            for k,(a,b) in enumerate(tip):
                (p.lineTo if k else p.moveTo)(a,HEIGHT-b)
            p.close()
            c.drawPath(p,stroke=0,fill=1)
    shape("input",145,36,start)
    shape("check",145,163,q1)
    shape("check",480,163,q2)
    shape("end",145,315,no1)
    shape("end",480,315,no2)
    shape("end",480,36,yes)
    arrow(145,61,145,100)
    arrow(145,225,145,289)
    arrow(283,163,341,163)
    arrow(480,225,480,289)
    arrow(480,101,480,62)
    word(312,153,"Yes")
    word(170,262,"No")
    word(505,262,"No")
    word(505,88,"Yes")
    return "".join(out)+"</g></svg>\n"


def write_diagrams():
    for i,ch in enumerate(PATHS,1):
        (ROOT/f"figures/decision-{i}.svg").write_bytes(render(ch).encode())
