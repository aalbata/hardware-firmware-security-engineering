"""Paper exercises about a museum audio guide and their worked solutions."""
from course import ROOT

cases = [
("Who can replace a recording?", "Part I    /    Chapters 1 to 5", "01 and 04",
 "A museum lends visitors an audio guide. Staff can load a new description for each exhibit. The guide should change the recording only if a staff member requests it, the exhibit number is valid and the guide is idle.",
 "The controller checks a fixed subset of these three conditions. It approves a request exactly when every condition it checks is true. There are no other tests. Record 1 gives staff status, validity and idle status in that order. A 1 means yes.",
 ["1 1 1     accepted", "0 1 1     refused", "1 1 0     refused"],
 ["Which conditions must the controller check? Give the observation that rules out each simpler explanation.",
  "Write one more request that distinguishes the remaining rules. Predict how each rule responds to that request.",
  "Suppose the guide becomes busy after it approves the request but before it changes the recording. What would you need to observe to decide whether the change was permitted?"]),
("Will the caption arrive in time?", "Part II    /    Chapters 6 to 10", "16 and 19",
 "A dock sends one caption to an audio guide during each 20 millisecond interval. The dock reserves the first 2 milliseconds for a reply from the guide. The caption must fit into the rest of that interval. Splitting a caption across intervals is forbidden.",
 "One transmitted byte takes 10 bits on the wire. The dock sends 10,000 bits per second with no gaps between bytes. Each frame has three extra bytes for the exhibit number, the length and a check value. Only the caption itself occupies storage. Record 2 gives the proposed caption, storage limit and an alternative bit rate.",
 ["Proposed caption     16 bytes", "Available storage    28 bytes", "Faster dock          20,000 bits per second"],
 ["Will the proposed caption fit in storage? Will it arrive before the deadline? Account for all the time used.",
  "Give the largest caption that meets both requirements. Check your boundary by trying one more byte.",
  "Repeat the calculation for the faster dock. Which requirement now determines the largest caption?"]),
("Which recording survives a restart?", "Part III    /    Chapters 11 to 15", "36 and 37",
 "The guide keeps two copies of a tour. It starts with tour A confirmed. A staff member loads tour B. The guide can play B once as a trial before it makes B the permanent choice.",
 "At a restart the guide selects the most recent confirmed tour. Confirmation takes effect only when its record is durably stored. Treat that write as a single event. Power can fail between events. Both tours remain intact. Record 3 shows when the screen message appears.",
 ["Step 1    Store and check B", "Step 2    Finish trial playback of B and display success", "Step 3    Store the confirmation record for B"],
 ["Which tour starts if power fails immediately after Step 2? What changes if it fails immediately after Step 3?",
  "A technician reports that B played and the screen displayed success. Which fact is still missing?",
  "Design two restart trials that isolate the effect of the confirmation record. State what you would hold fixed and what you would record."]),
("Did the new guide really pause less?", "Part IV    /    Chapters 16 to 20", "40 and 41",
 "The museum compares two versions of the playback software on the same four routes. Each route has ten scheduled stops. At each stop a pause either occurs or does not occur. A missing record leaves both possibilities open.",
 "The older version has a complete record. The newer one loses three records on the fourth route. Record 4 gives pause counts among recorded stops. The question concerns the 40 scheduled stops for each version.",
 ["Route               1       2       3       4", "Older pauses        2       1       0       3", "Newer pauses        1       1       0       2", "Newer stops seen   10      10      10       7"],
 ["Calculate the two pause rates among recorded stops. State both denominators.",
  "Find the smallest and largest possible pause rates for the new version across all scheduled stops.",
  "Does the direction of the change survive every completion of the record? Give the missing outcomes that would produce a tie."]),
("Should the museum replace all its guides?", "Part V    /    Chapters 21 to 25", "54, 57 and 60",
 "The museum is considering the new guide for all its galleries. Its acceptance rule requires three things. An invalid exhibit must never replace a recording. After a restart, the last confirmed tour must play. The new software must have strictly fewer pauses over the same 40 scheduled stops.",
 "Assume the fixed-subset rule from the first sheet. Record 5 adds a fourth request and two restart results. The pause records are unchanged. A technician and a curator each checked the display, both using the same exported log.",
 ["Staff, invalid exhibit, idle    Refused", "Before confirmation             A played after restart", "After confirmation              B played after restart", "Older and newer pauses          6 of 40 and 4 of 37 seen"],
 ["For each requirement, state what the evidence supports and the assumptions your conclusion needs.",
  "Explain one way both reviewers could agree and still be wrong. Choose a genuinely different observation.",
  "Would you authorize the rollout? How many individual missing stops would you need to recover at a minimum to establish an improvement? Which outcomes would suffice?"])
]
keys = [
("The one request that matters",
 [("Separate the rules","The first and second requests differ only in staff status. Removing that check would make the second request pass. The first and third requests similarly force an idle check. Both surviving rules check staff status and idle status. Only one also checks the exhibit number."),
 ("Test a single difference","Use 1 0 1. The shorter rule accepts it. The full rule refuses it. Repeating 1 1 1 cannot settle this question because both rules already accept that request."),
 ("Locate the decision","Record idle status at approval and at the actual write. Ask whether the requirement applies at approval, at the write or throughout the interval. If it applies at the write, a request approved while idle must wait or be checked again when the guide becomes busy.")]),
("A byte of storage and a byte on the wire",
 [("Count the frame","At 10,000 bits per second, sending 10 bits takes 1 millisecond. The caption occupies 16 of the 28 storage bytes. Its 19 transmitted bytes take 19 milliseconds. With the 2 milliseconds reserved for the reply, the interval lasts 21 milliseconds, one too many."),
 ("Test the boundary","There are 18 milliseconds for the frame. Eighteen transmitted bytes leave 15 caption bytes after the three extra bytes. A 15-byte caption fits exactly. A 16-byte caption misses the deadline."),
 ("Change the limiting condition","At twice the rate, 36 transmitted bytes fit in 18 milliseconds. The frame could carry 33 caption bytes. Storage limits the caption to 28. Its 31 transmitted bytes take 15.5 milliseconds. The reply brings the total to 17.5 milliseconds.")]),
("Playback and permanent selection",
 [("Predict the restart","After Step 2, A is still the most recent confirmed tour. After Step 3, B is the most recent confirmed tour. This conclusion assumes the single durable write described in the problem."),
 ("Read the message narrowly","The display establishes that the trial reached the success message. It gives no evidence that the confirmation record reached storage."),
 ("Control the comparison","Begin both trials with the same confirmed A, identical B and the same starting state. Stop one trial after Step 2 and the other after Step 3. Inspect the durable record and identify the first tour actually played after each restart. Changing the contents of B as well would make the comparison ambiguous.")]),
("The missing stops can reverse the comparison",
 [("Use the observed denominators","The older version pauses 6 times in 40 observed stops, or 15 percent. The newer version pauses 4 times in 37 observed stops, about 10.81 percent. The smaller denominator matters because the other stops might include pauses."),
 ("Allow every completion","If none of the three missing stops had a pause, the new rate is 4 in 40, or 10 percent. If all three had pauses, it is 7 in 40, or 17.5 percent. These bounds describe missing observations in these routes. They are not a statistical confidence interval."),
 ("Test a tie","Exactly two pauses and one pause-free stop give six pauses in 40, a tie. Three pauses make the new version worse. The observed rates alone cannot establish the direction across all 40 stops.")]),
("What would change the recommendation?",
 [("Separate the claims","Refusing 1 0 1 eliminates the shorter rule on sheet 1. Within the fixed-subset model the controller must check all three conditions. The two restart observations agree with the contract on the two tested paths. They leave other interruption points and storage failures open. The pause requirement remains undecided."),
 ("Challenge agreement","A recorder that omits pauses during a restart can give both reviewers the same incomplete history. A second export of that log repeats the omission. A separate recording of the audio output matched to a list of all scheduled stops can supply independent observations."),
 ("Make a decision","Defer the rollout. A strict improvement requires at most five pauses because the older total is six. If independent evidence shows that any two of the three missing stops had no pause, the third could raise the total only to five. One pause-free result leaves a possible tie. Evidence of two more pauses is enough to rule out strict improvement."),
 ("State what remains","Resolving the pause count settles only that requirement. Before making a broader reliability claim, specify the restart points and failure conditions that must be covered. Give credit for a more cautious decision when it identifies a concrete gap in the evidence.")])
]


def publish():
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.colors import HexColor
    from reportlab.lib.utils import simpleSplit
    from pypdf import PdfReader, PdfWriter
    from itertools import product


    p=ROOT/"instructor"
    f=p/'museum-audio-guide.pdf'
    c=Canvas(str(f),pagesize=(595,842),invariant=1,pageCompression=1)
    c.setTitle("The museum audio guide | Museum exercises")
    c.setAuthor("Dr. Ali Al Bataineh")
    c.setCreator("ReportLab")
    ink='#142120'
    teal='#144c4c'
    muted='#465958'
    count=0
    def put(x,y,s,font='Times-Roman',pt=12.6,color=ink,right=False):
        c.setFont(font,pt)
        c.setFillColor(HexColor(color))
        w=c.stringWidth(s,font,pt)
        assert (x-w>=49 if right else x+w<=546) and 24<=y<=810,(count,s,x+w,y)
        (c.drawRightString if right else c.drawString)(x,y,s)
    def para(y,s,font='Times-Roman',pt=12.6,lead=16.8,x=54):
        for line in simpleSplit(s,font,pt,540-x):
            put(x,y,line,font,pt)
            y-=lead
        return y-8
    def rule(y,x=54,color=teal):
        c.setStrokeColor(HexColor(color))
        c.setLineWidth(.6)
        c.line(x,y,541,y)
    def head(s,tag):
        nonlocal count
        count+=1
        c.bookmarkPage('page'+str(count))
        c.addOutlineEntry(s,'page'+str(count))
        put(54,799,tag.upper(),'Helvetica-Bold',9,teal)
        put(541,799,'THE MUSEUM AUDIO GUIDE','Helvetica',9,muted,True)
        rule(787)
        rule(51,color='#829993')
        put(54,34,'Dr. Ali Al Bataineh    /    Hardware and Firmware Security Engineering','Times-Italic',10,muted)
        put(541,34,str(count),'Helvetica-Bold',10,teal,True)
        return para(745,s,'Times-Roman',25,28)
    def sub(y,s):
        put(54,y,s,'Helvetica-Bold',12,teal)
        return y-21
    y=head('The museum audio guide','Instructor guide    /    Museum exercises')
    y=para(y-8,'Can students recognize a familiar engineering decision when the device, vocabulary and evidence all change?','Times-Italic',17,21)
    y=para(y-9,'These five paper exercises accompany the five parts of the textbook. The setting is a fictional museum. All numbers are stipulated examples. They describe no actual device or classroom study.')
    y=sub(y-12,'How to use the case')
    y=para(y,'Give students pages 2 to 6, one at a time. Keep pages 7 to 9 for discussion and marking. Give students their work from the earlier exercises before page 6. The last decision uses evidence from pages 2, 4 and 5.')
    y=para(y,'Ask for an unaided first attempt. Once the student has made a prediction, offer the related lab numbers as hints. The labs illustrate the reasoning. Use the museum data for the calculations.')
    y=sub(y-12,'What to watch for')
    y=para(y,'Ask a student who chose the right answer to explain what observation could change it. Ask a student who chose a different answer to identify the first assumption on which it depends. Record whether the student needed a hint and which term or step caused the difficulty.')
    y=sub(y-12,'How to mark each sheet')
    y=para(y,'For each question, award one point for a defensible answer and one for a supporting calculation, observation or stated assumption. Three questions give six points per sheet. Retain the separate reasoning scores. A total can conceal a correct choice made for the wrong reason.')
    y=para(y,'Use the results for feedback. Two instructors can mark the same anonymized sample independently, compare their reasons for disagreements and clarify the marking notes before another class uses them.')
    y=sub(y-12,'A useful first trial')
    y=para(y,'Try page 5 after the sampling chapters. If a reader calculates both observed percentages correctly, ask whether the new version could still be worse. Listen for the denominator and the three missing records. Those details reveal what the percentages alone leave open.')
    assert y>=52,y
    c.showPage()
    for i,(title,part,labs,intro,info,rows,qs) in enumerate(cases,1):
        y=head(title,'Sheet '+str(i)+'    /    '+part)
        y=para(y,intro)
        y=para(y,info)
        labels=['Requests in the order tested','Caption and dock specifications','Order of events','Playback by route','Results available to the museum']
        put(54,y,'Record '+str(i)+'. '+labels[i-1],'Helvetica-Bold',10,teal)
        y-=23
        c.setFillColor(HexColor('#edf3f0'))
        c.rect(54,y-18*len(rows)-1,487,18*len(rows)+14,fill=1,stroke=0)
        for row in rows:
            put(65,y-6,row,'Courier',10.6)
            y-=18
        y-=31
        for n,q in enumerate(qs,1):
            put(54,y,str(n)+'.','Helvetica-Bold',11,teal)
            y=para(y,q,'Helvetica-Bold',11,14.5,75)
            for _ in range(3):
                rule(y,75,'#95a9a2')
                y-=21
            y-=4
        assert y>=55,(i,y)
        put(54,69,'Name','Helvetica',9,muted)
        rule(67,88,'#95a9a2')
        c.showPage()
    for offset in [0,2,4]:
        title='Reasoning for sheets '+str(offset+1)+' and '+str(offset+2) if offset!=4 else 'The acceptance decision'
        y=head(title,'Instructor notes    /    Worked reasoning')
        for i in range(offset,min(offset+2,5)):
            label,answers=keys[i]
            y=para(y-4,str(i+1)+'. '+label,'Times-Bold',16,20)
            for n,(question,answer) in enumerate(answers,1):
                y=sub(y-2,question)
                y=para(y,answer,'Times-Roman',12.4,15.8)
            put(54,y,'Related textbook labs    '+cases[i][2],'Helvetica-Oblique',10,muted)
            y-=26
        if offset==4:
            y=sub(y-12,'A follow-up question')
            y=para(y,'If the museum accepted a tie, would one recovered pause-free stop be enough? Yes. At most two remaining pauses could raise the new total to six. That would meet the weaker rule. A student should state who is authorized to change the rule before using it.')
        assert y>=40,(offset,y)
        c.showPage()
    c.save()
    assert count==9
    truth=[(7,True),(3,False),(6,False)]
    possible=[m for m in range(8) if all(((v&m)==m)==ok for v,ok in truth)]
    assert possible==[5,7] and [v for v in range(8) if ((v&5)==5)!=((v&7)==7)]==[5]
    limit=lambda bit_rate:max(n for n in range(29) if (n+3)*10*1000<=bit_rate*18)
    assert (limit(10000),limit(20000))==(15,28)
    confirmed={0:'A',3:'B'}
    assert [confirmed[max(t for t in confirmed if t<=cut)] for cut in (2,3)]==['A','B']
    totals=sorted(set(4+sum(opt) for opt in product([0,1],repeat=3)))
    assert totals==[4,5,6,7] and round(400/37,2)==10.81
    assert min(i for i in range(4) if 4+3-i<6)==2 and min(i for i in range(4) if 4+3-i<=6)==1
    pdf=PdfReader(f)
    assert len(pdf.pages)==count
    handout=ROOT/'textbook/museum-worksheets.pdf'
    student=PdfWriter()
    student.add_metadata({'/Title':'The museum audio guide | Student exercises','/Author':'Dr. Ali Al Bataineh','/Producer':'ReportLab'})
    for i in range(1,6):
        student.add_page(pdf.pages[i])
        student.add_outline_item(title=cases[i-1][0],page_number=i-1)
    student.write(handout)
    sheets=PdfReader(handout)
    assert len(sheets.pages)==5
    for i,page in enumerate(sheets.pages,1):
        assert page.get_contents().get_data()==pdf.pages[i].get_contents().get_data()
        assert 'INSTRUCTOR' not in page.extract_text()
        assert 'SHEET '+str(i) in page.extract_text()
