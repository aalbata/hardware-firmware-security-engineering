<a id="s1"></a>

# Hardware and Firmware Security Engineering

From Digital Logic to Advanced Embedded Security Through Virtual Laboratories

### Dr. Ali Al Bataineh

[Higher Colleges of Technology, Ras Al Khaimah, United Arab Emirate](https://hct.ac.ae/en/)

2026

<a id="s2"></a>

# Publication details

## Copyright and citation

Copyright © 2026 Ali Al Bataineh

December 2026

### Suggested citation

A. Al Bataineh, Hardware and Firmware Security Engineering: From Digital Logic to Advanced Embedded Security Through Virtual Laboratories, 2026.

### Reuse and attribution

The original course software and accompanying documentation are distributed under the MIT License. The complete terms appear in the LICENSE file supplied with the course. Retain the copyright and permission notices when sharing copies or substantial portions.

The publications in the reading guide and the external software tools retain their own terms. Links identify the sources used for particular statements and activities.

### The companion materials

The textbook is available in PDF, HTML, EPUB and Markdown. The companion folder contains the virtual laboratory, student guides, source programs, recorded examples, practice questions and worked solutions. Preserve the folder structure when copying the course.

### Scope

The logger and its operating conditions are teaching examples. All practical work uses the supplied models and images. The results do not certify a product or establish how a physical device would behave.

<a id="s3"></a>

# Contents

### Before Chapter 1

[Preface](#s5)    v

[Who This Book Is For](#s6)    vi

[How to Use This Book](#s7)    vii

[Roadmap Through the Book](#s8)    viii

[Your First Session](#s9)    ix

[Run the Models Yourself](#s10)    x

[How to Read an Investigation](#s11)    xi

[How to Read the Python Examples](#s12)    xii

### Part I. Decisions, logic and processors

[01. Who may change a setting?](#s13)    1

[02. Build a decision from bits](#s25)    13

[03. A processor reads the logger](#s40)    28

[04. Read C alongside assembly](#s55)    43

[05. Run the same image twice](#s67)    55

### Part II. Storage, firmware files and communication

[06. What survives a power cut?](#s79)    67

[07. What is inside a firmware file?](#s94)    82

[08. Read a serial message by eye](#s108)    96

[09. Two ways to share a clock](#s120)    108

[10. Follow the test controller](#s134)    122

### Part III. Program behavior, protection and recovery

[11. Reconstruct a function you can check](#s146)    134

[12. An input can be legal and still not fit](#s157)    145

[13. Limit the damage of a mistake](#s172)    160

[14. What a checksum cannot tell you](#s183)    171

[15. The update that never finished](#s194)    182

[Contents continued](#s4) · [Preface](#s5)

<a id="s4"></a>

# Contents    /    Continued

## Contents continued

### Part IV. Signals, measurements and faults

[16. What the sampler actually sees](#s210)    198

[17. How surprising is the difference?](#s222)    210

[18. The loop finishes early](#s237)    225

[19. A pulse beside a wire](#s248)    236

[20. Trace the consequences of a fault](#s259)    247

### Part V. Digital safeguards and engineering verification

[21. From a behavior to a circuit](#s274)    262

[22. What will catch the next error?](#s285)    273

[23. Ask a question a machine can check](#s301)    289

[24. Make a failure easy to repeat](#s312)    300

[25. Decide whether to accept the logger](#s324)    312

### Reviews across chapters

[1. What would count as a successful repair?](#s78)    66

[2. Which bytes crossed the boundary?](#s145)    133

[3. May the old logger return to service?](#s209)    197

[4. Is a quiet trace evidence of improvement?](#s273)    261

[5. Should the class accept the logger?](#s335)    323

### Comparative reading and projects

[Comparing laboratory traces](#s336)    324

[Project 1. Assess the virtual logger](#s338)    326

[Project 2. Survive an interrupted update](#s339)    327

[Project 3. Evaluate a synthetic group effect](#s340)    328

[Project 4. Build a fault-resilient controller](#s341)    329

[Project 5. Chair an acceptance review](#s342)    330

[Field cases, museum exercises and challenges](#s343)    331

### Reference material

[Directory of laboratories](#s371)    359

[Glossary](#s374)    362

[Sources and evidence](#s377)    365

[Subject index](#s385)    373

[About the Author](#s390)    378

<a id="s5"></a>

# Preface

A shipment of medicine arrives with a temperature record. The alarm never sounded. Can the receiving team conclude that the shipment remained cold?

One detail changes the question. The instrument allows a technician to adjust the alarm threshold. During the journey, a visitor entered a different value. The value was within the permitted range. What evidence would show whether the instrument should have accepted the change?

This book begins with that decision. A temperature logger is small enough to follow from one bit to a complete program. It is also complicated enough to expose the distance between a plausible explanation and a defensible engineering conclusion.

### Why follow one device?

At first, the decision fits in a table of eight rows. Later, the same decision appears in compiled instructions and in a memory record left by a running program. Each view answers a different question. A table states what should happen. A program describes one way of making it happen. A recorded run shows what happened for particular inputs.

The distinction becomes important when a result looks reassuring. A program that refuses every request would stop the visitor. It would also prevent a technician from doing necessary work. A useful test must preserve that difference.

### What the laboratories contribute

The virtual laboratory makes it possible to stop, repeat and compare a decision without a physical board. Some investigations enumerate every case allowed by a small model. Others use a compiled image, an emulator or synthetic observations. Their conclusions have different limits.

By the last project, the task is to recommend whether a class should use the logger and to defend that recommendation. A good answer names the tested conditions, the observations that matter and the further evidence needed before making a stronger claim.

<a id="s6"></a>

# Preface    /    Readers

## Who This Book Is For

This book is for readers who want to understand how a small computer makes a decision and how to check that decision when a mistake could matter. An embedded system is a computer built into another device. Firmware is the program that directs its operation.

### If this is your first technical book

You need no prior programming, electronics or cybersecurity course. Begin with the worked examples and a sheet of paper. A bit records one of two possibilities. In the first investigation, a bit tells you whether the person requesting a change has a service role.

You should be comfortable adding small numbers and reading a table across a row. The later chapters introduce fractions, averages and variation through numerical examples. Work through the small groups in Chapter 17 before interpreting the larger data records.

### If you already write programs

Start with the distinction between a required rule and an implemented rule in Chapter 1. Then follow one value through a register, a memory address and an executable file in Chapters 3, 4 and 7. The laboratory asks which observations support your interpretation of the source code.

### If you work with circuits

Use the timing examples in Chapter 2 to establish how the book numbers clock edges. In Chapters 21 and 22, compare a logic rule with a hardware description and a simulated waveform. A waveform in this book represents an ordered record. Its appearance alone cannot establish electrical behavior.

### If you teach a course

The chapter objectives, laboratory guides and five projects support either a complete course or a shorter sequence. The companion file docs/pathways.md includes a suggested semester plan. The worked answers are public. For graded work, ask students to justify a new case and defend a retest.

<a id="s7"></a>

# Preface    /    Study method

## How to Use This Book

Read the opening case in each chapter before looking at its worked answer. The ideas that follow explain why the answer holds. The tutorial then shows how to use those ideas in the laboratory. Use the laboratory directory to look up a number and the subject index to look up a term.

### 1. Predict a result

Write down what you expect to happen and one observation that would change your mind. In Chapter 1, a visitor asks to change a setting. Predict whether the logger will accept the request. Separately record whether it should.

### 2. Follow the evidence

Each laboratory occupies three pages in the print edition. The first gives the procedure and a question to investigate. The second shows a trace, an ordered record of observations. The third connects the record with the program and lists the result for every setting.

Use the recorded laboratory in your browser or follow the printed records with a pencil. The Python route lets you calculate new results locally. The first session on page ix needs only the extracted course folder and a browser.

### 3. Change one condition

Keep the same request and change one rule. Compare the same row before and after the change. Then check a second row where the correct behavior should remain possible. Keep both observations in your notebook.

### 4. Explain what the result permits you to say

Write a short conclusion naming the setting, the evidence and one limitation. Use the chapter discussion to check your reasoning. Then try the design problem. In the HTML book, select Worked solution when you are ready. The records listed below it link back to the relevant labs.

### 5. Return to the design

At the end of each part, try its museum exercise and design challenge. The case studies after the projects also connect six real systems to the chapters. Use the roadmap to choose a project. Draw the path of the decision, identify where it can fail and propose a test of the change. A useful notebook lets another reader repeat that test.

<a id="s8"></a>

# Book outline

## Roadmap Through the Book

The five parts follow the logger from a single permission check to a decision about its use. Each chapter ends with a design problem. At the end of each part, a review brings together evidence from several investigations.

### I. Decisions, logic and processors

Chapters 1–5 begin with an eight-row rule and follow it through logic, memory and a running program. By Lab 12 you can explain what an emulator run demonstrates. Nand2Tetris offers a gate-building exercise [[2]](#s377). MIT connects logic and processor design in its laboratory course [[16]](#s380).

### II. Storage, firmware files and communication

Chapters 6–10 follow a stored value into a firmware file and along a wire. Read a byte in memory, then reconstruct it from a serial trace. For a separate browser environment for microcontrollers and peripherals, see [[17]](#s381).

### III. Program behavior, protection and recovery

Chapters 11–15 connect instructions to input checks, access rules and restart decisions. Use Project 1 to assess the request path and Project 2 to explain which copy starts after a power cut.

### IV. Signals, measurements and faults

Chapters 16–20 ask what a set of observations can reveal. Separate sampling effects from changes in the signal. Use Project 3 to compare groups, count false alarms and describe uncertainty.

### V. Digital safeguards and engineering verification

Chapters 21–25 examine digital protection, finite tests and the limits of coverage. Project 4 asks when a voter can fail. Project 5 combines the evidence in an acceptance review.

### A shorter reading route

For a first encounter with recovery, read Chapters 1, 6, 7 and 12–15 in order. For a first encounter with measurement, work through Chapter 2 and Chapters 16–19. Return to the prerequisites on each opening page before skipping ahead.

<a id="s9"></a>

# Getting started

## Your First Session

You can start without programming experience or equipment. The logger is fictional. Every investigation uses supplied examples. No external device or account is involved.

### 1. Open the course

Save the course ZIP. On Windows right-click it, choose Extract All and open the extracted folder. On a Mac double-click the ZIP and open the resulting folder. Look for Start Here.html beside README.md, textbook and webapp. If you see another folder with the course name, open that folder first.

Double-click Start Here.html. If asked to choose an application, select a web browser. Leave the companion folders in place. The words Offline replay identify saved observations. The live route on page x calculates the same experiments locally using Python. A virtual environment keeps its packages separate by default [[14]](#s380).

### 2. Read one decision

Choose Chapter 01 and the first investigation. Select Field guide for instructions, then return to Experiment. The first control, x, sets the device rule. The lower slider selects a record from the result. Choose x = 3 and press Run experiment. Look for Unsafe writes = 1.

Expand Raw observations. Find case 3 in the first column, even if the record counter says 4 / 8. Case labels start at zero. Required is 0 and accepted is 1. The device did something the rule forbids. Press CSV to save these rows.

### 3. Make and check a change

Select Compare x = 7. The result should now be zero unsafe writes. Find case 3 again and check that accepted fell to 0. In case 7 it must stay 1. Save a second CSV. Under Make the decision, write what changed and why case 7 matters. Choose Save notes.

If you see no graph, reopen the extracted folder and check that webapp is present. Read the printed trace for Lab 01 while you resolve a browser restriction. Closing a replay tab stops the activity. No installation needs to be removed.

<a id="s10"></a>

# Getting started    /    Optional live route

## Run the Models Yourself

Use this route to compute new results, inspect the program or run tests. The first setup requires 64-bit Python 3.12 and an internet connection for packages. For a classroom with no Internet, use the replay or the wheel instructions in docs/installation.md.

### Windows

In File Explorer open the extracted folder containing start.py and lab.py. Click the address bar, type powershell and press Enter. In the new window type each line below and press Enter. Wait for the prompt to return after each of the first two commands.

```
python --version
python start.py --check
python start.py
```

The first line should report Python 3.12. If the Store opens, close it and try py -3.12 --version. If that works, replace python with py -3.12 on the other two lines. If neither works, install 64-bit Python 3.12 from python.org or use the offline page. Leave system security settings unchanged.

The second command prepares .venv and checks the packages. Look for ready set to true. The third opens the live workbench. Leave that window running. If no tab opens, copy the complete address beginning with http://127.0.0.1 from the terminal into your browser. Press Ctrl+C in the terminal when finished.

### macOS or Linux

Open Terminal. Type cd followed by a space, drag the extracted course folder into the window and press Enter. Run python3.12 --version, then python3.12 start.py. Use .venv/bin/python for later commands. The tested build used Windows.

### Check a result outside the browser

After stopping the server, run these lines in the Windows window. The first displays a record and writes work/01-3.json. The second should report one passing test. If Python cannot open lab.py, check the folder. If an import fails, repeat setup and check the interpreter path.

```
.\.venv\Scripts\python.exe lab.py run --lab 01 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 01
```

<a id="s11"></a>

# Getting started    /    Reading records

## How to Read an Investigation

Each lab asks you to predict a result, operate two settings and explain the evidence. Use the next page of that lab to check the trace. The third page takes you through the program and an additional setting. A chapter closes with the design questions and worked answers.

### Three numbers that look alike

Lab 01 names the experiment. The setting x selects a rule to test. The first trace column identifies an input, moment or location within that experiment. Changing the record slider moves a cursor. Changing x and pressing Run experiment selects another result. Play trace animates the records in order and says nothing about real speed.

Read across a record to connect cause and effect. Read down one column to follow a signal. Each strip has its own vertical scale. A high point on one strip need not exceed a low point on another. Horizontal spacing shows record order even when successive addresses are unequally spaced. A step between cases has no physical duration.

### Keep a useful notebook

Before running, write the lab, setting, expected result and a row that would disprove it. Save a CSV, a file of values separated by commas, for each setting. JSON includes the settings, column names, numbered rows and extra details. SVG saves a scalable picture. Browser downloads normally appear in Downloads. Export notes before changing computers or clearing browser storage.

For example, a short entry might read as follows. I expected case 3 to be refused. At mask 3 the required value was 0 but accepted was 1. At mask 7 both were 0. Case 7 still succeeded. This supports adding the service check under the supplied role assumption.

### When the answer seems different

Check the result heading for the last setting actually run. Check the lab number, scenario and column labels. A zero can mean no fault, a refused request or a valid low level. Use the named quantity. If a graph is crowded, use Raw observations or the JSON. Keep a copy of any unexplained discrepancy.

<a id="s12"></a>

# Getting started    /    Source guide

## How to Read the Python Examples

No typing is required to follow the code pages. Each shows the function used by the model. A function is a named set of instructions. Its input x is the control you selected. Its output is a record containing the column names, rows, summary and sometimes extra details. Supporting functions live in models.py.

### Read from top to bottom

The word def begins a definition. Lines indented beneath it belong to that function. A line beginning with a hash is a note. The equals sign assigns a value to a name. Two equals signs ask whether two values agree. An exclamation mark followed by an equals sign tests for inequality.

A for loop repeats work. range(3) supplies 0, 1 and 2. The upper endpoint is excluded. An if condition decides whether to perform the indented work. A list keeps values in order. The operation append adds one entry at the end. Square brackets select a position, starting at zero. Position -1 selects the last entry.

### Rehearse a tiny function

```python
def count_high(values):
    total = 0
    for value in values:
        if value == 1:
            total = total + 1
    return total
```

Use the values 1, 0 and 1. Write the running total after each turn. It becomes one, stays one, then becomes two. The return line gives that answer back to the caller. A sum of flags makes the same calculation when each flag is zero or one.

### Keep a symbol key beside you

An ampersand compares bits with AND. A vertical bar applies OR and a caret applies XOR. A tilde complements the bits. Two less-than signs shift left and two greater-than signs shift right. A percent sign gives a remainder. Two slashes mean floor division. Two asterisks raise a number to a power.

Look for the return line in a lab. In trace, the first argument names the columns, the second supplies the rows and the third gives the headline value. Work backward from the third argument whenever the graph seems surprising.

<a id="s13"></a>

# Chapter 01

## Who may change a setting?

### Before you start

No electronics background is needed. A bit is a yes or no answer written as 1 or 0. A mask specifies which answers a rule requires.

### Learning objectives

Distinguish an allowed value from an authorized change. Show how one missing condition affects a decision and how a reset can alter the evidence for it.

Use Table 1 to compare four requests when the service check is absent.

Table 1. Lab 01 at x = 3. Who changed the alarm threshold?

| case | service | valid | idle | required | accepted | unsafe writes |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 | 0 | 1 | 1 |
| 5 | 1 | 0 | 1 | 0 | 0 | 0 |
| 7 | 1 | 1 | 1 | 1 | 1 | 0 |

The columns service, valid and idle describe the request. Required gives the decision the policy demands. Accepted gives the decision the device made. Cases 3 and 7 agree in every input except service. The device accepts both, although the policy authorizes only the second.

### Decide from the evidence

A test checks only that the setting ends at 4 degrees Celsius. Can this test identify the person who changed it? Design a test that would detect an unauthorized write even if the value stayed at 8.

### Worked answer

Start at 8 and request 8 as a visitor. Expect refusal. Record the write signal in addition to the contents. Repeat as an authorized technician. With a valid request and an idle device the two signals should be 0 and 1, although both stored values are 8. The final number alone cannot separate the cases.

[Design problem. Which checks did the designer leave out?](#s24)

[Lab 01. Who changed the alarm threshold?](#s16)

[Lab 02. Permission after reset](#s19)

<a id="s14"></a>

# Chapter 01    /    Principles

## Permission, validity and state

The temperature logger has an alarm threshold of 8 degrees Celsius. In one test a technician requests 4 degrees. In a second test with the same initial setting, a visitor asks for 4 degrees. The two messages contain exactly the same number. The device needs one more piece of information to decide what to do.

### Follow the write

Start with the effect you care about. The logger stores a threshold in a settings register, a small piece of storage with a specific job. Firmware is the program that reads requests and decides when to write that register. Hardware includes the register, the wires that carry the new value and the logic that enables the write. A correct check in one program helps only if every path to the register respects it.

Draw a line between the request and the device that accepts it. This is a trust boundary. The number may cross that line as data. A claim of authority needs independent evidence. For this chapter a service switch provides that evidence. Later we will ask what happens to the switch state after a reset.

### Three different promises

Confidentiality concerns who can read stored measurements. Integrity concerns who can change the threshold and whether changes are detectable. Availability concerns whether the alarm still works when a request fails. Refusing every write would protect one narrow property while making maintenance impossible.

A threat model names the asset, the person or event that might affect it, the available paths and the assumptions behind a control. A visitor with a message interface and a technician holding a disconnected board have different opportunities. Our visitor can request a value. Only the model supplies the role bit. No physical access is assumed.

### Work through a request

Read 011 from left to right. The visitor lacks service authority, the proposed number is in range and the device is idle. If the program checks only the last two conditions it accepts this request. Now read 111. A repair must still accept this second request. This pair is a more useful test than a hundred copies of a valid service message.

### Try it on paper

At the bench, try masks 7, 3, 5 and 6 in that order. The first demands every check. Each subsequent mask omits exactly one. Write down the input that becomes unsafe and identify which condition it lacks.

### Review

A student proposes adding a second range check. Which test should you show them?

For the distinction between protecting firmware, detecting a change and recovering from it, see [[1]](#s377). The three flags here are a classroom policy.

<a id="s15"></a>

# Chapter 01    /    Worked tutorial

## Turn a complaint into a test

Imagine the service desk receives two photographs. The first shows a setting of 8 degrees Celsius and the second shows 4. Can you tell whether anything went wrong? A technician could have made an approved change. You need a record of the request, the conditions when it arrived and the result.

### Write a rule that someone else can test

Divide a sheet into three columns headed Before, Request and After. Under Before write 8 and idle. Under Request write visitor and 4. Now cover the After column. Decide what a well-designed logger should do, then write 8 there. This expected result is sometimes called an oracle. Write it independently of the program you plan to check.

A bit is a symbol with two possible values. Here 1 means yes and 0 means no. Put the answers to three questions in order. Does the sender have service authority? Is the number allowed? Is the device idle? The visitor in this example gives 0, 1, 1. Keeping the zero on the left preserves the position of the answer.

### Change one fact at a time

Make a second line for a technician asking for 4 under the same conditions. Only the first answer changes. If both requests succeed, the system has failed to distinguish the two people. If both fail, the technician cannot do the job. Recording the new value alone also misses a write of 8 over 8. Observe the permission to write as well as the contents.

### Put time back into the story

Suppose a technician finishes a repair and the power returns with the old permission still set. A correct rule applied to an out-of-date fact can still authorize the visitor. Lab 01 checks the rule for every input. Lab 02 asks how long the input can remain wrong. Keep those two diagnoses separate in your notebook.

### At the bench

[Lab 01. Who changed the alarm threshold?](#s16)    4

[Lab 02. Permission after reset](#s19)    7

<a id="s16"></a>

<a id="lesson-01"></a>

# Lab 01    /    Finite enumeration

## Who changed the alarm threshold?

A visitor requests a change from 8 to 4 degrees while the logger is idle. The value is in range. Should the setting change?

### Predict before opening the trace

Which two people could submit the same value but deserve different decisions?

Read the mask from left to right as service role, valid value and idle device. A set bit requires that condition. Compare case 3 with case 7 before counting all disagreements.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 01 and Lab 01. Read the control labeled Guard mask.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Keep Valid and Idle selected. Leave Service clear. Locate case 3, then case 7. Copy required and accepted for each. In the details find threshold after case 3.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Confirm that Service is now selected. Return the cursor to case 3. Recheck both cases. Count rows with a 1 in unsafe writes.

4. Save the second CSV. Which guard explains the changed value in case 3?

### If the result looks wrong

If the visitor still succeeds, check the result heading. Moving the slider alone leaves the last run on screen. A selected guard means the device demands that fact.

### Try a third setting, x = 6

Keep Service and Valid but drop Idle. Which extra case passes?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 6 and record the value labeled Unsafe writes before checking the worked example.

<a id="s17"></a>

# Lab 01    /    Evidence

## Read the trace for Lab 01

Figure 1 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled unsafe writes. Each strip has its own scale. The heading compares the two summaries.

![Figure 1](../figures/01.svg)

Figure 1. Who changed the alarm threshold? Finite enumeration. The traces show x = 3.

### Check two records

At x = 3, record 4 of 8 gives case = 3, service = 0, valid = 1, idle = 1, required = 0, accepted = 1, unsafe writes = 1.

At x = 7, record 4 of 8 gives case = 3, service = 0, valid = 1, idle = 1, required = 0, accepted = 0, unsafe writes = 0.

The first differing row has case = 3. Read across from the left. The first field to change is accepted, from 1 to 0.

### Account for the result

With two conditions required, service can take either value. The accepted set is 3 and 7. Remove the one authorized case from that pair and one excess grant remains. With all three required, only 7 survives.

At x = 3, the result for unsafe writes was 1. At x = 7, it was 0. The visitor is the only extra writer when the role check is missing. The idle and range checks still operate.

The role bit is supplied by the model. A real product must establish who sent it.

<a id="s18"></a>

# Lab 01    /    Implementation

## How Lab 01 works

The product loop lists all eight requests. The expression service or not x & 4 passes when service is present or the guard is omitted. The other two tests use weights two and one. Only requests meeting all enabled tests are accepted.

```python
def lab01(x):
    """Read, validate and commit are separate decisions. A missing guard is always true."""
    rows = []
    for service, valid, idle in product(range(2), repeat=3):
        required = service and valid and idle
        allowed = (service or not x & 4) and (valid or not x & 2) and (
            idle or not x & 1)
        rows.append([4*service+2*valid+idle, service, valid, idle, required, int(
            allowed), int(allowed != required)])
    return trace("case|service|valid|idle|required|accepted|unsafe writes", rows,
                 sum(r[-1] for r in rows), guards=f"{x:03b}", threshold_before=8,
                 threshold_after_case_3=4 if rows[3][-2] else 8)
```

### Check every setting

Each pair gives the setting followed by the result for unsafe writes. Check both rows against Compare all eight settings.

```
0 -> 7   1 -> 3   2 -> 3   3 -> 1
4 -> 3   5 -> 1   6 -> 1   7 -> 0
```

### Your third setting

At x = 6, Unsafe writes = 1. Case 6 is 110. Its last bit is zero. Only the busy request from an authorized sender with a valid value slips through.

### Extend the investigation

Replace the service omission with a missing range check. Predict the new witness before running x = 5.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/01-3.json. The second compares the model against the recorded sweep. See labs/01.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 01 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 01
```

<a id="s19"></a>

<a id="lesson-02"></a>

# Lab 02    /    Behavioral simulation

## Permission after reset

A service session ends when power returns. Find how long an old grant survives in a defective latch.

### Predict before opening the trace

Will a reset clear a stored permission on the reset tick or one tick later?

Start both latches at one. Reset arrives at tick x plus one. Count every following tick where the sticky and cleared outputs differ, including the reset tick.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 01 and Lab 02. Read the control labeled Reset offset.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Find the single 1 in reset. Read sticky and cleared on the row above it and on the reset row itself. Underline the first 1 in stale grant.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Move the reset later. Count marked rows through tick 9, including both endpoints. Compare the length of the marked region with the lifetime of the permission.

4. Save the second CSV. What if a second reset arrives without a new login?

### If the result looks wrong

A shorter marked region can look like a repair. Check sticky at tick 9 in both runs. The recording simply ends sooner relative to reset.

### Try a third setting, x = 7

Use the latest reset. Is the stale permission gone when the recording ends?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Stale ticks before checking the worked example.

<a id="s20"></a>

# Lab 02    /    Evidence

## Read the trace for Lab 02

Figure 2 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled stale grant. Each strip has its own scale. The heading compares the two summaries.

![Figure 2](../figures/02.svg)

Figure 2. Permission after reset. Behavioral simulation. The traces show x = 1.

### Check two records

At x = 1, record 3 of 10 gives tick = 2, reset = 1, sticky = 1, cleared = 0, stale grant = 1.

At x = 6, record 3 of 10 gives tick = 2, reset = 0, sticky = 1, cleared = 1, stale grant = 0.

The first differing row has tick = 2. Read across from the left. The first field to change is reset, from 1 to 0.

### Account for the result

The first reset occurs at tick 2. Mark ticks 2 through 9 for eight stale ticks. Reset at tick 7 leaves ticks 7, 8 and 9, a total of three. The five-tick reduction comes entirely from the observation window.

At x = 1, the result for stale ticks was 8. At x = 6, it was 3. An earlier reset leaves the sticky permission active for more of the observation window.

The clock is ideal and reset arrives exactly on an edge.

<a id="s21"></a>

# Lab 02    /    Implementation

## How Lab 02 works

Both variables become one at tick 0. Only good is assigned zero on reset. Subtraction is valid here because bad never falls below good. The summary adds the resulting flags.

```python
def lab02(x):
    """Reset clears a service permit. Compare sticky and cleared state."""
    bad = good = 0
    rows = []
    for tick in range(10):
        reset = tick == x+1
        if tick == 0:
            bad = good = 1
        if reset:
            good = 0
        rows.append([tick,int(reset),bad,good,bad-good])
    return trace("tick|reset|sticky|cleared|stale grant",rows,sum(r[
            -1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for stale ticks. Check both rows against Compare all eight settings.

```
0 -> 9   1 -> 8   2 -> 7   3 -> 6
4 -> 5   5 -> 4   6 -> 3   7 -> 2
```

### Your third setting

At x = 7, Stale ticks = 2. Reset occurs at tick 8. Ticks 8 and 9 both show a stale grant. The trace supplies no later clearing event.

### Extend the investigation

Move the reset one tick later. How many rows change in the cleared register?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/02-1.json. The second compares the model against the recorded sweep. See labs/02.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 02 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 02
```

<a id="s22"></a>

# Chapter 01    /    Discussion

## Check your reasoning

### Lab 01. Who changed the alarm threshold?

Which guard explains the changed value in case 3?

The service check is missing from mask 3. Both other conditions hold. Requiring all three leaves only case 7 authorized.

Replace the service omission with a missing range check. Predict the new witness before running x = 5.

Case 5 has service authority and an idle device, but the value is invalid. Compare with case 7. The new failure is about data validity.

### Lab 02. Permission after reset

What if a second reset arrives without a new login?

Clearing an already clear latch changes nothing. A sticky latch remains unsafe. Drive reset from every state in a regression test.

Move the reset one tick later. How many rows change in the cleared register?

Only the former reset row changes. Count from the new reset through tick nine, including both endpoints.

### Chapter review

A student proposes adding a second range check. Which test should you show them?

Show 011. It passes the range test twice. Compare it with 111 to isolate the missing service decision.

### What to remember

A permission check needs both a trustworthy source of authority and a rule that actually uses it. Reset is part of the lifetime of that authority.

<a id="s23"></a>

# Chapter 01    /    Decision diagram

## Which condition prevents a write?

Use Diagram 1 to read the required policy in Lab 01. Start at the top, follow one answer at each diamond and stop at a rounded box. An idle device is available to accept a request. A valid value is within its allowed range.

![Diagram 1. Read the three flags. Service role? If no, refuse the visitor. If yes, continue. Valid and idle? If no, refuse the request. If yes, allow the change.](../figures/decision-1.svg)

Diagram 1. The required policy for one logger setting.

At case 3 the three flags are 0, 1 and 1. A visitor fails the first decision. Changing only the service flag gives case 7, which passes both decisions. The actual model evaluates the same conditions when the guard mask is 7. Mask 3 skips the first test.

### Test a different case

A service technician asks for a valid change while the logger is busy. Does granting the technician access suffice? Which case tests just this distinction against case 7?

### Check your reasoning

Case 6 has flags 1, 1 and 0. Follow Yes and then No. The request fails because the device is busy. Comparing cases 6 and 7 holds the role and value constant. Cases 3 and 7 isolate a different condition, the role.

<a id="s24"></a>

# Chapter 01    /    Design problem

## Which checks did the designer leave out?

A technician tests three requests. The logger accepts cases 3 and 7 and refuses case 1. She concludes that it checks both validity and idleness. Does her evidence actually identify the rule?

Write each case as three bits in the order service, valid, idle. Use only the family of rules available in Lab 01. A selected condition must be true. An unselected condition places no restriction on the request. Find every rule that fits, then choose one more request that separates them.

### Worked solution

Case 3 is 011. Since the request succeeded without service authority, the device cannot require service. Case 1 is 001. It differs from case 3 only in validity. Refusal therefore tells us that the validity check is present.

All three requests have idle equal to one. An idle check would succeed every time, and its absence would produce exactly the same observations. Both mask 2, which requires validity alone, and mask 3, which also requires idle, fit.

### One informative request

Use case 2, or 010. Its value is valid and the device is busy. Mask 2 accepts and mask 3 refuses. Run both settings and read the accepted column. Another trial of case 7 would leave the uncertainty intact.

### What remains unknown

Identifying the implemented rule does not make it acceptable. Both candidates allow a visitor to change a setting. Test the intended mask 7 on cases 2, 3 and 7. Only the last should succeed. The exercise assumes that each supplied bit accurately represents its condition.

### Records for this problem

[Lab 01. Who changed the alarm threshold?](#s16)    4

<a id="s25"></a>

# Chapter 02

## Build a decision from bits

### Before you start

Read three bits in a fixed order as in Chapter 1. A wire carries a signal. In the models, low and high levels stand for 0 and 1. A clock edge is a chosen instant of change.

### Learning objectives

Compute an addition with a carry, distinguish a selector from a storage element and predict which event makes a counter wrap.

Use Table 2 to locate the first change stored by a register.

Table 2. Lab 04 at x = 3. One clock late.

| edge | A | B | select | D | Q before edge |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 1 | 0 | 0 |
| 2 | 0 | 1 | 0 | 0 | 0 |
| 3 | 1 | 1 | 1 | 1 | 0 |
| 4 | 0 | 0 | 1 | 0 | 1 |
| 5 | 1 | 0 | 0 | 1 | 0 |

Select chooses input A for 0 and B for 1. D is the chosen input. Q is the saved value just before the edge. At edge 3 the selected input is 1 and the old value is 0. At edge 4 the old value is now 1, even though D has fallen to 0.

### Decide from the evidence

A classmate counts only rows where Q changes from the previous row. Can this method count every capture that changes storage? Try a record ending at edge 3.

### Worked answer

Through edge 3 the visible Q values are all zero. The change caused by edge 3 would appear in the next row. Compare D with Q in each row instead. At edge 3 they differ, so this shortened record contains one change. A final state recorded after the edge would also resolve the ambiguity.

[Design problem. A counter that went backward](#s39)

[Lab 03. A carry that changes the alarm](#s29)

[Lab 04. One clock late](#s32)

[Lab 05. When a counter looks new](#s35)

<a id="s26"></a>

# Chapter 02    /    Principles

## Logic gates and stored bits

The permission code 011 looks like a small number. It is also three answers to three different questions. Mixing these interpretations explains many mistakes in embedded programs.

### Add or combine

Binary place values double from right to left. The rightmost bit contributes one, the next two, and the next four. Binary 101 therefore represents five. An unsigned three-bit register has eight possible patterns and can represent zero through seven.

AND produces a one when both inputs are one. OR accepts either or both. Exclusive OR, written XOR, accepts exactly one. NOT reverses a bit. A half adder uses XOR for the low sum and AND for the carry. Adding one and one gives a low zero and a carry of one. Each higher position must add two input bits and the carry from its neighbor. A full adder handles those three inputs. Two half adders can do this by adding the incoming carry to the first low sum and combining the two carry outputs with OR.

### Where time enters

Combinational logic responds to present inputs. A multiplexer uses a select signal to choose one of several inputs. A D flip-flop samples its input D at a clock edge and holds that value at Q. A group of flip-flops can hold a word. Feed the incremented word back to the input and you have a counter.

A finite-state machine stores a state and uses that state together with current inputs to choose what comes next. When drawing a trace, write the old state first. Then calculate the next state. Reading both from the same column can make a correct design look a cycle late.

### Work with seven

Increment 111. Each bit becomes zero and passes a carry upward. A wrapping counter stores 000. A saturating counter stays at 111. Ask whether the user needs elapsed events, a limit indication or both before choosing the circuit.

### Review

Why might a full counter need an extra flag?

Build gates with a hardware description language and simulator in [[2]](#s377).

<a id="s27"></a>

# Chapter 02    /    Worked tutorial

## Read a word one column at a time

Write 4, 2 and 1 across the top of three squares. To represent six, take four, take two and skip one. Put a mark in each square you used. Reading a mark as 1 and a blank as 0 gives 110. For zero leave all three squares empty and write 000. The width of a word tells you how many places are available.

### Make the difference between gates visible

Place 110 above 011. Circle a column only if both marks are present. The result is 010. Next use a fresh copy and circle any occupied column. You get 111. Finally cancel any pair of marks in the same column. The marks left are 101. These are the results of AND, OR and XOR in that order.

For addition do something different with a pair. Exchange two units of one weight for a single unit of the next weight. The middle pair makes another four. Two fours make an eight, which lies outside the three squares. Six plus three gives a stored 001 with a carry of one. Check the full value by adding the eight back to the low word.

### Separate a choice from a memory

Draw two boxes with a pencil line between them. The first chooses input A or B. The second stores that choice when a clock edge occurs. Imagine A is 1, B is 0 and the old stored value is 0. Select A. The wire now carries 1 while storage still holds 0. Immediately after the edge storage holds 1. If the trace is labeled before edge, you see that new value on the next line.

Now connect the stored value to an incrementer. A carry can be discarded, saved as a flag or used to hold the count at its limit. The right choice depends on what the operator must know after the count reaches seven.

### At the bench

[Lab 03. A carry that changes the alarm](#s29)    17

[Lab 04. One clock late](#s32)    20

[Lab 05. When a counter looks new](#s35)    23

<a id="s28"></a>

# Chapter 02    /    Calculations

## Work through the numbers

Use Equation (2.1) to calculate the unsigned place value,

    V = 4a + 2b + c     (2.1)

where V is the value of a three-bit word. The bits a, b and c, from high to low, each take zero or one. The coefficients are their binary weights. For 101 the value is five.

### A word with two jobs

A service message contains 101. Treat the same pattern first as a quantity and then as three permissions. In the first interpretation the word means five. In the second, the sender has service authority and the logger is idle. The value is outside the approved range.

The engineer who wrote the test checked that the word was greater than zero. Would the test detect this failure? List every pattern it permits, then compare that list with the required all-one pattern.

Every word from one through seven passes the numerical check. Only seven satisfies all three conditions. The six extra grants show why a numerical comparison is a poor substitute for independent checks. Verify the list by writing each number with exactly three binary digits.

### Check your units

The bits carry no unit by themselves. A stored 101 can mean a count of five or three independent answers. Attach a field definition before converting it into a measurement.

<a id="s29"></a>

<a id="lesson-03"></a>

# Lab 03    /    Finite enumeration

## A carry that changes the alarm

A three-bit event total sometimes gets smaller after a new event. Find the first addition that causes it.

### Predict before opening the trace

Where does the first eight go if the result has only three places?

Sweep operand B through all eight values. Check each gate a bit at a time. Split the sum into a three-bit word and a carry by dividing by eight.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 02 and Lab 03. Read the control labeled Operand A.

2. Set x to 2 and choose Run experiment. Expand Raw observations. Write B values 0 through 7 down a page. Add two to each. At the first total of eight, circle sum low and carry. Rebuild that total by adding eight times the carry to the low value.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Start with seven instead. Find the last row with no carry. Compare XOR and sum low at B equal to one, then count all rows with carry.

4. Save the second CSV. Can XOR replace an adder?

### If the result looks wrong

A carry of one is a weight of eight here. Adding one directly to the low result gives the wrong total.

### Try a third setting, x = 4

Try four as the first operand. For which values of B does the carry occur?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 4 and record the value labeled Carries before checking the worked example.

<a id="s30"></a>

# Lab 03    /    Evidence

## Read the trace for Lab 03

Figure 3 shows the first setting. The bottom axis is labeled operand B. Follow the last strip, labeled carry. Each strip has its own scale. The heading compares the two summaries.

![Figure 3](../figures/03.svg)

Figure 3. A carry that changes the alarm. Finite enumeration. The traces show x = 2.

### Check two records

At x = 2, record 7 of 8 gives operand B = 6, AND = 2, OR = 6, XOR = 4, sum low = 0, carry = 1.

At x = 7, record 2 of 8 gives operand B = 1, AND = 1, OR = 7, XOR = 6, sum low = 0, carry = 1.

The first differing row has operand B = 0. Read across from the left. The first field to change is OR, from 2 to 7.

### Account for the result

For A equal to two, B must reach six to make eight. Only six and seven do so. For A equal to seven, any nonzero B suffices. That gives two carries in the first table and seven in the second.

At x = 2, the result for carries was 2. At x = 7, it was 7. Increasing the first operand lowers the smallest second operand that produces a carry.

No propagation delay is modeled.

<a id="s31"></a>

# Lab 03    /    Implementation

## How Lab 03 works

The ampersand keeps the low three positions when the mask is seven. The right shift by three discards those positions. The largest total is fourteen, so at most one carry remains.

```python
def lab03(x):
    rows = []
    for b in range(8):
        total = x+b
        rows.append([b,x & b,x | b,x ^ b,total & 7,total >> 3])
    return trace("operand B|AND|OR|XOR|sum low|carry",rows,sum(r[
            -1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for carries. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 2   3 -> 3
4 -> 4   5 -> 5   6 -> 6   7 -> 7
```

### Your third setting

At x = 4, Carries = 4. B from four through seven produces totals from eight through eleven. The four low results are zero through three.

### Extend the investigation

Design an input that separates XOR from addition without overflowing a three-bit sum.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/03-2.json. The second compares the model against the recorded sweep. See labs/03.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 03 --x 2
.\.venv\Scripts\python.exe lab.py test --lab 03
```

<a id="s32"></a>

<a id="lesson-04"></a>

# Lab 04    /    Behavioral simulation

## One clock late

A probe on the input of a flip-flop disagrees with a probe on the output. Decide whether the register failed.

### Predict before opening the trace

Can two probes disagree immediately before a correct capture?

Read successive low bits of x, repeating after three. Select A for zero and B for one. Write the selected D value beside the next row of Q.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 02 and Lab 04. Read the control labeled Selection pattern.

2. Set x to 0 and choose Run experiment. Expand Raw observations. At edge 1, copy A and D. Carry D forward with a pencil arrow to Q before edge 2. Repeat for edges 2 and 3. Mark every row where D differs from the old Q.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Read the three low bits of 3 from the right. Follow select through two repetitions of 1, 1, 0. Repeat your arrows using B when selected.

4. Save the second CSV. Which row shows the initial cleared register?

### If the result looks wrong

If every transition seems late, move the end of each arrow down one row. The last capture is counted even though the next Q is outside the picture.

### Try a third setting, x = 7

Which input is captured when all three selector bits are set? Locate the first high Q.

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Register changes before checking the worked example.

<a id="s33"></a>

# Lab 04    /    Evidence

## Read the trace for Lab 04

Figure 4 shows the first setting. The bottom axis is labeled edge. Follow the last strip, labeled Q before edge. Each strip has its own scale. The heading compares the two summaries.

![Figure 4](../figures/04.svg)

Figure 4. One clock late. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 3 of 8 gives edge = 2, A = 0, B = 1, select = 0, D = 0, Q before edge = 1.

At x = 3, record 3 of 8 gives edge = 2, A = 0, B = 1, select = 0, D = 0, Q before edge = 0.

The first differing row has edge = 0. Read across from the left. The first field to change is select, from 0 to 1.

### Account for the result

For selector zero the chosen values alternate 0 and 1. An initial zero followed by seven changes gives seven. With selector three, D runs 0, 0, 0, 1, 0, 1, 1, 1. The changes at edges 3, 4 and 5 give three.

At x = 0, the result for register changes was 7. At x = 3, it was 3. Changing the selector changes which data transitions the flip-flop sees. Compare consecutive D values, starting with Q cleared.

No setup or hold violation occurs in this model.

<a id="s34"></a>

# Lab 04    /    Implementation

## How Lab 04 works

The tuple is saved before q is assigned d. Taking t modulo three repeats the selector index. The count compares positions four and five in each saved row, beginning at position zero.

```python
def lab04(x):
    q = 0
    rows = []
    for t in range(8):
        a,b,sel = t & 1,(t>>1)&1,(x>>(t%3))&1
        d = b if sel else a
        rows.append([t,a,b,sel,d,q])
        q = d
    return trace("edge|A|B|select|D|Q before edge",rows,sum(r[4] != r[
            5] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for register changes. Check both rows against Compare all eight settings.

```
0 -> 7   1 -> 5   2 -> 5   3 -> 3
4 -> 3   5 -> 3   6 -> 3   7 -> 3
```

### Your third setting

At x = 7, Register changes = 3. Every edge selects B. B first rises at edge 2. The first high Q before an edge occurs at edge 3.

### Extend the investigation

Hold the select input high and reconstruct all eight Q values before the edge.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/04-0.json. The second compares the model against the recorded sweep. See labs/04.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 04 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 04
```

<a id="s35"></a>

<a id="lesson-05"></a>

# Lab 05    /    Behavioral simulation

## When a counter looks new

A maintenance counter reads zero after a busy interval. Compare two ways to handle the eighth event.

### Predict before opening the trace

Could an apparently new counter already have completed a full cycle?

Follow both counts until one reaches zero again. In the wrapping path keep the remainder after division by eight. Clamp the other path to seven.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 02 and Lab 05. Read the control labeled Initial count.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Treat tick 0 as a photograph of the initial state. Move until wrapping first returns to zero. Record the preceding value, the new value and overflow seen.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Start at the largest count. Compare the two columns after one event. Continue to tick 9 to see whether another wrap changes the overflow indication.

4. Save the second CSV. Does saturation preserve the total?

### If the result looks wrong

Count elapsed increments, excluding the initial photograph. Overflow seen remains high after the first crossing, so its sum cannot count wraps.

### Try a third setting, x = 0

Start from zero. What does the display tell you at tick 9?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled Ticks to wrap before checking the worked example.

<a id="s36"></a>

# Lab 05    /    Evidence

## Read the trace for Lab 05

Figure 5 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled overflow seen. Each strip has its own scale. The heading compares the two summaries.

![Figure 5](../figures/05.svg)

Figure 5. When a counter looks new. Behavioral simulation. The traces show x = 1.

### Check two records

At x = 1, record 8 of 10 gives tick = 7, wrapping = 0, saturating = 7, overflow seen = 1.

At x = 7, record 2 of 10 gives tick = 1, wrapping = 0, saturating = 7, overflow seen = 1.

The first differing row has tick = 0. Read across from the left. The first field to change is wrapping, from 1 to 7.

### Account for the result

The first wrap requires a total of eight. Starting at one leaves seven increments. Starting at seven leaves one. The observation that the saturating register stays at seven cannot distinguish those histories by itself.

At x = 1, the result for ticks to wrap was 7. At x = 7, it was 1. The initial count uses part of the available range before the first event arrives.

The model never clears the counter for maintenance.

<a id="s37"></a>

# Lab 05    /    Implementation

## How Lab 05 works

The percent operator gives the remainder after division by eight. The minimum operation caps the other result at seven. Subtracting the start from eight predicts the first crossing.

```python
def lab05(x):
    rows = [(t,(x+t)%8,min(x+t,7),int(x+t>=8)) for t in range(10)]
    return trace("tick|wrapping|saturating|overflow seen",rows,8-x)
```

### Check every setting

Each pair gives the setting followed by the result for ticks to wrap. Check both rows against Compare all eight settings.

```
0 -> 8   1 -> 7   2 -> 6   3 -> 5
4 -> 4   5 -> 3   6 -> 2   7 -> 1
```

### Your third setting

At x = 0, Ticks to wrap = 8. The wrapping count is one, the saturating count is seven and overflow has been seen. One alone also occurs at tick 1.

### Extend the investigation

Predict the first wrap for a four-bit counter starting at six and justify the threshold.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/05-1.json. The second compares the model against the recorded sweep. See labs/05.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 05 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 05
```

<a id="s38"></a>

# Chapter 02    /    Discussion

## Check your reasoning

### Lab 03. A carry that changes the alarm

Can XOR replace an adder?

For the full sum, only when no position produces a carry. For two plus two the XOR is zero while the sum is four. Route the carry to an overflow flag.

Design an input that separates XOR from addition without overflowing a three-bit sum.

Use A = 1 and B = 1. XOR gives zero and addition gives two. The carry is internal to the word.

### Lab 04. One clock late

Which row shows the initial cleared register?

The first Q is zero by initialization. Later rows check capture. The last D would need another row to be visible at Q.

Hold the select input high and reconstruct all eight Q values before the edge.

B follows 0, 0, 1, 1, 0, 0, 1, 1. Delaying one sample gives 0, 0, 0, 1, 1, 0, 0, 1.

### Lab 05. When a counter looks new

Does saturation preserve the total?

It preserves evidence that the limit was reached but loses the number of extra events. Record a wider total if exact counts matter.

Predict the first wrap for a four-bit counter starting at six and justify the threshold.

Six plus ten reaches sixteen. The low four bits return to zero on event ten.

### Chapter review

Why might a full counter need an extra flag?

The value seven cannot distinguish exactly seven events from a longer history after saturation. A separate overflow flag can record that distinction.

### What to remember

A combinational output depends on current inputs. A register adds memory. State which side of the clock edge a stored value describes.

<a id="s39"></a>

# Chapter 02    /    Design problem

## A counter that went backward

A three-bit counter reads 6 before an inspection and 1 afterward. Each event adds one. A separate clock limits the number of events between inspections to ten. There was no reset. How many events occurred? Would the same argument work if the clock allowed eleven?

### Worked solution

List the displayed values after each event. Starting at 6, the counter visits 7, then 0, then 1. The first possible answer is three. The next visit to 1 requires a complete turn through eight further values, so it would take eleven events. The ten-event limit rules that out.

At a limit of eleven, both histories fit. Reading the last value again gives no information about which history occurred. A single flag saying that a wrap occurred is also insufficient. Both histories cross zero at least once.

### Choose a representation

Check Lab 05 at x = 6. After three ticks the wrapping column reads 1. The saturating column reads 7 and stays there. Saturation is useful for a question such as whether a limit has ever been reached. It cannot tell you exactly how many events followed.

### Design a guarantee

For a guarantee that works at every starting value, arrange inspections so that at most seven events can occur between them. The eight possible counts, zero through seven, end at eight different readings. Allow eight and the initial reading could mean either no events or a full turn. This guarantee also depends on detecting resets between inspections.

### Records for this problem

[Lab 05. When a counter looks new](#s35)    23

<a id="s40"></a>

# Chapter 03

## A processor reads the logger

### Before you start

Recall the stored bit in Chapter 2. Eight bits make a byte. An address names a location. A processor follows instructions, and an interrupt requests attention between ordinary operations.

### Learning objectives

Trace a register write, determine whether a stack frame fits and account for events when a single pending bit is shared.

Use Table 3 to account for three arrivals when service begins at tick 3.

Table 3. Lab 08 at x = 3. Three arrivals and one pending bit.

| tick | arrival | masked | served | pending | merged |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 | 1 | 0 |
| 2 | 0 | 1 | 0 | 1 | 0 |
| 3 | 1 | 0 | 1 | 0 | 1 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 6 | 1 | 0 | 1 | 0 | 0 |

Masked means that service is temporarily disabled. The first arrival sets pending. At tick 3 the second arrival finds pending already set. The model records a merge before it serves the request. Pending at the end of that tick is zero. The third arrival gets a separate service.

### Decide from the evidence

A counter at the handler reports two completions. The sensor reports three arrivals. Must the handler have failed? Reconstruct the missing event and propose a way to distinguish another possible cause.

### Worked answer

One completion covers arrivals at 1 and 3. Another covers the arrival at 6. Two completions plus one merge account for three arrivals. Without the merge flag, a request still waiting at the end could explain the same deficit. Record both merges and the ending pending bit.

[Design problem. How much waiting space is enough?](#s54)

[Lab 06. Three instructions and a stubborn zero](#s44)

[Lab 07. The last safe stack frame](#s47)

[Lab 08. Three arrivals and one pending bit](#s50)

<a id="s41"></a>

# Chapter 03    /    Principles

## Registers, memory and interrupts

A software instruction can read a temperature, change a register or start an output transfer. To follow it, distinguish the number used as an address from the value stored there.

### A small map

The central processing unit fetches an instruction at its program counter, decodes the operation and reads its operands. A register file holds short-lived values. A bus carries addresses, control and data between components. A memory map gives each accessible region a meaning.

The Cortex-M3 teaching image places its vector table at address zero. The QEMU board model maps random-access memory there [[21]](#s382). Its test mailbox starts at hexadecimal 0x20000000 in static memory. A normal store changes a word there. At a memory-mapped peripheral address the same kind of store might acknowledge an event. A read may also have side effects. Always identify the region first.

### Two starting points

The Cortex-M example takes an initial stack pointer and reset entry from its vector table. The RISC-V exercise starts with a program counter and a register file for the base 32-bit integer instruction set, RV32I. It decodes three addition instructions. Register x0 always reads zero. The model increments the program counter by four for these particular instructions.

An interrupt lets a processor respond to an event outside its ordinary sequence. The handler needs somewhere to preserve interrupted work. The stack is a last-in, first-out region used for saved state and local data. Its capacity has to include the deepest possible combination of normal calls and interrupts.

### Count before you reserve

Suppose four calls each need eight bytes. A 32-byte reserve is exactly full. An interrupt needing another eight bytes now matters even if the deepest routine runs only once a day.

### Review

Can more frequent polling recover two edges that became one pending bit?

Check the fixed zero register in [[3]](#s377). The Cortex-M3 board map belongs to a different processor model [[21]](#s382).

<a id="s42"></a>

# Chapter 03    /    Worked tutorial

## Keep addresses, names and values separate

A processor follows a list of instructions. An instruction names an operation and says where to find its inputs. For this exercise imagine a row of boxes named x0, x1, x2 and so on. A box name can stay the same while its contents change. The slider labeled x supplies a number. The label x1 identifies a particular box.

### Act out one instruction

Write three zeros under the first three box names. Write the program counter, abbreviated PC, in a separate column. At PC 0 copy the value in x0 onto scrap paper, add five and write the result to x1. This is the idea behind ADDI, add immediate. The immediate is a number included in the instruction itself. Advance the PC by four because this instruction occupies four bytes. A byte contains eight bits.

At PC 4 read x1, add three and put eight in x2. At PC 8 read x2 and add one. The destination is x0, whose value is fixed. Discard nine. A useful trace records the attempted destination even when the stored values do not change.

### What if work is interrupted?

A routine may ask another routine to do something before it can finish. Write each unfinished routine on a separate card and stack the newest on top. When the top routine finishes, the card below tells you whose work resumes. Each card costs storage. Count the cards present at the same instant, including any interrupt that can arrive then.

A pending bit answers a different question. It records whether any work is waiting. Imagine a doorbell lamp that stays lit until acknowledged. Ringing twice while it is lit cannot make the lamp more lit. If a logger must account for every sample, compare the arrival count with the service count and what remains pending.

### At the bench

[Lab 06. Three instructions and a stubborn zero](#s44)    32

[Lab 07. The last safe stack frame](#s47)    35

[Lab 08. Three arrivals and one pending bit](#s50)    38

<a id="s43"></a>

# Chapter 03    /    Calculations

## Work through the numbers

Use Equation (3.1) to calculate the remaining stack capacity,

    R = K - jBf     (3.1)

where R is remaining capacity in bytes, K is total capacity in bytes, j counts frames and Bf is bytes per frame. The product jBf assumes equal frame sizes. A negative result predicts excess demand.

### A call arrives at the worst time

Three normal calls consume eight bytes each. An interrupt needs twelve bytes of saved state. Work out the peak demand with and without the interrupt. Decide whether a reserve of 32 bytes still works.

A colleague suggests using the average interrupt rate in the calculation. Would an interrupt that arrives only once a minute change the amount of space needed at the deepest call?

The three calls consume 24 bytes and leave eight. The interrupt needs twelve. Peak demand is 36 bytes and the shortfall is four. Frequency affects how often this occurs. It does not reduce the capacity needed if the overlap is possible. A real estimate must include alignment and the actual saved registers.

### Check your units

For a 48-byte stack and five equal eight-byte frames, eight bytes remain. A twelve-byte interrupt frame would exceed this reserve by four bytes. Keep the sign of the result until you decide whether the request fits.

<a id="s44"></a>

<a id="lesson-06"></a>

# Lab 06    /    Behavioral simulation

## Three instructions and a stubborn zero

The logger loads an offset and adds three. An instruction then tries to change register zero.

### Predict before opening the trace

What value will be discarded by the last instruction?

Decode the destination from bits 11 through 7 and the source from bits 19 through 15. Add the immediate, advance the program counter by four bytes and skip writes to register zero.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 03 and Lab 06. Read the control labeled Immediate.

2. Set x to 0 and choose Run experiment. Expand Raw observations. At address zero copy rd, the destination, and rs1, the source. Use the immediate column to calculate the value written. Repeat at byte address 4 using the updated x1.

3. Save the first CSV. Select Compare x = 5 or set x to 5 and run again. Set the immediate to five. Trace the source register at address 8. Write its value plus one on paper, then inspect the destination and the stored x0.

4. Save the second CSV. Why does the third instruction leave x2 unchanged?

### If the result looks wrong

A 2 in rs1 names register x2. Look at the preceding row to obtain its contents. The slider value and a register number play different roles.

### Try a third setting, x = 7

Choose seven. Which registers change at the last address?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Final x2 before checking the worked example.

<a id="s45"></a>

# Lab 06    /    Evidence

## Read the trace for Lab 06

Figure 6 shows the first setting. The bottom axis is labeled PC (bytes). Follow the last strip, labeled x2. Each strip has its own scale. The heading compares the two summaries.

![Figure 6](../figures/06.svg)

Figure 6. Three instructions and a stubborn zero. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 2 of 3 gives PC (bytes) = 4, rd = 2, rs1 = 1, immediate = 3, x0 = 0, x1 = 0, x2 = 3.

At x = 5, record 2 of 3 gives PC (bytes) = 4, rd = 2, rs1 = 1, immediate = 3, x0 = 0, x1 = 5, x2 = 8.

The first differing row has PC (bytes) = 0. Read across from the left. The first field to change is immediate, from 0 to 5.

### Account for the result

With an immediate of zero, x1 receives zero and x2 receives three. With five, x1 receives five and x2 receives eight. The last instruction attempts to write four or nine to x0. Neither attempt changes x2.

At x = 0, the result for final x2 was 3. At x = 5, it was 8. Register x2 receives x1 plus three. The last destination discards the attempted result.

Only three nonnegative-immediate RV32I instructions are modeled.

<a id="s46"></a>

# Lab 06    /    Implementation

## How Lab 06 works

A shift moves the field of interest into the lowest positions. Masking with 31 retains five bits, enough to name 32 registers. The if rd condition skips storage for destination zero.

```python
def lab06(x):
    # Three RV32I ADDI words including an attempted write to x0.
    regs = [0]*32
    words = [x<<20 | 0x93, 0x00308113, 0x00110013]
    rows = []
    for pc, inst in enumerate(words):
        rd, rs, imm = (inst>>7)&31,(inst>>15)&31,inst>>20
        if rd:
            regs[rd] = (regs[rs]+imm)&0xffffffff
        rows.append([4*pc,rd,rs,imm,*regs[:3]])
    return trace("PC (bytes)|rd|rs1|immediate|x0|x1|x2",rows,regs[2],words=[
            f"{w:08x}" for w in words])
```

### Check every setting

Each pair gives the setting followed by the result for final x2. Check both rows against Compare all eight settings.

```
0 -> 3   1 -> 4   2 -> 5   3 -> 6
4 -> 7   5 -> 8   6 -> 9   7 -> 10
```

### Your third setting

At x = 7, Final x2 = 10. None. x1 holds seven, x2 holds ten and x0 reads zero even though the arithmetic result would be eleven.

### Extend the investigation

Replace the third destination with x3 on paper. What would x3 contain for x = 5?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/06-0.json. The second compares the model against the recorded sweep. See labs/06.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 06 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 06
```

<a id="s47"></a>

<a id="lesson-07"></a>

# Lab 07    /    Behavioral simulation

## The last safe stack frame

A reserve of 32 bytes must accommodate nested calls of eight bytes each. Decide which call to refuse.

### Predict before opening the trace

Is using the last available byte itself an overflow?

Request x plus one frames. Subtract eight from the starting pointer for each frame. Compare the requested pointer with zero before storing anything.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 03 and Lab 07. Read the control labeled Extra calls.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Start with 32 free bytes. Cross out eight for each new frame. At four frames inspect requested SP and free bytes together. SP means stack pointer.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Request one more call. Follow the signed pointer below zero and notice where the displayed free space stops decreasing. Count the rows beyond capacity.

4. Save the second CSV. Is a pointer of zero already an overflow?

### If the result looks wrong

The control counts extra calls beyond one. Depth zero describes the empty stack. Count frames in the first column instead of counting all displayed rows.

### Try a third setting, x = 5

Ask for six frames. How many must be refused if no interrupt reserve is needed?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Frames beyond limit before checking the worked example.

<a id="s48"></a>

# Lab 07    /    Evidence

## Read the trace for Lab 07

Figure 7 shows the first setting. The bottom axis is labeled frames. Follow the last strip, labeled would overflow. Each strip has its own scale. The heading compares the two summaries.

![Figure 7](../figures/07.svg)

Figure 7. The last safe stack frame. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 5 of 5 gives frames = 4, requested SP (bytes) = 0, free bytes = 0, would overflow = 0.

At x = 4, record 6 of 6 gives frames = 5, requested SP (bytes) = -8, free bytes = 0, would overflow = 1.

The common rows agree up to this point. The first unmatched frames is 5, present only at x = 4.

### Account for the result

One initial call plus three extra calls requires four frames. Four groups of eight bytes exactly consume 32 bytes. Adding a fourth extra call requires 40 bytes. Only the row at depth five lies beyond the limit.

At x = 3, the result for frames beyond limit was 0. At x = 4, it was 1. The fourth frame fits exactly. Crossing the boundary is different from reaching it.

Real frames depend on the calling convention, compiler and alignment.

<a id="s49"></a>

# Lab 07    /    Implementation

## How Lab 07 works

The loop includes the empty state and each requested depth. max clips the free-space display at zero. The comparison uses the unclipped pointer, preserving evidence of excess demand.

```python
def lab07(x):
    rows = []
    for depth in range(x+2):
        sp = 32-8*depth
        rows.append([depth,sp,max(0,sp),int(sp<0)])
    return trace("frames|requested SP (bytes)|free bytes|would overflow",rows,sum(
            r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for frames beyond limit. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 0   2 -> 0   3 -> 0
4 -> 1   5 -> 2   6 -> 3   7 -> 4
```

### Your third setting

At x = 5, Frames beyond limit = 2. The fifth and sixth would start eight and sixteen bytes below the permitted region. Four frames fit.

### Extend the investigation

Reserve one eight-byte interrupt frame before admitting normal calls.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/07-3.json. The second compares the model against the recorded sweep. See labs/07.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 07 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 07
```

<a id="s50"></a>

<a id="lesson-08"></a>

# Lab 08    /    Behavioral simulation

## Three arrivals and one pending bit

Three sensor events arrive while the processor sometimes masks interrupts. Find out whether every event is counted.

### Predict before opening the trace

Can servicing the pending bit on the very tick of an arrival be too late?

Mark ticks 1, 3 and 6. A new edge meets the old pending bit before service at each tick. Count edges that arrive while it is already set.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 03 and Lab 08. Read the control labeled Masked ticks.

2. Set x to 2 and choose Run experiment. Expand Raw observations. Draw a small square for pending. Put a mark in it at tick 1. At each tick process arrival before service. Erase the mark only after a service. Compare with the pending column.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Cover the served column until tick 6. Mark arrivals at 1, 3 and 6. Each time a mark already exists, tally one merge. Then allow the service.

4. Save the second CSV. Would a faster handler always repair the count?

### If the result looks wrong

The pending column is the state after service. A zero beside merged equal to one means the combined request was served on that tick.

### Try a third setting, x = 3

Unmask at tick 3. Reconcile the three arrivals with service and merges.

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Merged arrivals before checking the worked example.

<a id="s51"></a>

# Lab 08    /    Evidence

## Read the trace for Lab 08

Figure 8 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled merged. Each strip has its own scale. The heading compares the two summaries.

![Figure 8](../figures/08.svg)

Figure 8. Three arrivals and one pending bit. Behavioral simulation. The traces show x = 2.

### Check two records

At x = 2, record 4 of 12 gives tick = 3, arrival = 1, masked = 0, served = 1, pending = 0, merged = 0.

At x = 6, record 4 of 12 gives tick = 3, arrival = 1, masked = 1, served = 0, pending = 1, merged = 1.

The first differing row has tick = 2. Read across from the left. The first field to change is masked, from 0 to 1.

### Account for the result

With two masked ticks, service occurs at 2, 3 and 6. With six masked ticks, only tick 6 provides service. The arrivals at 3 and 6 each meet pending work. Three arrivals less one service leaves two merged events and no outstanding request.

At x = 2, the result for merged arrivals was 0. At x = 6, it was 2. Arrival precedes service in this model. An edge on the unmasking tick can merge with an earlier event.

Arrival order within a tick is fixed here.

<a id="s52"></a>

# Lab 08    /    Implementation

## How Lab 08 works

The expression for lost reads the previous pending value. The new pending value combines old and new work. Subtracting served clears it only after these decisions.

```python
def lab08(x):
    pending = 0
    rows = []
    for t in range(12):
        event = t in (1,3,6)
        lost = event and pending
        pending = int(event or pending)
        served = pending if t>=x else 0
        pending -= served
        rows.append([t,int(event),int(t<x),served,pending,int(lost)])
    return trace("tick|arrival|masked|served|pending|merged",rows,sum(r[
            -1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for merged arrivals. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 0   2 -> 0   3 -> 1
4 -> 1   5 -> 1   6 -> 2   7 -> 2
```

### Your third setting

At x = 3, Merged arrivals = 1. Tick 3 merges the first two events and serves their single flag. Tick 6 serves the third. Two services plus one merge account for all arrivals.

### Extend the investigation

Reverse the order of arrival and service at tick three when x = 3. What changes?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/08-2.json. The second compares the model against the recorded sweep. See labs/08.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 08 --x 2
.\.venv\Scripts\python.exe lab.py test --lab 08
```

<a id="s53"></a>

# Chapter 03    /    Discussion

## Check your reasoning

### Lab 06. Three instructions and a stubborn zero

Why does the third instruction leave x2 unchanged?

Its destination is x0. Reading x2 as a source cannot change it. Verify both columns on the last row.

Replace the third destination with x3 on paper. What would x3 contain for x = 5?

The second instruction leaves eight in x2. Adding one writes nine to x3. The zero register remains zero.

### Lab 07. The last safe stack frame

Is a pointer of zero already an overflow?

The fourth frame uses the last legal bytes. A further subtraction crosses the lower bound. Reserve space for interrupts separately.

Reserve one eight-byte interrupt frame before admitting normal calls.

Twenty-four bytes remain. Admit three ordinary frames and reserve the fourth for the interrupt handler.

### Lab 08. Three arrivals and one pending bit

Would a faster handler always repair the count?

A handler cannot separate edges already merged during masking. Use a bounded event counter or queue with an overflow signal.

Reverse the order of arrival and service at tick three when x = 3. What changes?

Servicing the old event first frees the pending bit. The arriving event can remain pending for tick four.

### Chapter review

Can more frequent polling recover two edges that became one pending bit?

Once the events have merged the bit holds no count. Preserve a count at arrival if every edge matters.

### What to remember

Storage capacity matters for information as well as bytes. A one-bit pending flag can preserve the existence of work while losing its multiplicity.

<a id="s54"></a>

# Chapter 03    /    Design problem

## How much waiting space is enough?

A sensor produces one event at ticks 1, 3 and 6. Service is disabled before tick 6. It can remove one event per tick beginning at tick 6. The design must preserve all three events. Decide whether a queue with space for two is sufficient.

Before calculating, state which operation takes place first when an arrival and service share a tick. Lab 08 records an arrival before service. Use that convention first.

### Worked solution

After ticks 1 and 3 there are one and two waiting events. Nothing leaves before tick 6. At the beginning of tick 6 a third place is needed. Service then removes one and leaves two. Ticks 7 and 8 empty the queue.

A record taken only at the end of each tick never shows more than two events. Sizing the queue from those records would lose an event at tick 6. With the stated ordering, three places are necessary and sufficient for this trace.

### Change the ordering

Suppose an old item can depart just before the new arrival at tick 6. Occupancy falls from two to one and returns to two. Two places now suffice. A real implementation would need to guarantee that ordering when full.

### Compare with the model

Lab 08 uses one pending bit. At x = 6 the arrivals at 3 and 6 both find it set. One service occurs and two arrivals merge. Replacing the bit with a count can preserve multiplicity. If each event carries a different reading, the design also needs somewhere to keep those readings.

### Records for this problem

[Lab 08. Three arrivals and one pending bit](#s50)    38

<a id="s55"></a>

# Chapter 04

## Read C alongside assembly

### Before you start

Use the binary weights of Chapter 2 and byte addresses of Chapter 3. In hexadecimal, each digit represents four bits. The prefix 0x marks this notation. C is the language of the example firmware.

### Learning objectives

Check a two-byte read, preserve neighboring register fields and relate a C assignment to a specific address and instruction sequence.

Use Table 4 to compare three ways to request channel 3 in a shared register.

Table 4. Lab 10 at x = 3. Change one field and keep the rest.

| bit | old | blind write | OR | masked write |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 |
| 2 | 1 | 0 | 1 | 0 |
| 4 | 1 | 0 | 1 | 1 |
| 7 | 1 | 0 | 1 | 1 |

The old register is 0xB4. Bits 0 to 2 select a channel. A blind write of 3 loses the high flag at bit 7. OR keeps that flag but also keeps bit 2. The masked write clears the channel field first, then inserts the new value.

### Decide from the evidence

Suppose an interrupt clears bit 7 after the main routine reads the old byte. What value does the routine write if it calculates from the old copy? What would the two changes together require?

### Worked answer

The old high field is 0xB0. Inserting 3 produces 0xB3. Removing the weight 128 as well gives 0x33. A stale write restores the flag. The mask protects adjacent fields only when the saved copy is current. Give one routine ownership of both changes or synchronize the update.

[Design problem. When two correct writes lose an update](#s66)

[Lab 09. The last byte is a legal address](#s58)

[Lab 10. Change one field and keep the rest](#s61)

<a id="s56"></a>

# Chapter 04    /    Principles

## From a field in C to a machine operation

Open firmware/logger.c and find the assignment to log_words[i]. It looks like a normal array write. The address gives it a special purpose. Another part of the experiment will read the value from the same location.

### Objects, lifetimes and addresses

A pointer holds an address associated with a type. Adding one to a pointer to a four-byte word advances four bytes. Indexing that pointer is valid only inside the corresponding region. A structure groups fields under one name, but alignment can introduce padding. Decode stored bytes explicitly when an external format has a fixed layout.

An automatic local object ordinarily lasts until its block ends. A static object lasts for the program. Dynamic allocation obtains storage at runtime and introduces ownership and failure paths. This small firmware uses fixed storage so you can account for each write.

The volatile qualifier asks the compiler to preserve observable accesses. It does not make a read followed by a write indivisible. If an interrupt updates a second field between those operations, an old copy can overwrite its change. Assign ownership or use an appropriate synchronization mechanism.

### Follow one call

The Arm calling convention for this example passes the first word argument in register r0 and returns the result there. A branch with link saves a return address. The instruction bx lr returns through the link register. At higher optimization the compiler may choose a different sequence for the same comparison.

In accept, the expression flags & 7 keeps three bits. Subtracting seven from that result gives zero only for the accepted pattern. In the optimized listing count leading zeros and a right shift turn that zero test into a return value. Look for the effect of the instructions together.

### Try it on paper

In the optimized build, trace r0 for input 7. The mask retains 7, the subtraction gives 0, the count of leading zeros gives 32 and the shift by five gives 1. Now compute the same sequence for input 0. Check both in Lab 27.

### Review

Why can a source comparison produce no conditional branch?

Use [[19]](#s381) to read the disassembly options and [[22]](#s382) for the argument, return value and link register in the Arm example.

<a id="s57"></a>

# Chapter 04    /    Worked tutorial

## Read the C file without a compiler

Use a plain text editor to open firmware/logger.c in the extracted course. Leave the file unchanged. A line surrounded by slash-star and star-slash is a comment for humans. Braces group statements. The word typedef gives a type a convenient name. Here word means an unsigned integer, four bytes on this teaching target.

### Start at reset

Find void reset(void). The first void says the function returns no value. The second says it takes no arguments. Read the for line in three stages. Start i at zero. Continue while i is less than eight. After each body, increase i by one. The body therefore runs for 0 through 7. Square brackets select a numbered element starting at zero.

Trace i equal to three. The expression accept(i) passes three to a function whose local name for it is flags. The single ampersand in flags & 7u keeps the low three bits. The u marks an unsigned constant. Two equal signs compare values. Three is unequal to seven, so the returned answer is zero. A single equal sign in the caller stores that answer in log_words[3].

### Locate the result in memory

The prefix 0x denotes hexadecimal. After 9 come A through F for ten through fifteen. Each digit covers four bits. Starting at 0x20000000, move three groups of four bytes. Twelve bytes is C in hexadecimal, so the store starts at 0x2000000C. The next word starts at 0x20000010.

A compiler translates the C instructions into machine instructions. An assembly listing gives those operations short names. Compare the inputs and the returned value first. Lab 27 lets you see why counting source lines is a poor guide to the number of instructions executed.

### At the bench

[Lab 09. The last byte is a legal address](#s58)    46

[Lab 10. Change one field and keep the rest](#s61)    49

<a id="s58"></a>

<a id="lesson-09"></a>

# Lab 09    /    Behavioral simulation

## The last byte is a legal address

A two-byte sensor field starts inside an eight-byte buffer. Decide whether both bytes fit.

### Predict before opening the trace

How much room remains at the last legal start for a two-byte value?

Mark the start and next position. Multiply the second byte by 256 and add the first. Report minus one when the second position is outside the buffer.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 04 and Lab 09. Read the control labeled Start offset.

2. Set x to 6 and choose Run experiment. Expand Raw observations. Follow first to offset 6 and second to offset 7. Copy decimal bytes 54 and 55. Make 55 groups of 256 and add 54. Compare the result with the decoded word.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Move the start to the last byte. Look for a second marker anywhere in the trace. Consult status before treating the summary as a reading.

4. Save the second CSV. Why test the remaining length first?

### If the result looks wrong

The inspector above the graph displays a separate compiled image. Use the eight rows in Raw observations for this exercise. Minus one denotes an error.

### Try a third setting, x = 0

Read the first pair. What changes if you reverse their significance?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled Decoded word before checking the worked example.

<a id="s59"></a>

# Lab 09    /    Evidence

## Read the trace for Lab 09

Figure 9 shows the first setting. The bottom axis is labeled offset. Follow the last strip, labeled second. Each strip has its own scale. The heading compares the two summaries.

![Figure 9](../figures/09.svg)

Figure 9. The last byte is a legal address. Behavioral simulation. The traces show x = 6.

### Check two records

At x = 6, record 7 of 8 gives offset = 6, byte = 54, first = 1, second = 0.

At x = 7, record 8 of 8 gives offset = 7, byte = 55, first = 1, second = 0.

The first differing row has offset = 6. Read across from the left. The first field to change is first, from 1 to 0.

### Account for the result

At offset 6, multiply the high byte 55 by 256 to get 14080 and add 54. At offset 7 only byte 55 remains. The return code -1 reports that the two-byte operation cannot be completed. Do not subtract the error code from a reading.

At x = 6, the result for decoded word was 14134. At x = 7, it was -1. The last byte has no successor in the buffer. The error marker lies outside the range of an unsigned word.

Unaligned loads are decoded in software.

<a id="s60"></a>

# Lab 09    /    Implementation

## How Lab 09 works

The slice starts at x and excludes x plus two. Python would allow a shorter slice at the end. The explicit check on x prevents accepting a one-byte result as a word.

```python
def lab09(x):
    raw = bytes(range(0x30,0x38))
    rows = [(p,raw[p],int(p==x),int(p==x+1)) for p in range(8)]
    return trace("offset|byte|first|second",rows,int.from_bytes(raw[x:x+2],
            "little") if x<=6 else -1,
                 status="bounds error" if x==7 else "permitted")
```

### Check every setting

Each pair gives the setting followed by the result for decoded word. Check both rows against Compare all eight settings.

```
0 -> 12592   1 -> 12849   2 -> 13106   3 -> 13363
4 -> 13620   5 -> 13877   6 -> 14134   7 -> -1
```

### Your third setting

At x = 0, Decoded word = 12592. The bytes are 48 and 49. The little-endian value is 12592. Weighting 48 by 256 instead gives 12337.

### Extend the investigation

Decode offsets zero and one in big-endian order instead of little-endian order.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/09-6.json. The second compares the model against the recorded sweep. See labs/09.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 09 --x 6
.\.venv\Scripts\python.exe lab.py test --lab 09
```

<a id="s61"></a>

<a id="lesson-10"></a>

# Lab 10    /    Behavioral simulation

## Change one field and keep the rest

The low three bits select a channel. Preserve the other five bits and prove that an old one can be cleared.

### Predict before opening the trace

How can a channel change erase a flag that belongs to another function?

Write the old byte 0xB4 in binary. Compare assigning x, OR with x, and clearing the low three bits before OR. Recombine the masked column.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 04 and Lab 10. Read the control labeled Field value.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Write the old byte with bit 7 on the left. Inspect bit 2 as you request zero. Compare the blind write and OR with the masked write. Then check bit 7.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Request three. Copy the masked bits from row 7 back to row 0. Group them into two groups of four and convert each group to hexadecimal.

4. Save the second CSV. When does OR give the wrong channel?

### If the result looks wrong

The table lists bit 0 first. Reading downward as if it were the most significant bit reverses the word. Verify the high group is still 1011.

### Try a third setting, x = 5

Request five. Why can the OR and masked results agree this time?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled New register before checking the worked example.

<a id="s62"></a>

# Lab 10    /    Evidence

## Read the trace for Lab 10

Figure 10 shows the first setting. The bottom axis is labeled bit. Follow the last strip, labeled masked write. Each strip has its own scale. The heading compares the two summaries.

![Figure 10](../figures/10.svg)

Figure 10. Change one field and keep the rest. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 3 of 8 gives bit = 2, old = 1, blind write = 0, OR = 1, masked write = 0.

At x = 3, record 3 of 8 gives bit = 2, old = 1, blind write = 0, OR = 1, masked write = 0.

The first differing row has bit = 0. Read across from the left. The first field to change is blind write, from 0 to 1.

### Account for the result

Clearing the low three bits of 0xB4 yields 0xB0, decimal 176. Insert zero or three to obtain 176 or 179. Plain OR with three would give 0xB7, decimal 183, because bit 2 would survive.

At x = 0, the result for new register was 176. At x = 3, it was 179. The upper five bits stay fixed. Replacing the field removes low ones that an OR operation preserves.

Some status registers have write-one-to-clear semantics that require a different operation.

<a id="s63"></a>

# Lab 10    /    Implementation

## How Lab 10 works

The complement of seven has zeros in the low three places. AND removes the previous channel. OR now introduces the replacement without touching the upper field.

```python
def lab10(x):
    old = 0b10110100
    rows = [(b,(old>>b)&1,(x>>b)&1,((old|x)>>b)&1,(((
            old&~7)|x)>>b)&1) for b in range(8)]
    return trace("bit|old|blind write|OR|masked write",rows,(old&~7)|x)
```

### Check every setting

Each pair gives the setting followed by the result for new register. Check both rows against Compare all eight settings.

```
0 -> 176   1 -> 177   2 -> 178   3 -> 179
4 -> 180   5 -> 181   6 -> 182   7 -> 183
```

### Your third setting

At x = 5, New register = 181. Five contains the old channel's set bit. Both operations produce 0xB5. This single agreement cannot establish that OR works for zero.

### Extend the investigation

Start with 0xB4 and request channel two. Compare the two updates in hexadecimal.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/10-0.json. The second compares the model against the recorded sweep. See labs/10.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 10 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 10
```

<a id="s64"></a>

# Chapter 04    /    Discussion

## Check your reasoning

### Lab 09. The last byte is a legal address

Why test the remaining length first?

An allowed first byte can still leave the second outside the object. Require two bytes before the read.

Decode offsets zero and one in big-endian order instead of little-endian order.

The first pair becomes 0x3031 instead of 0x3130. The bytes did not move. The interpretation changed.

### Lab 10. Change one field and keep the rest

When does OR give the wrong channel?

If an old one must become zero, OR leaves it set. Clear just the writable field first.

Start with 0xB4 and request channel two. Compare the two updates in hexadecimal.

OR produces 0xB6 because it retains the old bit of weight four. Replacing the low field gives 0xB2.

### Chapter review

Why can a source comparison produce no conditional branch?

A compiler can calculate a Boolean value directly from arithmetic or condition codes. Verify all inputs against the returned value.

### What to remember

Check the full extent of a memory access. For a shared update, also check who can change the object between the read and the write.

<a id="s65"></a>

# Chapter 04    /    Decision diagram

## When is it safe to read the next byte?

Diagram 2 separates two checks for the eight-byte object in Lab 09. Count offsets from zero. A byte fits if its offset lies between 0 and 7 inclusive. The course control supplies only legal starts, so the first No branch describes what the input restriction prevents.

![Diagram 2. Select a start offset. First byte fits? If no, invalid start. If yes, continue. Second byte fits? If no, bounds error. If yes, decode both bytes.](../figures/decision-2.svg)

Diagram 2. The two positions needed for a little-endian read.

At offset 6 the low byte is 54 and the next byte is 55. The next byte counts groups of 256. The product of 55 and 256 is 14,080. Adding 54 gives 14,134. Starting at offset 7 would need a byte at offset 8. The model reports -1 as an error indicator and never substitutes a zero byte.

### Test a different case

A reader reports 55 at offset 7. Could this be a valid value calculated from the supplied two-byte field? Explain why checking only the start does not detect this mistake.

### Check your reasoning

The start is valid in both examples. At 7 there is only one byte left. Its value is 55. Returning that value silently changes the field width. The correct test requires at least two remaining bytes before decoding.

<a id="s66"></a>

# Chapter 04    /    Design problem

## When two correct writes lose an update

A register starts at 0xB4. The logger must set its three low bits to 3 while a separate routine sets bit 6. Both routines read the old byte, edit their own field and write a complete byte. Predict the intended result and the two results that can occur if both reads finish before either write.

### Worked solution

Write 0xB4 as 10110100. Clearing the three low bits leaves 10110000. Inserting 011 gives 10110011, or 0xB3. This is the masked result in Lab 10 at x = 3.

Bit 6 has weight 64. Setting it in the original byte gives 11110100, or 0xF4. Applying both edits to one current value would give 11110011, or 0xF3.

### Reconstruct the two schedules

If the logger writes 0xB3 and the second routine then writes its saved 0xF4, the low field reverts to 4. Reverse the writes and the byte ends at 0xB3. The request to set bit 6 has disappeared.

The masks can be correct in both routines. The lost information comes from using an old copy as the basis of the last write.

### Specify a repair

In this paper design, give one routine exclusive ownership from its read through its write. The next routine must reread the resulting byte. Test both orders and require 0xF3 each time. Lab 10 checks a single field edit. Establishing exclusive ownership would need a separate scheduling test.

### Records for this problem

[Lab 10. Change one field and keep the rest](#s61)    49

<a id="s67"></a>

# Chapter 05

## Run the same image twice

### Before you start

Chapter 4 locates the test mailbox in memory. A poll is a scheduled read of a status value. A tick here counts one abstract time step.

### Learning objectives

Distinguish completion from its observation, calculate the delay to the next poll and identify the evidence shared by two board emulators.

Use Table 5 to separate readiness at tick 4 from detection by software.

Table 5. Lab 11 at x = 4. Waiting for a ready bit.

| tick | ready | poll | ready at poll |
| ---: | ---: | ---: | ---: |
| 3 | 0 | 1 | 0 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 0 |
| 6 | 1 | 1 | 1 |

The poll at tick 3 precedes readiness. Tick 4 changes the peripheral state. Tick 5 adds another ready row without a poll. Tick 6 is the first row with both flags high. The observed delay is 6 minus 4, or two ticks.

### Decide from the evidence

A shorter signal stays high only at ticks 4 and 5. The poll schedule stays the same. Which observation would rule out a claim that the device was never ready?

### Worked answer

Neither poll at 3 or 6 sees the pulse. Record an independent transition or latch readiness until the next poll acknowledges it. The latched signal at 6 would distinguish the brief event from no event. Agreement on the separate firmware mailbox cannot resolve this question.

[Design problem. How soon must the logger notice?](#s77)

[Lab 11. Waiting for a ready bit](#s70)

[Lab 12. The timer phase you never sample](#s73)

<a id="s68"></a>

# Chapter 05    /    Principles

## What an emulator can establish

A blank terminal tells you almost nothing. The program may be waiting, the modeled serial port may be disconnected or the board may never have left reset. Our logger writes its answers into memory and places a completion word after them.

### Give the processor a board

An emulator models instructions and enough of a platform to run a program. The processor type alone cannot tell you where memory begins or which peripherals exist. QEMU uses a named board. Renode can read a platform description that specifies components and their connections.

For the first comparison the program needs readable vectors at zero and executable memory for code, writable memory at 0x20000000 and a Cortex-M3 instruction set. Choose the MPS2 AN385 machine in QEMU. In firmware/logger.repl, flash names a mapped region. The QEMU board uses static random-access memory (RAM) at zero. Neither execution tests flash retention. The machines differ. The firmware uses their common subset.

### Locate the last completed operation

Write a prediction for each of the first eight words. After the program evaluates every permission pattern, it writes 0x53414645 to the ninth word. A row of zeros without that marker is inconclusive. With a marker, a wrong result directs you back to the predicate or the memory layout.

A debugger can stop a virtual processor and expose its current instruction and registers. A trace preserves an ordered record. For a repeated problem, stop at reset, confirm the stack and instruction address, then inspect the last completed mailbox entry. This narrows the question without relying on elapsed host time.

### Try it on paper

After running the board extension, read the nine words from address 0x20000000. Seven zeros followed by one and the completion marker are the expected record. Change the permission model in Lab 1 and predict which mailbox word would disagree first.

### Review

Does agreement between two machines establish the real sensor response time?

Check board selection in QEMU [[5]](#s378), loading a program in Renode [[6]](#s378) and the memory mapping for the chosen QEMU board [[21]](#s382).

<a id="s69"></a>

# Chapter 05    /    Worked tutorial

## Decide what counts as a completed run

Imagine seeing a row of eight zeros in the logger's test area. Seven of them are exactly what you expected. One should have been a one. Before blaming the permission rule, ask whether the processor has reached the eighth test yet. Unwritten storage that started at zero can make the first seven answers look correct.

### Build a paper copy of the mailbox

Number nine squares from 0 to 8. Put a question mark in each square. For the first eight, write the expected acceptance decisions in pencil above them. Put the word complete above square 8. Now imitate reset in firmware/logger.c. Replace a question mark only when the corresponding store executes.

Pause after the seventh store. You can account for seven zeros. The last test and the marker are still unknown. Resume for two more stores. Square 7 becomes one and square 8 receives the constant 0x53414645. With four bytes per word, the marker starts 32 bytes beyond the base, at 0x20000020. If you repeat the experiment, use a fresh machine or clear the previous evidence first. An old marker can be misleading.

### Separate the timing question

Suppose the processor looks for the marker at ticks 0, 3 and 6. If it appears at tick 4, the first observation is at tick 6. Two ticks of the apparent delay belong to observation. If a status flag disappears at tick 5, the observer may miss it entirely.

Lab 11 assumes a persistent flag. Lab 12 changes the spacing between observations. Neither runs a board emulator. To compare the two virtual processors separately, follow Extension A in docs/instruments.md. A paper check can establish the expected mailbox even when the optional tools are unavailable.

### At the bench

[Lab 11. Waiting for a ready bit](#s70)    58

[Lab 12. The timer phase you never sample](#s73)    61

<a id="s70"></a>

<a id="lesson-11"></a>

# Lab 11    /    Behavioral simulation

## Waiting for a ready bit

A peripheral becomes ready once and stays ready. Software reads its status every third tick.

### Predict before opening the trace

If a flag changes at a poll, must software wait a whole period?

Circle the first simultaneous ready and poll. Subtract the first ready tick. Compare adjacent start times and use the emulator extension to inspect a completed mailbox.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 05 and Lab 11. Read the control labeled Ready tick.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Underline poll at ticks 0, 3, 6 and 9. Find the first ready tick. Draw an arrow to the first poll at or after it, even if the arrow has zero length.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Move readiness to tick 1. Inspect ticks 1 and 2 before advancing to 3. Subtract the assertion time from the observation time.

4. Save the second CSV. What happens to a one-tick pulse between polls?

### If the result looks wrong

Several rows may show ready at poll. Use the first one. Later polls re-read the same persistent flag.

### Try a third setting, x = 7

Assert ready at tick 7. Which row completes the observation?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Wait ticks before checking the worked example.

<a id="s71"></a>

# Lab 11    /    Evidence

## Read the trace for Lab 11

Figure 11 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled ready at poll. Each strip has its own scale. The heading compares the two summaries.

![Figure 11](../figures/11.svg)

Figure 11. Waiting for a ready bit. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 4 of 10 gives tick = 3, ready = 1, poll = 1, ready at poll = 1.

At x = 1, record 4 of 10 gives tick = 3, ready = 1, poll = 1, ready at poll = 1.

The first differing row has tick = 1. Read across from the left. The first field to change is ready, from 0 to 1.

### Account for the result

Tick 3 is both readiness and a poll. Their difference is zero. Readiness at tick 1 has to wait for the poll at 3. There are two elapsed intervals between ticks 1 and 3.

At x = 3, the result for wait ticks was 0. At x = 1, it was 2. A persistent flag asserted one tick after a poll waits two ticks in this model.

Polling ticks are abstract and cannot predict board latency.

<a id="s72"></a>

# Lab 11    /    Implementation

## How Lab 11 works

The generator expression selects only rows whose last column is true. next takes the earliest matching tick. Subtracting x removes the waiting time before readiness.

```python
def lab11(x):
    rows = [(t,int(t>=x),int(t%3==0),int(t>=x and t%3==0)) for t in range(10)]
    return trace("tick|ready|poll|ready at poll",rows,next(r[0] for r in rows if r[
            3])-x)
```

### Check every setting

Each pair gives the setting followed by the result for wait ticks. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 2   2 -> 1   3 -> 0
4 -> 2   5 -> 1   6 -> 0   7 -> 2
```

### Your third setting

At x = 7, Wait ticks = 2. The poll at tick 6 is too early. Tick 9 sees the flag, giving two ticks of waiting.

### Extend the investigation

Choose a four-tick poll interval. Which first ready tick gives the largest wait?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/11-3.json. The second compares the model against the recorded sweep. See labs/11.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 11 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 11
```

<a id="s73"></a>

<a id="lesson-12"></a>

# Lab 12    /    Behavioral simulation

## The timer phase you never sample

A four-phase timer looks stationary in a trace. Test whether the sampler always returns at the same phase.

### Predict before opening the trace

How can a timer advance while the observed phase never changes?

Increment time by x plus one and take its remainder modulo four. Mark which phases appear in eight samples.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 05 and Lab 12. Read the control labeled Interval less one.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Write the actual interval as one more than the control. Multiply by each sample number, starting with one. Divide by four. Put the whole quotient under wraps and the remainder under phase.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Increase the interval to four. Compare wraps on adjacent samples and circle each new phase only once. Check aligned separately.

4. Save the second CSV. Which intervals visit all phases?

### If the result looks wrong

The first observation occurs after an interval. Eight aligned samples can represent eight different elapsed times. Look for movement in the wrap count.

### Try a third setting, x = 1

Take samples every two ticks. What is the shortest repeating phase list?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Distinct phases before checking the worked example.

<a id="s74"></a>

# Lab 12    /    Evidence

## Read the trace for Lab 12

Figure 12 shows the first setting. The bottom axis is labeled sample. Follow the last strip, labeled aligned. Each strip has its own scale. The heading compares the two summaries.

![Figure 12](../figures/12.svg)

Figure 12. The timer phase you never sample. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 4 of 8 gives sample = 4, timer wraps = 1, phase = 0, aligned = 1.

At x = 3, record 4 of 8 gives sample = 4, timer wraps = 4, phase = 0, aligned = 1.

The first differing row has sample = 1. Read across from the left. The first field to change is timer wraps, from 0 to 1.

### Account for the result

For interval one the phases repeat 1, 2, 3, 0 twice. Counting each distinct value once gives four. For interval four every phase is zero, so a recording of eight samples visits only one phase.

At x = 0, the result for distinct phases was 4. At x = 3, it was 1. The observed phases depend on the common factors of the sampling interval and the timer period.

No oscillator drift or scheduling jitter is included.

<a id="s75"></a>

# Lab 12    /    Implementation

## How Lab 12 works

The double slash takes the whole quotient. The set in braces drops duplicate phases before len counts them. Repeated visits do not add coverage.

```python
def lab12(x):
    rows = [(i,(i*(x+1))//4, i*(x+1)%4,int(i*(x+1)%4==0)) for i in range(1,9)]
    return trace("sample|timer wraps|phase|aligned",rows,len({r[2] for r in rows}))
```

### Check every setting

Each pair gives the setting followed by the result for distinct phases. Check both rows against Compare all eight settings.

```
0 -> 4   1 -> 2   2 -> 4   3 -> 1
4 -> 4   5 -> 2   6 -> 4   7 -> 1
```

### Your third setting

At x = 1, Distinct phases = 2. The first sample is at phase two and the next at zero. The sequence repeats, leaving phases one and three unseen.

### Extend the investigation

Predict how many phases a six-state timer visits when sampled every four ticks.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/12-0.json. The second compares the model against the recorded sweep. See labs/12.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 12 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 12
```

<a id="s76"></a>

# Chapter 05    /    Discussion

## Check your reasoning

### Lab 11. Waiting for a ready bit

What happens to a one-tick pulse between polls?

It can disappear. Latch the event or provide an interrupt. The persistent flag assumption makes the current bound possible.

Choose a four-tick poll interval. Which first ready tick gives the largest wait?

Tick one waits until tick four, a delay of three ticks. The same phase repeats after each poll.

### Lab 12. The timer phase you never sample

Which intervals visit all phases?

Odd intervals do. Each is relatively prime to four. An interval of four or eight visits only phase zero.

Predict how many phases a six-state timer visits when sampled every four ticks.

The residues repeat as four, two and zero. Three phases are observed before repetition.

### Chapter review

Does agreement between two machines establish the real sensor response time?

Both models can agree on the stored values while using different clocks and peripheral abstractions. Timing requires a separate calibrated test.

### What to remember

Readiness, observation and completion evidence are distinct. Compare the same program and the same output locations when checking emulators.

<a id="s77"></a>

# Chapter 05    /    Design problem

## How soon must the logger notice?

A device becomes ready at an unknown integer tick and stays ready. The logger polls at ticks 0, 3, 6 and 9. A requirement says the logger must notice readiness within two ticks. Another says it must collect every ready indication, even if an indication lasts only one tick. Can the same evidence support both requirements?

### Worked solution

Split the possible arrival times into three groups. Arrival on a poll gives zero delay. Arrival one tick after a poll gives two ticks of waiting. Arrival two ticks after a poll gives one. In Lab 11 the eight settings therefore give delays of 0, 2, 1, 0, 2, 1, 0 and 2 ticks.

The largest delay is two ticks. This supports the first requirement for the modeled range. It also explains why a run that happens to start on a poll would give an optimistic estimate.

### A counterexample

Let ready be high at tick 1 only. Both the poll at 0 and the poll at 3 see a low input. The record is identical to one in which ready never became high. Lab 11 cannot generate that short indication because it holds ready high.

### Revise the interface

One option is to retain an indication until the logger acknowledges it. Ask what should happen if another indication arrives while the first is waiting. Lab 08 gives a reason to specify a count or a queue when the events must remain distinct.

### Records for this problem

[Lab 11. Waiting for a ready bit](#s70)    58

[Lab 08. Three arrivals and one pending bit](#s50)    38

<a id="s78"></a>

# Part 1    /    Review across chapters

## What would count as a successful repair?

An inspection team reports that it repaired the logger by requiring the service bit on every write. The team shows one refused visitor request and a screenshot of a quiet alarm. Decide whether a successful repair has been demonstrated. Design a short acceptance test that a second team could repeat.

### Worked solution

Begin with the failure the repair is meant to prevent. Use a valid value and an idle device. Lab 01 at x = 3 accepts case 3 and case 7. At x = 7 it refuses case 3 and still accepts case 7. The second result matters because a device that refuses every write would pass the visitor test alone.

### Start a fresh session

A correct decision can use an obsolete permission. Grant service at tick 0, reset at tick 2 and make the same request immediately after reset. In Lab 02 at x = 1 the sticky copy remains high for ticks 2 through 9. The cleared copy is low for those eight ticks. Specify which copy reaches the decision.

### Inspect the observation path

A quiet display can also mean that a short indication went unobserved. With polls at 0 and 3, an indication confined to tick 1 would disappear. For the acceptance test, record the write decision directly at the event, along with the supplied role, reset history and requested value.

### Decision

Accept the change to the three-input rule under the supplied inputs. Keep the complete repair open until one connected test demonstrates that reset clears the actual permission used by that rule. The three separate models motivate this test. None connects the entire path.

### Records for this problem

[Lab 01. Who changed the alarm threshold?](#s16)    4

[Lab 02. Permission after reset](#s19)    7

[Lab 11. Waiting for a ready bit](#s70)    58

<a id="s79"></a>

# Chapter 06

## What survives a power cut?

### Before you start

Recall AND and exclusive OR from Chapter 2. Persistent storage keeps information after power is removed. An erase operation in this model restores a whole block to ones.

### Learning objectives

Identify the bit that requires erasure, locate a single changed position with parity checks and estimate wear at the busiest cell.

Use Table 6 to find the bit that prevents a direct update.

Table 6. Lab 13 at x = 1. Why programming twice fails.

| bit | old | desired | program only | erase then write |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 | 1 |
| 5 | 1 | 1 | 1 | 1 |
| 7 | 1 | 1 | 1 | 1 |

The old low bits are 001. The target ends in 101. At bit 2 the old value is 0 and the target is 1. Programming alone leaves 0 there. Erasure first allows the target bit to remain 1. The other selected positions agree after either operation.

### Decide from the evidence

A page holds 16 bytes and an erase block holds four pages. Only one byte changes. How much other information might need preservation, and would a single parity bit be enough to restore it?

### Worked answer

Four times 16 gives 64 bytes. The other 63 bytes can be lost with the changed byte. A parity bit supplies one check, far too little information to reconstruct 63 unknown bytes. Retain a verified complete copy with a recovery decision that survives interruption.

[Design problem. Can a spare cell buy another month?](#s93)

[Lab 13. Why programming twice fails](#s83)

[Lab 14. Repair a corrupted page word](#s86)

[Lab 15. A worn settings cell](#s89)

<a id="s80"></a>

# Chapter 06    /    Principles

## Writing, correcting and retaining a value

A sample can live in a processor register, a queue and a permanent log during the same second. Each copy has a different lifetime. Identify the copy that must still exist after a restart.

### Volatile and persistent storage

Static random-access memory, or SRAM, holds a bit in a circuit while supplied with power. Dynamic random-access memory, or DRAM, uses charge that needs periodic refresh. Both normally lose working data when power is removed. Read-only memory fixes content. One-time programmable memory allows an irreversible configuration under its specified programming rules.

Electrically erasable programmable read-only memory, usually called EEPROM, often exposes small updates. Flash organizes erase operations in larger blocks. NOR flash commonly supports direct reads of code. NAND flash commonly transfers pages through a controller that handles spare information, errors and unusable blocks. Consult the device specification for the actual unit sizes.

### Think in blocks

In our NOR model an erased byte contains eight ones. Programming can clear a one. It cannot restore a zero. If a desired byte needs even one restored bit, save the surrounding block before erasing. A power interruption between erase and restore can otherwise destroy unrelated settings.

A page may need an error-correcting code in addition to a check on the complete log. A small Hamming code introduces the idea of a syndrome, a pattern of failed checks. The pattern identifies a position only within the assumed error model.

### Count wear where it occurs

Twenty-four writes to one cell and six writes each to four cells preserve the same number of updates. They stress individual cells differently. A rotating record also needs a way to identify the latest complete copy.

### Review

Why keep the old page until the replacement is verified?

Compare the recovery objective in [[1]](#s377) with the storage choices here. The wear model uses classroom assumptions.

<a id="s81"></a>

# Chapter 06    /    Worked tutorial

## A record is more than its newest byte

Write a four-digit locker code in pencil. Now imagine that the only permitted edit is crossing out a digit. You can remove a mark, but restoring a crossed-out digit requires replacing the entire card. The card illustrates why a device that can read a single byte may need a much larger operation to change it.

### Decide if erasure is necessary

For the storage rule in Lab 13, write 1100 above 1010. Inspect each position vertically. The first one can stay. The second one can be cleared. The third position needs a one where a zero already exists. The fourth can stay zero. Programming alone gives 1000. Restoring the third position requires erasure in this model.

Now imagine that the card also holds yesterday's measurements. Erasing and rewriting the threshold alone loses those neighbors. Save a separate complete copy, check that it can be read and plan which copy a restart will choose if power disappears during the operation.

### Check a stored word

An extra parity bit can tell you that a set of bits has an odd number of ones. Three overlapping checks say more. Number seven places from 1 to 7. The first check covers 1, 3, 5, 7. The second covers 2, 3, 6, 7. The fourth covers 4, 5, 6, 7. A change at position 6 disturbs the second and fourth checks. Their labels add to six. A second simultaneous change invalidates this reasoning.

### Count the busiest location

Draw four cells. Deal one mark to each in turn for ten updates. Two cells receive three and two receive two. The mean is two and a half. A cell with a limit of two would already be past that limit. Count the busiest cell and include any frequently rewritten index in a real design review.

### At the bench

[Lab 13. Why programming twice fails](#s83)    71

[Lab 14. Repair a corrupted page word](#s86)    74

[Lab 15. A worn settings cell](#s89)    77

<a id="s82"></a>

# Chapter 06    /    Calculations

## Work through the numbers

Use Equation (6.1) to calculate the Hamming distance,

    D = weight(A XOR B)     (6.1)

where D counts differing bits. A and B are equal-width words. XOR sets exactly the differing positions and weight counts ones. For 101 and 110 the result is two.

### Find the differing positions

The saved word reads 10110100. A second copy reads 10100101. Cover the identical columns and count the remaining ones before calculating XOR.

The exclusive OR is 00010001. Positions four and zero differ when numbered from the right starting at zero. The Hamming distance is two. The numerical values, 180 and 165, differ by fifteen. These two measures answer different questions.

Now ask whether either copy is the right one. Comparing the two tells you where they disagree. A trusted record or a suitable error-correcting code is needed to decide what to restore. A parity check alone would miss this pair of changes.

### Check your units

Keep the same width on both sides of XOR. For 0001 and 1000 the numerical gap is seven, but only the outer two positions differ. Hamming distance is symmetric, so reversing the two inputs must leave it at two.

<a id="s83"></a>

<a id="lesson-13"></a>

# Lab 13    /    Behavioral simulation

## Why programming twice fails

A NOR byte must become 0xA5. Some bits have already been programmed to zero.

### Predict before opening the trace

Which required ones are missing before programming starts?

Set the old byte to 0xF8 OR x. Compare the bitwise AND of old and desired with an erased byte programmed once. Count positions that still disagree.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 06 and Lab 13. Read the control labeled Initial low bits.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Write 0xA5 as 10100101. Circle bit rows 0, 2, 5 and 7. In those rows compare old with desired. Tally the ones the old byte cannot supply.

3. Save the first CSV. Select Compare x = 5 or set x to 5 and run again. Set the low bits to 101. Revisit bits 0 and 2, then inspect a position where the old one must fall to zero. Compare both programming paths.

4. Save the second CSV. How do you preserve neighboring bytes during erase?

### If the result looks wrong

A stored one above a desired zero is permitted to change. Count the differences remaining after programming, not every difference in the original byte.

### Try a third setting, x = 7

Start with all ones. Do you need another erase for this target?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Wrong bits before checking the worked example.

<a id="s84"></a>

# Lab 13    /    Evidence

## Read the trace for Lab 13

Figure 13 shows the first setting. The bottom axis is labeled bit. Follow the last strip, labeled erase then write. Each strip has its own scale. The heading compares the two summaries.

![Figure 13](../figures/13.svg)

Figure 13. Why programming twice fails. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 3 of 8 gives bit = 2, old = 0, desired = 1, program only = 0, erase then write = 1.

At x = 5, record 3 of 8 gives bit = 2, old = 1, desired = 1, program only = 1, erase then write = 1.

The first differing row has bit = 0. Read across from the left. The first field to change is old, from 0 to 1.

### Account for the result

The first old byte is 0xF8. Programming 0xA5 gives 0xA0, missing weights four and one. Starting from 0xFD instead gives 0xA5. Count the two differing positions in the first result and none in the second.

At x = 0, the result for wrong bits was 2. At x = 5, it was 0. Only a desired one above a stored zero needs an erase. A desired zero can still be programmed.

The byte example omits the other bytes of the erase block. No erase time is measured.

<a id="s85"></a>

# Lab 13    /    Implementation

## How Lab 13 works

The OR operation constructs the starting byte. AND with the desired byte keeps only common ones. XOR flags differences from the target and bit_count counts those flags.

```python
def lab13(x):
    old = 0xF8|x
    desired = 0xA5
    rows = [(i,(old>>i)&1,(desired>>i)&1,((old&desired)>>i)&1,(
            desired>>i)&1) for i in range(8)]
    return trace("bit|old|desired|program only|erase then write",rows,((
            old&desired)^desired).bit_count())
```

### Check every setting

Each pair gives the setting followed by the result for wrong bits. Check both rows against Compare all eight settings.

```
0 -> 2   1 -> 1   2 -> 2   3 -> 1
4 -> 1   5 -> 0   6 -> 1   7 -> 0
```

### Your third setting

At x = 7, Wrong bits = 0. No. All required ones already exist. Clearing the other four positions gives 0xA5.

### Extend the investigation

Set x = 1 and locate the remaining impossible bit in the desired value.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/13-0.json. The second compares the model against the recorded sweep. See labs/13.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 13 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 13
```

<a id="s86"></a>

<a id="lesson-14"></a>

# Lab 14    /    Behavioral simulation

## Repair a corrupted page word

One small word in a NAND page changes after storage. Locate the affected position with three parity checks.

### Predict before opening the trace

Can a damaged bit be located even when the corrected output looks unchanged?

Place the bits of 11 at positions 3, 5, 6 and 7, least significant first. Set even parity at 1, 2 and 4. XOR the one-based indices of all received ones. Zero input selects no fault.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 06 and Lab 14. Read the control labeled Flip position.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Copy stored from positions 1 through 7. For each check group in Chapter 6 count the ones. Confirm that every group has even parity before introducing a change.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Select position 6. Repeat with read. Add the labels of the failed groups, then compare corrected against stored for every position.

4. Save the second CSV. Can two errors be corrected this way?

### If the result looks wrong

Use one-based positions. A slider value of zero means a clean read. A zero syndrome alone cannot rule out every combination of multiple errors.

### Try a third setting, x = 4

Change position 4 alone. Does a data bit have to change to raise a syndrome?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 4 and record the value labeled Syndrome before checking the worked example.

<a id="s87"></a>

# Lab 14    /    Evidence

## Read the trace for Lab 14

Figure 14 shows the first setting. The bottom axis is labeled position. Follow the last strip, labeled corrected. Each strip has its own scale. The heading compares the two summaries.

![Figure 14](../figures/14.svg)

Figure 14. Repair a corrupted page word. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 6 of 7 gives position = 6, stored = 0, read = 0, corrected = 0.

At x = 6, record 6 of 7 gives position = 6, stored = 0, read = 1, corrected = 0.

The first differing row has position = 6. Read across from the left. The first field to change is read, from 0 to 1.

### Account for the result

The stored sequence from position 1 to 7 is 1, 0, 1, 0, 1, 0, 1. With no change, all three groups contain an even number of ones. A flip at position 6 changes checks 2 and 4. Their labels sum to six.

At x = 0, the result for syndrome was 0. At x = 6, it was 6. The syndrome changes with the fault location even when the final corrected word stays the same.

This seven-bit code illustrates protection of a fragment. It does not represent a NAND controller.

<a id="s88"></a>

# Lab 14    /    Implementation

## How Lab 14 works

The helper places data at non-power-of-two positions. Exclusive OR of indices accumulates each parity check independently. Subtracting one converts a position to a Python list index.

```python
def lab14(x):
    clean = hamming(11)
    read = clean.copy()
    if x:
        read[x-1] ^= 1
    syndrome = 0
    for i,b in enumerate(read,1):
        if b:
            syndrome ^= i
    fixed = read.copy()
    if syndrome:
        fixed[syndrome-1] ^= 1
    return trace("position|stored|read|corrected",[(i+1,*v) for i,v in enumerate(
            zip(clean,read,fixed))],
                 syndrome,restored=clean==fixed,page_bytes=16,erase_pages=4)
```

### Check every setting

Each pair gives the setting followed by the result for syndrome. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 2   3 -> 3
4 -> 4   5 -> 5   6 -> 6   7 -> 7
```

### Your third setting

At x = 4, Syndrome = 4. No. The fourth position is a check bit. Only group four fails and the single correction restores it.

### Extend the investigation

Combine changes at positions one and two. What would a single-error decoder infer?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/14-0.json. The second compares the model against the recorded sweep. See labs/14.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 14 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 14
```

<a id="s89"></a>

<a id="lesson-15"></a>

# Lab 15    /    Behavioral simulation

## A worn settings cell

Every restart saves a setting. Compare one fixed EEPROM cell with rotation over four cells.

### Predict before opening the trace

Will distributing the writes keep the busiest cell within its budget?

Start with eight writes and add four per batch. Assign write number zero to cell zero and continue cyclically. Compare peak counts with the assumed limit of six.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 06 and Lab 15. Read the control labeled Write batches.

2. Set x to 4 and choose Run experiment. Expand Raw observations. Make four columns labeled 0 through 3. Start with eight marks and add four for each batch. Deal the marks in rotation. Compare the largest pile with fixed writes in cell 0.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Repeat for seven batches. Add all four rotated counts before comparing peaks. Verify that both strategies represent the same number of writes.

4. Save the second CSV. When does the rotating scheme first exceed six?

### If the result looks wrong

Six is the assumed limit. Reaching it and exceeding it are different decisions. Compare the busiest cell with six, not the combined count.

### Try a third setting, x = 5

Which cells first cross the budget at five batches?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Peak rotated writes before checking the worked example.

<a id="s90"></a>

# Lab 15    /    Evidence

## Read the trace for Lab 15

Figure 15 shows the first setting. The bottom axis is labeled cell. Follow the last strip, labeled rotated writes. Each strip has its own scale. The heading compares the two summaries.

![Figure 15](../figures/15.svg)

Figure 15. A worn settings cell. Behavioral simulation. The traces show x = 4.

### Check two records

At x = 4, record 1 of 4 gives cell = 0, fixed writes = 24, rotated writes = 6.

At x = 7, record 1 of 4 gives cell = 0, fixed writes = 36, rotated writes = 9.

The first differing row has cell = 0. Read across from the left. The first field to change is fixed writes, from 24 to 36.

### Account for the result

Four batches give eight initial writes plus sixteen more. Dividing 24 equally among four cells gives six. Seven batches give 36 writes, or nine per cell. The extra three writes per cell are above the assumed limit.

At x = 4, the result for peak rotated writes was 6. At x = 7, it was 9. Rotation distributes updates but still increases the maximum as the write count grows.

The endurance limit is illustrative and ignores manufacturing variation.

<a id="s91"></a>

# Lab 15    /    Implementation

## How Lab 15 works

The range begins at the cell number and advances by four. Counting its entries gives how many write numbers belong to that cell. max selects the peak.

```python
def lab15(x):
    n = 8+4*x
    rows = [(i,n if i==0 else 0,len(range(i,n,4))) for i in range(4)]
    return trace("cell|fixed writes|rotated writes",rows,max(r[2] for r in rows),
            assumed_limit=6)
```

### Check every setting

Each pair gives the setting followed by the result for peak rotated writes. Check both rows against Compare all eight settings.

```
0 -> 2   1 -> 3   2 -> 4   3 -> 5
4 -> 6   5 -> 7   6 -> 8   7 -> 9
```

### Your third setting

At x = 5, Peak rotated writes = 7. There are 28 writes. Each cell receives seven, so all four cross together at this batch boundary.

### Extend the investigation

Use three cells for twenty writes. Identify the busiest cell or cells.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/15-4.json. The second compares the model against the recorded sweep. See labs/15.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 15 --x 4
.\.venv\Scripts\python.exe lab.py test --lab 15
```

<a id="s92"></a>

# Chapter 06    /    Discussion

## Check your reasoning

### Lab 13. Why programming twice fails

How do you preserve neighboring bytes during erase?

Keep a verified copy of the whole erase block, update the byte, then restore and verify the block with recovery for power loss.

Set x = 1 and locate the remaining impossible bit in the desired value.

The old low bits are 001 and the desired low bits are 101. Bit two cannot rise by programming alone.

### Lab 14. Repair a corrupted page word

Can two errors be corrected this way?

Two positions can yield the same syndrome as a third. Flipping that third position makes the data worse. Require a stronger code for multiple errors.

Combine changes at positions one and two. What would a single-error decoder infer?

The syndrome is three. The decoder could damage position three. The original guarantee excluded two simultaneous errors.

### Lab 15. A worn settings cell

When does the rotating scheme first exceed six?

After 28 total writes each cell has seven. At 24 writes every cell is still at the limit. Keep recoverable sequence metadata.

Use three cells for twenty writes. Identify the busiest cell or cells.

Cells zero and one receive seven writes each and cell two receives six. Starting position determines which cells do extra work.

### Chapter review

Why keep the old page until the replacement is verified?

If power disappears during programming, a separate committed page provides a known point from which to restart.

### What to remember

The unit read by software, the unit erased by hardware and the unit protected by a code can differ. Count wear where writes actually occur.

<a id="s93"></a>

# Chapter 06    /    Design problem

## Can a spare cell buy another month?

A classroom logger has four cells. Each cell may receive six writes during the exercise. The logger saves one update a day for 24 days. A designer claims that rotating the writes leaves enough capacity for one more day because some cells must still be fresh. Decide whether that claim follows.

### Worked solution

Number the cells 0 through 3. On days 1 through 4 each receives one update. After six complete rounds, each has received six. Inspect Lab 15 at x = 4. All 24 writes went to cell 0 under the fixed policy. Rotation puts six in each cell.

Day 25 must use a cell already at its assumed limit. A different order cannot help. Four groups of six can accommodate only 24 writes in total.

### A different requirement

Now suppose the logger must survive the loss of any one cell before the first day. How many cells must it have at installation? After losing one, it still needs four usable cells. Install at least five and rotate over the four that remain. With all five available, the first 24 writes divide into four groups of five and one group of four.

### State the cost of the simplification

This calculation counts one cell write per update. A design that also writes a location record after every update has a second source of wear. Draw the write schedule for that record before accepting the lifetime calculation. The six-write limit is an assumption of this exercise.

### Records for this problem

[Lab 15. A worn settings cell](#s89)    77

<a id="s94"></a>

# Chapter 07

## What is inside a firmware file?

### Before you start

Use byte order and addresses from Chapter 4. A compiler produces machine code. A linker assigns addresses to code and data. A section groups related bytes.

### Learning objectives

Map an instruction between a structured file and a flat image, recover the reset address and test one transport record.

Use Table 7 to locate the vector table and the instruction section in the optimized image.

Table 7. Lab 16 at x = 1. Where does the code actually live?

| section index | file byte | address | bytes |
| ---: | ---: | ---: | ---: |
| 1 | 65536 | 0 | 8 |
| 2 | 65544 | 8 | 108 |

The first two allocated sections are .vectors and .text. The second begins at file byte 65544 and address 8. The first eight bytes at address zero describe initial values. The second section occupies 108 bytes, so its first excluded address is 116.

### Decide from the evidence

The reset vector contains 0x19. In this image the low bit selects the instruction state. Where in the structured file would you read the first reset instruction? Show how to find the same byte in the flat image.

### Worked answer

Clear the state bit to get 0x18, or 24. Subtract the section address 8 to obtain displacement 16. Add 16 to 65544 for file byte 65560. The flat image begins at address zero, so the corresponding offset is 24. Applying the state bit as part of the address would put the read one byte late.

[Design problem. Where should a reader look for byte 120?](#s107)

[Lab 16. Where does the code actually live?](#s97)

[Lab 17. First two words after reset](#s100)

[Lab 18. A line that no longer adds up](#s103)

<a id="s95"></a>

# Chapter 07    /    Principles

## File positions and memory addresses

A student sees an executable file larger than the available flash. Before choosing a bigger part, ask how many of those bytes the processor actually needs.

### Three representations

An Executable and Linkable Format file, usually called an ELF file, has a header describing the target and tables describing its contents. Sections organize related bytes for tools. Program headers describe segments a loader can place in memory. A section may occupy space at runtime without storing that many bytes in the file.

A BIN file in this course is a flat sequence of bytes. Its base address comes from a separate agreement. Intel HEX represents bytes as text records with a length, address, type and checksum. These encodings are useful for different jobs. Comparing their file lengths directly answers very little.

### Read the map before the code

The linker script places the vector table at zero followed by instructions and read-only data. A bootloader would normally select, verify and transfer control to a suitable application. Our small reset image starts directly. The update lab supplies the selection logic separately.

The first four bytes 00 10 00 20 represent 0x20001000 when the least significant byte comes first. That is the initial stack pointer. Start decoding instructions at the reset destination, after accounting for the Thumb bit. Treating the vector table as code produces convincing nonsense.

### Try it on paper

A raw file does not carry a starting address. Open the image viewer, click byte zero, then click byte four. These are the low bytes of two different words. Compare them with the decoded values in Lab 17.

### Review

What permission does the memory viewer have?

Check the meanings of file offsets and section addresses in [[7]](#s378). Use [[19]](#s381) for the command that lists section headers.

<a id="s96"></a>

# Chapter 07    /    Worked tutorial

## Map one byte across three files

A file offset answers how far to move from the beginning of a file. An address tells the processor where to find something in its memory map. An index identifies an entry in a list. In Lab 16 all three appear on one line. Give each a label before doing arithmetic with it.

### Trace the first instruction

Open the names under the trace. The second displayed section is .text. In the supplied optimized file its offset is 65544 and its destination starts at address 8. The first instruction is eight bytes from the beginning of the flat image. The extra 65536 bytes of offset in the ELF file do not describe a delay or a flash requirement. Do not generalize that difference to a different layout.

### Read a vector with a pencil

Write four byte positions from zero through three. Place 00, 10, 00 and 20 beneath them. These pairs are hexadecimal. Reverse the order of the pairs to write the conventional high-first word, preserving the order of the digits inside each pair. The result is 20 00 10 00. Repeat on positions four through seven. The result is 00 00 00 19. Removing the low state bit leaves address 0x18, decimal 24. The address of reset differs from the beginning of .text because another function comes first.

### Check the transport copy

Open firmware/logger.hex as plain text. Ignore the initial colon. The first pair 10 represents sixteen data bytes. The next four digits give address zero. The next pair 00 identifies a data record. Count sixteen more pairs and leave the last pair, C7, for the checksum. Lab 18 checks the sum of these byte values. It operates on a copy in memory. Keep the supplied file intact.

### At the bench

[Lab 16. Where does the code actually live?](#s97)    85

[Lab 17. First two words after reset](#s100)    88

[Lab 18. A line that no longer adds up](#s103)    91

<a id="s97"></a>

<a id="lesson-16"></a>

# Lab 16    /    Compiled teaching image

## Where does the code actually live?

The optimized executable occupies 66,268 bytes on disk. Its flat image contains only 124 bytes. Which bytes will the processor use?

### Predict before opening the trace

Must the entire instruction section shrink when one function becomes smaller?

Even selectors open the unoptimized ELF and odd selectors open the optimized one. Use the section names to locate .text and compare its address, file offset and size.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 07 and Lab 16. Read the control labeled Build selector.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Match names below the graph with section index in order. For .text copy file byte, address and bytes to three separately labeled boxes. Locate .rodata next.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Switch to the optimized build. Add the text size to its starting address. Compare the sum with the next section's address. Inspect Lab 27 before explaining the size change.

4. Save the second CSV. Should a loader copy the entire ELF file to address zero?

### If the result looks wrong

The expandable byte grid always shows the optimized flat image. The section table follows the selected ELF. Use that table for both builds.

### Try a third setting, x = 2

Choose selector 2. Is this the optimization level named 2 in the details?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 2 and record the value labeled Text bytes before checking the worked example.

<a id="s98"></a>

# Lab 16    /    Evidence

## Read the trace for Lab 16

Figure 16 shows the first setting. The bottom axis is labeled section index. Follow the last strip, labeled bytes. Each strip has its own scale. The heading compares the two summaries.

![Figure 16](../figures/16.svg)

Figure 16. Where does the code actually live? Compiled teaching image. The traces show x = 0.

### Check two records

At x = 0, record 2 of 3 gives section index = 2, file byte = 65544, address = 8, bytes = 92.

At x = 1, record 2 of 3 gives section index = 2, file byte = 65544, address = 8, bytes = 108.

The first differing row has section index = 2. Read across from the left. The first field to change is bytes, from 92 to 108.

### Account for the result

The first .text interval starts at address 8 and ends just before 100. Its length is 92 bytes. The second starts at 8 and ends just before 116. Its length is 108 bytes. Here the larger section gains sixteen bytes.

At x = 0, the result for text bytes was 92. At x = 1, it was 108. The optimized caller contains repeated call sites. Local optimization and total size can move in opposite directions.

The linker places the vectors at zero. The memory technology depends on the board model.

<a id="s99"></a>

# Lab 16    /    Implementation

## How Lab 16 works

The image helper selects a file by the remainder after division by two. A section flag filters allocated sections. The summary reads the size of .text alone.

```python
def lab16(x):
    from elftools.elf.elffile import ELFFile
    with image(x) as f:
        elf = ELFFile(f)
        rows = [(i,s["sh_offset"],s["sh_addr"],s["sh_size"]) for i,s in enumerate(
            elf.iter_sections()) if s["sh_flags"]&2]
        names = [elf.get_section(r[0]).name for r in rows]
        size = elf.get_section_by_name(".text")["sh_size"]
    return trace("section index|file byte|address|bytes",rows,size,names=names,
            optimization=2*(x%2))
```

### Check every setting

Each pair gives the setting followed by the result for text bytes. Check both rows against Compare all eight settings.

```
0 -> 92   1 -> 108   2 -> 92   3 -> 108
4 -> 92   5 -> 108   6 -> 92   7 -> 108
```

### Your third setting

At x = 2, Text bytes = 92. No. Even selectors choose the unoptimized file. Its text occupies 92 bytes starting at address 8.

### Extend the investigation

Compare the last address of the vector section with the first instruction address.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/16-0.json. The second compares the model against the recorded sweep. See labs/16.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 16 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 16
```

<a id="s100"></a>

<a id="lesson-17"></a>

# Lab 17    /    Compiled teaching image

## First two words after reset

The board begins executing without an ordinary function call. Recover its starting stack pointer and entry point.

### Predict before opening the trace

Does the same bit position have the same significance in both words?

Collect bytes zero through three and four through seven into two little-endian words. Isolate bit x in each byte. Compare the reset word with the first reset instruction address.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 07 and Lab 17. Read the control labeled Bit plane.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Copy all eight bytes and split them after offset 3. Convert decimal 16, 32 and 25 to hexadecimal pairs 10, 20 and 19. Reassemble the two words as in Chapter 7.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Look for the weight 16 in each byte. Mark offsets 1 and 4. Compare the count with the initial SP and reset vector in the details.

4. Save the second CSV. Why can the entry word be odd?

### If the result looks wrong

The grid uses hexadecimal. Raw observations uses decimal byte values. The first eight cells are vector data. A bit-plane count cannot replace decoding the words.

### Try a third setting, x = 0

Choose bit zero. Which offset carries the state flag?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled Ones in plane before checking the worked example.

<a id="s101"></a>

# Lab 17    /    Evidence

## Read the trace for Lab 17

Figure 17 shows the first setting. The bottom axis is labeled offset. Follow the last strip, labeled selected bit. Each strip has its own scale. The heading compares the two summaries.

![Figure 17](../figures/17.svg)

Figure 17. First two words after reset. Compiled teaching image. The traces show x = 1.

### Check two records

At x = 1, record 5 of 8 gives offset = 4, byte = 25, selected bit = 0.

At x = 4, record 5 of 8 gives offset = 4, byte = 25, selected bit = 1.

The first differing row has offset = 1. Read across from the left. The first field to change is selected bit, from 0 to 1.

### Account for the result

The nonzero vector bytes are 16, 32 and 25. None contains the weight two. The weight sixteen appears in 16 and in 25, giving two selected ones for plane four. All other bytes are zero.

At x = 1, the result for ones in plane was 0. At x = 4, it was 2. Each selected bit plane cuts through both initial words. A plane count alone discards byte order.

The example supplies only the initial two vector entries.

<a id="s102"></a>

# Lab 17    /    Implementation

## How Lab 17 works

The format begins with a less-than sign for little-endian order. Each capital I reads a four-byte unsigned integer. Shifting and masking selects one bit per byte.

```python
def lab17(x):
    raw = (FW/"logger2.bin").read_bytes()
    sp,pc = struct.unpack_from("<II",raw)
    rows = [(i,b,(b >> x)&1) for i,b in enumerate(raw[:8])]
    return trace("offset|byte|selected bit",rows,sum(r[-1] for r in rows),
            initial_SP=hex(sp),reset_vector=hex(pc),thumb=bool(pc&1))
```

### Check every setting

Each pair gives the setting followed by the result for ones in plane. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 0   2 -> 0   3 -> 1
4 -> 2   5 -> 1   6 -> 0   7 -> 0
```

### Your third setting

At x = 0, Ones in plane = 1. Only offset 4 is odd. Its low bit records Thumb state. The entry word 0x19 points to instruction address 0x18.

### Extend the investigation

Reverse the stack pointer bytes and decide whether the resulting address lies in the modeled RAM.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/17-1.json. The second compares the model against the recorded sweep. See labs/17.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 17 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 17
```

<a id="s103"></a>

<a id="lesson-18"></a>

# Lab 18    /    Compiled teaching image

## A line that no longer adds up

A saved HEX record differs by one bit. Locate the affected line without running the image.

### Predict before opening the trace

Can a structurally complete line still contain a data error?

Zero leaves the file intact. Otherwise toggle bit zero of data byte x in the first record, counting from one. Add the count, address, type, data and checksum, retaining the low byte.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 07 and Lab 18. Read the control labeled Changed byte number.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Find record 0 and copy data bytes, residue and bad. Match the count with the first pair in firmware/logger.hex. At the bottom find the zero-length ending record.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Choose the fourth data byte. In the first line locate 20 after the first three data pairs. On paper change 20 to 21 hexadecimal. Predict how the residue moves.

4. Save the second CSV. Can this checksum establish authorship?

### If the result looks wrong

The count, address and type occupy four bytes before the data. Do not count the initial colon or edit the supplied file.

### Try a third setting, x = 1

Change the first data byte instead. Which record should fail?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Failed records before checking the worked example.

<a id="s104"></a>

# Lab 18    /    Evidence

## Read the trace for Lab 18

Figure 18 shows the first setting. The bottom axis is labeled record. Follow the last strip, labeled bad. Each strip has its own scale. The heading compares the two summaries.

![Figure 18](../figures/18.svg)

Figure 18. A line that no longer adds up. Compiled teaching image. The traces show x = 0.

### Check two records

At x = 0, record 1 of 9 gives record = 0, data bytes = 16, residue = 0, bad = 0.

At x = 4, record 1 of 9 gives record = 0, data bytes = 16, residue = 1, bad = 1.

The first differing row has record = 0. Read across from the left. The first field to change is residue, from 0 to 1.

### Account for the result

The original first record, including its checksum, sums to a multiple of 256. The fourth data byte rises from 32 to 33 in decimal. The residue rises by one and only that record is flagged.

At x = 0, the result for failed records was 0. At x = 4, it was 1. A one-bit change alters the record sum while leaving its syntax intact.

Only one record changes and record syntax remains valid.

<a id="s105"></a>

# Lab 18    /    Implementation

## How Lab 18 works

The first data index in the decoded array is four. Adding three to the one-based control reaches the intended byte. The checksum participates in the sum that is reduced modulo 256.

```python
def lab18(x):
    recs = [bytearray.fromhex(l[1:]) for l in (FW/"logger.hex").read_text(
            ).splitlines()]
    if x:
        recs[0][3+x] ^= 1
    rows = [(i,r[0],sum(r)%256,int(sum(r)%256!=0)) for i,r in enumerate(recs)]
    return trace("record|data bytes|residue|bad",rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for failed records. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 1   3 -> 1
4 -> 1   5 -> 1   6 -> 1   7 -> 1
```

### Your third setting

At x = 1, Failed records = 1. The first data byte rises from zero to one. Record 0 alone has a nonzero residue again. The alarm cannot locate the byte inside that record.

### Extend the investigation

Explain why a valid record checksum cannot guarantee that every required record is present.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/18-0.json. The second compares the model against the recorded sweep. See labs/18.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 18 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 18
```

<a id="s106"></a>

# Chapter 07    /    Discussion

## Check your reasoning

### Lab 16. Where does the code actually live?

Should a loader copy the entire ELF file to address zero?

No. The optimized flat image contains 8 vector bytes, 108 code bytes and 8 read-only data bytes. They sum to 124. The ELF file also carries metadata and alignment gaps. A loader follows its loadable segments.

Compare the last address of the vector section with the first instruction address.

Two four-byte words occupy offsets zero through seven. The text starts at eight. This example needs no gap there.

### Lab 17. First two words after reset

Why can the entry word be odd?

The low bit records Thumb state on this target. Clear that bit for the instruction address. Do not subtract one from every code pointer on other architectures.

Reverse the stack pointer bytes and decide whether the resulting address lies in the modeled RAM.

The reversed word is 0x00100020, outside the RAM beginning at 0x20000000. The byte order matters before any instruction runs.

### Lab 18. A line that no longer adds up

Can this checksum establish authorship?

No. It catches this accidental change but contains no trusted signer identity. Check the complete signed package before activation.

Explain why a valid record checksum cannot guarantee that every required record is present.

An entire omitted record takes its own checksum with it. Validate the expected address range and total content.

### Chapter review

What permission does the memory viewer have?

It displays only the supplied virtual image. Physical collection depends on ownership, device state and authorized interfaces and can alter the state being measured.

### What to remember

A section index selects metadata. A file offset selects stored bytes. A processor address belongs to a memory map. Convert using the boundaries of the relevant section.

<a id="s107"></a>

# Chapter 07    /    Design problem

## Where should a reader look for byte 120?

A colleague opens the optimized executable, counts 120 bytes from its beginning and reports that the result disagrees with the flat image at offset 120. Is the image damaged? Find the corresponding file position and predict the character stored there before inspecting it.

### Worked solution

Use the section rows in Lab 16 at x = 1. The first eight bytes contain vectors. The next 108 contain instructions and related code bytes. The read-only data section therefore starts at address 116 and extends through 123.

Address 120 is four bytes beyond the start of that section. The section begins at file offset 65,652 in the executable. Move four more bytes, to 65,656. In the flat image the corresponding section starts at offset 116, so the requested byte really is at 120 there.

### Check the prediction

The label in the supplied image reads COLD/07. Count from zero. The first four characters occupy positions 116 to 119. The slash occupies 120. Compare that character in the flat image with the byte at position 65,656 in the executable. Both are hexadecimal 2F.

### A useful boundary

Position 124 is the first byte beyond this flat image. An executable may still contain information elsewhere in the file. Its presence cannot extend this particular section. Repeat the mapping from the section rows for a different build before reusing any offset.

### Records for this problem

[Lab 16. Where does the code actually live?](#s97)    85

[Lab 26. A label among instructions](#s149)    137

<a id="s108"></a>

# Chapter 08

## Read a serial message by eye

### Before you start

Chapter 2 explains positional weights. In a serial link one bit follows another over time. A frame groups the bits a receiver interprets together.

### Learning objectives

Reconstruct a character in transmission order, compute the time occupied by a frame and distinguish parity from framing.

Use Table 8 to separate the boundary cells from the high data bits of character A.

Table 8. Lab 19 at x = 0. Read a letter from a wire.

| bit time | TX | role |
| ---: | ---: | ---: |
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 7 | 1 | 1 |
| 8 | 0 | 1 |
| 9 | 1 | 2 |

TX is the transmitted level. Role 0 marks the start, 1 marks data and 2 marks the stop. Bit times 1 and 7 have high data. Their weights are 1 and 64. The high stop at time 9 contributes nothing to the character.

### Decide from the evidence

A sender adds even parity to this frame and keeps one stop cell. What bit is added? Can the link still carry 900 characters per second at 9600 bits per second?

### Worked answer

Two high data cells are already even, so the extra bit is 0. Each frame grows to 11 bits. A demand of 900 times 11 is 9900 bits per second, 300 above capacity. At most 872 complete frames fit in one second from an empty start, with eight bit times left.

[Design problem. How many readings fit before the deadline?](#s119)

[Lab 19. Read a letter from a wire](#s112)

[Lab 20. A quiet parity alarm](#s115)

<a id="s109"></a>

# Chapter 08    /    Principles

## Framing, bit order and parity

The display shows A. On a wire the same character is a series of voltage levels held for carefully chosen intervals. Draw ten empty boxes and follow the frame from left to right.

### Find the first data cell

A universal asynchronous receiver and transmitter, or UART, uses an agreed rate instead of a shared clock wire. The line rests high in this example. A low start bit establishes the beginning. Eight data bits follow, least significant first. A high stop bit ends this frame.

The American Standard Code for Information Interchange (ASCII) value for A is 65. Its data bits in time order are 1, 0, 0, 0, 0, 0, 1, 0. Give the first one weight one and the next one weight 64. The sum returns 65. Reading a binary number on paper from left to right would give the opposite ordering.

### Pay for framing

At 9600 binary symbols per second, ten symbols occupy about 1.042 milliseconds. A continuous eight-data-bit stream with this framing carries at most 960 characters per second. Add a parity bit and each character needs another interval.

Even parity chooses an extra bit so that the total number of ones is even. A single flipped bit changes that parity. Two flips preserve it. A receiver can also flag a framing problem when the expected stop level is missing. These conditions say different things about the received frame.

### Review

A line stays high. Has the sender transmitted repeated ones?

For comparison, see the acknowledgment clock on a different bus in [[8]](#s378).

<a id="s110"></a>

# Chapter 08    /    Worked tutorial

## Give each bit a job

Write a capital B. A transmitter needs a numerical representation of this character and an agreement about the order in which the pieces will travel. The American Standard Code for Information Interchange, abbreviated ASCII, assigns B the value 66. The two set positions have weights 64 and 2.

### Draw the time axis first

Draw ten cells. Write start over the first cell and stop over the last. Give the middle cells the weights 1, 2, 4, 8, 16, 32, 64 and 128 from left to right. Fill in the start with zero and the stop with one. Between them write 0, 1, 0, 0, 0, 0, 1, 0. A long row of zeros is several cells at the same level. Counting changes in level would miss the boundaries between them.

### Test the receiver separately

Cover the character you started with. Exclude both end cells and add the weights of the high data cells. You should recover 66. If you get a different letter, inspect where you began counting and which end you gave weight one. Move the final boundary one cell early on paper. You would inspect the last data bit as a stop and see a low level.

### Add a check

The two ones in B already form an even count, so a separate even parity bit would be zero. Change a zero into a one. An odd count now signals a discrepancy. Change a second zero into a one. The count is even again although the value has changed. In Lab 20 the trace includes data and parity only. The start and stop cells belong to the separate framing exercise in Lab 19.

### At the bench

[Lab 19. Read a letter from a wire](#s112)    100

[Lab 20. A quiet parity alarm](#s115)    103

<a id="s111"></a>

# Chapter 08    /    Calculations

## Work through the numbers

Use Equation (8.1) to calculate the serial frame duration,

    T = N / L     (8.1)

where T is time in seconds, N counts all frame bits and L is the positive bit rate in bits per second. Division converts a count to elapsed time. Ten bits at 9600 bits per second occupy about 0.001042 seconds.

### Will a report fit between samples?

Each report occupies 24 characters. The logger sends 50 reports per second. Assume eight data bits, no parity and one stop bit in addition to the start bit. The link runs at 9600 bits per second.

One character occupies ten bits. The report therefore needs 240 bits, or 0.025 seconds. The source produces a report every 0.020 seconds. A queue grows even when no frame is damaged.

The source offers 1200 characters per second to a link that can carry 960. After one second 240 characters remain in the queue. A bigger queue postpones the problem. Shortening the report to 18 characters reduces the offered load to 900 characters per second. That leaves little room for retransmission.

### Check your units

At 9600 bits per second a frame with one added parity cell takes 11 divided by 9600 seconds, about 1.146 milliseconds. A report of 24 such characters occupies 27.5 milliseconds before any pause between frames.

<a id="s112"></a>

<a id="lesson-19"></a>

# Lab 19    /    Behavioral simulation

## Read a letter from a wire

The terminal shows a letter. Rebuild it from a start bit, eight data bits and a stop bit.

### Predict before opening the trace

Which data cell distinguishes A from E?

Choose A plus x at 9600 bits per second. Ignore the low start and high stop. Give the first data sample weight one, doubling at each following sample.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 08 and Lab 19. Read the control labeled Letter offset.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Select A. Draw ten boxes and copy TX in order. Cross out role 0 and role 2. Assign weight one to the first remaining box and double it at each step.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Confirm E is selected. Line up the boxes under the earlier frame and circle the changed data bit. Add only the weights of high data cells.

4. Save the second CSV. How long does the complete frame occupy?

### If the result looks wrong

Bit time 0 is the start. The data weight at bit time 3 is four. Including the stop would add an extra weight.

### Try a third setting, x = 1

Choose B. How many data positions change relative to A?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Decoded byte before checking the worked example.

<a id="s113"></a>

# Lab 19    /    Evidence

## Read the trace for Lab 19

Figure 19 shows the first setting. The bottom axis is labeled bit time. Follow the last strip, labeled role. Each strip has its own scale. The heading compares the two summaries.

![Figure 19](../figures/19.svg)

Figure 19. Read a letter from a wire. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 4 of 10 gives bit time = 3, TX = 0, role = 1.

At x = 4, record 4 of 10 gives bit time = 3, TX = 1, role = 1.

The first differing row has bit time = 3. Read across from the left. The first field to change is TX, from 0 to 1.

### Account for the result

For A the high data cells contribute one and 64. For E add the weight four. The results are 65 and 69. A high stop cell never enters either sum.

At x = 0, the result for decoded byte was 65. At x = 4, it was 69. The ASCII code advances by one per selected letter. Carries can change several wire cells at once.

The receiver samples exactly once in each ideal bit cell.

<a id="s114"></a>

# Lab 19    /    Implementation

## How Lab 19 works

The helper extracts low bits first. The slice drops both ends. enumerate starts the data index again at zero so the first bit contributes one when high.

```python
def lab19(x):
    byte = 0x41+x
    wire = [0]+bits(byte)+[1]
    rows = [(i,v,0 if i==0 else 2 if i==9 else 1) for i,v in enumerate(wire)]
    return trace("bit time|TX|role",rows,sum(b<<i for i,b in enumerate(wire[1:9])),
                 character=chr(byte),baud=9600,role="0 start, 1 data, 2 stop")
```

### Check every setting

Each pair gives the setting followed by the result for decoded byte. Check both rows against Compare all eight settings.

```
0 -> 65   1 -> 66   2 -> 67   3 -> 68
4 -> 69   5 -> 70   6 -> 71   7 -> 72
```

### Your third setting

At x = 1, Decoded byte = 66. The units bit falls and the twos bit rises. The weight 64 remains. Two changes produce a net increase of one.

### Extend the investigation

Compare C with D in time order and count how many data cells change.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/19-0.json. The second compares the model against the recorded sweep. See labs/19.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 19 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 19
```

<a id="s115"></a>

<a id="lesson-20"></a>

# Lab 20    /    Behavioral simulation

## A quiet parity alarm

A parity check can miss a changed character. Determine when even parity can miss a problem.

### Predict before opening the trace

Is an even count evidence that the received byte matches the sent byte?

Append one parity bit to byte 0x53. Toggle the first x data positions. Add the received ones, including parity, and keep the remainder modulo two.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 08 and Lab 20. Read the control labeled Changed bits.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Count ones in sent across positions 0 through 8. Position 8 is the parity bit. Compare sent and received at 0 and compute the new count's remainder after division by two.

3. Save the first CSV. Select Compare x = 2 or set x to 2 and run again. Flip two positions. Read changed separately from the alarm. Confirm that the received byte differs even when the parity check is quiet.

4. Save the second CSV. What does a zero alarm tell you?

### If the result looks wrong

The changed column identifies each edit because the simulation knows the original. A receiver given only the received column would lack that comparison.

### Try a third setting, x = 0

Choose zero changes. What distinguishes this recording from the two-change case?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled Parity alarm before checking the worked example.

<a id="s116"></a>

# Lab 20    /    Evidence

## Read the trace for Lab 20

Figure 20 shows the first setting. The bottom axis is labeled position. Follow the last strip, labeled changed. Each strip has its own scale. The heading compares the two summaries.

![Figure 20](../figures/20.svg)

Figure 20. A quiet parity alarm. Behavioral simulation. The traces show x = 1.

### Check two records

At x = 1, record 2 of 9 gives position = 1, sent = 1, received = 1, changed = 0.

At x = 2, record 2 of 9 gives position = 1, sent = 1, received = 0, changed = 1.

The first differing row has position = 1. Read across from the left. The first field to change is received, from 1 to 0.

### Account for the result

The original 0x53 contains four ones and its even parity bit is zero. The two lowest bits are both one. Changing the first leaves three ones and an alarm. Changing both leaves two ones and no alarm.

At x = 1, the result for parity alarm was 1. At x = 2, it was 0. An even number of toggles preserves the parity of the total even when the data are wrong.

Framing errors are outside this test.

<a id="s117"></a>

# Lab 20    /    Implementation

## How Lab 20 works

The loop toggles the first x data bits. The appended bit makes the original count even. The return expression tests the whole received list including that bit.

```python
def lab20(x):
    data = bits(0x53)
    sent = data+[sum(data)%2]
    got = sent.copy()
    for i in range(x):
        got[i] ^= 1
    return trace("position|sent|received|changed",[(i,a,b,a^b) for i,(a,
            b) in enumerate(zip(sent,got))],sum(got)%2)
```

### Check every setting

Each pair gives the setting followed by the result for parity alarm. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 0   3 -> 1
4 -> 0   5 -> 1   6 -> 0   7 -> 1
```

### Your third setting

At x = 0, Parity alarm = 0. Both alarms are zero. Only the clean recording has no marked positions in changed.

### Extend the investigation

Compare one changed data bit with a changed parity bit alone.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/20-1.json. The second compares the model against the recorded sweep. See labs/20.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 20 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 20
```

<a id="s118"></a>

# Chapter 08    /    Discussion

## Check your reasoning

### Lab 19. Read a letter from a wire

How long does the complete frame occupy?

Ten bit periods at 9600 bits per second give about 1.042 milliseconds. Count both framing bits when estimating throughput.

Compare C with D in time order and count how many data cells change.

0x43 XOR 0x44 gives 0x07. The first three data cells change and both framing cells remain fixed.

### Lab 20. A quiet parity alarm

What does a zero alarm tell you?

The count is even. Zero errors and two errors can both yield this answer. Use a stronger frame check when multiple bit changes matter.

Compare one changed data bit with a changed parity bit alone.

Both raise the alarm. Parity alone provides no position information, so the receiver cannot tell which one occurred.

### Chapter review

A line stays high. Has the sender transmitted repeated ones?

With this framing, a start bit is necessary. A steady high level is consistent with an idle transmitter.

### What to remember

Timing identifies the cells. The frame assigns their roles. A correct count of ones cannot by itself confirm either the boundary or the intended character.

<a id="s119"></a>

# Chapter 08    /    Design problem

## How many readings fit before the deadline?

The logger must send a report in at most 25 milliseconds. It sends 24 characters at 9,600 bits per second. Each character uses one start bit, eight data bits and one stop bit. A colleague proposes adding one parity bit to every character. Decide which design meets the deadline and how much room remains for a pause.

### Worked solution

One second contains 1,000 milliseconds. In 25 milliseconds the line can carry 240 bits at this rate. Without parity, 24 groups of ten bits use all 240. The last stop bit finishes exactly at the deadline if transmission begins immediately and characters follow one another without a gap.

Parity adds 24 more bits. Sending 264 bits takes 27.5 milliseconds. This misses the deadline by 2.5 milliseconds even before any pauses.

### Work backward from the budget

With eleven bits per character, 21 complete characters use 231 bits and leave nine bit times. Those nine bit times amount to 0.9375 milliseconds. A twenty-second character would require 242 bits. If the report cannot shrink, the line would need to carry at least 10,560 bits per second with no pauses.

### Decide what parity buys

Lab 20 flags the one-bit change and misses the two-bit change. If both must be detected, adding a parity bit fails the reliability requirement as well as the original time budget. Write the two requirements separately before changing the report format.

### Records for this problem

[Lab 19. Read a letter from a wire](#s112)    100

[Lab 20. A quiet parity alarm](#s115)    103

<a id="s120"></a>

# Chapter 09

## Two ways to share a clock

### Before you start

Use the frame boundaries in Chapter 8. A clock synchronizes a transfer. A shared line is released when a participant stops pulling it low.

### Learning objectives

Separate the two directions of a clocked exchange, identify who provides an acknowledgment and determine when a competing sender withdraws.

Use Table 9 to distinguish the last address bit, direction, acknowledgment and stop.

Table 9. Lab 22 at x = 2. The ninth clock.

| event | SCL | SDA | sample |
| ---: | ---: | ---: | ---: |
| 15 | 1 | 0 | 1 |
| 17 | 1 | 0 | 1 |
| 18 | 0 | 0 | 0 |
| 19 | 1 | 0 | 1 |
| 21 | 1 | 0 | 0 |
| 22 | 1 | 1 | 0 |

SCL is the clock and SDA is the data line. With sample equal to 1, event 15 completes the seven address bits. Event 17 supplies the write direction. At event 19 the receiver holds the line low. Events 21 and 22 show a low-to-high data transition with the clock high.

### Decide from the evidence

A decoder reports nine address bits because it counts all nine high-clock samples. What address and direction should it report? What information does the ninth sample add?

### Worked answer

The first eight bits are 10010100. Remove the last 0 for a write. The remaining 1001010 has weights 64, 8 and 2, totaling 74 or 0x4A. The ninth low sample records acknowledgment of that address phase. It supplies no evidence that a later payload was accepted.

[Design problem. Two different meanings of a low wire](#s133)

[Lab 21. Two bytes on one clock](#s123)

[Lab 22. The ninth clock](#s126)

[Lab 23. When both controllers begin](#s129)

<a id="s121"></a>

# Chapter 09    /    Principles

## Clocked transfers and shared lines

A clock line makes the sampling instant visible. It still leaves several questions. Which edge matters? Which device drives the data? How do the two ends agree that a transfer has finished?

### Separate directions

The Serial Peripheral Interface, or SPI, commonly uses a controller clock, a select signal and separate outgoing and incoming data lines. MOSI (master out, slave in) labels data from the controller to the peripheral. MISO (master in, slave out) labels the return path. Clock polarity determines the resting level. Clock phase determines which edge captures data.

Use mode zero here. The clock rests low and the receiver samples on rising edges. Draw a vertical mark at each rise. Assemble the eight outgoing bits and the eight incoming bits separately. Both bytes traveled during the same eight clocks.

### Share a wire

On the Inter-Integrated Circuit bus, commonly written I2C, the data line SDA and clock line SCL use pull-ups in the basic open-drain arrangement. Participants pull low or release. A low drive wins. A falling data edge while the clock is high begins a transfer. A rising data edge while high ends it.

For our seven-bit write address, send seven bits followed by zero. The transmitter releases the data line for the ninth clock. A receiver can acknowledge by pulling low. Some protocol situations deliberately leave the line high, including the end of a read by a controller.

### Try it on paper

Draw the address transfer to 0x4A. The first eight sampled bits form 0x94 because the write direction contributes the last zero. Keep the ninth sample outside that byte. Use Lab 22 to check it.

### Review

Why does a controller compare the driven value with the wire?

For the ninth clock and the acknowledgment level on the two-wire bus, see [[8]](#s378).

<a id="s122"></a>

# Chapter 09    /    Worked tutorial

## Decide who owns a sample

Give one person a pencil and another a sheet of paper. At each clap the writer records a bit chosen by the partner. If both can send, you need either a separate channel for each direction or a rule for sharing. The first decision when reading a trace is which line carries the information of interest.

### Two lines sampled together

For the first arrangement draw an outgoing row and a returning row. Draw eight vertical strokes crossing both rows. The strokes stand for rising clock edges. Place one outgoing and one incoming bit under each stroke. Read each row from left to right using weights 128 down to 1. Eight clock periods can carry two different eight-bit words. A row for each half period in the recording gives sixteen rows but still only eight samples per direction.

### A shared line

For the second arrangement imagine a spring that holds a switch up. Either participant can press it down. A participant who lets go cannot force the switch up while the other is pressing. This is the point of the pull-up and open-drain model. The value 1 in a drive column means release.

For a write to the seven-bit address 0x4A, draw 1001010 followed by the write bit 0. The first eight samples therefore read 10010100. Give the receiver the next opportunity to pull the line low. Counting the ninth sample as part of the address would mix two participants' actions.

### When two senders begin together

Start with the two strings 010 and 011. Both participants observe the first two bits they intended. At the third bit one pulls low and the other releases. The participant that released observes zero and withdraws. Check the active columns to distinguish a participant that withdrew from one still sending a series of ones.

### At the bench

[Lab 21. Two bytes on one clock](#s123)    111

[Lab 22. The ninth clock](#s126)    114

[Lab 23. When both controllers begin](#s129)    117

<a id="s123"></a>

<a id="lesson-21"></a>

# Lab 21    /    Behavioral simulation

## Two bytes on one clock

The controller transmits a request while receiving an answer. Separate the two directions.

### Predict before opening the trace

How many independent bit pairs travel during sixteen half cycles?

In mode zero the clock rests low. Read output and return lines on rising edges, most significant bit first. The controller sends 0x90 plus x and the peripheral returns 0x32 plus x.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 09 and Lab 21. Read the control labeled Command offset.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Underline rows with sample equal to one. Read MOSI downward on those eight rows only. Then read MISO on exactly the same rows. Split each sequence into two groups of four.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. At the highest offset add seven to 0x90 and 0x32 separately. Check both against the sampled bytes. Compare the summary with the returning direction.

4. Save the second CSV. Why should the two decoders share an edge rule?

### If the result looks wrong

Repeated line levels on adjacent half cycles represent a held bit. Counting both rows as samples doubles the apparent frame length.

### Try a third setting, x = 1

Choose offset one. Which bits change relative to offset zero?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Reply byte before checking the worked example.

<a id="s124"></a>

# Lab 21    /    Evidence

## Read the trace for Lab 21

Figure 21 shows the first setting. The bottom axis is labeled half cycle. Follow the last strip, labeled sample. Each strip has its own scale. The heading compares the two summaries.

![Figure 21](../figures/21.svg)

Figure 21. Two bytes on one clock. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 8 of 16 gives half cycle = 7, SCLK = 1, MOSI = 1, MISO = 1, sample = 1.

At x = 7, record 8 of 16 gives half cycle = 7, SCLK = 1, MOSI = 1, MISO = 1, sample = 1.

The first differing row has half cycle = 8. Read across from the left. The first field to change is MISO, from 0 to 1.

### Account for the result

The first incoming byte is 00110010. Add 32, 16 and 2 to obtain 50. The second is 00111001. Add 32, 16, 8 and 1 to obtain 57. The outgoing command has a separate set of eight samples.

At x = 0, the result for reply byte was 50. At x = 7, it was 57. The command and reply advance together by design. The outgoing command is not a delayed copy of the reply.

Select is assumed active throughout a single transfer.

<a id="s125"></a>

# Lab 21    /    Implementation

## How Lab 21 works

Integer division by two chooses one data index for each pair of half cycles. The slice beginning at one with stride two takes the rising samples. The first incoming bit has weight 128.

```python
def lab21(x):
    tx = bits(0x90+x,range(7,-1,-1))
    rx = bits(0x32+x,range(7,-1,-1))
    rows = [(t,t%2,tx[t//2],rx[t//2],t%2) for t in range(16)]
    return trace("half cycle|SCLK|MOSI|MISO|sample",rows,sum(r[3]<<(7-i) for i,
            r in enumerate(rows[1::2])),
                 mode=0,command=0x90+x)
```

### Check every setting

Each pair gives the setting followed by the result for reply byte. Check both rows against Compare all eight settings.

```
0 -> 50   1 -> 51   2 -> 52   3 -> 53
4 -> 54   5 -> 55   6 -> 56   7 -> 57
```

### Your third setting

At x = 1, Reply byte = 51. Both starting bytes are even. Only their least significant bits rise. The new command is 0x91 and the reply is 0x33.

### Extend the investigation

At x = 0 write the first four incoming bits and the first four outgoing bits.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/21-0.json. The second compares the model against the recorded sweep. See labs/21.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 21 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 21
```

<a id="s126"></a>

<a id="lesson-22"></a>

# Lab 22    /    Behavioral simulation

## The ninth clock

Only one sensor responds to a scan of eight fictional addresses. Find it in the generated trace.

### Predict before opening the trace

Which of the nine samples belongs to the responding sensor?

Add x to 0x48, shift the address left and append zero for a write. Count eight rising samples then read the acknowledgment while the controller releases data.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 09 and Lab 22. Read the control labeled Address offset.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Read event 0 then 1 to find the start. Collect SDA only where sample is one. Group the first eight values and leave the final one in a separate box.

3. Save the first CSV. Select Compare x = 2 or set x to 2 and run again. Change the address to 0x4A. Confirm the first byte is 0x94. Compare event 19 with the previous recording. Follow events 20 to 22 to find the stop.

4. Save the second CSV. Which level confirms the address?

### If the result looks wrong

An acknowledged result of one corresponds to a low wire. The last event in the trace is a stop, several events after acknowledgment.

### Try a third setting, x = 0

Try the lowest address. What byte appears before the ninth sample?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled Acknowledged before checking the worked example.

<a id="s127"></a>

# Lab 22    /    Evidence

## Read the trace for Lab 22

Figure 22 shows the first setting. The bottom axis is labeled event. Follow the last strip, labeled sample. Each strip has its own scale. The heading compares the two summaries.

![Figure 22](../figures/22.svg)

Figure 22. The ninth clock. Behavioral simulation. The traces show x = 1.

### Check two records

At x = 1, record 20 of 23 gives event = 19, SCL = 1, SDA = 1, sample = 1.

At x = 2, record 20 of 23 gives event = 19, SCL = 1, SDA = 0, sample = 1.

The first differing row has event = 12. Read across from the left. The first field to change is SDA, from 0 to 1.

### Account for the result

The write bytes for 0x49 and 0x4A are 0x92 and 0x94. In the first trace the ninth data level stays high, so the acknowledgment flag is zero. In the second it falls low and the flag becomes one.

At x = 1, the result for acknowledged was 0. At x = 2, it was 1. Only the matching address causes the modeled peripheral to pull down the ninth bit.

No clock stretching, analog rise time or repeated start is modeled.

<a id="s128"></a>

# Lab 22    /    Implementation

## How Lab 22 works

The low direction bit comes from shifting the address. The final wave entry is high for an unmatched address. Subtracting that entry from one converts active-low signaling into a positive answer.

```python
def lab22(x):
    addr = 0x48+x
    # Low data while the clock is high starts the exchange. Release ends it.
    wave = [1,0]+bits(addr<<1,range(7,-1,-1))+[int(addr!=0x4A)]
    rows = [[0,1,1,0],[1,1,0,0]]
    for v in wave[2:]:
        rows.extend([[len(rows),0,v,0],[len(rows)+1,1,v,1]])
    rows.extend([[20,0,0,0],[21,1,0,0],[22,1,1,0]])
    return trace("event|SCL|SDA|sample",rows,1-wave[-1],address=hex(addr),
            direction="write")
```

### Check every setting

Each pair gives the setting followed by the result for acknowledged. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 0   2 -> 1   3 -> 0
4 -> 0   5 -> 0   6 -> 0   7 -> 0
```

### Your third setting

At x = 0, Acknowledged = 0. The address is 0x48. The write byte is 0x90 and the acknowledgment sample stays high.

### Extend the investigation

Reconstruct the first byte if the same address were followed by a read direction bit.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/22-1.json. The second compares the model against the recorded sweep. See labs/22.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 22 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 22
```

<a id="s129"></a>

<a id="lesson-23"></a>

# Lab 23    /    Behavioral simulation

## When both controllers begin

Two controllers share an open-drain bus. Decide who may keep transmitting after they disagree.

### Predict before opening the trace

Who stops participating when the controllers first disagree?

Compare 0x50 plus x against 0x54 from the most significant bit. A zero dominates a released line. A sender that releases and sees low withdraws.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 09 and Lab 23. Read the control labeled Address offset.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Write 0x53 and 0x54 as eight bits each. Begin at the high end. Find the first unequal pair and copy both drives, the shared level and the two active flags.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Make the two bytes equal. Trace the active flags through the last bit. Check how many senders remain, even if both released some earlier bits.

4. Save the second CSV. What if both addresses match?

### If the result looks wrong

Bit time counts upward from zero while weight counts downward from bit seven. Time 5 represents bit 2. A released line after withdrawal is not a fresh bid.

### Try a third setting, x = 5

Let A send 0x55 against 0x54. Who remains?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Remaining senders before checking the worked example.

<a id="s130"></a>

# Lab 23    /    Evidence

## Read the trace for Lab 23

Figure 23 shows the first setting. The bottom axis is labeled bit time. Follow the last strip, labeled B active. Each strip has its own scale. The heading compares the two summaries.

![Figure 23](../figures/23.svg)

Figure 23. When both controllers begin. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 6 of 8 gives bit time = 5, A drive = 0, B drive = 1, SDA = 0, A active = 1, B active = 0.

At x = 4, record 6 of 8 gives bit time = 5, A drive = 1, B drive = 1, SDA = 1, A active = 1, B active = 1.

The first differing row has bit time = 5. Read across from the left. The first field to change is A drive, from 0 to 1.

### Account for the result

At time 5 the bit of weight four is zero in 0x53 and one in 0x54. Controller B withdraws and only A remains. When both send 0x54, neither withdraws. The last active flags sum to two.

At x = 3, the result for remaining senders was 1. At x = 4, it was 2. Equal prefixes leave both controllers participating until the first disagreement.

Only a common arbitration interval is represented.

<a id="s131"></a>

# Lab 23    /    Implementation

## How Lab 23 works

An inactive sender contributes a release. AND gives the shared line. The cumulative AND on each active flag prevents a withdrawn participant from returning mid-byte.

```python
def lab23(x):
    a,b = bits(0x50+x,range(7,-1,-1)),bits(0x54,range(7,-1,-1))
    activeA = activeB = 1
    rows = []
    for i,(v,w) in enumerate(zip(a,b)):
        a_bus,b_bus = v if activeA else 1,w if activeB else 1
        line = a_bus & b_bus
        activeA &= int(v==line)
        activeB &= int(w==line)
        rows.append([i,a_bus,b_bus,line,activeA,activeB])
    return trace("bit time|A drive|B drive|SDA|A active|B active",rows,sum(rows[
            -1][-2:]))
```

### Check every setting

Each pair gives the setting followed by the result for remaining senders. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 1   2 -> 1   3 -> 1
4 -> 2   5 -> 1   6 -> 1   7 -> 1
```

### Your third setting

At x = 5, Remaining senders = 1. Only the last bit differs. A releases while B pulls low. B remains active.

### Extend the investigation

Compare 0x53 and 0x54. Locate the first disagreement counting the high bit as position seven.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/23-3.json. The second compares the model against the recorded sweep. See labs/23.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 23 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 23
```

<a id="s132"></a>

# Chapter 09    /    Discussion

## Check your reasoning

### Lab 21. Two bytes on one clock

Why should the two decoders share an edge rule?

A half-cycle shift can associate data with the wrong bit. Set polarity and phase before decoding and verify the clock count.

At x = 0 write the first four incoming bits and the first four outgoing bits.

The return byte begins 0011. The command begins 1001. Read each pair on the same rising edge.

### Lab 22. The ninth clock

Which level confirms the address?

Low on the ninth clock means acknowledgment. Only 0x4A is connected in this example. A high level alone cannot diagnose a broken sensor.

Reconstruct the first byte if the same address were followed by a read direction bit.

The seven-bit address 0x4A shifts to 0x94. A direction bit of one produces 0x95. The ninth clock remains separate.

### Lab 23. When both controllers begin

What if both addresses match?

Both remain active through this prefix. Arbitration can continue in later data. Address agreement alone cannot select a winner.

Compare 0x53 and 0x54. Locate the first disagreement counting the high bit as position seven.

Bit two differs first. The sender of 0x53 drives low and remains active. The other releases and withdraws.

### Chapter review

Why does a controller compare the driven value with the wire?

A controller releasing a one can observe another controller holding zero. It then yields arbitration while the winning message continues.

### What to remember

Count samples using the clock, then interpret them according to ownership of the data line. A low level can have different meanings in successive phases.

<a id="s133"></a>

# Chapter 09    /    Design problem

## Two different meanings of a low wire

Two traces contain a low data level while a clock is high. One observer calls it an acknowledgment. Another calls it the point where a controller lost arbitration. What information would distinguish these explanations? Reconstruct one example of each.

### Worked solution

In Lab 22 choose x = 2. The seven-bit address is 0x4A. Appending a zero for a write gives the transmitted byte 0x94. Read only the rows marked sample. The first eight levels are 1, 0, 0, 1, 0, 1, 0, 0. The ninth is low. Its position identifies the acknowledgment slot. The model reports a response.

### Reconstruct the contest

In Lab 23 at x = 3, controller A offers 0x53 and B offers 0x54. Write the bytes as 01010011 and 01010100. They agree through the first five places. In the sixth place A drives zero and B releases the line for one. The observed zero matches A. B sees a different value from the one it intended and withdraws.

At x = 4 both offer 0x54. Both remain active through the eight positions. The common trace cannot tell an observer how many controllers supplied the same sequence.

### Minimum record

Keep the clock position, the current phase of the exchange, each controller's intended level and the observed line. A single sampled low level without these labels cannot establish either explanation.

### Records for this problem

[Lab 22. The ninth clock](#s126)    114

[Lab 23. When both controllers begin](#s129)    117

<a id="s134"></a>

# Chapter 10

## Follow the test controller

### Before you start

Recall the clocked register in Chapter 2 and bit order in Chapter 8. A shift moves stored bits one place. A controller state determines what a clock will do.

### Learning objectives

Follow the test access port through a reset, distinguish the instruction and data paths and reconstruct an outgoing word.

Use Table 10 to reconstruct a captured word while another word enters.

Table 10. Lab 25 at x = 6. A four-bit scan register.

| clock | TDI | TDO | register |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 1 | 5 |
| 1 | 1 | 1 | 10 |
| 2 | 1 | 0 | 13 |
| 3 | 0 | 1 | 6 |

Test data in (TDI) supplies the new high bit. Test data out (TDO) gives the old low bit. Read outgoing bits 1, 1, 0, 1 with weights 1, 2, 4, 8. Their sum is 11. The register column is the state after each shift.

### Decide from the evidence

A student reports that the old word was 6 because the register reads 6 on the last line. Which observation would settle the disagreement without reading the starting register?

### Worked answer

Use the four outgoing bits to recover 11. Then read the incoming sequence 0, 1, 1, 0, giving 2 plus 4 or 6. Four shifts have displaced all four original positions. This explains why the last register agrees with the incoming value.

[Design problem. What does the first scan tell you?](#s144)

[Lab 24. Find reset from an unknown TAP state](#s137)

[Lab 25. A four-bit scan register](#s140)

<a id="s135"></a>

# Chapter 10    /    Principles

## State transitions and shifting

A boundary scan design puts storage near selected input and output pins. A chain can shift observations through a serial interface. Before interpreting a shifted bit, find out which register is active.

### States before data

The Joint Test Action Group name, JTAG, is commonly used for an interface with a test access port or TAP. The controller samples a test mode select signal (TMS) on a test clock. Its state determines whether a clock selects a path, captures a value, shifts it or updates the selected function.

The instruction register chooses an operation. A data register supplies the associated path. Capture copies an observation into shift storage. Shift moves the chain one bit. Update transfers the result where the selected operation defines it. A shifted value need not become active immediately.

### A four-bit example

Start with 1011. Shift toward the low end and insert a zero at the high end. The outgoing bit is one and the new contents are 0101. Repeat with a known input sequence. Record outgoing bits before changing the stored word.

Serial Wire Debug, or SWD, uses a different serial debug protocol. A real debugger also depends on device configuration, lifecycle policy and authorization. In manufacturing, development and field service, the allowed operations may differ. Keep debug permissions specific to the intended role and lifecycle.

### Try it on paper

Follow the virtual state sequence with the trace cursor. When you reach ShiftDR, find the TMS input that exits to Exit1DR. Pause there and decide which transition would reach UpdateDR.

### Review

Can a successful TAP trace establish that a product permits memory access?

See [[9]](#s379) for how a test access port and its instruction register length are described.

<a id="s136"></a>

# Chapter 10    /    Worked tutorial

## Read a state transition like a sentence

Draw four headings. Write clock, control, state before and state after. Read a completed line aloud. At clock zero, with the control high, the controller went from CaptureDR to Exit1DR. The next line must start in Exit1DR. This simple continuity test catches a skipped transition before you interpret any data.

### Use the state key

In the teaching model the numbers are names. The first group is 0 Reset and 1 Idle. The data register path is 2 SelectDR, 3 CaptureDR, 4 ShiftDR, 5 Exit1DR, 6 PauseDR, 7 Exit2DR and 8 UpdateDR. The instruction register path uses the same seven roles at 9 through 15 in order, with IR in place of DR.

The test mode select signal, abbreviated TMS, chooses one of two destinations. Find the row for the current state in the TAP list in models.py. The first number in the pair is the destination for zero and the second is for one. For state 4 the pair is 4 and 5. A low input keeps the controller shifting. A high input takes it to Exit1DR.

### Make a separate ledger for the data

Label the incoming bit TDI for test data in and the outgoing bit TDO for test data out. Write the old four-bit word, underline its rightmost bit and copy that bit to TDO. Slide the remaining three places to the right. Put the incoming bit on the left. The result is the next word.

Lab 24 follows the control path. Lab 25 assumes four shifts and studies only the data path. The two recordings start from independent conditions. Do not align their clock numbers as though they came from one capture.

### At the bench

[Lab 24. Find reset from an unknown TAP state](#s137)    125

[Lab 25. A four-bit scan register](#s140)    128

<a id="s137"></a>

<a id="lesson-24"></a>

# Lab 24    /    Behavioral simulation

## Find reset from an unknown TAP state

A captured state is uncertain. Work out how a virtual test access port reaches a known state.

### Predict before opening the trace

Will all initial states take exactly five clocks to reach reset?

Begin at state x plus three in STATES. Each clock chooses the zero or one successor in TAP. Trace five ones, then follow the data-register route to idle.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 10 and Lab 24. Read the control labeled Start index offset.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Use the Chapter 10 key. Start at state 3. For each of the first five high controls copy after into the next before box. Read the name shown under the slider.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Start instead at state 9. Mark the first row reaching state zero. Continue through the remaining high inputs and compare the routes from clock 5 onward.

4. Save the second CSV. What if the starting state was outside this sample?

### If the result looks wrong

Clock numbers begin at zero. The reported count includes the transition into reset. A visit on row 0 costs one clock.

### Try a third setting, x = 1

Start at ShiftDR. At which clock label does the first reset appear?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Clocks to reset before checking the worked example.

<a id="s138"></a>

# Lab 24    /    Evidence

## Read the trace for Lab 24

Figure 24 shows the first setting. The bottom axis is labeled clock. Follow the last strip, labeled after. Each strip has its own scale. The heading compares the two summaries.

![Figure 24](../figures/24.svg)

Figure 24. Find reset from an unknown TAP state. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 5 of 12 gives clock = 4, TMS = 1, before = 9, after = 0.

At x = 6, record 1 of 12 gives clock = 0, TMS = 1, before = 9, after = 0.

The first differing row has clock = 0. Read across from the left. The first field to change is before, from 3 to 9.

### Account for the result

From state 3 the high-input destinations are 5, 8, 2, 9 and 0. The first zero arrives on the fifth transition. From state 9 the first destination is already zero. Additional high inputs keep the state there.

At x = 0, the result for clocks to reset was 5. At x = 6, it was 1. Some starting states reach reset in fewer than five clocks. The five-clock sequence covers every starting state.

The virtual controller never operates debug pins or accesses a target.

<a id="s139"></a>

# Lab 24    /    Implementation

## How Lab 24 works

The current state selects a pair in TAP. The input bit selects one destination. next stops at the first reset, allowing the recording to continue beyond the measured event.

```python
def lab24(x):
    s = x+3
    rows = []
    for i,b in enumerate([1]*5+[0,1,0,0,1,1,0]):
        rows.append([i,b,s,TAP[s][b]])
        s = TAP[s][b]
    return trace("clock|TMS|before|after",rows,next(i+1 for i,r in enumerate(
            rows) if r[-1]==0),
                 path=[STATES[r[-1]] for r in rows])
```

### Check every setting

Each pair gives the setting followed by the result for clocks to reset. Check both rows against Compare all eight settings.

```
0 -> 5   1 -> 5   2 -> 4   3 -> 5
4 -> 4   5 -> 3   6 -> 1   7 -> 5
```

### Your third setting

At x = 1, Clocks to reset = 5. The path ends the five high inputs at Reset. Its first reset row is labeled 4, giving five clocks.

### Extend the investigation

From ShiftDR, write down the states reached under five consecutive high TMS values.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/24-0.json. The second compares the model against the recorded sweep. See labs/24.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 24 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 24
```

<a id="s140"></a>

<a id="lesson-25"></a>

# Lab 25    /    Behavioral simulation

## A four-bit scan register

A known value appears on the output while a new one enters. Recover both.

### Predict before opening the trace

Can the outgoing sequence tell you which new word is being loaded?

Start with binary 1011. Shift the low bit out, move the rest right and insert the next input at the high end. Send four low-first bits of x.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 10 and Lab 25. Read the control labeled Input nibble.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Write 1011 at the top of a page. For each clock copy the rightmost bit into TDO, erase it, then prefix TDI. Convert the new four places to decimal for the register column.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Repeat with six. Compare TDO row by row with the first trace, then compare the last register values. Reconstruct the original word from the four outgoing bits.

4. Save the second CSV. Does the first output show the first new input?

### If the result looks wrong

TDO is sampled before the shift. The register shown is the value after it. Always pad small numbers to four places.

### Try a third setting, x = 0

Load zero. Is the output already all zero on the first four clocks?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled New register before checking the worked example.

<a id="s141"></a>

# Lab 25    /    Evidence

## Read the trace for Lab 25

Figure 25 shows the first setting. The bottom axis is labeled clock. Follow the last strip, labeled register. Each strip has its own scale. The heading compares the two summaries.

![Figure 25](../figures/25.svg)

Figure 25. A four-bit scan register. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 2 of 4 gives clock = 1, TDI = 1, TDO = 1, register = 14.

At x = 6, record 2 of 4 gives clock = 1, TDI = 1, TDO = 1, register = 10.

The first differing row has clock = 0. Read across from the left. The first field to change is TDI, from 1 to 0.

### Account for the result

Starting from decimal 11, the four register values after shifts are 13, 14, 7 and 3 for input three. For input six they are 5, 10, 13 and 6. Read the last value in each list for the loaded word.

At x = 3, the result for new register was 3. At x = 6, it was 6. Four shifts replace all four stored bits. The output sequence still records the captured word.

The register is an isolated teaching model with no physical scan chain.

<a id="s142"></a>

# Lab 25    /    Implementation

## How Lab 25 works

The low-bit mask saves the outgoing bit. The shift by three puts the incoming bit at weight eight. OR joins it to the three retained bits.

```python
def lab25(x):
    reg = 0b1011
    rows = []
    for i,b in enumerate(bits(x)[:4]):
        out = reg&1
        reg = (reg>>1)|(b<<3)
        rows.append([i,b,out,reg])
    return trace("clock|TDI|TDO|register",rows,reg)
```

### Check every setting

Each pair gives the setting followed by the result for new register. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 2   3 -> 3
4 -> 4   5 -> 5   6 -> 6   7 -> 7
```

### Your third setting

At x = 0, New register = 0. The old word still leaves as 1, 1, 0, 1. After four incoming zeros the stored word is zero.

### Extend the investigation

Stop after two shifts with x = 3. What remains in the register?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/25-3.json. The second compares the model against the recorded sweep. See labs/25.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 25 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 25
```

<a id="s143"></a>

# Chapter 10    /    Discussion

## Check your reasoning

### Lab 24. Find reset from an unknown TAP state

What if the starting state was outside this sample?

Check all sixteen starting states with the same five high inputs. Each ends in reset. The displayed subset alone cannot establish the general result.

From ShiftDR, write down the states reached under five consecutive high TMS values.

Exit1DR, UpdateDR, SelectDR, SelectIR and Reset occur in order. Check each transition against the pair of successors.

### Lab 25. A four-bit scan register

Does the first output show the first new input?

It shows the old low bit. Four shifts reconstruct the old word on output while loading the new word.

Stop after two shifts with x = 3. What remains in the register?

The first two incoming bits are ones. The register moves from 1011 to 1101 and then 1110.

### Chapter review

Can a successful TAP trace establish that a product permits memory access?

The trace establishes state transitions in an educational machine. Access depends on other hardware and policy that the exercise does not implement.

### What to remember

Select a path before interpreting data. A capture, a shift and an update refer to different moments in the operation.

<a id="s144"></a>

# Chapter 10    /    Design problem

## What does the first scan tell you?

A four-bit register initially holds 1011. A student loads 0110, one bit at a time, starting with the least significant bit. The outgoing sequence is 1, 1, 0, 1. The student interprets this as a failed write. Decide which value the sequence describes and propose an independent readback.

### Worked solution

Copy the old low bit to the output before shifting. The first incoming zero enters at the left. After the shift the register holds 0101. The next incoming one gives 1010. A second one gives 1101. The last zero gives 0110.

Lab 25 at x = 6 shows these four register values as 5, 10, 13 and 6. The departing bits came from the initial contents. Read them in reverse order to recover 1011. The output observed during the load is exactly what a correct first scan predicts.

### Read back without losing the value

On paper, continue from 0110. Feed each departing low bit back into the high position. The four outputs are 0, 1, 1, 0. The successive states are 0011, 1001, 1100 and 0110. After one full rotation the stored value has returned.

### Watch the starting state

Running Lab 25 again initializes the register to 1011. That would repeat the first experiment. A physical readback claim would require evidence that state persisted between the load and readback. The second scan here is a calculation.

### Records for this problem

[Lab 25. A four-bit scan register](#s140)    128

<a id="s145"></a>

# Part 2    /    Review across chapters

## Which bytes crossed the boundary?

A student sends the seven characters COLD/07 from the supplied flat image to a display. The display shows the correct label. The student concludes that the correct firmware was loaded and that every byte arrived intact. Design a check that makes clear which parts of that claim can be tested.

### Worked solution

Begin at the source. For the optimized image, Lab 16 places read-only data at address 116. The seven printable bytes occupy 116 through 122. The section contains eight bytes. The last byte is zero. State whether the format sends seven characters or also sends the terminator.

### Predict the wire record

For the ten-bit frames in Lab 19, the seven characters take 70 bit times. At 9,600 bits per second this is about 7.292 milliseconds. Including the terminator takes 80 bit times, or about 8.333 milliseconds. These are calculated transmission times with no gaps.

Check the first character independently. C has value 67. The set places have weights 64, 2 and 1. In time order the eight data levels are 1, 1, 0, 0, 0, 0, 1, 0. Keep the start and stop levels separate.

### Decide what to accept

Compare the number of complete frames with the declared length and compare every decoded byte with the chosen image range. If the display hides a trailing zero, both transmissions could look identical. Even exact agreement proves only that these bytes were conveyed in the proposed test. Two builds could carry the same label. Identify the complete build separately before making a claim about the program.

### Records for this problem

[Lab 16. Where does the code actually live?](#s97)    85

[Lab 19. Read a letter from a wire](#s112)    100

[Lab 20. A quiet parity alarm](#s115)    103

<a id="s146"></a>

# Chapter 11

## Reconstruct a function you can check

### Before you start

Review the relation between files and addresses in Chapter 7. A symbol gives a program object a name. A disassembler translates instruction bytes into readable operations.

### Learning objectives

Distinguish text from printable coincidences and compare function size, section size and behavior in two compiled builds.

Use Table 11 to determine the extent of the optimized function accept.

Table 11. Lab 27 at x = 1. Recover the decision in accept.

| PC (bytes) | instruction bytes | return |
| ---: | ---: | ---: |
| 8 | 4 | 0 |
| 12 | 2 | 0 |
| 14 | 4 | 0 |
| 18 | 2 | 0 |
| 20 | 2 | 1 |

The program counter (PC) advances by the width of each instruction. The first instruction covers addresses 8 through 11. The next begins at 12. A return marker of 1 identifies the branch back to the caller in this listing.

### Decide from the evidence

The next function begins at 24. Does accept occupy sixteen bytes? Explain whether the label seen in the image affects this calculation.

### Worked answer

Add the widths 4, 2, 4, 2 and 2 to get 14. The interval begins at 8 and ends just before 22. The two bytes at 22 and 23 are outside the function symbol. The label belongs to a separate data section. Neither belongs in the function count.

[Design problem. Which program is smaller?](#s156)

[Lab 26. A label among instructions](#s149)

[Lab 27. Recover the decision in accept](#s152)

<a id="s147"></a>

# Chapter 11    /    Principles

## Evidence for a function boundary

Imagine receiving two builds of your own program with different file sizes. An engineer claims the larger one must do more work. You have the source, both images and a reproducible way to compare them.

### Give each byte a role

Start with the symbol table. It associates names with locations and, in this example, sizes. Find accept and identify its containing section. Convert its address into an offset within that section before asking a disassembler to decode bytes. A disassembler translates instruction encodings into assembly. A decompiler proposes a higher-level expression for the same behavior. Several expressions may lead to identical machine code.

A control-flow graph groups straight-line instructions into blocks with edges for possible transfers. A cross-reference identifies a possible use of another location. Find the call from reset to accept and trace the return to a store. A printable run in read-only storage without a reference deserves a different interpretation from a string passed to an output routine.

### Check a reconstruction

For the optimized function, start with input seven. The mask leaves seven. Subtraction yields zero. Counting leading zeros in a 32-bit zero gives 32. Shifting right five places leaves one. For input six, subtraction yields a word of ones. Its leading-zero count is zero. The result now agrees with the rejected case.

### Try it on paper

Compare Lab 16 with Lab 27. Count instructions in accept separately from bytes in the complete text section. A smaller function can live in a larger program. Check whether the caller still contains a loop.

### Review

Can recovered code reveal the original variable names?

Use [[7]](#s378) to tell section addresses from offsets and [[19]](#s381) to check which sections the disassembler selects.

<a id="s148"></a>

# Chapter 11    /    Worked tutorial

## Explain a listing with the source beside it

A string of readable characters can be an intentional label or an accidental sequence of instruction bytes. Make two columns headed Observation and Interpretation. Under Observation write the offset, exact characters and length. Under Interpretation write where you expect those bytes to live and how you think the program uses them. Keep alternatives until you have independent evidence.

### Give the label an address

The byte grid starts at offset zero. Scroll to its end. The last eight bytes of this build spell COLD/07 followed by a zero byte. Find label in firmware/logger.c. The used attribute asks the compiler to retain the object. Check the loop in reset. It writes permission decisions and a completion marker. There is no call there to print this text. Keeping a label and displaying a label are separate behaviors.

### Walk through the listed operations

Open Lab 27 and select the optimized build. In the assembly detail a number after a hash sign is a literal operand. Read and as a mask and subs as a subtraction that also sets status flags. The operation clz counts consecutive zeros from the most significant end. The operation lsrs shifts right, filling the vacated positions with zeros. Shifting right by five divides an unsigned value by 32 and discards the remainder.

After the mask there are only eight possible values. Subtracting seven gives zero in one case. For the seven smaller values the 32-bit representation of the negative difference has its high bit set. The leading-zero count is then zero. This explains all eight results without guessing which inputs are common.

### Check a size claim

Add the byte widths of instructions in the function, then compare that total with the entire .text section in Lab 16. A function, a section and a file have different boundaries. State the one your size claim refers to.

### At the bench

[Lab 26. A label among instructions](#s149)    137

[Lab 27. Recover the decision in accept](#s152)    140

<a id="s149"></a>

<a id="lesson-26"></a>

# Lab 26    /    Compiled teaching image

## A label among instructions

The build includes a product label. Separate plausible text from instruction bytes that happen to be printable.

### Predict before opening the trace

How could an instruction appear to be a message?

Scan the flat image for runs of printable ASCII at least x plus one bytes long. Compare the surviving offsets with .rodata and inspect the terminating byte.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 11 and Lab 26. Read the control labeled Minimum length less one.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Read the minimum as x plus one. Find the last candidate and compare its offset with .rodata in the optimized build of Lab 16. Inspect the byte just beyond its seven characters.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Raise the minimum to seven characters. Match the surviving label with firmware/logger.c. Check whether the reset routine actually sends the label anywhere.

4. Save the second CSV. Does the label prove that the processor displays it?

### If the result looks wrong

A pair of printable characters can occur inside instructions. Compare offsets with the section boundaries before assigning a purpose.

### Try a third setting, x = 7

Require eight printable characters. Why does a section of eight bytes yield no candidate?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Printable runs before checking the worked example.

<a id="s150"></a>

# Lab 26    /    Evidence

## Read the trace for Lab 26

Figure 26 shows the first setting. The bottom axis is labeled candidate. Follow the last strip, labeled length. Each strip has its own scale. The heading compares the two summaries.

![Figure 26](../figures/26.svg)

Figure 26. A label among instructions. Compiled teaching image. The traces show x = 1.

### Check two records

At x = 1, record 11 of 11 gives candidate = 10, offset = 116, length = 7.

At x = 6, record 1 of 1 gives candidate = 0, offset = 116, length = 7.

The first differing row has candidate = 0. Read across from the left. The first field to change is offset, from 20 to 116.

### Account for the result

The shorter minimum admits ten runs of two characters and one run of seven. Only the seven-character label survives the longer minimum. Offset 116 plus seven printable bytes puts the terminator at offset 123.

At x = 1, the result for printable runs was 11. At x = 6, it was 1. A length threshold removes many false candidates but can also hide a genuine short label.

The scan misses encoded text and strings split across regions.

<a id="s151"></a>

# Lab 26    /    Implementation

## How Lab 26 works

The expression looks for contiguous bytes from a space through a tilde. When no match exists the display uses a row with offset minus one and length zero. The summary counts real matches only.

```python
def lab26(x):
    import re
    raw = (FW/"logger2.bin").read_bytes()
    hits = list(re.finditer(rb"[ -~]{%d,}"%(x+1),raw))
    return trace("candidate|offset|length",[(i,m.start(),len(m[0])) for i,
            m in enumerate(hits)] or [(0,-1,0)],
                 len(hits),strings=[m[0].decode() for m in hits])
```

### Check every setting

Each pair gives the setting followed by the result for printable runs. Check both rows against Compare all eight settings.

```
0 -> 28   1 -> 11   2 -> 1   3 -> 1
4 -> 1   5 -> 1   6 -> 1   7 -> 0
```

### Your third setting

At x = 7, Printable runs = 0. The eighth byte is zero. Seven printable characters survive the earlier rule, but the terminator cannot extend that run.

### Extend the investigation

Locate the longest printable run, then increase the minimum by one and explain the empty list.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/26-1.json. The second compares the model against the recorded sweep. See labs/26.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 26 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 26
```

<a id="s152"></a>

<a id="lesson-27"></a>

# Lab 27    /    Compiled teaching image

## Recover the decision in accept

Two builds perform the same check. Recover the condition without relying on a branch mnemonic.

### Predict before opening the trace

Can fewer instructions occupy more bytes than their count suggests?

Use even x for the unoptimized image and odd x for the optimized one. Find the accept symbol, clear the Thumb tag, read its bytes and disassemble only its declared extent.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 11 and Lab 27. Read the control labeled Build selector.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Copy the unoptimized assembly detail. Put one tick beside each instruction and a second tally for its width. Locate the two changes to the stack pointer and the save and reload between them.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Repeat for the optimized file. Trace r0 for inputs 6 and 7 using Chapter 11. Compare the function total with the size of the entire text section in Lab 16.

4. Save the second CSV. Why might the faster-looking build still have a larger text section?

### If the result looks wrong

The assembly addresses are hexadecimal while the table uses decimal. The return at 0014 is at decimal address 20. A four-byte instruction still counts once.

### Try a third setting, x = 3

Choose selector 3. How many bytes belong to this function?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Instruction count before checking the worked example.

<a id="s153"></a>

# Lab 27    /    Evidence

## Read the trace for Lab 27

Figure 27 shows the first setting. The bottom axis is labeled PC (bytes). Follow the last strip, labeled return. Each strip has its own scale. The heading compares the two summaries.

![Figure 27](../figures/27.svg)

Figure 27. Recover the decision in accept. Compiled teaching image. The traces show x = 0.

### Check two records

At x = 0, record 9 of 9 gives PC (bytes) = 28, instruction bytes = 2, return = 1.

At x = 1, record 5 of 5 gives PC (bytes) = 20, instruction bytes = 2, return = 1.

The first differing row has PC (bytes) = 8. Read across from the left. The first field to change is instruction bytes, from 2 to 4.

### Account for the result

The first function has nine entries occupying 22 bytes. The second has five entries occupying 14 bytes. The two stack adjustments, store and reload account for the four extra entries in the first listing. These counts describe accept alone.

At x = 0, the result for instruction count was 9. At x = 1, it was 5. The optimized decision needs fewer instructions because it avoids saving an argument to the stack.

Instruction count alone gives no cycle count.

<a id="s154"></a>

# Lab 27    /    Implementation

## How Lab 27 works

The symbol supplies the start and size. The low state bit is cleared before subtracting the section address. This slice limits the disassembler to accept. The return marker recognizes bx in these listings.

```python
def lab27(x):
    from elftools.elf.elffile import ELFFile
    from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
    with image(x) as f:
        elf = ELFFile(f)
        sym = elf.get_section_by_name(".symtab").get_symbol_by_name("accept")[0]
        start = sym["st_value"] & ~1
        sec = elf.get_section_by_name(".text")
        offset = start-sec["sh_addr"]
        code = sec.data()[offset:offset+sym["st_size"]]
    ins = list(Cs(CS_ARCH_ARM, CS_MODE_THUMB).disasm(code,start))
    return trace("PC (bytes)|instruction bytes|return",[(i.address,i.size,int(
            i.mnemonic=="bx") ) for i in ins],
                 len(ins),assembly=[
            f"{i.address:04x}  {i.mnemonic} {i.op_str}" for i in ins])
```

### Check every setting

Each pair gives the setting followed by the result for instruction count. Check both rows against Compare all eight settings.

```
0 -> 9   1 -> 5   2 -> 9   3 -> 5
4 -> 9   5 -> 5   6 -> 9   7 -> 5
```

### Your third setting

At x = 3, Instruction count = 5. The optimized widths are 4, 2, 4, 2 and 2. They occupy fourteen bytes, ending just before address 22.

### Extend the investigation

Identify the return instruction and distinguish the alignment padding that follows it.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/27-0.json. The second compares the model against the recorded sweep. See labs/27.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 27 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 27
```

<a id="s155"></a>

# Chapter 11    /    Discussion

## Check your reasoning

### Lab 26. A label among instructions

Does the label prove that the processor displays it?

No. A retained constant can be unreferenced. Check the source and instruction references before inferring behavior.

Locate the longest printable run, then increase the minimum by one and explain the empty list.

COLD/07 contains seven printable characters. An eight-character requirement excludes the entire label.

### Lab 27. Recover the decision in accept

Why might the faster-looking build still have a larger text section?

Removing stack traffic shortens accept while unrolling the caller can increase total code size. Count both before claiming a space saving.

Identify the return instruction and distinguish the alignment padding that follows it.

The function returns through bx lr. The aligned next function may follow padding. The symbol size determines the analysis extent.

### Chapter review

Can recovered code reveal the original variable names?

Names may survive in symbols or debugging data. A plausible name invented by a decompiler is a hypothesis. Check the behavior independently.

### What to remember

Use the declared extent to bound decoding. Instruction count, byte count and execution time answer different questions.

<a id="s156"></a>

# Chapter 11    /    Design problem

## Which program is smaller?

A reviewer says that the optimized build must fit in less memory because the function accept has fewer instructions. The logger team has reserved 112 bytes for the entire flat image. Determine which build fits and explain how both observations can be true.

### Worked solution

Count bytes, first within the function. Lab 27 at x = 0 gives seven two-byte instructions and two four-byte instructions. That makes 22 bytes in nine instructions. At x = 1 there are three two-byte instructions and two four-byte instructions. That makes 14 bytes in five instructions.

The function has shrunk by eight bytes. Now change the boundary of the count. Lab 16 gives code section sizes of 92 and 108 bytes respectively. The rest of that section therefore occupies 70 bytes in the first build and 94 in the second. Its growth of 24 bytes exceeds the saving of eight.

### Check the whole image

Add the eight vector bytes and eight read-only bytes to each code size. The two flat images occupy 108 and 124 bytes. The first leaves four bytes free. The second exceeds the reservation by twelve.

### Explain the decision

Keep the first build if the 112-byte budget is mandatory and both builds meet the functional requirements. The measurement locates the growth outside accept. Attributing it to one particular optimization would require inspecting the remaining instructions and layout. A count of instructions in one function cannot settle that question.

### Records for this problem

[Lab 16. Where does the code actually live?](#s97)    85

[Lab 27. Recover the decision in accept](#s152)    140

<a id="s157"></a>

# Chapter 12

## An input can be legal and still not fit

### Before you start

Chapter 4 introduces arrays and memory. A buffer is a region reserved for data. Its capacity is the number of bytes available for a particular operation.

### Learning objectives

Check source and destination limits separately, detect overflow before narrowing a value and preserve evidence of a failed read.

Use Table 12 to identify the first excess byte and the writes permitted by the complete-record rule.

Table 12. Lab 28 at x = 4. One request beyond capacity.

| offset | requested | in buffer | safe copy |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 0 |
| 2 | 1 | 1 | 0 |
| 3 | 1 | 1 | 0 |
| 4 | 1 | 0 | 0 |
| 5 | 0 | 0 | 0 |

Offsets 0 through 3 fit the destination. Offset 4 is requested but lies outside it. Because the request is for five bytes, safe copy is zero even at offset 0. A count of one excess byte describes demand.

### Decide from the evidence

A different request declares four bytes. Only three arrived. Would a check based on this table alone be enough? Design a test that distinguishes refusal from an incomplete write.

### Worked answer

The four-byte destination is sufficient, but reading the fourth source byte would exceed availability. Set the destination to four recognizable bytes. Provide three different source bytes and claim four. Require failure and compare all four destination bytes with their original values. The host C test adds this source check.

[Design problem. Can an error look like a small request?](#s171)

[Lab 28. One request beyond capacity](#s160)

[Lab 29. The total becomes smaller](#s163)

[Lab 30. A missing sample is not a cold sample](#s166)

<a id="s158"></a>

# Chapter 12    /    Principles

## Capacity, arithmetic and missing data

You have four bytes of space and a message claiming five bytes of data. Decide what should happen to the old setting before writing any C. The answer determines where the first check belongs.

### Check the whole operation

A length field describes what the sender claims. It cannot establish how many bytes arrived or how many the destination can hold. Require the claimed length to fit both. If a text field requires a terminating zero, reserve room for it as well. An unbounded string copy gives the destination size no role in that decision.

For an unsigned counter, perform the capacity test before adding. A byte holding 250 has room for five more. Adding six and converting back to a byte produces zero. Testing that stored result against 255 can no longer reveal what happened.

### Use different kinds of evidence

Source review can expose a missing check even if no current test triggers it. A sanitizer adds checks to a compiled program and reports particular errors when the affected path executes. A regression test names a behavior that must continue to hold. Each answers a different question.

Try lengths zero, one below capacity, exactly capacity and one above. Fill the destination with a recognizable old value first. On refusal compare every byte with its original value. Also check the returned status. A correct error code can hide a partial write.

### Try it on paper

Ask a partner to review the proposed input check using a buffer of capacity four. Test claims for lengths three, four and five. Require the destination and status to agree about failure.

### Review

How should a missing sample appear in a report?

Consult [[4]](#s377) for compiler instrumentation and [[18]](#s381) for the distinct roles of source review and executable testing.

<a id="s159"></a>

# Chapter 12    /    Worked tutorial

## Design the refusal before the copy

Imagine a courier arrives with three sealed packets. The label says four. Four spaces are available on the shelf. The shelf can hold the declared delivery, yet the courier cannot supply it. Reverse the situation. Five packets arrive with an accurate label and only four spaces. Now the source is sufficient but the destination is too small.

### Build a contract

Write down the declared count, the number actually available and the capacity. For the optional C record exercise require a positive count and check it against both limits. An accepted operation copies exactly the count. A refused operation reports failure and leaves all destination bytes as they were. If a different format permits an empty record, decide explicitly what success means for zero.

Put A, B, C and D in four boxes as the old value. Try a record of length five. A program that replaces the first four entries before detecting the problem has broken the contract even if it reports failure. A test that checks only the return code would miss this.

### Preserve information until the decision

An unsigned eight-bit counter has 256 patterns, from zero to 255. At 250 there are five steps left. A proposed addition of six is already too large. Testing the available room works without ever having to store 256 in a byte.

The same principle applies to a missing sensor reading. Once a program replaces an unsuccessful read with a plausible older number and discards the validity flag, a later display cannot reconstruct what happened. Retain the acquisition time of the older value and mark the failed attempt separately. A useful test deliberately makes the last good reading match the value the operator expects to see.

### At the bench

[Lab 28. One request beyond capacity](#s160)    148

[Lab 29. The total becomes smaller](#s163)    151

[Lab 30. A missing sample is not a cold sample](#s166)    154

<a id="s160"></a>

<a id="lesson-28"></a>

# Lab 28    /    Behavioral simulation

## One request beyond capacity

An incoming record claims x plus one bytes. The logger has four bytes free. Compare accepting a prefix with rejecting the whole record.

### Predict before opening the trace

If the last byte will not fit, should the first byte be written?

Mark requested offsets and legal offsets separately. Count requested bytes outside the buffer. On failure require the destination to remain untouched.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 12 and Lab 28. Read the control labeled Length less one.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Label four boxes 0 to 3. With the declared length four mark each requested offset. Compare each mark with in buffer and safe copy.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Request five bytes. Find the first excess offset, then go back to offset zero and check safe copy. Count how many writes the all-or-nothing rule allows.

4. Save the second CSV. Why might copying only the first four be wrong?

### If the result looks wrong

Excess bytes counts unmet demand. A result of one does not mean one byte was actually written outside the buffer.

### Try a third setting, x = 0

Request a single byte. Which legal positions remain untouched?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 0 and record the value labeled Excess bytes before checking the worked example.

<a id="s161"></a>

# Lab 28    /    Evidence

## Read the trace for Lab 28

Figure 28 shows the first setting. The bottom axis is labeled offset. Follow the last strip, labeled safe copy. Each strip has its own scale. The heading compares the two summaries.

![Figure 28](../figures/28.svg)

Figure 28. One request beyond capacity. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 4 of 8 gives offset = 3, requested = 1, in buffer = 1, safe copy = 1.

At x = 4, record 5 of 8 gives offset = 4, requested = 1, in buffer = 0, safe copy = 0.

The first differing row has offset = 0. Read across from the left. The first field to change is safe copy, from 1 to 0.

### Account for the result

Four requested bytes occupy offsets 0 through 3, all legal. A fifth reaches offset 4. The excess count is one. Under the whole-record rule even the first four writes are suppressed for that request.

At x = 3, the result for excess bytes was 0. At x = 4, it was 1. The rejected request exceeds capacity by one. A partial copy would turn a failed operation into a state change.

The model records attempted writes. It never writes outside an allocated object.

<a id="s162"></a>

# Lab 28    /    Implementation

## How Lab 28 works

The last condition combines a per-position test with a check on the entire length. If the whole request fails, the last column stays zero even for legal offsets.

```python
def lab28(x):
    length = x+1
    rows = [(i,int(i<length),int(i<4),int(i<length and length<=4)) for i in range(
            8)]
    return trace("offset|requested|in buffer|safe copy",rows,max(0,length-4))
```

### Check every setting

Each pair gives the setting followed by the result for excess bytes. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 0   2 -> 0   3 -> 0
4 -> 1   5 -> 2   6 -> 3   7 -> 4
```

### Your third setting

At x = 0, Excess bytes = 0. Only offset 0 is requested. Positions 1, 2 and 3 are available but unused.

### Extend the investigation

Try an available length of three with a declared length of four in the host C exercise.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/28-3.json. The second compares the model against the recorded sweep. See labs/28.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 28 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 28
```

<a id="s163"></a>

<a id="lesson-29"></a>

# Lab 29    /    Behavioral simulation

## The total becomes smaller

A byte counter at 250 grows by a small amount. Decide whether the next addition fits.

### Predict before opening the trace

When does a larger addition produce a smaller stored number?

Compute the wide total for every increment through x. Keep its low eight bits and flag any sum above 255 before conversion.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 12 and Lab 29. Read the control labeled Increment.

2. Set x to 5 and choose Run experiment. Expand Raw observations. Read the last row at increment 5. Count remaining room by subtracting 250 from 255. Record the largest safe increment and the flag beside it.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Increase the upper limit by one. The trace grows. Compare just the extra row with the preceding one and account for the discarded weight of 256.

4. Save the second CSV. What guard avoids the conversion error?

### If the result looks wrong

The first six rows agree because the second experiment includes the first. Look at the new last row before concluding that nothing changed.

### Try a third setting, x = 7

Continue through seven. Does a stored one imply an addition of one?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Stored total before checking the worked example.

<a id="s164"></a>

# Lab 29    /    Evidence

## Read the trace for Lab 29

Figure 29 shows the first setting. The bottom axis is labeled increment. Follow the last strip, labeled overflow. Each strip has its own scale. The heading compares the two summaries.

![Figure 29](../figures/29.svg)

Figure 29. The total becomes smaller. Behavioral simulation. The traces show x = 5.

### Check two records

At x = 5, record 6 of 6 gives increment = 5, wide sum = 255, byte sum = 255, overflow = 0.

At x = 6, record 7 of 7 gives increment = 6, wide sum = 256, byte sum = 0, overflow = 1.

The common rows agree up to this point. The first unmatched increment is 6, present only at x = 6.

### Account for the result

The five-unit increment gives 255. The sixth yields 256 before conversion. Removing the weight 256 leaves zero. Retain the overflow indicator whenever showing that stored zero.

At x = 5, the result for stored total was 255. At x = 6, it was 0. The byte result drops at 256 because its high bit lies outside the destination width.

Unsigned byte conversion is modeled. Do not generalize to signed overflow in C.

<a id="s165"></a>

# Lab 29    /    Implementation

## How Lab 29 works

The wide sum is kept for comparison. The mask 255 retains eight bits. The summary uses the stored result at the selected endpoint, even when overflow is true.

```python
def lab29(x):
    rows = [(n,250+n,(250+n)&255,int(250+n>255)) for n in range(x+1)]
    return trace("increment|wide sum|byte sum|overflow",rows,(250+x)&255)
```

### Check every setting

Each pair gives the setting followed by the result for stored total. Check both rows against Compare all eight settings.

```
0 -> 250   1 -> 251   2 -> 252   3 -> 253
4 -> 254   5 -> 255   6 -> 0   7 -> 1
```

### Your third setting

At x = 7, Stored total = 1. The wide total is 257 and the retained byte is one. The overflow flag is needed to distinguish this history.

### Extend the investigation

Decide whether moving the guard after conversion can distinguish a wrapped zero from an original zero.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/29-5.json. The second compares the model against the recorded sweep. See labs/29.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 29 --x 5
.\.venv\Scripts\python.exe lab.py test --lab 29
```

<a id="s166"></a>

<a id="lesson-30"></a>

# Lab 30    /    Behavioral simulation

## A missing sample is not a cold sample

One sensor read fails. An operator sees a plausible old temperature. Find the hidden gap.

### Predict before opening the trace

Could a value in the cache predate every successful observation in this run?

Start the cache at two. At tick t a successful read gives two plus t. Compare holding the previous value with publishing a missing marker and an alarm.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 12 and Lab 30. Read the control labeled Failure tick.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Start at tick zero and locate valid equal to zero. Compare cache with the initialized value of two. Record alarm and reported separately.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Move failure to tick 6. Copy the successful reading just before the gap and the first one after it. Write the acquisition tick beside the cached value during failure.

4. Save the second CSV. Why avoid using minus one in a real temperature field?

### If the result looks wrong

The stale value summary shows the cache during failure. The reported column uses a missing marker instead. Confusing the columns hides the gap.

### Try a third setting, x = 1

Fail at tick 1. How can this produce the same stale value as failure at tick 0?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Stale value before checking the worked example.

<a id="s167"></a>

# Lab 30    /    Evidence

## Read the trace for Lab 30

Figure 30 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled reported. Each strip has its own scale. The heading compares the two summaries.

![Figure 30](../figures/30.svg)

Figure 30. A missing sample is not a cold sample. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 1 of 10 gives tick = 0, valid = 0, cache = 2, alarm = 1, reported = -1.

At x = 6, record 7 of 10 gives tick = 6, valid = 0, cache = 7, alarm = 1, reported = -1.

The first differing row has tick = 0. Read across from the left. The first field to change is valid, from 0 to 1.

### Account for the result

The initialized cache at tick 0 contains two. Before a failure at tick 6, the last successful read was at tick 5. Adding two to five gives seven. Both failure rows report the missing marker even though the cached values differ.

At x = 0, the result for stale value was 2. At x = 6, it was 7. A later fault may display a more recent cached reading. Its plausibility makes the error harder to notice.

The marker is unambiguous only for this nonnegative series.

<a id="s168"></a>

# Lab 30    /    Implementation

## How Lab 30 works

The assignment to last occurs only on a successful read. The conditional expression for reported chooses minus one on failure. The tuple keeps both values so the distinction can be tested.

```python
def lab30(x):
    last = 2
    rows = []
    for t in range(10):
        ok = t!=x
        if ok:
            last = 2+t
        rows.append([t,int(ok),last,int(not ok),last if ok else -1])
    return trace("tick|valid|cache|alarm|reported",rows,rows[x][2],missing=-1)
```

### Check every setting

Each pair gives the setting followed by the result for stale value. Check both rows against Compare all eight settings.

```
0 -> 2   1 -> 2   2 -> 3   3 -> 4
4 -> 5   5 -> 6   6 -> 7   7 -> 8
```

### Your third setting

At x = 1, Stale value = 2. A valid read at tick 0 supplies two. The same number was used to initialize the cache. The histories differ even though the summaries agree.

### Extend the investigation

Design a trace that separates two identical fresh readings from a failed second read.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/30-0.json. The second compares the model against the recorded sweep. See labs/30.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 30 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 30
```

<a id="s169"></a>

# Chapter 12    /    Discussion

## Check your reasoning

### Lab 28. One request beyond capacity

Why might copying only the first four be wrong?

A prefix can be interpreted as a complete setting. Reject a malformed record before changing any state unless the format explicitly permits truncation.

Try an available length of three with a declared length of four in the host C exercise.

A destination of four is sufficient but the source only offers three. The repaired function returns failure and preserves every destination byte.

### Lab 29. The total becomes smaller

What guard avoids the conversion error?

Require the increment to be at most 255 minus the old total. Otherwise report overflow and preserve the old value.

Decide whether moving the guard after conversion can distinguish a wrapped zero from an original zero.

The same stored zero represents two histories. Check the wide value before conversion or retain an independent overflow flag.

### Lab 30. A missing sample is not a cold sample

Why avoid using minus one in a real temperature field?

Minus one can be a real reading. Store validity separately and retain the original timestamp for old values.

Design a trace that separates two identical fresh readings from a failed second read.

Record a validity bit and acquisition timestamp with each reading. The second fresh read advances time even if the number is unchanged.

### Chapter review

How should a missing sample appear in a report?

Retain its time, mark it invalid and distinguish any cached value from a new observation.

### What to remember

Check the entire operation before changing state. Preserve length, validity and timing information long enough to explain a refusal.

<a id="s170"></a>

# Chapter 12    /    Decision diagram

## Does the destination change on refusal?

Read Diagram 3 once for each offset in the trace. The first decision concerns the whole request. The second asks whether this particular offset belongs to that request. The requested length is one more than the setting in Lab 28.

![Diagram 3. Select an offset. Length at most 4? If no, no bytes copied. If yes, continue. Offset requested? If no, leave this byte. If yes, copy this byte.](../figures/decision-3.svg)

Diagram 3. An all-or-nothing copy into a four-byte destination.

With setting 2, the request is for three bytes. The first test passes at every offset. Offsets 0, 1 and 2 are selected. Offset 3 still belongs to the destination but lies outside the request. The model sets the safe copy flag to 0 there.

### Test a different case

At setting 4 the excess is one byte. A student concludes that the first four bytes were copied. Which trace columns settle the question?

### Check your reasoning

The request is for five bytes. The first decision fails before any per-byte selection can authorize a write. The requested column contains five ones, the in buffer column contains four and the safe copy column contains none. The excess counts the size mismatch. It does not count writes.

<a id="s171"></a>

# Chapter 12    /    Design problem

## Can an error look like a small request?

A logger has room for 255 bytes. It already holds 250. An incoming record asks to append six more. A proposed implementation stores the total in one unsigned byte and then compares that total with the capacity. Predict the decision and write a rule that can refuse the request before changing any data.

### Worked solution

An unsigned byte has 256 different values, from 0 through 255. The exact total is 256. Lab 29 at x = 6 shows that the byte sum is zero. A comparison of that byte with 255 can never report a larger value. The information needed for the decision has already disappeared.

### Compare before adding

First verify that the recorded occupancy is between zero and the capacity. There are then five bytes free. Require a nonnegative request no larger than five. With a request of five, the last occupied index will be 254. With six, refuse the whole request and leave the prior occupancy and contents unchanged.

If the occupancy record itself says 260, stop before subtracting it from 255. An invalid starting state needs its own error response.

### Test the refusal

Copy the principle from Lab 28. Preload the destination with recognizable bytes and save a copy. After the rejected request, compare every byte and the reported length with the saved state. Also run the five-byte case and verify the appended data. A routine that always refuses would otherwise pass the preservation test.

### Records for this problem

[Lab 28. One request beyond capacity](#s160)    148

[Lab 29. The total becomes smaller](#s163)    151

<a id="s172"></a>

# Chapter 13

## Limit the damage of a mistake

### Before you start

Use masks from Chapter 2 and the refusal contract from Chapter 12. A slot is a storage area large enough to hold one complete copy of a record.

### Learning objectives

Translate duties into write permissions and compare the records visible to a reader during two interrupted updates.

Use Table 13 to compare visible bytes after two of four positions have been replaced.

Table 13. Lab 32 at x = 2. Power fails halfway through a setting.

| offset | old | in place | two slots |
| ---: | ---: | ---: | ---: |
| 0 | 8 | 4 | 8 |
| 1 | 8 | 4 | 8 |
| 2 | 8 | 8 | 8 |
| 3 | 8 | 8 | 8 |

The original record contains four eights. In place, the first two positions already contain fours. The last two still contain eights. With two slots the reader sees four eights because the active selector still points to the original copy.

### Decide from the evidence

If every individual value lies in the allowed range, can a range check detect the incomplete update? Which evidence should the reader require at cut 4?

### Worked answer

Both 4 and 8 are legal, so every byte passes. At cut 4 the candidate contains four fours, but the selector still points to the old record. Require an accepted complete record and the committed selector. In this model the visible change occurs at step 5.

[Design problem. Which copy may the display edit?](#s182)

[Lab 31. Protect the settings page](#s175)

[Lab 32. Power fails halfway through a setting](#s178)

<a id="s173"></a>

# Chapter 13    /    Principles

## Permissions and durable changes

The display task formats measurements. Why can it write the alarm threshold? Start with a list of operations each task needs. Turn the list into a small permission map and test both sides of every boundary.

### Separate duties

Least privilege gives a component only the access it needs. A memory protection unit can enforce permissions for configured regions on supported processors. Region sizes, alignment, privilege modes and what happens on a fault all matter. A page diagram alone cannot enforce anything.

Treat a new configuration as a candidate. Parse it without changing the active record, check ranges and relationships, then commit. Keep validity metadata and a sequence number alongside persistent contents. Detect invalid states explicitly. A default policy that grants access on an unknown state turns an error into a permission.

### Survive an interrupted write

Suppose a four-byte setting changes from four copies of eight to four copies of four. An in-place write interrupted after two bytes leaves a mixed record. With two slots the reader continues to use the old one while the writer fills and checks the new one. The small decision about which slot is active now deserves the same care as the data.

Compiler warnings, bounds diagnostics and stack protection can expose mistakes or limit damage where supported. Keep a record of the actual build flags. A protection that depends on a runtime routine needs that routine in the embedded build.

### Try it on paper

Give the display task data access alone. Which single-bit change grants write access to settings? Try that mask in Lab 31 and check every address in the newly writable page.

### Review

Why keep an authorized write in a negative test suite?

Compare the recovery goals in [[1]](#s377) with the verification practices in [[18]](#s381). The two-slot rule is one example.

<a id="s174"></a>

# Chapter 13    /    Worked tutorial

## Specify what a reader is allowed to see

A display task reads recent samples and prepares text for a small screen. Give it a scratch area for temporary work. If a calculation goes wrong, which bytes should it still be unable to overwrite? Answer from the task's duties before looking at how the memory has been arranged.

### Draw boundaries that can be tested

Number twelve boxes from zero to eleven. Enclose each group of four. The first group is data, the second code and the third settings. For this model the display may write only to data. Put a tick above 0 through 3. Put a cross above the other eight boxes. This is the expected policy. Make a second row for the permissions actually granted.

Check addresses 3 and 4 together. A check on address 0 alone would miss a region rounded up to include code. Check 7 and 8 as well. Both must be denied for this task, even though they belong to different pages. A separate service task could have a different map. The lab covers writes only.

### Keep a partial update private

Imagine four fields printed on one form. The clerk can replace fields on the public copy one at a time or prepare a separate complete form before changing the public copy. A reader arriving halfway through the first procedure sees a mixture. In the second procedure the clerk needs a reliable way to say which form is current.

For the logger, write the two slot names A and B. Point to A. Fill B one byte at a time while keeping the pointer on A. Change the pointer only after B is complete and accepted. Lab 32 treats the pointer change as indivisible. Lab 37 asks what additional evidence a new firmware image needs before the change.

### At the bench

[Lab 31. Protect the settings page](#s175)    163

[Lab 32. Power fails halfway through a setting](#s178)    166

<a id="s175"></a>

<a id="lesson-31"></a>

# Lab 31    /    Behavioral simulation

## Protect the settings page

A task needs four data bytes but inherits access to code and settings. Reduce its permissions.

### Predict before opening the trace

Where is the first address that the task may write but should not?

Split twelve addresses into three pages. Read permission bits from low to high as data, code and settings. Count both excess grants and refused legitimate writes.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 13 and Lab 31. Read the control labeled Write mask.

2. Set x to 7 and choose Run experiment. Expand Raw observations. Divide the twelve addresses into groups of four. Under mask seven record the last legal data address and the first illegal code address. Count excess grants in both protected groups.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Keep only the low bit. Revisit addresses 3, 4, 7 and 8. Also check address 0 to ensure ordinary work remains possible.

4. Save the second CSV. Why is refusing everything also a failure?

### If the result looks wrong

A mismatch can be an extra permission or an unfair refusal. Label each direction before combining the counts.

### Try a third setting, x = 5

Use mask five. Where should a reviewer concentrate?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Wrong permissions before checking the worked example.

<a id="s176"></a>

# Lab 31    /    Evidence

## Read the trace for Lab 31

Figure 31 shows the first setting. The bottom axis is labeled address. Follow the last strip, labeled policy. Each strip has its own scale. The heading compares the two summaries.

![Figure 31](../figures/31.svg)

Figure 31. Protect the settings page. Behavioral simulation. The traces show x = 7.

### Check two records

At x = 7, record 9 of 12 gives address = 8, permitted = 1, policy = 0.

At x = 1, record 9 of 12 gives address = 8, permitted = 0, policy = 0.

The first differing row has address = 4. Read across from the left. The first field to change is permitted, from 1 to 0.

### Account for the result

The policy allows four addresses. Granting all twelve leaves eight extra grants across code and settings. Mask one grants only the four data addresses. There are then neither excess grants nor missing permissions.

At x = 7, the result for wrong permissions was 8. At x = 1, it was 0. A write mask can remove an illegal permission and accidentally remove a required one. Count the two mistakes separately.

This is a policy model without a physical memory protection unit.

<a id="s177"></a>

# Lab 31    /    Implementation

## How Lab 31 works

Integer division by four selects a page. A one shifted by that page number selects its permission bit. Comparing against address less than four defines the independent policy.

```python
def lab31(x):
    rows = [(a,int(bool(x&(1<<(a//4)))),int(a<4)) for a in range(12)]
    return trace("address|permitted|policy",rows,sum(a[1]!=a[2] for a in rows),
            pages=["data","code","settings"])
```

### Check every setting

Each pair gives the setting followed by the result for wrong permissions. Check both rows against Compare all eight settings.

```
0 -> 4   1 -> 0   2 -> 8   3 -> 4
4 -> 8   5 -> 4   6 -> 12   7 -> 8
```

### Your third setting

At x = 5, Wrong permissions = 4. Only the settings page is incorrectly writable. Addresses 8 through 11 account for all four errors.

### Extend the investigation

Compare masks zero and three. They tie in total errors. Which actions fail?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/31-7.json. The second compares the model against the recorded sweep. See labs/31.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 31 --x 7
.\.venv\Scripts\python.exe lab.py test --lab 31
```

<a id="s178"></a>

<a id="lesson-32"></a>

# Lab 32    /    Behavioral simulation

## Power fails halfway through a setting

Four identical bytes encode a setting. A restart should find one complete value, even if writing stopped early.

### Predict before opening the trace

Is a complete candidate always visible immediately?

Change one byte per step from 8 to 4. Compare an in-place update with a second slot that becomes visible at step five. Stop after each prefix.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 13 and Lab 32. Read the control labeled Completed steps.

2. Set x to 2 and choose Run experiment. Expand Raw observations. Stop after two writes. Read the in-place column from offset 0 to 3 and put a line where the value changes. Read the two-slot column in the same order.

3. Save the first CSV. Select Compare x = 5 or set x to 5 and run again. Continue to step five. Check all four positions under each scheme. Identify the step that changes the reader's selection rather than another byte.

4. Save the second CSV. What must survive for two slots to work?

### If the result looks wrong

The horizontal axis lists offsets within one record. Change x to move through time. A zero mixed-record flag can describe either a complete old or a complete new record.

### Try a third setting, x = 4

Pause after the last data write, before the selector change. Do the two readers agree?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 4 and record the value labeled Mixed record before checking the worked example.

<a id="s179"></a>

# Lab 32    /    Evidence

## Read the trace for Lab 32

Figure 32 shows the first setting. The bottom axis is labeled offset. Follow the last strip, labeled two slots. Each strip has its own scale. The heading compares the two summaries.

![Figure 32](../figures/32.svg)

Figure 32. Power fails halfway through a setting. Behavioral simulation. The traces show x = 2.

### Check two records

At x = 2, record 3 of 4 gives offset = 2, old = 8, in place = 8, two slots = 8.

At x = 5, record 3 of 4 gives offset = 2, old = 8, in place = 4, two slots = 4.

The first differing row has offset = 0. Read across from the left. The first field to change is two slots, from 8 to 4.

### Account for the result

After two steps the in-place bytes read 4, 4, 8, 8. Two distinct values set the mixed flag to one. After five steps only four remains as a byte value. The flag is zero and the separate selector has also changed.

At x = 2, the result for mixed record was 1. At x = 5, it was 0. Completing the last data write removes the mixed record. The separate slot stays invisible for another step.

Selector commitment is atomic by assumption.

<a id="s180"></a>

# Lab 32    /    Implementation

## How Lab 32 works

The condition i less than x controls individual writes. The shared comparison against five changes visibility for every offset together. A set counts distinct in-place values.

```python
def lab32(x):
    old = [8,8,8,8]
    new = [4,4,4,4]
    rows = [(i,old[i],new[i] if i<x else old[i],new[i] if x>=5 else old[
            i]) for i in range(4)]
    return trace("offset|old|in place|two slots",rows,int(len({r[
            2] for r in rows})>1))
```

### Check every setting

Each pair gives the setting followed by the result for mixed record. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 1   3 -> 1
4 -> 0   5 -> 0   6 -> 0   7 -> 0
```

### Your third setting

At x = 4, Mixed record = 0. No. Both see internally uniform records. The in-place value is four while the two-slot value is still eight.

### Extend the investigation

At step four compare the visible values of both storage schemes.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/32-2.json. The second compares the model against the recorded sweep. See labs/32.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 32 --x 2
.\.venv\Scripts\python.exe lab.py test --lab 32
```

<a id="s181"></a>

# Chapter 13    /    Discussion

## Check your reasoning

### Lab 31. Protect the settings page

Why is refusing everything also a failure?

The task must write the data page. A zero mask causes four false denials. Test a legitimate operation beside each refusal.

Compare masks zero and three. They tie in total errors. Which actions fail?

Zero denies the four data addresses. Three grants four code addresses. Identical counts hide opposite defects.

### Lab 32. Power fails halfway through a setting

What must survive for two slots to work?

The last committed record and an unambiguous selection record must survive together. A torn selector needs its own integrity rule.

At step four compare the visible values of both storage schemes.

In-place storage shows four copies of four. The old slot still shows four copies of eight until the selector commits.

### Chapter review

Why keep an authorized write in a negative test suite?

A design that denies everything can pass every refusal test and still fail its service requirement.

### What to remember

Restrict each writer to the bytes it needs. Separate the existence of candidate data from the decision to expose it.

<a id="s182"></a>

# Chapter 13    /    Design problem

## Which copy may the display edit?

In a proposed extension of the logger, a display may write its own data page and read the current settings. To show progress during an update, a designer suggests letting the display write one status byte on the settings page. Can the three page permissions in Lab 31 express this exception precisely?

### Worked solution

Addresses 0 through 3 hold data, 4 through 7 hold code and 8 through 11 hold settings. The display already needs mask 1 for its data. Giving it the settings permission adds 4, producing mask 5.

Check addresses 8, 9, 10 and 11. All four become writable. Relative to the original policy this produces four disagreements. Even if the proposed policy permits address 8, three unintended permissions remain. No choice of the page mask can separate four addresses that share the same permission bit.

### Move the boundary

Suppose a spare byte exists on the data page. Put a request indicator there, keep mask 1 and let the trusted update routine decide whether to act. The routine owns the settings page. It must treat the indicator as a request from the display, never as proof of permission.

### Test the handoff

Set the indicator during an incomplete update. In the two-slot example of Lab 32, interrupt after two writes. The selected record should still contain four old bytes. A progress display may reflect work in flight. The selected settings must follow the commit decision.

### Records for this problem

[Lab 31. Protect the settings page](#s175)    163

[Lab 32. Power fails halfway through a setting](#s178)    166

<a id="s183"></a>

# Chapter 14

## What a checksum cannot tell you

### Before you start

Distinguish the data and check fields in Chapter 8. A protected message carries a tag that a receiver checks using a key. The unchanged message is the control.

### Learning objectives

Distinguish a digest comparison from a decision to accept a protected message. Identify what is authenticated and what still needs a freshness policy.

Use Table 14 to separate the unchanged control from three changed-message tests.

Table 14. Lab 34 at x = 0. Accept only an intact message.

| case | changed | accepted |
| ---: | ---: | ---: |
| 0 | 0 | 1 |
| 1 | 1 | 0 |
| 2 | 1 | 0 |
| 8 | 1 | 0 |

Case 0 passes. Each other displayed case changes the lowest bit in a different ciphertext byte. The receiver withholds the reading on rejection. The selected rows show decisions alone. A live run generates new key material.

### Decide from the evidence

A report claims one changed record passed because the acceptance total is one. Which denominator belongs in a report about changed records? Would a valid record from yesterday be covered?

### Worked answer

Separate the unchanged control first. Of the eight changed records, zero pass. One of one unchanged controls passes. These tests concern modifications within a single call. There is no clock or stored sequence in this receiver, so the experiment cannot decide whether a genuine record is recent.

[Design problem. A correct record from the wrong journey](#s193)

[Lab 33. A fingerprint for a reading](#s186)

[Lab 34. Accept only an intact message](#s189)

<a id="s184"></a>

# Chapter 14    /    Principles

## Integrity, authenticity and context

Two copies of a record have different fingerprints. You know they differ. You still do not know which copy came from the logger. Select the operation by the question you need answered.

### Choose the evidence

A cryptographic hash maps bytes to a fixed-length digest. An independently trusted expected digest helps identify a particular record. A message authentication code uses a shared secret to let holders check integrity and origin within that group. Anyone who can create the code needs appropriate authority.

Symmetric encryption uses shared secret material to protect confidentiality. An authenticated encryption mode also checks integrity of the ciphertext and any associated data. In the exercise the version context is authenticated even though it is not encrypted. The receiver waits for successful verification before using the reading.

Asymmetric systems separate public and private operations. A digital signature lets a holder of a private signing key endorse a message that others can verify with the corresponding public key. Some other asymmetric schemes support encryption or key agreement. These roles require appropriate algorithms and key management.

### Follow a key through its life

Use an established library and an operating system source of cryptographic randomness. Identify where keys are generated, who installs trusted public keys, how replacements arrive and what happens after retirement. A nonce is a per-operation value. For the authenticated encryption mode used here, use a different nonce for each encryption under a given key. Use the original nonce for decryption.

### Try it on paper

Ask which bytes are authenticated. Try Lab 34 with a bit change at each extreme of a byte. The tampered inputs should be refused in both cases. The experiment checks the receiver's use of the library.

### Review

Why can a deterministic lesson use fresh keys?

For signature operations see [[10]](#s379) and for standard test inputs see [[20]](#s381). Check the separate nonce and associated-data rules for authenticated encryption in [[23]](#s382).

<a id="s185"></a>

# Chapter 14    /    Worked tutorial

## Write the receiver's decision first

The display reads temperature=6. Two files that display those characters may contain different bytes. One might end in a line break and another in a zero byte. Before comparing files, agree on the exact sequence of bytes, the meaning of the fields and whether a terminator is included.

### Choose what to compare

For an exact local comparison put the two byte sequences side by side and check their lengths and contents. For a distributed copy you may instead have a previously trusted digest, a short fixed-size result computed from the original bytes. Record where that expected value came from. A digest supplied alongside a file by an unknown sender does not establish who approved the file.

Lab 33 uses the Secure Hash Algorithm with a 256-bit digest, usually called SHA-256. Thirty-two bytes make 256 bits. The exercise compares prepared examples from the standard library. Its count describes these records only.

### Decide when a reading becomes usable

Lab 34 uses the Advanced Encryption Standard in Galois/Counter Mode, abbreviated AES-GCM. Imagine a receiver with two trays, one for unopened records and one for readings approved for use. The receiver supplies a library with the complete protected record, its nonce, the shared key and the agreed context. The short label v1 is associated data. Both ends must agree on it even though it is visible.

Only an authenticated result may enter the second tray. On a failed check, leave the application value unchanged and report failure without interpreting partial data. The exercises store the outcome of the check. They do not store key material.

### Ask about time separately

A genuine observation from yesterday can still be inappropriate for today's alarm. An application needs its own freshness rule, such as an authenticated sequence number compared with a remembered accepted value. No freshness decision is included in the message lab.

### At the bench

[Lab 33. A fingerprint for a reading](#s186)    174

[Lab 34. Accept only an intact message](#s189)    177

<a id="s186"></a>

<a id="lesson-33"></a>

# Lab 33    /    Library verification

## A fingerprint for a reading

Two text displays look alike but one record includes an extra byte. Test whether they are identical.

### Predict before opening the trace

Does appending a byte of value zero leave the input length unchanged?

Hash the bytes for temperature=6, then append the single numeric byte x and hash again. XOR paired digest bytes and count the set bits.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 14 and Lab 33. Read the control labeled Appended byte.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Write the literal temperature=6 and count its characters. Draw one more box for the numeric zero byte. In the first digest row compare 124 and 186 as eight-bit values.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Choose three. Confirm that the original column is unchanged. Add the first few bit counts, then use all 32 rows for the complete count. Keep the two input descriptions with the results.

4. Save the second CSV. Why does appending zero still matter?

### If the result looks wrong

The row numbers belong to the digest. Row zero is not the first character of the reading. The appended byte is a single number, not its printed spelling.

### Try a third setting, x = 1

Append numeric one. How many bytes do you compare on each side?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Different digest bits before checking the worked example.

<a id="s187"></a>

# Lab 33    /    Evidence

## Read the trace for Lab 33

Figure 33 shows the first setting. The bottom axis is labeled offset. Follow the last strip, labeled different bits. Each strip has its own scale. The heading compares the two summaries.

![Figure 33](../figures/33.svg)

Figure 33. A fingerprint for a reading. Library verification. The traces show x = 0.

### Check two records

At x = 0, record 1 of 32 gives offset = 0, original = 124, appended = 186, different bits = 4.

At x = 3, record 1 of 32 gives offset = 0, original = 124, appended = 53, different bits = 3.

The first differing row has offset = 0. Read across from the left. The first field to change is appended, from 186 to 53.

### Account for the result

At offset zero, 124 is 01111100 and 186 is 10111010. Four positions differ. Repeat over the 32 pairs and add the counts. The first row contributes four of 122 in the first recording and three of 131 in the second.

At x = 0, the result for different digest bits was 122. At x = 3, it was 131. The digest comparison concerns two precise byte sequences. Different distances do not rank the quality of the algorithm.

The observed distance describes one pair. It cannot measure cryptographic strength.

<a id="s188"></a>

# Lab 33    /    Implementation

## How Lab 33 works

bytes with a one-element list produces one byte. The library computes both digests. XOR marks differing positions within each pair and bit_count counts those positions.

```python
def lab33(x):
    payload = b"temperature=6"
    a,b = sha256(payload).digest(),sha256(payload+bytes([x])).digest()
    rows = [(i,u,v,(u^v).bit_count()) for i,(u,v) in enumerate(zip(a,b))]
    return trace("offset|original|appended|different bits",rows,sum(r[
            -1] for r in rows),algorithm="SHA-256")
```

### Check every setting

Each pair gives the setting followed by the result for different digest bits. Check both rows against Compare all eight settings.

```
0 -> 122   1 -> 154   2 -> 138   3 -> 131
4 -> 123   5 -> 132   6 -> 139   7 -> 111
```

### Your third setting

At x = 1, Different digest bits = 154. Both digests still contain 32 bytes. The input lengths differ by one. This comparison concerns the serialized messages only.

### Extend the investigation

Repeat the check after serializing decimal zero as a text character. Describe the changed input.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/33-0.json. The second compares the model against the recorded sweep. See labs/33.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 33 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 33
```

<a id="s189"></a>

<a id="lesson-34"></a>

# Lab 34    /    Library verification

## Accept only an intact message

One original message and eight damaged copies arrive. Determine which may be used.

### Predict before opening the trace

Which row is the unchanged control needed to interpret a refusal?

Encrypt the public word reading! once with fresh key material, a random nonce and a v1 context. Change one bit of a different ciphertext byte per trial. Release data only after library verification.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 14 and Lab 34. Read the control labeled Bit position.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Identify case 0 and check that it is accepted. In cases 1 through 8 mark every changed record. Count accepted original and changed records separately.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Choose the other end of the bit range. Compare the complete decision columns. Confirm that the unchanged control succeeds in both runs.

4. Save the second CSV. Why can independent runs have the same decisions?

### If the result looks wrong

The setting chooses a bit position. The case chooses which of the eight message bytes is changed. Identical decisions are expected across these settings.

### Try a third setting, x = 3

Choose bit three. How many unchanged records are present in this run?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Accepted records before checking the worked example.

<a id="s190"></a>

# Lab 34    /    Evidence

## Read the trace for Lab 34

Figure 34 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled accepted. Each strip has its own scale. The heading compares the two summaries.

![Figure 34](../figures/34.svg)

Figure 34. Accept only an intact message. Library verification. The traces show x = 0.

### Check two records

At x = 0, record 2 of 9 gives case = 1, changed = 1, accepted = 0.

At x = 7, record 2 of 9 gives case = 1, changed = 1, accepted = 0.

Both settings produce the same decision rows. The selected bit position changes, while only the receiver's decision is recorded.

### Account for the result

For each selected bit, case 0 contributes one acceptance. The eight changed cases contribute zero each. The total is one out of nine, with no acceptance among the eight changed cases. Keep the control out of the changed-case denominator.

At x = 0, the result for accepted records was 1. At x = 7, it was 1. Each run contains a single valid record. The changed copies fail authentication irrespective of the selected bit.

The exercise omits provisioning and storage of long-lived keys.

<a id="s191"></a>

# Lab 34    /    Implementation

## How Lab 34 works

The library authenticates before returning the reading. The exception handler records a failed check as false. Each comparison starts with a fresh copy of the original protected record.

```python
def lab34(x):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.exceptions import InvalidTag
    # Fresh key and nonce for each call. Only decisions are recorded.
    import secrets
    box = AESGCM(AESGCM.generate_key(bit_length=128))
    nonce = secrets.token_bytes(12)
    record = box.encrypt(nonce,b"reading!",b"v1")
    rows = []
    for i in range(9):
        copy = bytearray(record)
        if i:
            copy[i-1] ^= 1<<x
        try:
            ok = box.decrypt(nonce,bytes(copy),b"v1")==b"reading!"
        except InvalidTag:
            ok = False
        rows.append([i,int(i>0),int(ok)])
    return trace("case|changed|accepted",rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for accepted records. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 1   2 -> 1   3 -> 1
4 -> 1   5 -> 1   6 -> 1   7 -> 1
```

### Your third setting

At x = 3, Accepted records = 1. One. Case 0 is the control. Eight separate copies of the same protected record each undergo one change. They are closely related test cases.

### Extend the investigation

List the information a receiver must agree on before opening this record.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/34-0.json. The second compares the model against the recorded sweep. See labs/34.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 34 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 34
```

<a id="s192"></a>

# Chapter 14    /    Discussion

## Check your reasoning

### Lab 33. A fingerprint for a reading

Why does appending zero still matter?

The byte sequence is longer. A hash processes the supplied length including zeros. Store any expected digest in a trusted location.

Repeat the check after serializing decimal zero as a text character. Describe the changed input.

The character adds byte 0x30. The original condition adds byte 0x00. Record the serialization before comparing digests.

### Lab 34. Accept only an intact message

Why can independent runs have the same decisions?

The checks record acceptance alone. Fresh keys and nonces change ciphertext while the untampered record remains valid. Never reuse a nonce with a key.

List the information a receiver must agree on before opening this record.

The two ends need the same key, nonce, authenticated context and complete ciphertext with its tag. A receiver also needs an independent freshness policy.

### Chapter review

Why can a deterministic lesson use fresh keys?

The recorded outcome is the accept or reject decision. It is reproducible even when the ciphertext and signature vary.

### What to remember

State exactly what was checked, which key was trusted and whether the application also checked freshness. A count without the control labels can reverse the interpretation.

<a id="s193"></a>

# Chapter 14    /    Design problem

## A correct record from the wrong journey

The receiver displays an intact temperature record from yesterday alongside today's shipment. The record passed the library check when it was created. What would the receiving application have to know before it could use that record as evidence about today's shipment?

### Worked solution

Separate three questions. Did the record pass verification under the intended key and context? Which shipment did the sender associate with it? Has the receiver already accounted for this reading? A positive answer to the first question leaves the other two open.

In Lab 34 the accompanying context is the fixed label v1. Inspect row 0 and rows 1 through 8 at one setting. Only the original is accepted. None of those rows carries a shipment number or a sequence history. The experiment therefore cannot demonstrate either association with today's shipment or freshness.

### Specify the application rule

For a paper design, bind a shipment identifier and reading number to the authenticated record. Maintain the expected shipment and next number at the receiver. Suppose it expects shipment 12, reading 41. A verified record for shipment 11 remains outside the current shipment. A second copy of reading 40 is already accounted for.

### Handle a gap

Reading 42 arrives first. Under a strict in-order rule, hold it and flag the missing 41. A policy that allows reordering needs a way to remember which numbers it has seen. State what happens to that memory after a restart. These are requirements for an extension to the application.

### Records for this problem

[Lab 34. Accept only an intact message](#s189)    177

<a id="s194"></a>

# Chapter 15

## The update that never finished

### Before you start

Review the two-slot design in Chapter 13 and the role of verification in Chapter 14. A trial runs a candidate while retaining the earlier confirmed choice.

### Learning objectives

Trace a signed version through policy and health checks. Identify the first interruption point at which the candidate survives a restart.

Use Table 15 to separate completion of a write from a durable boot decision.

Table 15. Lab 37 at x = 5. Pull the power at every step.

| cut after step | written | checked | trial | confirmed | restart version |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | 0 | 0 | 0 | 3 |
| 3 | 1 | 0 | 0 | 0 | 3 |
| 4 | 1 | 1 | 0 | 0 | 3 |
| 5 | 1 | 1 | 1 | 0 | 3 |
| 6 | 1 | 1 | 1 | 1 | 4 |

Written becomes 1 at step 3. Checked follows at 4 and trial at 5. The table contains several possible cut points. Setting 5 selects only one of them for the headline. Read across that row to see why the trial still restarts the old version.

### Decide from the evidence

Two restart logs both end in version 3 after step 6. One image was damaged. The other was intact but failed its trial. Which two fields identify the paths?

### Worked answer

For damage, verification fails. Checked and trial both remain 0. For poor health, checked and trial are both 1 but confirmed remains 0. The restart selection agrees. These intermediate flags identify the reason. Compare the same cut in all three scenarios.

[Design problem. When should the minimum version change?](#s208)

[Lab 35. Which image may start?](#s197)

[Lab 36. Yesterday's authentic update](#s200)

[Lab 37. Pull the power at every step](#s203)

<a id="s195"></a>

# Chapter 15    /    Principles

## Verification, trial and confirmation

The logger receives a correct update, starts it once and loses power. On restart the new file is still there. Has it earned the right to replace the old one?

### Ask three questions in order

First establish a root of trust, the initial key and code the design relies on. Each verified component can check the next component before passing control. This sequence is a chain of trust. In the laboratory a freshly generated key pair stands in for provisioning.

Second, verify what was signed. Serialize the version as four bytes in a fixed order. Append the exact image bytes. Verify the signature over this record and only then interpret the version for policy. A file that was authentic last year may be below today's minimum permitted version.

Third, distinguish the candidate from the last confirmed image. A verified file can still crash. Trial startup must test the functions needed for safe operation. A successful trial can authorize a durable commitment. Coordinate the version floor with recovery so that the last usable image does not become ineligible prematurely.

### Investigate the narrow gap

Version three is confirmed. Version four passes its signature check. The trial begins. Imagine a cut immediately before confirmation. A system that equates verification with confirmation selects four at the next boot. Our policy selects three. The difference concerns the evidence of health, even though the bytes and signature are identical.

### Try it on paper

Use Lab 37 to investigate three separate decisions. Which row first contains a complete candidate? Which row records the successful check? Which row first changes what will start after a reset?

### Review

Which evidence would justify the later switch to four?

See [[1]](#s377) for firmware resilience, [[10]](#s379) for verification and [[20]](#s381) for test vectors. The trial and commit sequence belongs to this model.

<a id="s196"></a>

# Chapter 15    /    Worked tutorial

## Rehearse a restart with two cards

Label one card A, version 3, confirmed. Label the other B, version 4, candidate. Put a coin on A. The coin marks the choice that will survive a power cut. Keep a separate finger on the image running during a trial. Your finger can move before the coin does.

### Establish eligibility

A signature is checked against a public key the verifier already trusts. In this course the signed record begins with a four-byte version, most significant byte first. Version four is encoded as 00 00 00 04. The rest is the supplied image. The verification decision concerns the complete record. The minimum version rule then decides whether an authentic package is still eligible.

Make three candidate slips. One has an invalid signature, one is an authentic version two, and one is an authentic version four. With the minimum at three the first fails verification, the second fails policy and the third may proceed to trial. None of those decisions by itself moves the coin.

### Interrupt the procedure

Finish writing B. Check its record. Place your finger on B when the trial starts. Freeze there and remove your finger to imitate a power cut. The coin is still on A. Now repeat from the beginning and allow the trial to succeed. Move the coin as the single confirmation action. Remove your finger again. The choice now survives on B.

### Test the reason for a refusal

A damaged image and an unsuccessful health trial both leave the coin on A. To tell the two stories apart, inspect the first stage that differs from a healthy run. A record of the restart version alone discards that evidence. Use the three scenario buttons in Lab 37 and save the checked, trial and confirmed fields alongside the version.

### At the bench

[Lab 35. Which image may start?](#s197)    185

[Lab 36. Yesterday's authentic update](#s200)    188

[Lab 37. Pull the power at every step](#s203)    191

<a id="s197"></a>

<a id="lesson-35"></a>

# Lab 35    /    Library verification

## Which image may start?

A correct file, a changed file and files checked under the wrong public key enter a boot test.

### Predict before opening the trace

Which cases distinguish a changed file from a mismatched trust key?

Sign the four-byte version and the complete educational image together. Check each case against a trusted public key. Keep the version floor at zero to isolate signature behavior.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 15 and Lab 35. Read the control labeled Signed version.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Match cases 0 through 3 to original, edited, other key and both in the details. Read signature valid first and then boot. Mark the positive control.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Sign version four in the model. Compare the two failure causes at cases 1 and 2. Check whether the decision columns identify which cause occurred.

4. Save the second CSV. Can a valid signature guarantee the software is safe?

### If the result looks wrong

The slider selects a signed version. The minimum is fixed at zero. To change the minimum move to Lab 36.

### Try a third setting, x = 7

Select the highest signed version. Can the wrong-key case start because it is newer?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Accepted cases before checking the worked example.

<a id="s198"></a>

# Lab 35    /    Evidence

## Read the trace for Lab 35

Figure 35 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled boot. Each strip has its own scale. The heading compares the two summaries.

![Figure 35](../figures/35.svg)

Figure 35. Which image may start? Library verification. The traces show x = 0.

### Check two records

At x = 0, record 3 of 4 gives case = 2, signature valid = 0, boot = 0.

At x = 4, record 3 of 4 gives case = 2, signature valid = 0, boot = 0.

Both settings produce the same decision rows. Find the version in the details. Every version is eligible under the floor used here.

### Account for the result

The four boot flags are 1, 0, 0, 0 under each version. The four-byte version is signed anew for each example. No comparison reuses a signature from version zero to authorize version four.

At x = 0, the result for accepted cases was 1. At x = 4, it was 1. The version floor stays at zero. Each version therefore isolates the same signature decisions.

Trust is supplied in memory for one run. No immutable root is emulated.

<a id="s199"></a>

# Lab 35    /    Implementation

## How Lab 35 works

The low case bit selects an edited record. The next bit selects the other verification key. Each call to boot prepares a separate example and returns two decisions.

```python
def lab35(x):
    rows = [(i,*boot(x,bool(i&1),bool(i&2),0)) for i in range(4)]
    return trace("case|signature valid|boot",rows,sum(r[-1] for r in rows),
                 version=x,cases=["original","edited","other key","both"])
```

### Check every setting

Each pair gives the setting followed by the result for accepted cases. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 1   2 -> 1   3 -> 1
4 -> 1   5 -> 1   6 -> 1   7 -> 1
```

### Your third setting

At x = 7, Accepted cases = 1. No. Verification fails before version eligibility can grant permission. Only the original case starts.

### Extend the investigation

Compare a changed file with a valid file checked under a different public key. Can the error alone distinguish them?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/35-0.json. The second compares the model against the recorded sweep. See labs/35.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 35 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 35
```

<a id="s200"></a>

<a id="lesson-36"></a>

# Lab 36    /    Library verification

## Yesterday's authentic update

An older package has a valid signature. Decide whether it should replace the current image.

### Predict before opening the trace

Which authenticated versions stop qualifying when the minimum rises?

Verify versions zero through seven, then compare each authenticated version with the minimum x. Count equality as eligible. Keep the two decisions visible.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 15 and Lab 36. Read the control labeled Minimum version.

2. Set x to 3 and choose Run experiment. Expand Raw observations. At minimum three find the first boot value of one. Record the signature decisions immediately below the boundary and at equality. List every permitted version.

3. Save the first CSV. Select Compare x = 5 or set x to 5 and run again. Raise the minimum to five. Cross out only the versions that changed boot status. Check whether either lost its signature validity.

4. Save the second CSV. Why authenticate the version with the payload?

### If the result looks wrong

The horizontal axis is candidate version. The slider is the minimum. A zero boot output beside a valid signature is a possible policy decision.

### Try a third setting, x = 7

Use minimum seven. Is an update still possible within these cases?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Eligible versions before checking the worked example.

<a id="s201"></a>

# Lab 36    /    Evidence

## Read the trace for Lab 36

Figure 36 shows the first setting. The bottom axis is labeled version. Follow the last strip, labeled boot. Each strip has its own scale. The heading compares the two summaries.

![Figure 36](../figures/36.svg)

Figure 36. Yesterday's authentic update. Library verification. The traces show x = 3.

### Check two records

At x = 3, record 5 of 8 gives version = 4, signature valid = 1, boot = 1.

At x = 5, record 5 of 8 gives version = 4, signature valid = 1, boot = 0.

The first differing row has version = 3. Read across from the left. The first field to change is boot, from 1 to 0.

### Account for the result

The first eligible list is 3, 4, 5, 6, 7. Raising the floor to five removes 3 and 4. The three remaining versions are 5, 6 and 7. Every tested signature is still valid.

At x = 3, the result for eligible versions was 5. At x = 5, it was 3. Raising the floor excludes earlier signed versions. Signature validity stays unchanged.

The policy permits equal versions. Real devices need a defined reinstall rule.

<a id="s202"></a>

# Lab 36    /    Implementation

## How Lab 36 works

The loop presents every version to the same floor. The greater-than-or-equal comparison includes equality. Summing the boot column therefore counts eligible versions, including a possible reinstall.

```python
def lab36(x):
    rows = [(v,*boot(v,floor=x)) for v in range(8)]
    return trace("version|signature valid|boot",rows,sum(r[-1] for r in rows),
            minimum=x)
```

### Check every setting

Each pair gives the setting followed by the result for eligible versions. Check both rows against Compare all eight settings.

```
0 -> 8   1 -> 7   2 -> 6   3 -> 5
4 -> 4   5 -> 3   6 -> 2   7 -> 1
```

### Your third setting

At x = 7, Eligible versions = 1. Only version seven qualifies. A policy requiring a strictly greater version would admit none here.

### Extend the investigation

If the minimum is five, list the candidates and decide whether reinstallation is possible.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/36-3.json. The second compares the model against the recorded sweep. See labs/36.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 36 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 36
```

<a id="s203"></a>

<a id="lesson-37"></a>

# Lab 37    /    Library verification

## Pull the power at every step

An update writes a second slot. Decide when the previous version can safely give way to the new one.

### Predict before opening the trace

Which decision survives removal of power during an otherwise healthy trial?

Reserve at step one, write two pieces at two and three, verify at four, trial at five and confirm at six. Step seven preserves the decision. Select the row at x, then repeat with a failed trial.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 15 and Lab 37. Read the control labeled Completed steps.

2. Set x to 5 and choose Run experiment. Expand Raw observations. Choose Healthy. At cut 5, read written, checked, trial and confirmed in order. Record the active slot and restart version. Keep the candidate version separate.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Advance to cut 6. Repeat at the same cut with Damaged image and Failed trial. For each select Raw observations and trace backward to the first departure from Healthy. Restore Healthy before continuing.

4. Save the second CSV. Which row first justifies committing version four?

### If the result looks wrong

The plot includes all cuts in every run. The selected row changes the summary. A trial flag of one records that trial began. It does not certify success.

### Try a third setting, x = 4

Return to Healthy and stop after step four. What has been established?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 4 and record the value labeled Restart version before checking the worked example.

<a id="s204"></a>

# Lab 37    /    Evidence

## Read the trace for Lab 37

Figure 37 shows the first setting. The bottom axis is labeled cut after step. Follow the last strip, labeled restart version. Each strip has its own scale. The heading compares the two summaries.

![Figure 37](../figures/37.svg)

Figure 37. Pull the power at every step. Library verification. The traces show x = 5.

### Check two records

At x = 5, record 6 of 8 gives cut after step = 5, written = 1, checked = 1, trial = 1, confirmed = 0, restart version = 3.

At x = 6, record 7 of 8 gives cut after step = 6, written = 1, checked = 1, trial = 1, confirmed = 1, restart version = 4.

All eight cut rows are present in both traces. The selected cut determines which row supplies the restart version.

### Account for the result

The healthy row after step five ends in version 3. The next row has confirmed set and ends in version 4. Six cuts, numbered 0 through 5, still select 3. Cuts 6 and 7 select 4. Neither failed scenario ever changes its selection.

At x = 5, the result for restart version was 3. At x = 6, it was 4. Trial startup changes the running candidate. Only confirmation changes the durable restart choice.

Persistent state transitions are atomic. Real flash tearing and boot metadata need separate tests.

<a id="s205"></a>

# Lab 37    /    Implementation

## How Lab 37 works

The outer function collects every cut. The update helper starts from version three each time. A successful check allows a trial, and the healthy condition permits confirmation only at step six.

```python
def lab37(x):
    # Power loss after x complete steps. A is retained until B is confirmed.
    rows = []
    for n in range(8):
        state = update(n)
        rows.append([n,*state])
    return trace("cut after step|written|checked|trial|confirmed|restart version",
            rows,rows[x][-1],
                 selected_cut=x,active="B" if x>=6 else "A")
```

### Check every setting

Each pair gives the setting followed by the result for restart version. Check both rows against Compare all eight settings.

```
0 -> 3   1 -> 3   2 -> 3   3 -> 3
4 -> 3   5 -> 3   6 -> 4   7 -> 4
```

### Your third setting

At x = 4, Restart version = 3. The image is complete and checked. Trial and confirmation remain zero. Version three still owns the restart decision.

### Extend the investigation

At step six repeat the run with damage and with failed health. Locate the first differing flag in each run.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/37-5.json. The second compares the model against the recorded sweep. See labs/37.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 37 --x 5
.\.venv\Scripts\python.exe lab.py test --lab 37
```

<a id="s206"></a>

# Chapter 15    /    Discussion

## Check your reasoning

### Lab 35. Which image may start?

Can a valid signature guarantee the software is safe?

It authenticates bytes under an assumed trusted key. It says nothing about logic errors or version freshness. Test those separately.

Compare a changed file with a valid file checked under a different public key. Can the error alone distinguish them?

Both fail verification. Inspect the trusted key identity and the expected file independently before assigning a cause.

### Lab 36. Yesterday's authentic update

Why authenticate the version with the payload?

Otherwise the version would be a separate untrusted claim. Check the signed version and protect the persistent floor against loss.

If the minimum is five, list the candidates and decide whether reinstallation is possible.

Versions five, six and seven remain eligible. Equality permits reinstallation unless a separate rule forbids it.

### Lab 37. Pull the power at every step

Which row first justifies committing version four?

Step six follows both verification and a healthy trial. A cut after step five must still select three. A corrupted candidate never reaches trial.

At step six repeat the run with damage and with failed health. Locate the first differing flag in each run.

A damaged image fails verification at four. An unhealthy one reaches trial at five and fails to confirm at six. Both retain version three.

### Chapter review

Which evidence would justify the later switch to four?

A verified candidate meeting version policy, a successful health trial and a durable commit decision. The model assumes the last step is atomic.

### What to remember

A verified candidate can be eligible for a trial before it is eligible for durable selection. This argument assumes an indivisible confirmation step.

<a id="s207"></a>

# Chapter 15    /    Decision diagram

## Which slot supplies the next restart?

Use Diagram 4 to reconstruct the restart decision from the durable state in Lab 37. Checks passed means that the candidate is complete and the signature and version tests have succeeded. The switch requires a successful trial and a completed commit. The diagram summarizes the saved flags. It does not rerun verification at restart.

![Diagram 4. Read the saved state. Checks passed? If no, keep version 3. If yes, continue. Switch complete? If no, keep version 3. If yes, start version 4.](../figures/decision-4.svg)

Diagram 4. Restart selection after an interruption in the two-slot model.

A changed candidate fails verification at step 4. The healthy and failed-trial candidates both reach step 5 with the trial flag set. Only the healthy one can complete the switch at step 6. After step 5, both follow Yes and then No. Both restart version 3.

### Test a different case

Two runs both restart version 3 at step 7. In one, the checked flag is zero. In the other, checked and trial are one. Can the version alone distinguish the failures?

### Check your reasoning

No. The first run follows the left branch. The second passes the checks but has no confirmation. Inspect checked, trial and confirmed together. The conclusion depends on the assumption that a commit cannot be partly durable.

<a id="s208"></a>

# Chapter 15    /    Design problem

## When should the minimum version change?

The confirmed slot holds version 3. A version 4 candidate is available. The team proposes raising the minimum permitted version to 4 as soon as verification succeeds. A trial and a separate confirmation must still follow. Find the first interruption that makes this proposal unsafe for recovery.

### Worked solution

Trace Lab 37 with a healthy candidate. Writing finishes at step 3. Verification succeeds at step 4. A trial is recorded at step 5. Confirmation first appears at step 6. After step 4 the selected version is still 3.

Now apply the proposed rule on paper. Power fails just after the minimum is raised at step 4. Version 3 is the only confirmed image, but the new minimum excludes it. Version 4 has yet to pass its trial. Neither image satisfies both requirements.

### State the invariant

An invariant is a condition that must remain true after every completed operation. Require at least one confirmed image that meets the current minimum after every interruption.

Keep the old minimum through the trial. Make the new image recoverably confirmed before raising the minimum. If the two decisions are separate, check the state between them as well. That interval could permit an older version longer than intended.

### Test both outcomes

At step 6 compare a healthy and a failed trial. The supplied model selects 4 and 3 respectively. A new persistent minimum would need its own interruption tests. The existing model does not store that extra decision.

### Records for this problem

[Lab 36. Yesterday's authentic update](#s200)    188

[Lab 37. Pull the power at every step](#s203)    191

<a id="s209"></a>

# Part 3    /    Review across chapters

## May the old logger return to service?

An update request arrives while the logger is recording a shipment. Its length is acceptable, the signed candidate is version 4 and the confirmed installation is version 3. A power interruption follows a successful trial. The operator sees version 3 on restart. Decide whether to report a recovery failure.

### Worked solution

Ask for the last completed step. A successful trial alone does not identify the durable decision. Lab 37 selects version 3 at step 5 and version 4 at step 6 in the healthy case. For an interruption after step 5 the observed restart is expected. After a completed confirmation at step 6 it demands investigation.

### Separate evidence at each boundary

The length check addresses the receiving buffer. A record that fits could still belong to a different shipment. Verification addresses the designated bytes. A verified version can still fall below the installation minimum. A candidate that passes both checks can still fail its trial.

Keep a separate record of the requested length, verification result, candidate version, applicable minimum, trial outcome and durable selection. Logging only the final version would make several different paths indistinguishable.

### Make the decision conditional

If the cut was after step 5 and the minimum remained 3, let the previous confirmed installation resume under the model. Preserve the pending update for review. If the receiving team cannot establish the minimum or confirmation state, record the uncertainty and withhold clearance. A successful restart alone cannot establish compliance with the version policy.

### Records for this problem

[Lab 28. One request beyond capacity](#s160)    148

[Lab 36. Yesterday's authentic update](#s200)    188

[Lab 37. Pull the power at every step](#s203)    191

<a id="s210"></a>

# Chapter 16

## What the sampler actually sees

### Before you start

A period is the time for one complete repetition. A hertz is one cycle per second. A sine wave rises from zero, reaches a peak, returns through zero and reaches a trough.

### Learning objectives

Calculate the spacing between samples, show how two tones can produce the same samples and compare powers on a logarithmic scale.

Use Table 16 to compare two tones sampled eight times per second.

Table 16. Lab 38 at x = 1. Two tones with identical samples.

| sample | tone (a.u.) | higher tone (a.u.) |
| ---: | ---: | ---: |
| 0 | 0.0 | 0.0 |
| 1 | 1.0 | 1.0 |
| 2 | 0.0 | 0.0 |
| 3 | -1.0 | -1.0 |
| 4 | -0.0 | -0.0 |

Both columns use arbitrary amplitude units (a.u.). The tones complete 2 and 10 cycles per second. At the first nonzero sample time, one eighth of a second, they have turned one quarter and one and a quarter cycles. Both readings equal 1.

### Decide from the evidence

A student doubles the sampling rate to 16 per second while keeping the tones. Will the first sample after time zero distinguish them? Use the point on the cycle, without a calculator.

### Worked answer

The two turns are now 2 divided by 16 and 10 divided by 16, or one eighth and five eighths. These points lie half a turn apart. The first sine is positive and the second is negative. This new grid separates these two hypotheses. Other frequencies can still coincide.

[Design problem. Can you tell the two tones apart?](#s221)

[Lab 38. Two tones with identical samples](#s214)

[Lab 39. How loud is the signal?](#s217)

<a id="s211"></a>

# Chapter 16    /    Principles

## Sampling rate and signal power

A colleague sends you a line of zeros and says the source was quiet. Could a changing signal have produced the same samples? Set the sample rate to eight per second and picture a sine wave crossing zero four times a second in each direction.

### Start with units

A sample is one recorded value. A sampling frequency of eight hertz means a spacing of one eighth of a second. A tone completing one extra full cycle between observations reaches the same phase at every observation. This ambiguity is called aliasing. Band limiting and a suitable sampling rate help control it.

Physical equipment can show variations in current, electromagnetic fields and execution time. The observations depend on the implementation, environment, instrument bandwidth and trigger. Our signals use arbitrary amplitude units. We know the generating rule and can repeat the same random noise. A physical instrument would require calibration, uncertainty estimates and a description of the setup.

### Compare two powers

A symmetric sequence of positive and negative values can have an average of zero and still carry considerable energy. Square before averaging when estimating mean-square power. Compare signal power with noise power under the same convention. A ratio of one is zero decibels. A ratio of ten is ten decibels.

### Review

Can a smoother plot rescue information lost to sampling?

For statistical comparisons in the next chapter, see [[11]](#s379).

<a id="s212"></a>

# Chapter 16    /    Worked tutorial

## Take snapshots of a moving signal

Imagine watching the mark on a rotating wheel under a flashing light. If the wheel makes exactly one turn between flashes, the mark appears to stand still. The observation is accurate at each flash. It is your inference about what happened between flashes that needs care.

### Label the observation times

Draw nine dots from zero through one second, evenly spaced. There are eight gaps. A recorder taking eight samples per second reaches dot eight at the start of its next second. If you keep both endpoints in two adjacent blocks, you count their shared dot twice.

At two cycles per second, one gap is a quarter turn. Starting at a zero crossing, the sine values run zero, one, zero, minus one and back to zero. At ten cycles per second one gap is a whole turn plus a quarter. The additional full turn disappears from the observations. Try the motion with a pencil on a clock face before opening Lab 38.

### Distinguish level from power

Write minus two, two, minus two, two. The average is zero. Square each value before averaging and the result is four. Now write a separate disturbance sequence of one, one, minus one, minus one. Its mean square is one. The signal has four times this noise power under the common scaling used here.

A decibel expresses a ratio on a logarithmic scale. Multiplying the power ratio by ten adds ten decibels. A negative value is possible when the signal power is smaller than the noise power. In Lab 39 you can inspect the clean signal and noise separately because both were generated. That separation would require justification in a measured recording.

### At the bench

[Lab 38. Two tones with identical samples](#s214)    202

[Lab 39. How loud is the signal?](#s217)    205

<a id="s213"></a>

# Chapter 16    /    Calculations

## Work through the numbers

Use Equation (16.1) to calculate the sample spacing,

    h = 1 / f     (16.1)

where h is seconds between samples and f is the positive sampling rate in hertz. The reciprocal of eight hertz is 0.125 seconds.

Use Equation (16.2) to calculate the signal-to-noise ratio,

    S = 10 log10(P / Q)     (16.2)

where S is the power ratio in decibels. P and Q are positive signal and noise mean squares in the same units. The function log10 is the base-ten logarithm. Four times the noise power gives about 6.02 decibels.

### Count periods on the sampling grid

Take the first four sample times at eight samples per second. They are zero, 0.125, 0.250 and 0.375 seconds. At those instants, compare a one-hertz tone with a nine-hertz tone.

By the second observation the higher tone has made exactly one more complete turn. By the third it has made two more. Equal sampled phase persists even though the unsampled curves differ. Record which claim about frequency you could support if the generator were hidden.

Try a second experiment with a different sampling interval. A new grid may separate the two candidates. An independent bound on the frequency range is still needed before drawing a unique conclusion about an arbitrary source.

### Check your units

Sample spacing is in seconds. Frequency is in cycles per second. Their product gives cycles per sample. For a two-hertz tone on the eight-hertz grid the result is one quarter of a cycle per sample.

<a id="s214"></a>

<a id="lesson-38"></a>

# Lab 38    /    Synthetic observations

## Two tones with identical samples

Two different tones draw the same sampled curve. Determine what a recorder at eight samples per second loses.

### Predict before opening the trace

If a recorder draws the same curve twice, did it necessarily hear the same tone?

Use frequencies x plus one and eight higher. Compare sixteen sine samples index by index. Fold the lower frequency into the range zero through four.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 16 and Lab 38. Read the control labeled Frequency less one.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Write 2 Hz and 10 Hz above two columns. At sample 1 each tone has advanced by a quarter turn plus a whole number of turns. Copy both outputs through sample 4.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Change to 7 Hz and 15 Hz. Compare each row within this pair. For the folded label subtract seven from the sampling rate of eight.

4. Save the second CSV. What happens at a four-hertz sine with zero phase?

### If the result looks wrong

The label uses the known lower generator frequency. You cannot recover that generator uniquely by counting the zeros in the displayed trace. A printed negative zero is still zero.

### Try a third setting, x = 3

Choose 4 Hz. Could a recording of zero amplitude also fit these samples?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Folded frequency in Hz before checking the worked example.

<a id="s215"></a>

# Lab 38    /    Evidence

## Read the trace for Lab 38

Figure 38 shows the first setting. The bottom axis is labeled sample. Follow the last strip, labeled higher tone (a.u.). Each strip has its own scale. The heading compares the two summaries.

![Figure 38](../figures/38.svg)

Figure 38. Two tones with identical samples. Synthetic observations. The traces show x = 1.

### Check two records

At x = 1, record 2 of 16 gives sample = 1, tone (a.u.) = 1.0, higher tone (a.u.) = 1.0.

At x = 6, record 2 of 16 gives sample = 1, tone (a.u.) = -0.707107, higher tone (a.u.) = -0.707107.

The first differing row has sample = 1. Read across from the left. The first field to change is tone (a.u.), from 1.0 to -0.707107.

### Account for the result

For the first pair the lower frequency 2 is below half the sample rate. For the next pair, seven cycles per second appear one cycle short of eight. The folded magnitude is one hertz. Its sampled phase progression is reversed relative to a positive one-hertz sine.

At x = 1, the result for folded frequency in hz was 2. At x = 6, it was 1. Tones separated by the sample rate accumulate an extra whole turn between samples. Their sampled phases coincide.

Both clocks have exact phase and amplitude.

<a id="s216"></a>

# Lab 38    /    Implementation

## How Lab 38 works

The sine argument counts turns in radians, with two times pi per full turn. Adding the sample rate to frequency adds whole turns at integer sample indices.

```python
def lab38(x):
    fs = 8
    f = x+1
    rows = [(i,round(sin(2*pi*f*i/fs),6),round(sin(2*pi*(f+fs)*i/fs),
            6)) for i in range(16)]
    return trace("sample|tone (a.u.)|higher tone (a.u.)",rows,min(f,fs-f),
            sample_rate_Hz=fs,tone_Hz=f)
```

### Check every setting

Each pair gives the setting followed by the result for folded frequency in hz. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 2   2 -> 3   3 -> 4
4 -> 3   5 -> 2   6 -> 1   7 -> 0
```

### Your third setting

At x = 3, Folded frequency in Hz = 4. Yes. Both tones cross zero at every observation for this initial phase. The generator label still reports four.

### Extend the investigation

For a generator frequency of six hertz, identify the folded frequency and describe the sign relative to a two-hertz sine.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/38-1.json. The second compares the model against the recorded sweep. See labs/38.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 38 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 38
```

<a id="s217"></a>

<a id="lesson-39"></a>

# Lab 39    /    Synthetic observations

## How loud is the signal?

A test signal grows while the same synthetic noise stays in place. Measure the change in power ratio.

### Predict before opening the trace

If a signal doubles while the disturbance stays fixed, what happens to its mean square?

Square each clean sample and average. Repeat for the noise alone. Divide the powers, take the base-ten logarithm and multiply by ten. Use the same 64 noise values in both runs.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 16 and Lab 39. Read the control labeled Amplitude less one.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Export CSV and open it as four columns. Square the signal in each row, then average those squares. Repeat separately for noise. Divide the first mean by the second before using the base-ten logarithm.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Double the signal amplitude. Check sample 0 to verify the noise was reused. Compare the two mean squares and subtract the earlier decibel result from the later one.

4. Save the second CSV. Why does doubling amplitude add about six decibels?

### If the result looks wrong

Use the signal and noise columns directly. Squaring their sum includes cross products. The mean of the alternating signal is zero even though its power is positive.

### Try a third setting, x = 3

Choose amplitude four. How much higher is the ratio than at amplitude one?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Power ratio in dB before checking the worked example.

<a id="s218"></a>

# Lab 39    /    Evidence

## Read the trace for Lab 39

Figure 39 shows the first setting. The bottom axis is labeled sample. Follow the last strip, labeled sum. Each strip has its own scale. The heading compares the two summaries.

![Figure 39](../figures/39.svg)

Figure 39. How loud is the signal? Synthetic observations. The traces show x = 0.

### Check two records

At x = 0, record 1 of 64 gives sample = 0, signal = -1, noise = 0.58963, sum = -0.41037.

At x = 1, record 1 of 64 gives sample = 0, signal = -2, noise = 0.58963, sum = -1.41037.

The first differing row has sample = 0. Read across from the left. The first field to change is signal, from -1 to -2.

### Account for the result

The clean mean squares are one and four. The same noise mean square appears in both denominators. Divide the two power ratios to cancel it. Ten times the base-ten logarithm of four gives 6.0206 dB, matching the change from 0.8052 to 6.8258 dB.

At x = 0, the result for power ratio in db was 0.8052. At x = 1, it was 6.8258. The two signal powers differ by a factor of four. Both runs reuse exactly the same noise sequence.

The noise is generated and known separately, unlike an ordinary field measurement.

<a id="s219"></a>

# Lab 39    /    Implementation

## How Lab 39 works

The expression two times b minus one maps labels zero and one to opposite signs. The generator supplies the same noise list. Only the signal multiplier changes.

```python
def lab39(x):
    rows = [(i,(2*b-1)*(x+1),e,round((2*b-1)*(x+1)+e,6)) for i,b,e in sensor(x)]
    return trace("sample|signal|noise|sum",rows,round(10*log10(mean(r[
            1]**2 for r in rows)/mean(r[2]**2 for r in rows)),4),
            unit="arbitrary amplitude",seed=721)
```

### Check every setting

Each pair gives the setting followed by the result for power ratio in db. Check both rows against Compare all eight settings.

```
0 -> 0.8052   1 -> 6.8258   2 -> 10.3476   3 -> 12.8464
4 -> 14.7846   5 -> 16.3682   6 -> 17.7072   7 -> 18.867
```

### Your third setting

At x = 3, Power ratio in dB = 12.8464. Sixteen times the signal power adds about 12.04 decibels. Small differences in the last printed digit reflect rounding.

### Extend the investigation

Predict the effect of doubling both the clean amplitude and the noise amplitude.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/39-0.json. The second compares the model against the recorded sweep. See labs/39.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 39 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 39
```

<a id="s220"></a>

# Chapter 16    /    Discussion

## Check your reasoning

### Lab 38. Two tones with identical samples

What happens at a four-hertz sine with zero phase?

Every sample lands at a zero crossing. The folded frequency label comes from the generator. The samples alone cannot reveal that tone.

For a generator frequency of six hertz, identify the folded frequency and describe the sign relative to a two-hertz sine.

The folded frequency is two hertz. Starting at phase zero, the sampled six-hertz sine is the negative of the two-hertz sine.

### Lab 39. How loud is the signal?

Why does doubling amplitude add about six decibels?

Power grows by four, so the change is ten times the logarithm of four, about 6.02 dB. Never take the average of signed amplitudes as power.

Predict the effect of doubling both the clean amplitude and the noise amplitude.

Both mean squares grow by four. The ratio and its decibel representation remain unchanged.

### Chapter review

Can a smoother plot rescue information lost to sampling?

Interpolation can draw a curve between points. It cannot choose uniquely between two sources that produced identical samples.

### What to remember

Sampling retains values at chosen instants. Any claim about the signal between them needs assumptions about the source. Mean-square power also depends on the scale used.

<a id="s221"></a>

# Chapter 16    /    Design problem

## Can you tell the two tones apart?

A recorder samples eight times per second. Two proposed signals are sine waves at 2 and 10 hertz with the same amplitude and starting phase. The recorded columns in Lab 38 at x = 1 agree. A student proposes recording for twice as long. Will the extra samples distinguish the signals?

### Worked solution

Look at the first interval of one eighth of a second. The slower tone completes one quarter of a turn. The faster one completes one and a quarter turns. The two arrive at the same place on the cycle. After two intervals the faster tone has gained two complete turns. After any whole number of intervals its lead is a whole number of turns.

At this sampling rate no longer record can separate this particular pair under the stated conditions. The repeated pattern begins 0, 1, 0, -1. Check both columns, including the signs of the nonzero samples.

### Change the experiment

Take one additional sample halfway between the first two original samples, at one sixteenth of a second. The slower tone has completed one eighth of a turn. The faster one has completed five eighths. Their predicted amplitudes are approximately +0.707 and -0.707 for a unit sine wave.

### Bound the inference

The additional sample separates these two ideal candidates. Its time and the starting phase were known. If either is uncertain, record that uncertainty before interpreting a difference. The eight-hertz trace itself contains no observation at the proposed time.

### Records for this problem

[Lab 38. Two tones with identical samples](#s214)    202

<a id="s222"></a>

# Chapter 17

## How surprising is the difference?

### Before you start

An average is the sum divided by the count. A deviation is a value minus its average. Chapter 16 introduces squaring to measure size without cancellation.

### Learning objectives

Reconstruct a standardized difference, explain what its sign means and distinguish a false-alarm count from a probability.

Use Table 17 to inspect a two-sided rule on trials generated with equal population means.

Table 17. Lab 42 at x = 3. An alarm with no injected effect.

| trial | t statistic | flag |
| ---: | ---: | ---: |
| 0 | -0.805337 | 0 |
| 26 | 2.300589 | 1 |
| 34 | -2.585641 | 1 |
| 64 | -2.560091 | 1 |
| 74 | -2.565984 | 1 |

The statistic t expresses a difference in estimated standard errors. The cutoff is 2. Either sign can trigger the rule. The four flagged rows are shown with an unflagged row for comparison. These five selected rows deliberately overrepresent alarms.

### Decide from the evidence

A reviewer estimates a false-alarm fraction of four fifths from these rows. Reconstruct the correct denominator. Why would comparing the result at cutoff 3 need the trial numbers?

### Worked answer

The complete sweep has 80 trials at this setting. Four divided by 80 is 0.05. The table selected cases by outcome, so its fraction is misleading. The stricter cutoff uses the same trials, yielding zero flags. Match trial numbers to show which decisions changed. The two counts share observations.

[Design problem. Why did the interval move by exactly one?](#s236)

[Lab 40. Does a public label predict amplitude?](#s226)

[Lab 41. A difference and its uncertainty](#s229)

[Lab 42. An alarm with no injected effect](#s232)

<a id="s223"></a>

# Chapter 17    /    Principles

## Variation within and between groups

Two groups of public sensor readings have different averages. Generate both from the same distribution and you will usually see a difference anyway. We need a scale for judging the size of that difference.

### Make the comparison explicit

The mean describes the sample center. Sample variance summarizes squared departures from that center with one degree of freedom spent estimating the mean. Pearson correlation compares paired deviations after scaling each column by its spread. It measures linear association and is undefined for a constant column.

Welch's two-sample statistic divides a difference in means by its estimated standard error. The two groups may have different variances. Independent observations are essential to the usual calculation. Repeated samples from the same device may need grouping before analysis.

### Decide what an alarm means

A null hypothesis specifies a reference case, here equal population means. A false positive is an alarm under that case. Power is the probability of detecting a specified alternative under a stated decision rule. A confidence interval describes uncertainty through a procedure whose repeated-sample coverage depends on its assumptions.

For two labels coded zero and one, a difference in means and the correlation with that label are mathematically related. Their signs agree whenever both are defined. Computing both on the same readings provides two descriptions of one contrast. The exercises use fictional sensor labels and independent synthetic errors. They make no inference about secret data or a cryptographic implementation.

### Try it on paper

For samples 2, 4 and 6, the mean is four and the squared deviations sum to eight. Dividing by two gives a sample variance of four. Try the calculation again after adding ten to every value. The mean moves while the variance stays fixed.

### Review

Why retain the null experiments when the effect is obvious?

Check the independent-sample statistic and estimated degrees of freedom in [[11]](#s379). The normal multiplier in this exercise is an approximation.

<a id="s224"></a>

# Chapter 17    /    Worked tutorial

## Do a small comparison by hand

Give group zero the readings 1, 2 and 3. Give group one the readings 3, 4 and 5. Their means are two and four. Always specify the order of subtraction. Group one minus group zero gives a difference of two units. Reversing that order would change the sign of the answer.

### Estimate the spread

Subtract two from the first group. Its deviations are minus one, zero and one. Their squares add to two. Divide by two, the sample count less one, to obtain a sample variance of one. The second group has the same deviations around four. Its variance is also one.

For an independent comparison divide each variance by its own group size. Add one third from each group to get two thirds and take the square root. The estimated standard error is about 0.8165 units. The difference of two divided by this number gives a Welch statistic of about 2.45. It measures size relative to estimated sampling variation. It has no temperature unit.

### What does the interval describe?

Imagine drawing many independent pairs of groups and applying the same interval procedure each time. A well-calibrated 95 percent procedure would include the true difference in about 95 percent of those repetitions. The normal approximation in the viewer is an illustration. With very small groups, use an appropriate finite-sample method. Do not interpret the endpoints as a range for individual readings.

### A second view of the same data

Give every observation its group label as a second column. In a balanced design the average label is one half. A reading above the overall mean paired with label one contributes a positive product after centering. A high reading paired with zero contributes a negative product. Lab 40 combines all those products. Lab 41 instead compares the group means. They reuse the same readings, so agreement is not independent confirmation.

### At the bench

[Lab 40. Does a public label predict amplitude?](#s226)    214

[Lab 41. A difference and its uncertainty](#s229)    217

[Lab 42. An alarm with no injected effect](#s232)    220

<a id="s225"></a>

# Chapter 17    /    Calculations

## Work through the numbers

Use Equation (17.1) to calculate the arithmetic mean,

    m = sum(y[i]) / n     (17.1)

where m is the sample mean and y[i] is observation i in the original units. The sum includes indices i from one to n, the positive number of observations.

Use Equation (17.2) to calculate the sample variance,

    v = sum((y[i] - m)^2) / (n - 1)     (17.2)

where v is variance in squared units, y[i] is observation i, m is the sample mean and n exceeds one. The sum covers i from one to n. The exponent two squares each difference.

Use Equation (17.3) to calculate the Pearson correlation,

    r = sum(u[i] w[i]) / sqrt(sum(u[i]^2) sum(w[i]^2))     (17.3)

where r is dimensionless. The values u[i] and w[i] are paired deviations from their respective column means. Each sum covers every pair i. Adjacent terms multiply, ^2 denotes squaring, and sqrt takes a square root. Both columns need positive spread.

Use Equation (17.4) to calculate the standard error of a difference,

    s = sqrt(v1 / n1 + v0 / n0)     (17.4)

where s estimates the standard deviation of a difference in independent sample means. The sample variances v1 and v0 and counts n1 and n0 refer to groups one and zero. Each count exceeds one. The square root restores the original units.

Use Equation (17.5) to calculate the Welch statistic,

    t = (m1 - m0) / s     (17.5)

where t is a dimensionless statistic under the equal-means null. The numbers m1 and m0 are sample means for groups one and zero, and s is their positive estimated standard error of the difference.

Use Equation (17.6) to calculate the approximate 95 percent interval,

    I = [d - 1.96s, d + 1.96s]     (17.6)

where I is the interval in observation units, d is the group-one mean minus the group-zero mean, s is its standard error and 1.96 is the approximate standard normal critical value. Brackets include both endpoints. Use a suitable t quantile for a Welch interval.

### Check your units

Shifting every reading by one unit changes the two means but preserves their difference. Rescaling by a positive factor multiplies the difference and standard error by that factor. Their ratio is unchanged.

<a id="s226"></a>

<a id="lesson-40"></a>

# Lab 40    /    Synthetic observations

## Does a public label predict amplitude?

A fictional sensor alternates between two public test groups. Estimate a linear association without giving the groups physical meaning.

### Predict before opening the trace

What sign do you expect when higher labels receive a positive shift?

Add x divided by four to group one only. Center both columns, sum paired products and divide by the product of their Euclidean lengths. Compare with the zero-offset control.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 17 and Lab 40. Read the control labeled Group offset in quarters.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Export CSV. In a spreadsheet with headers in row 1, enter =CORREL(B2:B65,C2:C65). Compare with the reported coefficient. Inspect the two readings at sample indices 0 and 1.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Repeat at six quarters. Compare each selected reading against its own earlier value. Determine which group moved and by how much. Keep each label beside its original reading.

4. Save the second CSV. Would a coefficient close to zero prove independence?

### If the result looks wrong

Sorting the two columns independently changes the pairing. If the coefficient is unexpected, reload the original file and check that the labels still alternate.

### Try a third setting, x = 1

Add a quarter to group one. Does the sample coefficient have to be exactly zero at the starting setting?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Pearson correlation before checking the worked example.

<a id="s227"></a>

# Lab 40    /    Evidence

## Read the trace for Lab 40

Figure 40 shows the first setting. The bottom axis is labeled sample. Follow the last strip, labeled sensor (a.u.). Each strip has its own scale. The heading compares the two summaries.

![Figure 40](../figures/40.svg)

Figure 40. Does a public label predict amplitude? Synthetic observations. The traces show x = 0.

### Check two records

At x = 0, record 2 of 64 gives sample = 1, public group = 1, sensor (a.u.) = 0.848852.

At x = 6, record 2 of 64 gives sample = 1, public group = 1, sensor (a.u.) = 2.348852.

The first differing row has sample = 1. Read across from the left. The first field to change is sensor (a.u.), from 0.848852 to 2.348852.

### Account for the result

The 32 labels of each kind give a mean of 0.5. Each squared deviation is 0.25, so their sum is 16. Only odd indices move by 1.5. Each has centered label 0.5, so the sum of centered products rises by 32 times 0.5 times 1.5, or 24. Recalculate the sensor spread before dividing.

At x = 0, the result for pearson correlation was -0.035724. At x = 6, it was 0.61941. The engineered group offset grows relative to a fixed spread. The coefficient changes without identifying a physical mechanism.

Groups are public and noise is simulated. There is no cryptographic computation.

<a id="s228"></a>

# Lab 40    /    Implementation

## How Lab 40 works

The centered lists subtract their own column means. The numerator sums products on corresponding rows. The denominator scales by both spreads. A constant column would make this step undefined.

```python
def lab40(x):
    rows = [(i,b,round(b*x/4+e,6)) for i,b,e in sensor(x)]
    a,b = [[r[k] for r in rows] for k in (1,2)]
    u,v = [[t-mean(z) for t in z] for z in (a,b)]
    r = sum(i*j for i,j in zip(u,v))/sqrt(sum(t*t for t in u)*sum(t*t for t in v))
    return trace("sample|public group|sensor (a.u.)",rows,round(r,6),seed=721)
```

### Check every setting

Each pair gives the setting followed by the result for pearson correlation. Check both rows against Compare all eight settings.

```
0 -> -0.035724   1 -> 0.101187   2 -> 0.232605   3 -> 0.352453
4 -> 0.457201   5 -> 0.545891   6 -> 0.61941   7 -> 0.679613
```

### Your third setting

At x = 1, Pearson correlation = 0.101187. No. The starting sample has a small negative association by chance. The added quarter moves the coefficient above zero for this recording.

### Extend the investigation

Swap the public labels zero and one without changing the observations.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/40-0.json. The second compares the model against the recorded sweep. See labs/40.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 40 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 40
```

<a id="s229"></a>

<a id="lesson-41"></a>

# Lab 41    /    Synthetic observations

## A difference and its uncertainty

The means differ even with no injected effect. Decide how much of that difference is large relative to sampling uncertainty.

### Predict before opening the trace

How can a nonzero difference be small compared with the uncertainty?

Split the 64 readings by group. Subtract the group-zero mean from the group-one mean. Divide by the square root of the sum of the two sample variances divided by their group sizes.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 17 and Lab 41. Read the control labeled Group offset in quarters.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Export the rows. Separate the sensor column into two lists of 32 by group. Compute each average and sample variance. Subtract the group-zero average from the group-one average. Keep full precision.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Shift group one by a full unit. Add the two variances divided by 32, take the square root and divide the new difference by that value. Compare with the details and the summary.

4. Save the second CSV. How should the interval be read?

### If the result looks wrong

A spreadsheet's VAR.S uses the sample denominator. Use the sensor readings alone. Including the group column or reversing the subtraction changes the answer.

### Try a third setting, x = 1

Choose a quarter-unit shift. Does the illustrated interval still include zero?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Welch t statistic before checking the worked example.

<a id="s230"></a>

# Lab 41    /    Evidence

## Read the trace for Lab 41

Figure 41 shows the first setting. The bottom axis is labeled sample. Follow the last strip, labeled sensor (a.u.). Each strip has its own scale. The heading compares the two summaries.

![Figure 41](../figures/41.svg)

Figure 41. A difference and its uncertainty. Synthetic observations. The traces show x = 0.

### Check two records

At x = 0, record 2 of 64 gives sample = 1, group = 1, sensor (a.u.) = 0.848852.

At x = 4, record 2 of 64 gives sample = 1, group = 1, sensor (a.u.) = 1.848852.

The first differing row has sample = 1. Read across from the left. The first field to change is sensor (a.u.), from 0.848852 to 1.848852.

### Account for the result

A constant addition of one changes the difference from -0.065015 to 0.934985. Both standard errors are about 0.231. Dividing the two differences by the unrounded standard error gives approximately -0.281 and 4.048.

At x = 0, the result for welch t statistic was -0.281469. At x = 4, it was 4.047849. Increasing a group by a constant shifts its mean without changing its within-group variance.

A threshold crossing is evidence under assumptions. It is neither a cause nor a security assessment.

<a id="s231"></a>

# Lab 41    /    Implementation

## How Lab 41 works

The helper returns a statistic, a standard error and approximate degrees of freedom. The displayed interval uses the difference plus or minus 1.96 standard errors. It does not use a t quantile.

```python
def lab41(x):
    rows = [(i,b,round(e+b*x/4,6)) for i,b,e in sensor(x)]
    a,b = [[z for i,g,z in rows if g==j] for j in (1,0)]
    t,se,df = welch(a,b)
    diff = mean(a)-mean(b)
    return trace("sample|group|sensor (a.u.)",rows,round(t,6),difference=round(
            diff,6),
                 df=round(df,5),approx_95_normal=[round(diff+s*1.96*se,
            5) for s in (-1,1)],seed=721)
```

### Check every setting

Each pair gives the setting followed by the result for welch t statistic. Check both rows against Compare all eight settings.

```
0 -> -0.281469   1 -> 0.80086   2 -> 1.88319   3 -> 2.965519
4 -> 4.047849   5 -> 5.130178   6 -> 6.212508   7 -> 7.294837
```

### Your third setting

At x = 1, Welch t statistic = 0.80086. Yes. The endpoints are about -0.268 and 0.638. A positive estimate can accompany an interval covering zero.

### Extend the investigation

Add two units to every reading in both groups. Predict the effect on the statistic and interval for the difference.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/41-0.json. The second compares the model against the recorded sweep. See labs/41.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 41 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 41
```

<a id="s232"></a>

<a id="lesson-42"></a>

# Lab 42    /    Synthetic observations

## An alarm with no injected effect

Eighty independent synthetic records have equal population means. Count how often a screening rule still fires.

### Predict before opening the trace

How often will the rule flag a record with no designed group shift?

Use random initializations 100 to 179. For each record split alternating samples and compute the absolute Welch statistic. Flag values strictly above (x + 1) / 2.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 17 and Lab 42. Read the control labeled Cutoff index.

2. Set x to 3 and choose Run experiment. Expand Raw observations. At cutoff two, scan flag for ones. Write the trial number and the signed statistic for each. Compare the magnitude of each statistic with two, including negative observations.

3. Save the first CSV. Select Compare x = 5 or set x to 5 and run again. Raise the cutoff to three. Revisit the flagged trial numbers. Confirm the statistic stayed fixed on each and that only the rule changed.

4. Save the second CSV. Does a threshold with zero observed alarms have zero error probability?

### If the result looks wrong

The rule uses a strict greater-than comparison on the absolute value. A large negative statistic can trigger. The setting is an index, so check cutoff in the details.

### Try a third setting, x = 4

Choose cutoff 2.5. Which earlier alarm is removed first?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 4 and record the value labeled Null alarms before checking the worked example.

<a id="s233"></a>

# Lab 42    /    Evidence

## Read the trace for Lab 42

Figure 42 shows the first setting. The bottom axis is labeled trial. Follow the last strip, labeled flag. Each strip has its own scale. The heading compares the two summaries.

![Figure 42](../figures/42.svg)

Figure 42. An alarm with no injected effect. Synthetic observations. The traces show x = 3.

### Check two records

At x = 3, record 27 of 80 gives trial = 26, t statistic = 2.300589, flag = 1.

At x = 5, record 27 of 80 gives trial = 26, t statistic = 2.300589, flag = 0.

The first differing row has trial = 26. Read across from the left. The first field to change is flag, from 1 to 0.

### Account for the result

At cutoff two, trials 26, 34, 64 and 74 exceed the cutoff in magnitude. Four out of 80 is five percent of this set. At cutoff three none of these 80 is flagged. The second count uses exactly the same trials.

At x = 3, the result for null alarms was 4. At x = 5, it was 0. The stricter cutoff flags a subset of the same null trials. This experiment cannot establish sensitivity to a true effect.

The empirical count applies to this generator and rule.

<a id="s234"></a>

# Lab 42    /    Implementation

## How Lab 42 works

The outer loop creates 80 records. Changing x changes the half-step cutoff. The fixed sequence of initializations makes each trial comparable across settings.

```python
def lab42(x):
    rows = []
    for j in range(80):
        samples = sensor(0,100+j)
        t,_,_ = welch(*[[e for i,g,e in samples if g==k] for k in (1,0)])
        rows.append([j,round(t,6),int(abs(t)>(x+1)/2)])
    return trace("trial|t statistic|flag",rows,sum(r[-1] for r in rows),cutoff=(x+
            1)/2,first_seed=100)
```

### Check every setting

Each pair gives the setting followed by the result for null alarms. Check both rows against Compare all eight settings.

```
0 -> 52   1 -> 22   2 -> 10   3 -> 4
4 -> 3   5 -> 0   6 -> 0   7 -> 0
```

### Your third setting

At x = 4, Null alarms = 3. Trial 26 has magnitude about 2.301. The other three flagged magnitudes exceed 2.5, so they remain.

### Extend the investigation

Define a second study of sensitivity without changing the cutoff after viewing the new data.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/42-3.json. The second compares the model against the recorded sweep. See labs/42.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 42 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 42
```

<a id="s235"></a>

# Chapter 17    /    Discussion

## Check your reasoning

### Lab 40. Does a public label predict amplitude?

Would a coefficient close to zero prove independence?

A curved relation can have zero linear correlation. Inspect group distributions and a scatterplot before interpreting a single coefficient.

Swap the public labels zero and one without changing the observations.

The centered label column changes sign. The numerator reverses sign and the denominator stays fixed, so the coefficient negates.

### Lab 41. A difference and its uncertainty

How should the interval be read?

The displayed interval uses a normal approximation with 1.96 standard errors. A finite-sample Welch interval uses a t quantile with the displayed degrees of freedom.

Add two units to every reading in both groups. Predict the effect on the statistic and interval for the difference.

Both means rise by two. Their difference and each variance remain unchanged. The statistic and interval stay the same.

### Lab 42. An alarm with no injected effect

Does a threshold with zero observed alarms have zero error probability?

No. Eighty records give limited precision. Increasing the cutoff also reduces sensitivity to a real shift. Evaluate power on separate records.

Define a second study of sensitivity without changing the cutoff after viewing the new data.

Choose a group shift in advance, draw fresh independent records with that shift and report the fraction flagged with uncertainty.

### Chapter review

Why retain the null experiments when the effect is obvious?

They reveal how often the rule responds to noise alone. Testing many windows also increases opportunities for a chance alarm.

### What to remember

Define the population, group order and sampling unit before computing a statistic. The observed fraction depends on the decision rule and the records selected.

<a id="s236"></a>

# Chapter 17    /    Design problem

## Why did the interval move by exactly one?

A student runs Lab 41 at x = 0 and x = 4. The difference between the two group means rises by one unit, yet the widths of the displayed intervals agree. The student wonders whether the display has reused an old uncertainty estimate. Decide what the two runs imply.

### Worked solution

The model uses the same 64 disturbances in both runs. Changing x from 0 to 4 adds one unit to every observation in group one. Group zero is unchanged. The mean of group one rises by one and each deviation from that new mean stays the same. Neither sample variance changes. Each group still contains 32 readings.

### Check the endpoints

The recorded differences are -0.065015 and 0.934985. Subtracting gives 1.000000. The first approximate interval runs from -0.51774 to 0.38771. The second runs from 0.48226 to 1.38771. Each endpoint has moved by one. Both displayed widths are 0.90545.

The first interval includes zero. The second excludes zero under the stated normal approximation. Their equal widths are an expected consequence of the construction.

### What would count as replication?

Comparing corresponding observations in these two runs reveals the imposed shift exactly. It cannot show how much that estimate would vary with a new set of disturbances. For that question, generate independent records under a fixed condition, choose a summary in advance and report variation across those records. Replaying the same saved data does not increase the sample size.

### Records for this problem

[Lab 41. A difference and its uncertainty](#s229)    217

<a id="s237"></a>

# Chapter 18

## The loop finishes early

### Before you start

Review paired observations in Chapter 17. A simulated tick is one unit of the model's time. A disturbance is an amount added to the undisturbed cost.

### Learning objectives

Compare work counts with elapsed ticks and explain why ranges can overlap when every paired difference is positive.

Use Table 18 to compare the lengths of two jobs that share a trial disturbance.

Table 18. Lab 44 at x = 4. When timing ranges overlap.

| trial | short path | long path | balanced path |
| ---: | ---: | ---: | ---: |
| 0 | 11 | 17 | 17 |
| 1 | 6 | 12 | 12 |
| 2 | 11 | 17 | 17 |
| 3 | 12 | 18 | 18 |
| 4 | 6 | 12 | 12 |
| 5 | 13 | 19 | 19 |

Subtract the short path from the long path in each row. At trial 1 the difference is 12 minus 6. At trial 5 it is 19 minus 13. Both give 6 ticks. The balanced path is assigned the long cost in this model.

### Decide from the evidence

A colleague compares the short job at trial 5 with the long job at trial 1 and reports that the short job took longer. Is the arithmetic correct? Which comparison answers the paired question?

### Worked answer

Thirteen exceeds twelve by one, but the two jobs received different disturbances. Within trial 5 the long job took 19. Within trial 1 the short job took 6. Subtracting within either trial gives the original six-tick difference. A different disturbance model need not preserve it.

[Design problem. Can two timing ranges overlap without a tie?](#s247)

[Lab 43. How much work does the loop do?](#s240)

[Lab 44. When timing ranges overlap](#s243)

<a id="s238"></a>

# Chapter 18    /    Principles

## Work counts and elapsed time

A logger searches an eight-entry queue for a public event. When the event comes first, the search stops almost immediately. When it comes last, every entry is visited. What can someone infer from the amount of work?

### Count first, time second

Counting visited slots gives a deterministic observation tied to the algorithm. Timing a compiled program adds clock resolution, caches, branch prediction, interrupts and scheduling. A change in loop count may have a small effect on elapsed time. Equal counts can still use different addresses and instructions.

Constant-time programming aims to keep relevant observable behavior independent of sensitive values. Use vetted routines for sensitive operations. A source-level loop with fixed bounds is only one design consideration. Data-dependent branches and memory access can remain after the loop count is fixed.

### Pair the observations

The timing model gives two public tasks the same disturbance on each trial. One needs ten ticks and the other sixteen before the disturbance. Their paired difference stays six even when the ranges overlap. With independent disturbances that cancellation would disappear. Choose the comparison before looking at the plot.

### Try it on paper

Pair the samples by trial index. Subtract each early path from its longer counterpart. Compare the resulting list with the widths of the two observed ranges.

### Review

What does a failed statistical test establish about timing safety?

For a comparison of independent samples, see [[11]](#s379). The paired example here uses a different design.

<a id="s239"></a>

# Chapter 18    /    Worked tutorial

## Choose the unit of comparison

A public queue contains eight entries. A clerk checks entries from the front until a blue card appears. Place the blue card in the third slot. The clerk examines three cards. Another clerk examines every card and then returns the position of the first blue one. The two answers agree although the work counts differ.

### Turn the story into a test

Number the slots 0 through 7. Put a mark under each slot reached by the first clerk, including the match. Draw a second row with a mark under every slot. Move the card one slot to the right. The first row gains one mark while the second stays unchanged. Put the card at the end and both rows contain eight marks. That single comparison would miss the difference between the procedures.

### Pair before subtracting

Suppose the short job takes ten ticks and the long job takes sixteen. On a busy trial both receive an extra four ticks. Write 14 and 20 on one line. On a quiet trial both finish four ticks early. Write 6 and 12 on another. Subtract across each line. Both differences are six.

Now ignore the lines. The slowest short job took fourteen ticks while the fastest long job took twelve. Those ranges overlap by two ticks. No short job in the same trial took longer than its partner. Both statements can be true because they compare different observations.

### Check the design assumption

The model deliberately adds the same disturbance to both jobs in a pair. Matching row numbers in two unrelated files would not create that shared disturbance. A real comparison needs a reason to pair observations and a record of what the two members share. Keep the trial identifier whenever you export the simulated data.

### At the bench

[Lab 43. How much work does the loop do?](#s240)    228

[Lab 44. When timing ranges overlap](#s243)    231

<a id="s240"></a>

<a id="lesson-43"></a>

# Lab 43    /    Synthetic observations

## How much work does the loop do?

A public event marker moves through an eight-slot log. Compare stopping immediately with scanning every slot.

### Predict before opening the trace

Does finding the first slot cost zero visits?

Mark the first visit as position zero. Count visits through the marker, then count all eight visits in the second implementation. Include the matching slot.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 18 and Lab 43. Read the control labeled Marker position.

2. Set x to 0 and choose Run experiment. Expand Raw observations. At position 0, mark all rows with early work equal to one. Separately count the ones in full work. Check whether the matching slot was examined.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Move the marker to 6. Follow both columns through position 7. Identify the one row that a complete traversal visits after early exit.

4. Save the second CSV. Does equal work guarantee equal elapsed time?

### If the result looks wrong

Position zero is the first visit. The marker is a location flag, not a work count. Summing markers always gives one.

### Try a third setting, x = 7

Move the marker to the last slot. Can this case distinguish the visit counts?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Early visits before checking the worked example.

<a id="s241"></a>

# Lab 43    /    Evidence

## Read the trace for Lab 43

Figure 43 shows the first setting. The bottom axis is labeled position. Follow the last strip, labeled marker. Each strip has its own scale. The heading compares the two summaries.

![Figure 43](../figures/43.svg)

Figure 43. How much work does the loop do? Synthetic observations. The traces show x = 0.

### Check two records

At x = 0, record 1 of 8 gives position = 0, early work = 1, full work = 1, marker = 1.

At x = 6, record 7 of 8 gives position = 6, early work = 1, full work = 1, marker = 1.

The first differing row has position = 0. Read across from the left. The first field to change is marker, from 1 to 0.

### Account for the result

With the marker at zero only one visit is necessary. With the marker at six the visited positions run from 0 through 6, giving seven visits. The complete traversal still costs eight, so the savings fall from seven visits to one.

At x = 0, the result for early visits was 1. At x = 6, it was 7. Moving the marker later increases the work of an early exit. The full traversal always visits eight entries.

Only logical visits are counted.

<a id="s242"></a>

# Lab 43    /    Implementation

## How Lab 43 works

The comparison i less than or equal to x includes the matching position. A constant one models the full traversal. No instruction times enter the calculation.

```python
def lab43(x):
    rows = [(i,int(i<=x),1,int(i==x)) for i in range(8)]
    return trace("position|early work|full work|marker",rows,x+1)
```

### Check every setting

Each pair gives the setting followed by the result for early visits. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 2   2 -> 3   3 -> 4
4 -> 5   5 -> 6   6 -> 7   7 -> 8
```

### Your third setting

At x = 7, Early visits = 8. Both visit eight slots. The first-slot case is needed to exhibit a difference.

### Extend the investigation

Put a second marker before the first and compare visits under the two policies.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/43-0.json. The second compares the model against the recorded sweep. See labs/43.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 43 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 43
```

<a id="s243"></a>

<a id="lesson-44"></a>

# Lab 44    /    Synthetic observations

## When timing ranges overlap

Two tasks have different work counts, but simulated scheduler noise makes their durations harder to separate.

### Predict before opening the trace

Can overlapping ranges coexist with a fixed difference on every trial?

Add the same integer jitter to lengths ten and sixteen on each trial. Subtract the minimum long duration from the maximum short one. A negative result denotes a gap.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 18 and Lab 44. Read the control labeled Jitter radius.

2. Set x to 2 and choose Run experiment. Expand Raw observations. For the first three rows subtract short from long on each line. Then find the largest short value and the smallest long value over all 48 trials. Subtract the latter from the former.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Widen the disturbance. Repeat both calculations. Record the trial numbers for the two extrema and check whether those values form a pair.

4. Save the second CSV. Why preserve the pairs?

### If the result looks wrong

The paired difference uses long minus short. The range measure uses largest short minus smallest long. A negative range measure means a gap. The balanced column duplicates long here.

### Try a third setting, x = 3

Set radius three. What does a range result of zero say?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Range overlap in ticks before checking the worked example.

<a id="s244"></a>

# Lab 44    /    Evidence

## Read the trace for Lab 44

Figure 44 shows the first setting. The bottom axis is labeled trial. Follow the last strip, labeled balanced path. Each strip has its own scale. The heading compares the two summaries.

![Figure 44](../figures/44.svg)

Figure 44. When timing ranges overlap. Synthetic observations. The traces show x = 2.

### Check two records

At x = 2, record 2 of 48 gives trial = 1, short path = 12, long path = 18, balanced path = 18.

At x = 4, record 2 of 48 gives trial = 1, short path = 6, long path = 12, balanced path = 12.

The first differing row has trial = 0. Read across from the left. The first field to change is short path, from 10 to 11.

### Account for the result

At radius two the largest short value is 12 and the smallest long value is 14. The difference is -2. At radius four the limits become 14 and 12, giving +2. Across each individual row the long job still takes six additional ticks.

At x = 2, the result for range overlap in ticks was -2. At x = 4, it was 2. The range comparison loses the trial pairing. Shared disturbances cancel within a pair.

Ticks are artificial. No processor time is measured.

<a id="s245"></a>

# Lab 44    /    Implementation

## How Lab 44 works

One random integer is shared across the three entries in a row. It cancels in a paired subtraction. The separate maximum and minimum discard that pairing.

```python
def lab44(x):
    rng = Random(98)
    rows = []
    for i in range(48):
        noise = rng.randrange(-x,x+1)
        rows.append([i,10+noise,16+noise,16+noise])
    return trace("trial|short path|long path|balanced path",rows,max(r[
            1] for r in rows)-min(r[2] for r in rows),
                 units="simulated ticks",seed=98)
```

### Check every setting

Each pair gives the setting followed by the result for range overlap in ticks. Check both rows against Compare all eight settings.

```
0 -> -6   1 -> -4   2 -> -2   3 -> 0
4 -> 2   5 -> 4   6 -> 6   7 -> 8
```

### Your third setting

At x = 3, Range overlap in ticks = 0. The ranges touch at thirteen across trials. No paired observation ties because the underlying task lengths still differ by six.

### Extend the investigation

Choose jitter radius three. Can the two tasks tie within the same trial?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/44-2.json. The second compares the model against the recorded sweep. See labs/44.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 44 --x 2
.\.venv\Scripts\python.exe lab.py test --lab 44
```

<a id="s246"></a>

# Chapter 18    /    Discussion

## Check your reasoning

### Lab 43. How much work does the loop do?

Does equal work guarantee equal elapsed time?

No. Branches, addresses, caches and compilation can still affect time. Inspect the generated code and specify a measurement protocol.

Put a second marker before the first and compare visits under the two policies.

Early exit stops at the new first marker. A complete scan still visits eight entries. Specify separately which event is reported.

### Lab 44. When timing ranges overlap

Why preserve the pairs?

Shared jitter cancels in each paired difference. Ignoring pairing can hide the fixed six-tick gap even when the observed ranges overlap.

Choose jitter radius three. Can the two tasks tie within the same trial?

No. Their ranges touch but each paired difference is six ticks. Equal values from different trials do not establish a tie within one.

### Chapter review

What does a failed statistical test establish about timing safety?

It describes the evidence under one workload and test. A lack of detected difference cannot establish the absence of other timing effects.

### What to remember

Counts describe an algorithm. Timings also reflect the observation process. Preserve the pairing that the experimental design actually supplies.

<a id="s247"></a>

# Chapter 18    /    Design problem

## Can two timing ranges overlap without a tie?

Two simulated routines require 10 and 16 ticks before timing variation is added. In Lab 44 at x = 4 each trial adds the same disturbance to both routines. The possible disturbance is an integer from -4 to 4. Find the overlap of the timing ranges. Then decide whether the two times can agree in the same trial.

### Worked solution

The shorter routine can take 6 through 14 ticks. The longer one can take 12 through 20. The common readings are 12, 13 and 14. The summary subtracts the smallest observed long time from the largest observed short time. In this record it gives 14 minus 12, or 2 ticks. The width is two ticks even though the overlap contains three integer readings.

### Keep the pairing

A short reading of 13 requires a disturbance of +3. In that trial the long routine takes 19. A long reading of 13 requires a disturbance of -3. In that trial the short routine takes 7. The two readings of 13 belong to different trials.

Subtract the two columns within any single row. The common disturbance cancels. The difference is six ticks throughout the record.

### Change one assumption

If each routine experienced a separate disturbance, +3 on the short routine and -3 on the long one could produce a tie. The displayed experiment cannot estimate the frequency of that outcome. Report whether the observations were paired before using their ranges to make a decision.

### Records for this problem

[Lab 44. When timing ranges overlap](#s243)    231

<a id="s248"></a>

# Chapter 19

## A pulse beside a wire

### Before you start

Use adjacent samples as in Chapter 16. A moving average combines a fixed number of recent values. Amplitude here is a number in arbitrary units (a.u.).

### Learning objectives

Predict the sign of a response to a transition and distinguish reduction of a filtered peak from loss of the total sample sum.

Use Table 19 to follow an isolated input through a four-sample moving average.

Table 19. Lab 46 at x = 3. A smaller peak with a longer tail.

| tick | input (a.u.) | filtered (a.u.) |
| ---: | ---: | ---: |
| 7 | 0 | 0.0 |
| 8 | 8 | 2.0 |
| 9 | 0 | 2.0 |
| 10 | 0 | 2.0 |
| 11 | 0 | 2.0 |
| 12 | 0 | 0.0 |

At tick 8 the window contains three zeros and an eight. Dividing by four gives 2. The input becomes zero again at tick 9, but the eight remains within the window through tick 11. At tick 12 it leaves.

### Decide from the evidence

An alarm uses a strict threshold above 2. A second alarm triggers at 2 or above. How many times does each fire? What happens if the recording ends at tick 10?

### Worked answer

The strict alarm never fires on the filtered output. The inclusive alarm fires four times in the full trace. Ending at tick 10 retains only three of these four samples. Their sum is 6, compared with 8 over the complete response. Record the endpoint with the peak and the rule.

[Design problem. A smaller peak and a longer alarm](#s258)

[Lab 45. Edges in a pickup trace](#s251)

[Lab 46. A smaller peak with a longer tail](#s254)

<a id="s249"></a>

# Chapter 19    /    Principles

## Coupling and the measurement window

A digital line changes level. A nearby trace briefly moves and returns to its former value. The receiving circuit never had a direct connection to the driver. Where might the disturbance come from?

### Separate the model from the instrument

Changing electric and magnetic fields can couple between conductors. Geometry, return paths and the speed of a transition matter. Close to a source, the electric and magnetic components can depend strongly on the local structure. Farther away, propagating fields can dominate. Distance alone has little meaning without frequency and source size.

A near-field probe can reveal localized activity. A spectrum analyzer separates frequency components. An oscilloscope shows variation over time. Each measurement needs a reference, specified bandwidth and known instrument settings. For defensive design, reduce unnecessary loop area, give current a suitable return path and evaluate shielding as part of the assembled system.

### Model one feature

Our pickup value is proportional to the change between adjacent samples. A rising edge produces a positive pulse and a falling edge produces a negative one. Averaging can reduce the displayed peak and spread it over more samples. Neither step solves a physical field equation.

### Try it on paper

In the edge model, double the coupling setting by changing x from zero to one. Check the positive and negative extrema separately. Do not attach a field unit to the resulting numbers.

### Review

Which measurement would turn the arbitrary amplitude into volts per meter?

For comparing two independent group means, see [[11]](#s379).

<a id="s250"></a>

# Chapter 19    /    Worked tutorial

## Predict the shape before looking at the peak

Sketch two horizontal lines. On the upper line draw a step from zero to one. Hold it there for four ticks before returning to zero. On the lower line draw a mark only when the upper line changes. Use an upward mark for a rise and a downward one for a fall. You have made the core prediction in Lab 45.

### Use a reference value

The difference at the first recorded sample needs a preceding value. The model declares the first response zero. For later samples subtract the previous value from the current one. A change from one to zero yields minus one. A change from one to one yields zero. Doubling the scale doubles both positive and negative responses and leaves their locations unchanged.

### Follow a moving window

For a separate exercise imagine a narrow window that covers four boxes on a strip of paper. Each box holds zero except box 8, which holds eight. Put the right edge at box 7. The average is zero. Slide right by one. Eight enters the window and the average becomes two. Keep moving. The window includes the eight at right edges 8, 9, 10 and 11. At 12 the eight is gone.

A rule that triggers above three would respond to the original sample but miss all four averages. Yet adding the four output values gives eight. A smaller peak can coexist with an unchanged sum. If you stopped recording at box 9, you would miss half the output sum.

Lab 46 starts with its own pulse. It does not filter the output of Lab 45. Treat the two experiments as separate ways of thinking about brief events.

### At the bench

[Lab 45. Edges in a pickup trace](#s251)    239

[Lab 46. A smaller peak with a longer tail](#s254)    242

<a id="s251"></a>

<a id="lesson-45"></a>

# Lab 45    /    Synthetic observations

## Edges in a pickup trace

A square wave is flat for several ticks yet the adjacent trace responds briefly. Locate the response.

### Predict before opening the trace

Will a high level produce a sustained response or only a brief one?

Subtract the previous driver sample from the present one and multiply by x plus one. Start with zero response. Mark the sign at rising and falling edges.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 19 and Lab 45. Read the control labeled Coupling index.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Record the driver at ticks 3, 4 and 5. Subtract the preceding value at each step. Repeat at ticks 7, 8 and 9 to capture the opposite change.

3. Save the first CSV. Select Compare x = 5 or set x to 5 and run again. Multiply both sets of differences by six. Compare signed peaks and timing with the earlier run. Count how many nonzero samples occur during the high plateau after its leading edge.

4. Save the second CSV. Does the amplitude predict a field strength?

### If the result looks wrong

Read the vertical scale separately on each plot. Automatic scaling can make two peaks of different magnitudes look equally tall.

### Try a third setting, x = 1

Choose gain two. What happens at the first fall?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 1 and record the value labeled Peak pickup before checking the worked example.

<a id="s252"></a>

# Lab 45    /    Evidence

## Read the trace for Lab 45

Figure 45 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled pickup (a.u.). Each strip has its own scale. The heading compares the two summaries.

![Figure 45](../figures/45.svg)

Figure 45. Edges in a pickup trace. Synthetic observations. The traces show x = 0.

### Check two records

At x = 0, record 5 of 24 gives tick = 4, driver = 1, pickup (a.u.) = 1.

At x = 5, record 5 of 24 gives tick = 4, driver = 1, pickup (a.u.) = 6.

The first differing row has tick = 4. Read across from the left. The first field to change is pickup (a.u.), from 1 to 6.

### Account for the result

At ticks 4, 8, 12, 16 and 20 the driver changes. Three rises and two falls give five signed responses. Multiplying by one or six changes the positive maximum from one to six and the negative minimum from minus one to minus six.

At x = 0, the result for peak pickup was 1. At x = 5, it was 6. The pickup trace responds to changes in the driver. Flat portions contribute zero regardless of gain.

There are no volts, distances or electromagnetic field solutions in this model.

<a id="s253"></a>

# Lab 45    /    Implementation

## How Lab 45 works

Integer division by four forms blocks. The remainder modulo two alternates their level. Subtracting consecutive levels gives a signed edge, with the initial output explicitly zero.

```python
def lab45(x):
    rows = [(i,(i//4)%2,((i//4)%2-(((i-1)//4)%2) if i else 0)*(x+
            1)) for i in range(24)]
    return trace("tick|driver|pickup (a.u.)",rows,max(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for peak pickup. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 2   2 -> 3   3 -> 4
4 -> 5   5 -> 6   6 -> 7   7 -> 8
```

### Your third setting

At x = 1, Peak pickup = 2. At tick 8 the driver drops from one to zero. The response is minus two and returns to zero at tick 9.

### Extend the investigation

Reverse the driver levels and keep the same gain. Predict the nonzero response.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/45-0.json. The second compares the model against the recorded sweep. See labs/45.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 45 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 45
```

<a id="s254"></a>

<a id="lesson-46"></a>

# Lab 46    /    Synthetic observations

## A smaller peak with a longer tail

A single sample has amplitude eight. Decide what a moving average hides and what it preserves.

### Predict before opening the trace

If the peak falls, must the sum of the recorded samples fall too?

Average the last x plus one values including the current one. Use zero before the trace. Compare the peak, nonzero duration and total area across windows.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 19 and Lab 46. Read the control labeled Window less one.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Find the single input pulse at tick 8. With width one copy the peak, count the nonzero output samples and add their values.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Use width eight. Keep moving until the pulse leaves the averaging window. Record the first and last nonzero ticks, then add all nonzero outputs.

4. Save the second CSV. Why can smoothing obscure an alarm?

### If the result looks wrong

The window includes the current tick. Ending at tick 8 loses most of the wider window's response. Some other widths introduce tiny rounding differences in the printed sum.

### Try a third setting, x = 3

Use width four. Would a rule requiring a value above three still fire?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Filtered peak before checking the worked example.

<a id="s255"></a>

# Lab 46    /    Evidence

## Read the trace for Lab 46

Figure 46 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled filtered (a.u.). Each strip has its own scale. The heading compares the two summaries.

![Figure 46](../figures/46.svg)

Figure 46. A smaller peak with a longer tail. Synthetic observations. The traces show x = 0.

### Check two records

At x = 0, record 9 of 24 gives tick = 8, input (a.u.) = 8, filtered (a.u.) = 8.0.

At x = 7, record 9 of 24 gives tick = 8, input (a.u.) = 8, filtered (a.u.) = 1.0.

The first differing row has tick = 8. Read across from the left. The first field to change is filtered (a.u.), from 8.0 to 1.0.

### Account for the result

With width one, tick 8 alone contributes eight. With width eight, each tick from 8 through 15 contributes one. Both lists sum to eight. Their maxima differ by seven amplitude units.

At x = 0, the result for filtered peak was 8.0. At x = 7, it was 1.0. A wider averaging window spreads the same pulse over more samples and reduces its maximum.

The filter is digital. It does not model a physical shield.

<a id="s256"></a>

# Lab 46    /    Implementation

## How Lab 46 works

The slice ends just beyond the current sample. Its lower bound stops at zero, but the divisor stays at the full width. That convention supplies zero history before the recording.

```python
def lab46(x):
    samples = [0]*8+[8]+[0]*15
    rows = [(i,v,round(sum(samples[max(0,i-x):i+1])/(x+1),5)) for i,v in enumerate(
            samples)]
    return trace("tick|input (a.u.)|filtered (a.u.)",rows,max(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for filtered peak. Check both rows against Compare all eight settings.

```
0 -> 8.0   1 -> 4.0   2 -> 2.66667   3 -> 2.0
4 -> 1.6   5 -> 1.33333   6 -> 1.14286   7 -> 1.0
```

### Your third setting

At x = 3, Filtered peak = 2.0. No. The filtered trace contains four samples of two at ticks 8 through 11. None exceeds three.

### Extend the investigation

Determine the sum of the output samples for a width of four when the full tail is retained.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/46-0.json. The second compares the model against the recorded sweep. See labs/46.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 46 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 46
```

<a id="s257"></a>

# Chapter 19    /    Discussion

## Check your reasoning

### Lab 45. Edges in a pickup trace

Does the amplitude predict a field strength?

No. It is a discrete edge model. Physical geometry, frequency response and probe calibration determine measured fields.

Reverse the driver levels and keep the same gain. Predict the nonzero response.

Each transition reverses sign while retaining its absolute amplitude. This follows from the difference between consecutive samples.

### Lab 46. A smaller peak with a longer tail

Why can smoothing obscure an alarm?

Spreading the same area over more ticks lowers its peak. A peak detector calibrated before filtering may miss the event.

Determine the sum of the output samples for a width of four when the full tail is retained.

Four nonzero outputs each have amplitude two. Their sum is eight, equal to the original pulse sum.

### Chapter review

Which measurement would turn the arbitrary amplitude into volts per meter?

A calibrated field measurement with appropriate equipment, geometry and uncertainty is required. Relabeling a plot cannot supply that evidence.

### What to remember

A transition model and an averaging model answer different questions. The observation window and threshold determine which effects remain visible.

<a id="s258"></a>

# Chapter 19    /    Design problem

## A smaller peak and a longer alarm

A short disturbance has value 8 at tick 8 and zero at every other tick. The logger reports the mean of the last four inputs, including the current one. One alarm trips when a reported value reaches 5. Another trips after three consecutive reports of at least 2. Predict both alarms before and after filtering.

### Worked solution

Without filtering, the first alarm trips at tick 8. The second sees only one qualifying report, so it stays quiet.

Set x = 3 in Lab 46 for a window of four. The first window containing the disturbance ends at tick 8. The sum is 8 and the mean is 2. The windows ending at ticks 9, 10 and 11 still contain the same input. The window ending at tick 12 no longer contains it.

### Count duration as well as height

The peak is now 2, so the first alarm never trips. The second reaches three consecutive reports at tick 10. The filtering has exchanged the outcomes of the two alarm rules.

Add the reported values over the complete trace. Four reports of 2 give 8, equal to the unfiltered sum. Ending the record at tick 9 would leave a reported sum of only 4.

### Interpret the total

These are sums of sampled amplitudes. Physical energy would require a definition of the measured quantity and a different calculation. When evaluating the design, keep enough of the record to see the tail and state which alarm rule the filtered samples will feed.

### Records for this problem

[Lab 46. A smaller peak with a longer tail](#s254)    242

<a id="s259"></a>

# Chapter 20

## Trace the consequences of a fault

### Before you start

Review bit weights and stored state in Chapter 2. A fault is a prescribed disturbance or defect. An error is a wrong state or value that may result.

### Learning objectives

Distinguish transient and persistent changes, determine whether an input exposes a defect and test the action taken on an invalid state.

Use Table 20 to reconstruct the recovery path after an invalid state replaces publication.

Table 20. Lab 49 at x = 2. An illegal state on the publish path.

| tick | observed | alarm | next | publish |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 2 | 0 |
| 2 | 3 | 1 | 0 | 0 |
| 3 | 0 | 0 | 1 | 0 |
| 4 | 1 | 0 | 2 | 0 |
| 5 | 2 | 0 | 0 | 1 |

States 0, 1 and 2 mean acquire, check and publish. State 3 is invalid. At tick 2 the alarm rises and publish remains zero. The next state is 0. Ticks 3 and 4 repeat acquisition and checking before tick 5 publishes.

### Decide from the evidence

An engineer checks only that exactly one alarm occurs. Give two faulty responses that pass this check. Which rows rule them out here?

### Worked answer

A controller could publish on the alarm tick or enter an endless wait afterward. At tick 2 the publish field excludes the first error. State 0 at tick 3 and publication at tick 5 exclude the second for this run. Neither check covers a wrong but legal state.

[Design problem. Which test inputs are missing?](#s272)

[Lab 47. Same number of flips, different damage](#s262)

[Lab 48. The fault your tests miss](#s265)

[Lab 49. An illegal state on the publish path](#s268)

<a id="s260"></a>

# Chapter 20    /    Principles

## Faults, errors and observed failures

An engineer counts a single changed bit and rates the incident as small. In a byte, changing the lowest bit alters a value by one. Changing the highest can alter it by 128. The location and the use of the word matter.

### Classify the effect

A transient fault can affect one operation. A permanent fault persists, as when a signal remains at zero. The first question is whether the applied input makes the defect visible. The second is whether the resulting error reaches an output. Detection and recovery are separate events.

Supply and clock disturbances, electromagnetic interference and radiation can affect electronics. Their physical effects depend on equipment and construction. Our experiments introduce a specified change in a numerical model without representing a physical mechanism.

### Protect the next action

A controller with three valid states can store them in two bits. This leaves one unused encoding. If the controller reads that encoding, it should suppress publication, report the condition and recover to a defined state. Also test a change from one valid encoding to another. An illegal-state check alone cannot recognize it.

### Try it on paper

Flip bit three of the value eight. The output becomes zero. Removing the same bit permanently also gives zero for that input. Use a sequence of reads to separate a one-time change from a persistent condition.

### Review

A stuck line caused no differences. What should you inspect first?

For writing a digital test bench to exercise faults, see [[12]](#s379).

<a id="s261"></a>

# Chapter 20    /    Worked tutorial

## Separate a fault from its visible effect

Suppose a number should be copied unchanged. One line can carry only zero. When the requested bit is zero the delivered number is correct. The restriction on the line is still present. When the requested bit is one the same restriction produces an error. A later check may detect it before the operator receives an incorrect report.

### Make a fault diary

Use one row per input. Record the intended value, the imposed change, the value observed and the action taken. For input five, write 00000101. Change bit two to zero. The result is one. For input one, forcing that same bit low leaves the number unchanged. Toggling the bit instead would turn one into five. A permanent low and a one-time inversion make different predictions.

### Test the stimulus

A set of sixteen inputs can sound substantial. Write zero through fifteen as eight-bit words. All the high four positions are zero on every row. A stuck-low line in that half has never been asked to do anything it cannot do. A test plan should say which positions were actually driven high.

### Follow the action after detection

For the logger draw three circles labeled acquire, check and publish. Put a token on acquire. Advance one place at each tick and start again after publish. Now substitute an unused state on one tick. The recovery rule raises an alarm, suppresses publication and puts the token back on acquire for the next tick. Follow two more ticks to see when work can resume.

A test that only counts alarms could pass even if a bad sample was published on the alarm tick. Check the forbidden action at that tick and a permitted action after recovery.

### At the bench

[Lab 47. Same number of flips, different damage](#s262)    250

[Lab 48. The fault your tests miss](#s265)    253

[Lab 49. An illegal state on the publish path](#s268)    256

<a id="s262"></a>

<a id="lesson-47"></a>

# Lab 47    /    Behavioral simulation

## Same number of flips, different damage

Every sample changes in exactly one bit. Compare the numerical damage at the low and high ends of a byte.

### Predict before opening the trace

Can every error change one bit yet differ greatly in numerical size?

For inputs zero to fifteen XOR a one shifted left x places. Take the absolute difference and compare with the Hamming distance.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 20 and Lab 47. Read the control labeled Bit index.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Choose an input of one in the case column. Write it with eight positions. Invert the lowest position and compare input with output. Repeat for input zero to check the sign.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Invert the highest position. For the same two cases record signed differences before consulting absolute error. Check whether any supplied input already had the top bit set.

4. Save the second CSV. Is Hamming distance enough to rate severity?

### If the result looks wrong

The distance in bits counts changed places. Absolute error measures the difference between represented numbers. The two units are distinct.

### Try a third setting, x = 2

Choose bit two. Which input reverses the signed error seen at zero?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 2 and record the value labeled Maximum absolute error before checking the worked example.

<a id="s263"></a>

# Lab 47    /    Evidence

## Read the trace for Lab 47

Figure 47 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled absolute error. Each strip has its own scale. The heading compares the two summaries.

![Figure 47](../figures/47.svg)

Figure 47. Same number of flips, different damage. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 2 of 16 gives case = 1, input = 1, output = 0, absolute error = 1.

At x = 7, record 2 of 16 gives case = 1, input = 1, output = 129, absolute error = 128.

The first differing row has case = 0. Read across from the left. The first field to change is output, from 1 to 128.

### Account for the result

For input one, the low flip changes one to zero. The high flip changes one to 129. The absolute differences are one and 128. No other bit is modified, so the magnitude is constant within each sweep of inputs.

At x = 0, the result for maximum absolute error was 1. At x = 7, it was 128. A single changed bit has a weight determined by its position. The absolute error can be large despite a small bit count.

A transient data error is assumed at a single abstract boundary.

<a id="s264"></a>

# Lab 47    /    Implementation

## How Lab 47 works

Shifting a single one by x builds the selected weight. XOR toggles that place. The absolute value removes direction before the largest error is selected.

```python
def lab47(x):
    rows = [(i,i,i^(1<<x),abs(i-(i^(1<<x)))) for i in range(16)]
    return trace("case|input|output|absolute error",rows,max(r[3] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for maximum absolute error. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 2   2 -> 4   3 -> 8
4 -> 16   5 -> 32   6 -> 64   7 -> 128
```

### Your third setting

At x = 2, Maximum absolute error = 4. Input four becomes zero. The signed error changes from plus four to minus four while the absolute error stays four.

### Extend the investigation

Find a pair of inputs that produce errors of opposite signs at bit two.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/47-0.json. The second compares the model against the recorded sweep. See labs/47.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 47 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 47
```

<a id="s265"></a>

<a id="lesson-48"></a>

# Lab 48    /    Behavioral simulation

## The fault your tests miss

A line is permanently low. A passing suite might never have driven it high.

### Predict before opening the trace

Which tests ever demand a one on the selected line?

Clear bit x for every input from zero to fifteen. Count differences. For an unexposed line, construct a value that demands a one in that position.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 20 and Lab 48. Read the control labeled Stuck bit.

2. Set x to 3 and choose Run experiment. Expand Raw observations. At bit three write the inputs that contain the weight eight. Compare the two halves of the trace. Count every row whose output differs from the original.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Move to bit four. Write the smallest number containing that weight and compare it with the largest supplied input. Explain what a quiet exposed column can establish.

4. Save the second CSV. What one extra vector exposes bit seven?

### If the result looks wrong

The slider selects a fault position. It does not extend the input range. Propose additional input values on paper rather than searching for a missing input control.

### Try a third setting, x = 7

Select bit seven. Name the smallest additional input needed to see the fault.

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Exposing inputs before checking the worked example.

<a id="s266"></a>

# Lab 48    /    Evidence

## Read the trace for Lab 48

Figure 48 shows the first setting. The bottom axis is labeled input. Follow the last strip, labeled exposed. Each strip has its own scale. The heading compares the two summaries.

![Figure 48](../figures/48.svg)

Figure 48. The fault your tests miss. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 9 of 16 gives input = 8, stuck low = 0, exposed = 1.

At x = 4, record 9 of 16 gives input = 8, stuck low = 8, exposed = 0.

The first differing row has input = 8. Read across from the left. The first field to change is stuck low, from 0 to 8.

### Account for the result

Inputs 8 through 15 set bit three. Eight inputs therefore expose that fault. Bit four first appears at 16, which lies outside this stimulus. Zero exposing inputs for that line is a coverage gap.

At x = 3, the result for exposing inputs was 8. At x = 4, it was 0. The original inputs never set the upper four bits. The apparent improvement at bit four reflects missing stimulus.

The original stimulus covers only the low four bits.

<a id="s267"></a>

# Lab 48    /    Implementation

## How Lab 48 works

Complementing a one-bit mask gives zeros only at the selected place within the byte. AND clears that bit whether or not the input was high.

```python
def lab48(x):
    rows = [(i,i&~(1<<x),int(i!=(i&~(1<<x)))) for i in range(16)]
    return trace("input|stuck low|exposed",rows,sum(r[2] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for exposing inputs. Check both rows against Compare all eight settings.

```
0 -> 8   1 -> 8   2 -> 8   3 -> 8
4 -> 0   5 -> 0   6 -> 0   7 -> 0
```

### Your third setting

At x = 7, Exposing inputs = 0. The smallest is 128. The existing sixteen cases all request zero at that position.

### Extend the investigation

Propose a minimal extension that exercises every high bit against a stuck-low assumption.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/48-3.json. The second compares the model against the recorded sweep. See labs/48.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 48 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 48
```

<a id="s268"></a>

<a id="lesson-49"></a>

# Lab 49    /    Behavioral simulation

## An illegal state on the publish path

A three-state controller briefly reads state three, which has no assigned function. Decide how to recover.

### Predict before opening the trace

Can recovery change the number of reports even when every fault raises an alarm?

Cycle through acquire, check and publish encoded as zero, one and two. At tick x substitute three. Demand an alarm, suppress publication and return to acquire.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 20 and Lab 49. Read the control labeled Fault tick.

2. Set x to 0 and choose Run experiment. Expand Raw observations. At tick 0 inspect observed, alarm, next and publish together. Trace the return to acquire and mark the first later publication. Count publications to tick 9.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Move the invalid state to tick 1. Rebuild the cycle from the following tick. Compare publication times with the earlier list and look at the end of the recording.

4. Save the second CSV. Why might the number of published samples depend on fault time?

### If the result looks wrong

The next column is the intended state for the following tick. A scheduled substitution can override it. An alarm must suppress publication on that same row.

### Try a third setting, x = 2

Replace the first publish state at tick 2. Which later ticks publish?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 2 and record the value labeled Published samples before checking the worked example.

<a id="s269"></a>

# Lab 49    /    Evidence

## Read the trace for Lab 49

Figure 49 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled publish. Each strip has its own scale. The heading compares the two summaries.

![Figure 49](../figures/49.svg)

Figure 49. An illegal state on the publish path. Behavioral simulation. The traces show x = 0.

### Check two records

At x = 0, record 1 of 10 gives tick = 0, observed = 3, alarm = 1, next = 0, publish = 0.

At x = 1, record 2 of 10 gives tick = 1, observed = 3, alarm = 1, next = 0, publish = 0.

The first differing row has tick = 0. Read across from the left. The first field to change is observed, from 3 to 0.

### Account for the result

After the fault at zero, acquire starts at tick 1. Publication occurs at 3, 6 and 9. After a fault at one, acquisition restarts at 2 and publication occurs at 4 and 7. Tick 10 would be outside the record.

At x = 0, the result for published samples was 3. At x = 1, it was 2. Recovery resets the phase of the publication cycle. The count of lost outputs depends on the replaced state.

Only a single invalid encoding is injected.

<a id="s270"></a>

# Lab 49    /    Implementation

## How Lab 49 works

The raw variable takes value three at the selected tick. That value sets alarm and forces the stored state to zero. Publication requires raw to equal two.

```python
def lab49(x):
    state = 0
    rows = []
    for i in range(10):
        raw = 3 if i==x else state
        alarm = raw==3
        state = 0 if alarm else (raw+1)%3
        rows.append([i,raw,int(alarm),state,int(raw==2)])
    return trace("tick|observed|alarm|next|publish",rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for published samples. Check both rows against Compare all eight settings.

```
0 -> 3   1 -> 2   2 -> 2   3 -> 3
4 -> 2   5 -> 2   6 -> 3   7 -> 2
```

### Your third setting

At x = 2, Published samples = 2. The next acquisition is at 3. Publication follows at 5 and 8. The ten-tick recording ends before another publication.

### Extend the investigation

Substitute a valid publish encoding during acquire. Would the illegal-state alarm notice?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/49-0.json. The second compares the model against the recorded sweep. See labs/49.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 49 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 49
```

<a id="s271"></a>

# Chapter 20    /    Discussion

## Check your reasoning

### Lab 47. Same number of flips, different damage

Is Hamming distance enough to rate severity?

One bit always changes, yet its numerical weight is two raised to x. Rank consequences in the units used by the application.

Find a pair of inputs that produce errors of opposite signs at bit two.

Zero becomes four, while four becomes zero. Both absolute errors are four and each word differs by one bit.

### Lab 48. The fault your tests miss

What one extra vector exposes bit seven?

Use 128. The expected output is 128 and the defective output is zero. Add a walking-one test over all lines.

Propose a minimal extension that exercises every high bit against a stuck-low assumption.

Add the value 255 to require a one at every position. Use separate walking-one values when the failing position must be isolated.

### Lab 49. An illegal state on the publish path

Why might the number of published samples depend on fault time?

A recovery replaces the current phase and restarts the sequence. A fault just before publication discards different work from one at acquisition.

Substitute a valid publish encoding during acquire. Would the illegal-state alarm notice?

The encoding passes the membership test. Enforce legal transitions or preserve independent progress evidence.

### Chapter review

A stuck line caused no differences. What should you inspect first?

Check whether the test ever requested the opposite level. A fault can be present throughout a test without being activated.

### What to remember

A fault must first be exposed. Then inspect both the forbidden action during detection and the required action after recovery.

<a id="s272"></a>

# Chapter 20    /    Design problem

## Which test inputs are missing?

A device processes eight-bit values. The test team tries every input from 0 through 15 and reports that a bit permanently held at zero was never observed to be wrong. Lab 48 at x = 4 produces this result. Find the smallest extra input that can expose the fault. Then design a short test for all eight single stuck-low faults.

### Worked solution

Bit 4 carries weight 16. Every input from 0 through 15 has a zero there. Forcing that bit low leaves every tested value unchanged. Input 16 should return 16 from a correct identity device. With bit 4 held low, it returns zero.

### Choose the observation first

If a tester sees the whole output byte, a single input of 255 exercises all eight positions at once. Each single stuck-low fault removes its own weight from 255. An output of 239, for example, is short by 16 and identifies bit 4 under the stated fault model.

If the tester records only whether the output was wrong, all eight faults give the same failure indication for input 255. Detection is still possible. Identification now needs more information.

### Design for a one-bit result

Test 1, 2, 4, 8, 16, 32, 64 and 128 separately. Each test raises exactly one input bit. A failure identifies the position that could not pass a one. The extra inputs are proposed tests beyond the supplied sweep. Neither design establishes coverage for unrelated arithmetic faults or several interacting defects.

### Records for this problem

[Lab 48. The fault your tests miss](#s265)    253

<a id="s273"></a>

# Part 4    /    Review across chapters

## Is a quiet trace evidence of improvement?

The logger team adds a moving average to its display. The displayed peak drops from 8 to 1. A report says that the source disturbance has fallen by 87.5 percent and the alarm is more reliable. Review the two claims and propose a comparison that would separate them.

### Worked solution

The arithmetic describes the displayed peak. The drop is seven units relative to the original eight. In Lab 46 an eight-sample window produces exactly this result from the same input. The single input of 8 remains. Its contribution appears as eight consecutive reports of 1.

### Keep an observation before the filter

Record the input and output on a common time scale. Compare both channels with and without the filter under the same input. Lab 38 shows why the sampling times also matter. Two different continuous signals can agree at every point on one sampling grid.

### Test both costs of an alarm

Define the events the alarm must report and the time allowed for a response. Include trials with no event and trials with short events. Count false alarms in the first set and missed or late detections in the second.

In Lab 42, changing the cutoff from 2 to 3 reduces the number of flags from four to zero in 80 simulated trials without an injected effect. The observed fraction drops from 5 percent to zero. Those trials contain no positive examples from which to estimate missed detections.

### Decision

Report the reduced displayed peak. Withhold the claims about the source and the alarm until the input comparison and both kinds of alarm trials are available.

### Records for this problem

[Lab 38. Two tones with identical samples](#s214)    202

[Lab 42. An alarm with no injected effect](#s232)    220

[Lab 46. A smaller peak with a longer tail](#s254)    242

<a id="s274"></a>

# Chapter 21

## From a behavior to a circuit

### Before you start

Use old and new values from Chapter 2. A pulse here is a single high output at a sampled edge. The circuit remembers one previous input.

### Learning objectives

Predict pulse and vote separately. Identify which result requires history and distinguish a behavioral trace from a hardware description simulation.

Use Table 21 to examine the low sample separating two requests.

Table 21. Lab 50 at x = 5. One pulse for a long request.

| edge | ready | pulse |
| ---: | ---: | ---: |
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 1 | 0 |
| 6 | 1 | 0 |
| 7 | 0 | 0 |
| 8 | 1 | 1 |

Ready rises at edge 1 and remains high through edge 6. Pulse is already zero at edge 2. Edge 7 samples a low level, allowing edge 8 to produce a second pulse. Only selected edges are displayed.

### Decide from the evidence

If edge 7 also samples high, how many pulses remain? Would a disagreement between three voter inputs necessarily change that answer?

### Worked answer

Without the intervening low, the second high interval continues the first. Only edge 1 produces a pulse. The voter uses the current channel bits separately. Its disagreement alarm does not supply the remembered ready value. Check these behaviors independently.

[Design problem. How wide must the gap be?](#s284)

[Lab 50. One pulse for a long request](#s277)

[Lab 51. Three opinions and one decision](#s280)

<a id="s275"></a>

# Chapter 21    /    Principles

## Sequential and combinational logic

A sensor holds ready high for three successive clock edges. The logger should count one event. Sketch the ready line and mark the first high sample after a low sample. That mark is the output we want.

### Describe concurrent work

A field-programmable gate array, or FPGA, contains configurable logic, storage and routing. A hardware description language expresses connections and behavior. In a register-transfer level description, usually called RTL, clocked storage separates combinational calculations.

Open hardware/monitor.sv. The always_ff block updates previous and pulse at a rising edge. Nonblocking assignments use the values sampled before the update. This lets pulse compare the current ready input with the earlier stored ready. The always_comb block computes a vote directly from the three current channel inputs.

### Check the right representation

A simulator evaluates the description for a sequence of inputs. Synthesis maps it to logic. A post-synthesis check can expose a mismatch in the resulting network. Timing analysis uses delay assumptions and constraints. Routing and physical measurements answer further questions about an implemented device.

The Python test bench drives inputs before the active edge and reads after the outputs settle. Record both the stimulus and the observed response. A waveform that looks reasonable still needs an explicit check.

### Try it on paper

The clocked pulse observer and the voter share one module. The vote responds to the current channels. The pulse depends on history. Compare them at two adjacent ticks in the recorded HDL table.

### Review

Why can a high signal lasting two events be counted only once?

Compare the Python test bench in [[12]](#s379) with the compiled simulation approach in [[13]](#s380).

<a id="s276"></a>

# Chapter 21    /    Worked tutorial

## Trace two kinds of logic on the same clock

Open hardware/monitor.sv in a text editor. The module is a list of inputs and outputs followed by rules. clk supplies timing. reset initializes the stored history. ready says a request is present. The three positions of channels provide the votes. A signal called previous keeps a single bit of history inside the module.

### Read two edges slowly

In the block labeled always_ff, posedge means a transition from low to high. The statements marked with a less-than sign followed by an equals sign schedule updates. For this block read every right-hand side using the old stored values before replacing any of them. The tilde reverses a bit.

Suppose previous is zero and ready is one, with reset low. The pulse calculation uses one AND the complement of zero, so pulse becomes one. At the same edge previous becomes one. On another high sample the complement of previous is now zero and the pulse falls. An intervening low sample is needed to prepare for another rise.

### Test a rule with no history

The always_comb block uses current channel values. For 011 the low pair is high, so the vote is high. The channels disagree, so mismatch is high as well. For 111 the vote remains high but disagreement disappears. The reset branch of the clocked block does not clear this combinational vote.

### Compare with a separate recording

Open hardware/simulation.csv. At ticks 2 and 3 ready stays high while pulse falls from one to zero. In the same rows vote changes from zero to one. Different signals are answering different questions. The recorded hardware simulation uses its own stimulus. For a comparison match ready history or channel pattern before comparing outputs.

### At the bench

[Lab 50. One pulse for a long request](#s277)    265

[Lab 51. Three opinions and one decision](#s280)    268

<a id="s277"></a>

<a id="lesson-50"></a>

# Lab 50    /    Behavioral simulation

## One pulse for a long request

A request remains high for several cycles. A downstream counter must advance once per rising edge.

### Predict before opening the trace

Can a second request be counted if ready never goes low between requests?

Start low. Raise ready at tick one for x plus one ticks and again from tick eight. Compare each sampled level with the previous one. Check the independent HDL trace too.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 21 and Lab 50. Read the control labeled Extra high ticks.

2. Set x to 5 and choose Run experiment. Expand Raw observations. At edges 6, 7 and 8 read ready in order. Draw a mark over each high sample preceded by a low one. Count marks over the whole recording and compare with pulse.

3. Save the first CSV. Select Compare x = 6 or set x to 6 and run again. Extend the first interval by one tick. Revisit edge 7 before checking the pulse at 8. Open the recorded Icarus run and find two adjacent high samples in that separate stimulus.

4. Save the second CSV. When do the two requests merge?

### If the result looks wrong

The hardware simulation has its own pattern. Match consecutive ready levels instead of expecting the same numbered edges. In particular compare its ticks 2 and 3.

### Try a third setting, x = 7

Make the first interval even longer. Will the shared edge create a new pulse?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Rising pulses before checking the worked example.

<a id="s278"></a>

# Lab 50    /    Evidence

## Read the trace for Lab 50

Figure 50 shows the first setting. The bottom axis is labeled edge. Follow the last strip, labeled pulse. Each strip has its own scale. The heading compares the two summaries.

![Figure 50](../figures/50.svg)

Figure 50. One pulse for a long request. Behavioral simulation. The traces show x = 5.

### Check two records

At x = 5, record 9 of 12 gives edge = 8, ready = 1, pulse = 1.

At x = 6, record 9 of 12 gives edge = 8, ready = 1, pulse = 0.

The first differing row has edge = 7. Read across from the left. The first field to change is ready, from 0 to 1.

### Account for the result

The first high interval spans edges 1 through 6 or 1 through 7. Edge 7 is low only in the first case. Thus the pulse positions are 1 and 8 for the shorter request and only 1 for the longer one.

At x = 5, the result for rising pulses was 2. At x = 6, it was 1. Consecutive high intervals merge when no low clock separates them. Pulse counting then loses the second request.

The input is synchronous. Crossing clock domains needs a separate design.

<a id="s279"></a>

# Lab 50    /    Implementation

## How Lab 50 works

The condition for v joins two high intervals. The old value of previous is used to calculate pulse before being replaced. A run of high samples therefore gives one leading pulse.

```python
def lab50(x):
    previous = 0
    rows = []
    for i in range(12):
        v = int(1<=i<2+x or i>=8)
        rows.append([i,v,int(v and not previous)])
        previous = v
    return trace("edge|ready|pulse",rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for rising pulses. Check both rows against Compare all eight settings.

```
0 -> 2   1 -> 2   2 -> 2   3 -> 2
4 -> 2   5 -> 2   6 -> 1   7 -> 1
```

### Your third setting

At x = 7, Rising pulses = 1. No. The intervals overlap at edge 8. Only the rise at edge 1 remains visible.

### Extend the investigation

At x = 6 add a low sample just before tick eight. What changes?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/50-5.json. The second compares the model against the recorded sweep. See labs/50.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 50 --x 5
.\.venv\Scripts\python.exe lab.py test --lab 50
```

<a id="s280"></a>

<a id="lesson-51"></a>

# Lab 51    /    Behavioral simulation

## Three opinions and one decision

Three channels feed a voter. Identify when a majority and a disagreement can be true together.

### Predict before opening the trace

Does a disagreement necessarily make the majority low?

XOR each three-bit pattern with x. Compute the OR of all pairwise AND terms. Compare with a count of at least two ones and check the disagreement output.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 21 and Lab 51. Read the control labeled Pattern XOR mask.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Copy A, B and C from pattern 0. Underline every pair that contains two ones. Give the vote a one when at least one pair is underlined. Mark a split separately.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Repeat the first pattern for mask three. Compare the vote and mismatch columns, then find the row with three high inputs and compare again.

4. Save the second CSV. Why keep an alarm when the vote looks right?

### If the result looks wrong

Pattern labels show the input before XOR. The A, B and C columns show the actual voter inputs afterward. The headline reports the first row alone.

### Try a third setting, x = 7

Choose mask seven. What happens on pattern zero?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled First vote before checking the worked example.

<a id="s281"></a>

# Lab 51    /    Evidence

## Read the trace for Lab 51

Figure 51 shows the first setting. The bottom axis is labeled pattern. Follow the last strip, labeled mismatch. Each strip has its own scale. The heading compares the two summaries.

![Figure 51](../figures/51.svg)

Figure 51. Three opinions and one decision. Behavioral simulation. The traces show x = 1.

### Check two records

At x = 1, record 1 of 8 gives pattern = 0, A = 1, B = 0, C = 0, vote = 0, mismatch = 1.

At x = 3, record 1 of 8 gives pattern = 0, A = 1, B = 1, C = 0, vote = 1, mismatch = 1.

The first differing row has pattern = 0. Read across from the left. The first field to change is B, from 0 to 1.

### Account for the result

At pattern zero the mask determines the channel bits. Mask one gives A alone high. Mask three gives A and B high. Their pair satisfies the majority rule. Both rows still indicate disagreement.

At x = 1, the result for first vote was 0. At x = 3, it was 1. At pattern zero the channel word after XOR equals the selected mask. Two high inputs are sufficient for a high vote.

The voter itself is assumed reliable.

<a id="s282"></a>

# Lab 51    /    Implementation

## How Lab 51 works

The mask reorders all eight combinations. The three AND expressions cover every pair and OR combines them. Counting one or two high channels gives disagreement.

```python
def lab51(x):
    rows = []
    for t in range(8):
        a,b,c = bits(t^x)[:3]
        rows.append([t,a,b,c,(a&b)|(b&c)|(a&c),int(a+b+c in (1,2))])
    return trace("pattern|A|B|C|vote|mismatch",rows,rows[0][4])
```

### Check every setting

Each pair gives the setting followed by the result for first vote. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 0   2 -> 0   3 -> 1
4 -> 0   5 -> 1   6 -> 1   7 -> 1
```

### Your third setting

At x = 7, First vote = 1. All three channels are one. The voter returns one, with no mismatch because the inputs agree.

### Extend the investigation

List the channel words after XOR that cause both a high vote and disagreement.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/51-1.json. The second compares the model against the recorded sweep. See labs/51.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 51 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 51
```

<a id="s283"></a>

# Chapter 21    /    Discussion

## Check your reasoning

### Lab 50. One pulse for a long request

When do the two requests merge?

At x equal to six the first high interval reaches tick seven. With no intervening low sample the second rising edge disappears.

At x = 6 add a low sample just before tick eight. What changes?

The stored previous level becomes zero and the high sample at eight produces a second pulse.

### Lab 51. Three opinions and one decision

Why keep an alarm when the vote looks right?

A split vote can mask a degraded channel. The alarm gives maintenance evidence before another channel fails.

List the channel words after XOR that cause both a high vote and disagreement.

Patterns 011, 101 and 110 contain two ones and one zero. Pattern 111 is unanimous and raises no disagreement.

### Chapter review

Why can a high signal lasting two events be counted only once?

With no intervening low sample, both events produce the same observed history as one long event. Use a handshake or a count when separation matters.

### What to remember

Stateful logic consumes a history. Combinational logic consumes a current input pattern. Compare the same histories and patterns when checking a separate simulator.

<a id="s284"></a>

# Chapter 21    /    Design problem

## How wide must the gap be?

Two requests are meant to produce two pulses. In Lab 50 the first request begins at edge 1. The second begins at edge 8. The detector emits a pulse only when it sees a high sample immediately after a low sample. How long can the first request remain high without hiding the second?

### Worked solution

For the pulse at edge 8, the detector needs a low value at edge 7. The first request may therefore occupy edges 1 through 6 inclusive. That is six consecutive high samples. At x = 5, inspect edges 6, 7 and 8. The sampled levels are 1, 0 and 1. The pulses occur at 1 and 8.

At x = 6 the first request includes edge 7. The sampled sequence now remains high from the first request into the second. Only the pulse at edge 1 survives. A longer request has reduced the event count.

### Draw a different history

One long request and two requests with a brief low gap entirely between sampling edges could supply the same sequence of high samples. A detector using only those samples must give the same answer to both histories.

### Write an interface condition

Require at least one sampled low level between consecutive requests and ensure that each request reaches a sampling edge. If the sender cannot guarantee these conditions, the two sides could instead exchange an explicit acknowledgment. That design would need a test for a second request arriving before the first acknowledgment.

### Records for this problem

[Lab 50. One pulse for a long request](#s277)    265

<a id="s285"></a>

# Chapter 22

## What will catch the next error?

### Before you start

Review the majority rule in Chapter 21. A fault mask marks which channels invert. The alarm reports disagreement, regardless of which channel is right.

### Learning objectives

Separate detection from correct delivery. Count outcomes under a declared fault distribution and explain the watchdog boundary.

Use Table 22 to test whether disagreement alone identifies a correct vote.

Table 22. Lab 54 at x = 3. When two copies agree on the wrong bit.

| correct bit | A | B | C | vote | alarm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 |

Mask 3 inverts A and B. For a correct bit of 0, two ones win. For a correct bit of 1, two zeros win. Both rows raise the alarm. The same alarm also occurs with just one inverted channel.

### Decide from the evidence

Suppose the mask is equally likely to be any of the seven nonzero masks. How often is the vote wrong? How often is the vote wrong without an alarm?

### Worked answer

Three masks invert exactly two channels and one inverts all three. Four of seven produce a wrong majority. Only the all-three mask also preserves agreement, giving one silent failure in seven. If only single inversions are possible both fractions become zero.

[Design problem. When should a voter raise an alarm?](#s300)

[Lab 52. A heartbeat just in time](#s289)

[Lab 53. Count every parity blind spot](#s292)

[Lab 54. When two copies agree on the wrong bit](#s295)

<a id="s286"></a>

# Chapter 22    /    Principles

## Detection, voting and recovery

Three copies of a calculation agree. That sounds reassuring until you learn that all three read the same damaged input. A defense needs a stated fault model and a clear response when its assumptions fail.

### Detection, correction and recovery

A parity bit detects odd numbers of flips. A single-error-correcting code can identify the changed position within its assumptions. A majority voter can mask one faulty channel among three. The channel disagreement still deserves an alarm because the next fault may change the vote.

A watchdog observes progress over time. Tie the heartbeat to completed work, define which event wins at the timeout boundary and verify that recovery cannot endlessly repeat a bad action. A fail-safe response depends on the application. For this logger a visible missing record is preferable to publishing a fabricated temperature.

### Match the defense to the observation

Integrity checks protect a record under specific assumptions about its reference. Restricted debug permissions reduce the set of permitted operations. Constant-time routines aim to reduce dependence on sensitive inputs. Evaluate each protection against its own failure model. A timing check provides little evidence about persistence after a reset.

### Review

How can redundancy make failure harder to notice?

For driving a simulated hardware monitor, see [[12]](#s379).

<a id="s287"></a>

# Chapter 22    /    Worked tutorial

## Ask which failures look alike

A manager requests a single alarm for every problem in the logger. Consider three incidents. The acquisition routine stops, a stored reading changes, and three independent computations no longer agree. Each needs a different observation. An alarm that watches time cannot tell whether a completed computation returned the right answer.

### Watch time between completions

Draw four empty squares after a confirmed heartbeat. Each missed tick fills one square. A heartbeat clears the row before the timeout is considered. If the fourth square would be filled but a heartbeat arrives then, the monitor accepts the heartbeat. Without it, the monitor records a reset and begins counting again. This order is a design choice worth documenting explicitly.

### Watch consistency within a word

Write 101 beside a copy. Toggle the two lowest bits of the copy to get 110. The two words have the same number of ones. A parity check misses the change. Now toggle only the lowest bit of the original to obtain 100. Parity changes. To discuss detection probability you must also specify how often each kind of change occurs.

### Watch agreement between copies

Give three students the correct answer zero. Ask one to invert it. A majority still gives zero and disagreement is visible. Ask two to invert it. Disagreement is still visible, but the answer is now wrong. Ask all three. The answer remains wrong and the disagreement disappears.

A design review needs two separate entries for each event. Did the system return a correct output? Did it report degraded conditions? Keeping both entries helps distinguish an urgent wrong result from a maintenance need that has not yet changed the answer.

### At the bench

[Lab 52. A heartbeat just in time](#s289)    277

[Lab 53. Count every parity blind spot](#s292)    280

[Lab 54. When two copies agree on the wrong bit](#s295)    283

<a id="s288"></a>

# Chapter 22    /    Calculations

## Work through the numbers

Use Equation (22.1) to calculate the conditional miss probability,

    p = U / M     (22.1)

where p is the probability of missing an error under uniform sampling over nonzero error masks. U counts undetected nonzero masks and M counts all nonzero masks. M must be positive. For three bits, three of seven masks escape even parity checking.

### Change the probability model

For a three-bit word, list the nonzero masks. The odd-weight masks are 001, 010, 100 and 111. Even parity detects each one. The even-weight masks are 011, 101 and 110. Each passes undetected.

Now suppose a process always changes exactly one bit. How does the result change? Keep the same detector and the same word length. Change only which masks can occur.

The three legal masks all have weight one. Detection is certain within this restricted model. The earlier ratio of three misses in seven was conditional on uniform sampling of every nonzero mask. Record the distribution whenever you quote a probability.

### Check your units

The numerator counts missed masks and the denominator counts eligible masks. Both are counts of the same kind of object. Three divided by seven is about 0.429, or 42.9 percent under that distribution.

<a id="s289"></a>

<a id="lesson-52"></a>

# Lab 52    /    Behavioral simulation

## A heartbeat just in time

A watchdog expires after four missed ticks. Determine what happens when a heartbeat coincides with the deadline.

### Predict before opening the trace

Does a beat arriving on the fourth tick prevent expiration?

Send beats at zero, x plus one and ten. Process a beat before testing expiration. Count to four, log a reset, then clear the age.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 22 and Lab 52. Read the control labeled Second beat offset.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Write beats above ticks 0, 4 and 10. Count the empty ticks between them. Inspect age at 3 and 4, then follow the next four empty ticks through 8.

3. Save the first CSV. Select Compare x = 4 or set x to 4 and run again. Move the second beat to tick 5. Reconstruct the age at 4 and 9. Mark the resets on the timeline and check the following tick each time.

4. Save the second CSV. Could a busy loop keep a failing system alive?

### If the result looks wrong

An age of four is visible on the reset row. Internal age is cleared just after that row. Do not carry four into the next calculation.

### Try a third setting, x = 5

Send the second beat at tick 6. Does the monitor expire twice?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Resets before checking the worked example.

<a id="s290"></a>

# Lab 52    /    Evidence

## Read the trace for Lab 52

Figure 52 shows the first setting. The bottom axis is labeled tick. Follow the last strip, labeled reset. Each strip has its own scale. The heading compares the two summaries.

![Figure 52](../figures/52.svg)

Figure 52. A heartbeat just in time. Behavioral simulation. The traces show x = 3.

### Check two records

At x = 3, record 5 of 12 gives tick = 4, heartbeat = 1, age = 0, reset = 0.

At x = 4, record 5 of 12 gives tick = 4, heartbeat = 0, age = 4, reset = 1.

The first differing row has tick = 4. Read across from the left. The first field to change is heartbeat, from 1 to 0.

### Account for the result

With a beat at tick 4 the only expiry occurs at 8. With a beat at 5 the monitor first expires at 4 and again at 9. Each expiry starts a new count even before another beat arrives.

At x = 3, the result for resets was 1. At x = 4, it was 2. The first deadline stays at tick 4 as the second beat moves. A reset also clears the elapsed count.

The timeout is a rule in ticks. No independent clock is present.

<a id="s291"></a>

# Lab 52    /    Implementation

## How Lab 52 works

A heartbeat first sets age to zero. The equality test then checks for four. The row is saved before the reset action clears the counter for the next tick.

```python
def lab52(x):
    age = 0
    rows = []
    for t in range(12):
        beat = int(t in (0,x+1,10))
        age = 0 if beat else age+1
        reset = int(age==4)
        rows.append([t,beat,age,reset])
        if reset:
            age = 0
    return trace("tick|heartbeat|age|reset",rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for resets. Check both rows against Compare all eight settings.

```
0 -> 2   1 -> 1   2 -> 1   3 -> 1
4 -> 2   5 -> 1   6 -> 1   7 -> 1
```

### Your third setting

At x = 5, Resets = 1. Only tick 4 expires. Tick 6 starts a new count and the beat at 10 wins at its deadline.

### Extend the investigation

For x = 3 identify the reset after the second beat and explain why the earlier deadline does not fire.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/52-3.json. The second compares the model against the recorded sweep. See labs/52.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 52 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 52
```

<a id="s292"></a>

<a id="lesson-53"></a>

# Lab 53    /    Finite enumeration

## Count every parity blind spot

A parity check covers a word. Determine exactly how many changed words evade its alarm under one stated distribution.

### Predict before opening the trace

Which changed words are invisible to parity?

Enumerate all nonzero masks for x plus one bits. Count ones in each mask. Separate odd masks that raise an alarm from nonzero even masks.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 22 and Lab 53. Read the control labeled Width less one.

2. Set x to 1 and choose Run experiment. Expand Raw observations. Use a two-bit word. List masks 01, 10 and 11. Count their ones. Match your counts with weight and identify which nonzero pattern leaves even parity unchanged.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Expand to four bits. Tally missed masks separately for weights two and four. Divide their total by the number of rows only if nonzero masks are equally likely.

4. Save the second CSV. What is the denominator for conditional miss probability?

### If the result looks wrong

The first mask is one. A mask of zero would describe no error and is deliberately absent. The setting is one below the word width.

### Try a third setting, x = 2

Set the width to three. Which mask numbers are missed?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 2 and record the value labeled Missed nonzero masks before checking the worked example.

<a id="s293"></a>

# Lab 53    /    Evidence

## Read the trace for Lab 53

Figure 53 shows the first setting. The bottom axis is labeled error mask. Follow the last strip, labeled missed. Each strip has its own scale. The heading compares the two summaries.

![Figure 53](../figures/53.svg)

Figure 53. Count every parity blind spot. Finite enumeration. The traces show x = 1.

### Check two records

At x = 1, record 3 of 3 gives error mask = 3, weight = 2, detected = 0, missed = 1.

At x = 3, record 3 of 15 gives error mask = 3, weight = 2, detected = 0, missed = 1.

The common rows agree up to this point. The first unmatched error mask is 4, present only at x = 3.

### Account for the result

The two-bit masks contain one nonzero even-weight member, 11. For four bits choose any pair of the four positions in six ways, or all four positions in one way. This gives seven misses among fifteen nonzero masks.

At x = 1, the result for missed nonzero masks was 1. At x = 3, it was 7. Increasing the width grows the set of nonzero even-weight masks. Compare probabilities using the corresponding denominator.

Independent rare bit errors would weight the masks differently.

<a id="s294"></a>

# Lab 53    /    Implementation

## How Lab 53 works

The loop stops before the first value too large for the width. bit_count counts ones. Taking the remainder after division by two distinguishes odd from even weights.

```python
def lab53(x):
    rows = [(i,i.bit_count(),i.bit_count()%2,int(i!=0 and i.bit_count(
            )%2==0)) for i in range(1,2**(x+1))]
    return trace("error mask|weight|detected|missed",rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for missed nonzero masks. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 3   3 -> 7
4 -> 15   5 -> 31   6 -> 63   7 -> 127
```

### Your third setting

At x = 2, Missed nonzero masks = 3. Three, five and six have two set positions. They account for three of the seven nonzero masks.

### Extend the investigation

At width four, count the missed patterns by their weight.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/53-1.json. The second compares the model against the recorded sweep. See labs/53.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 53 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 53
```

<a id="s295"></a>

<a id="lesson-54"></a>

# Lab 54    /    Behavioral simulation

## When two copies agree on the wrong bit

A design review proposes triplication. Find a fault pattern where agreement is misleading.

### Predict before opening the trace

Can a voter issue an alarm while still returning the right bit?

For correct bits zero and one, invert the channels selected by x. Compare the majority with the known answer and record disagreement separately.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 22 and Lab 54. Read the control labeled Fault mask.

2. Set x to 1 and choose Run experiment. Expand Raw observations. For each correct bit, invert A only. Count the high channels. Compare vote directly with correct bit, then inspect alarm as a separate decision.

3. Save the first CSV. Select Compare x = 3 or set x to 3 and run again. Invert A and B. Recheck both rows. Tally wrong votes and alarms independently. Compare these tallies with the first run.

4. Save the second CSV. Which case is wrong without an alarm?

### If the result looks wrong

The summary counts wrong outputs, not alarms. The two rows represent different intended bit values under the same fault pattern.

### Try a third setting, x = 7

Invert every channel. Which observation would be lost if you kept only alarms?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 7 and record the value labeled Wrong votes before checking the worked example.

<a id="s296"></a>

# Lab 54    /    Evidence

## Read the trace for Lab 54

Figure 54 shows the first setting. The bottom axis is labeled correct bit. Follow the last strip, labeled alarm. Each strip has its own scale. The heading compares the two summaries.

![Figure 54](../figures/54.svg)

Figure 54. When two copies agree on the wrong bit. Behavioral simulation. The traces show x = 1.

### Check two records

At x = 1, record 1 of 2 gives correct bit = 0, A = 1, B = 0, C = 0, vote = 0, alarm = 1.

At x = 3, record 1 of 2 gives correct bit = 0, A = 1, B = 1, C = 0, vote = 1, alarm = 1.

The first differing row has correct bit = 0. Read across from the left. The first field to change is B, from 0 to 1.

### Account for the result

For correct zero under mask one the majority sees 1, 0, 0. Under mask three it sees 1, 1, 0. Complement all three for correct one. The single inversion preserves both answers and the double inversion reverses both.

At x = 1, the result for wrong votes was 0. At x = 3, it was 2. Two concurrent inversions defeat the majority even though disagreement remains visible.

Voting cannot repair a shared design error.

<a id="s297"></a>

# Lab 54    /    Implementation

## How Lab 54 works

The three low mask bits choose which channels invert. At least two high inputs produce one. A count strictly between zero and three indicates disagreement.

```python
def lab54(x):
    rows = []
    for v in (0,1):
        a,b,c = [v^i for i in bits(x)[:3]]
        rows.append([v,a,b,c,int(a+b+c>=2),int(0<a+b+c<3)])
    return trace("correct bit|A|B|C|vote|alarm",rows,sum(r[0]!=r[4] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for wrong votes. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 0   2 -> 0   3 -> 2
4 -> 0   5 -> 2   6 -> 2   7 -> 2
```

### Your third setting

At x = 7, Wrong votes = 2. Both intended values are reversed without any disagreement. Both wrong votes would be invisible in an alarm-only report.

### Extend the investigation

Compare masks three and seven using the alarm as well as the vote.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/54-1.json. The second compares the model against the recorded sweep. See labs/54.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 54 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 54
```

<a id="s298"></a>

# Chapter 22    /    Discussion

## Check your reasoning

### Lab 52. A heartbeat just in time

Could a busy loop keep a failing system alive?

Yes, if it feeds the watchdog unconditionally. Require evidence that each critical task progressed before feeding.

For x = 3 identify the reset after the second beat and explain why the earlier deadline does not fire.

A beat at tick four takes priority. Ticks five through eight have no beat, so tick eight raises the reset.

### Lab 53. Count every parity blind spot

What is the denominator for conditional miss probability?

Use all nonzero masks, raise two to the word width and then subtract one. Equal weights are justified only under a uniform nonzero mask model.

At width four, count the missed patterns by their weight.

Six patterns change two bits and one changes all four. Seven of the fifteen nonzero masks are missed under uniform sampling.

### Lab 54. When two copies agree on the wrong bit

Which case is wrong without an alarm?

Mask seven inverts all three. Unanimity returns but the result is wrong. Separate common causes from independent channel errors.

Compare masks three and seven using the alarm as well as the vote.

Both votes are wrong. Three produces a split and an alarm, while seven produces a unanimous error.

### Chapter review

How can redundancy make failure harder to notice?

The majority can keep the output correct while one channel fails. Preserve disagreement evidence and plan a maintenance response.

### What to remember

A correct result can hide a degraded channel. An incorrect result can be unanimous. Report delivery and detection separately and name the conditions used for both counts.

<a id="s299"></a>

# Chapter 22    /    Decision diagram

## Can unanimous channels be wrong?

Diagram 5 classifies Lab 54 with a known correct input. The alarm sees whether the three channels agree. Only the experimenter knows which channels were inverted. The second decision is an analysis of the fault mask and is unavailable to the voter itself.

![Diagram 5. Compare three bits. Any disagreement? If no, no alarm. If yes, continue. Two bits inverted? If no, right vote, alarm. If yes, wrong vote, alarm.](../figures/decision-5.svg)

Diagram 5. Alarm and vote outcomes for a known three-channel test.

Start with a correct bit of 0. Mask 1 changes just A, giving 1, 0, 0. The majority stays 0. Mask 3 gives 1, 1, 0 and the majority becomes 1. The alarm is identical in both cases. The number of changed channels determines whether the vote survives.

### Test a different case

The alarm is quiet. Name two possible masks and explain how a test can distinguish them. Would a second trial using a correct bit of 1 remove the ambiguity if only the alarm were recorded?

### Check your reasoning

Masks 0 and 7 both give unanimity. Mask 0 preserves the correct bit and mask 7 complements it. Changing the stimulus keeps the alarm quiet for both. Record the known input and vote as well as the alarm to reveal the difference.

<a id="s300"></a>

# Chapter 22    /    Design problem

## When should a voter raise an alarm?

A display uses three copies of one bit. It presents the majority value and raises an alarm whenever the copies disagree. The operator asks whether the alarm means the displayed value is wrong. Answer for all seven nonzero fault masks in Lab 54, first with equally weighted masks and then with a different fault assumption.

### Worked solution

Use a correct bit of zero. Masks 1, 2 and 4 flip one copy. The other two remain zero. All three masks raise an alarm and the majority is correct.

Masks 3, 5 and 6 flip two copies. They also raise an alarm, but the majority is wrong. Mask 7 flips every copy. The three ones agree, the alarm stays quiet and the majority is wrong. Reversing the intended bit leaves these classifications unchanged.

### Choose the denominator

Among the six masks that raise an alarm, three give a wrong vote. Among the four masks that give a wrong vote, three raise an alarm. One half and three quarters answer different questions. Both fractions assume that each nonzero mask has the same weight.

### Change the assumption

Suppose the only possible disturbance affects all three copies together. The only nonzero mask in that model is 7. Every such event is silent and wrong. A claim about field performance would need evidence about shared and independent disturbances. The gate truth table supplies neither frequency.

Use the alarm to trigger investigation of disagreement. A quiet alarm alone cannot certify the displayed value.

### Records for this problem

[Lab 54. When two copies agree on the wrong bit](#s295)    283

<a id="s301"></a>

# Chapter 23

## Ask a question a machine can check

### Before you start

Chapter 2 gives binary choices and Chapter 21 introduces clocked behavior. A history is a sequence of inputs. Its depth is the number of ticks included.

### Learning objectives

Give a counterexample to a safety rule and explain which progress claim depends on an assumption about readiness.

Use Table 23 to compare waiting histories with and without a readiness guarantee.

Table 23. Lab 56 at x = 3. A promise to eventually respond.

| depth | histories | waiting | waiting with assumption |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 1 | 1 |
| 2 | 4 | 1 | 1 |
| 3 | 8 | 1 | 0 |
| 4 | 16 | 1 | 0 |

Every extra tick doubles the unrestricted histories. Waiting means that no ready input has appeared. One all-zero history survives at every unrestricted depth. The last column excludes histories incompatible with readiness at tick 3 once that tick is present.

### Decide from the evidence

At depth 4, how many entire histories satisfy the readiness assumption? Is the histories column the correct denominator for a fraction conditional on the assumption?

### Worked answer

Fix the third bit at 1. The first, second and fourth bits still have two choices each. Two times two times two gives eight eligible histories out of sixteen. None is waiting. The conditional fraction is zero out of eight. The displayed histories count includes the excluded half.

[Design problem. Who made the promise about tick three?](#s311)

[Lab 55. Publish during reset](#s304)

[Lab 56. A promise to eventually respond](#s307)

<a id="s302"></a>

# Chapter 23    /    Principles

## Requirements and assumptions

Write a precise rule for the publish output. While reset is asserted, publication must be low. A colleague claims the controller satisfies it. The input space is small enough to settle that claim exactly.

### Search for a witness

An assertion expresses a condition that must hold. An invariant holds in every reachable state under the stated model. A safety property excludes a bad event. One counterexample settles a violated safety claim. Save the inputs and the first failing step, then replay them after the correction.

Our combinational controller has three binary inputs. Eight assignments exhaust this space. If the publish expression uses only valid and ready, the all-one assignment violates the rule. Adding a reset interlock removes that witness. Also check the valid, ready and reset-low case so that a disconnected output cannot pass unnoticed.

### Waiting is a different question

Liveness concerns eventual progress. A pending request cannot force a peripheral to become ready. If the environment guarantees readiness at the third tick, a bounded search can check that deadline. Without such an assumption a history of zeros can extend indefinitely.

### Try it on paper

Design two assertions. Require publication to stay low during reset. Then require publication when valid and ready are high with reset low. A constant zero satisfies only the first.

### Review

Does a successful search to depth ten establish unbounded progress?

Compare gate tests [[2]](#s377) and compiled simulation [[13]](#s380) with the finite search here.

<a id="s303"></a>

# Chapter 23    /    Worked tutorial

## Write the failure you would accept as proof

Suppose a specification says that reset must prevent publication. Circle the two facts that together would refute it. Reset is active and publication occurs. The remaining inputs can be chosen in any way. A single row with both circled facts is enough to send the design back for correction.

### Enumerate a small space

Write the eight three-bit patterns from 000 to 111. For this chapter label the places reset, ready and valid from left to right. Pattern 011 is a normal request with both ready and valid true. Pattern 111 adds reset. A controller that checks only the two low bits publishes in both rows. A correct reset interlock separates them. Test both rows again after the change.

The meaning of a bit is a local agreement. In Chapter 1 the high bit stood for service authority. Here it means reset. Copy the column names whenever you move a test from one chapter to another.

### Examine a promise with a deadline

Draw a tree with two branches at each tick, one marked zero for unavailable and one marked one for ready. After two ticks the paths are 00, 01, 10 and 11. Service occurs at the first one. Only 00 is still waiting. The assumption that tick three will be ready leaves 00 possible so far.

Extend that waiting path. It can become 000 or 001 without a constraint. The stated guarantee removes 000. The surviving path receives service on the third tick. This argument relies on the environment keeping its promise. If your application cannot require that promise, specify a timeout and a visible failure action instead of claiming a response is inevitable.

### At the bench

[Lab 55. Publish during reset](#s304)    292

[Lab 56. A promise to eventually respond](#s307)    295

<a id="s304"></a>

<a id="lesson-55"></a>

# Lab 55    /    Finite enumeration

## Publish during reset

The specification forbids publishing during reset. Search for a complete input assignment that contradicts it.

### Predict before opening the trace

Which exact request can disprove the rule about reset?

Enumerate valid, ready and reset. An even selector omits the interlock. An odd selector requires reset to be low. Record every simultaneous reset and publish.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 23 and Lab 55. Read the control labeled Interlock selector.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Find case 7 with valid, ready and reset all high. Read publish and violation. Check the remaining reset cases to establish whether the failure needs both other inputs.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Enable the interlock. Return to case 7 and then to case 3. Verify refusal during reset and publication when the other conditions hold without reset.

4. Save the second CSV. Can passing this check prove the controller is correct?

### If the result looks wrong

The high bit in the request means reset. The low bit of the separate slider selects the interlock. Keep these two words apart.

### Try a third setting, x = 3

Choose selector three. Does its additional high bit introduce a different interlock?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Violating assignments before checking the worked example.

<a id="s305"></a>

# Lab 55    /    Evidence

## Read the trace for Lab 55

Figure 55 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled violation. Each strip has its own scale. The heading compares the two summaries.

![Figure 55](../figures/55.svg)

Figure 55. Publish during reset. Finite enumeration. The traces show x = 0.

### Check two records

At x = 0, record 8 of 8 gives case = 7, valid = 1, ready = 1, reset = 1, publish = 1, violation = 1.

At x = 1, record 8 of 8 gives case = 7, valid = 1, ready = 1, reset = 1, publish = 0, violation = 0.

The first differing row has case = 7. Read across from the left. The first field to change is publish, from 1 to 0.

### Account for the result

Before interlocking, cases 3 and 7 publish. Only case 7 also asserts reset. After interlocking, case 3 alone publishes. The number of forbidden publications falls by one while the legitimate one remains.

At x = 0, the result for violating assignments was 1. At x = 1, it was 0. The interlock blocks the single violating assignment. Check that a legal publication still exists.

Timing, metastability and sequences are outside the state space.

<a id="s306"></a>

# Lab 55    /    Implementation

## How Lab 55 works

The variable bad represents publication without reset protection. The final decision combines it with the reset condition when the selector is odd. A violation needs publication and reset together.

```python
def lab55(x):
    rows = []
    for n in range(8):
        valid,ready,reset = bits(n)[:3]
        bad = valid and ready
        publish = bad and (not reset or not (x&1))
        rows.append([n,valid,ready,reset,int(publish),int(publish and reset)])
    return trace("case|valid|ready|reset|publish|violation",rows,sum(r[
            -1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for violating assignments. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 0   2 -> 1   3 -> 0
4 -> 1   5 -> 0   6 -> 1   7 -> 0
```

### Your third setting

At x = 3, Violating assignments = 0. No. Only the low selector bit is used. Every odd value enables the same condition, and case 3 still publishes.

### Extend the investigation

Construct a second property that rejects a controller whose output is permanently zero.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/55-0.json. The second compares the model against the recorded sweep. See labs/55.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 55 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 55
```

<a id="s307"></a>

<a id="lesson-56"></a>

# Lab 56    /    Finite enumeration

## A promise to eventually respond

A pending request is served at the first ready tick. Without a cooperating environment it might wait indefinitely.

### Predict before opening the trace

Does two ticks of silence already contradict a third-tick guarantee?

Enumerate binary ready histories through x plus one ticks. Compare unrestricted waiting with a rule that the third tick is ready whenever reached.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 23 and Lab 56. Read the control labeled Depth less one.

2. Set x to 1 and choose Run experiment. Expand Raw observations. List 00, 01, 10 and 11. Cross out every history containing a ready tick. Compare the remaining count with both waiting columns at depth two.

3. Save the first CSV. Select Compare x = 2 or set x to 2 and run again. Extend the remaining history by one tick with each possible bit. Compare unrestricted waiting with waiting under the assumption at depth three. Mark which continuation the assumption excludes.

4. Save the second CSV. Does a two-tick counterexample refute the third-tick guarantee?

### If the result looks wrong

Histories counts the unrestricted space. The last column counts waiting histories satisfying the promise. It is not the total number of histories satisfying it.

### Try a third setting, x = 5

Extend the bound to six. Which history is still waiting without the promise?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Waiting under assumption before checking the worked example.

<a id="s308"></a>

# Lab 56    /    Evidence

## Read the trace for Lab 56

Figure 56 shows the first setting. The bottom axis is labeled depth. Follow the last strip, labeled waiting with assumption. Each strip has its own scale. The heading compares the two summaries.

![Figure 56](../figures/56.svg)

Figure 56. A promise to eventually respond. Finite enumeration. The traces show x = 1.

### Check two records

At x = 1, record 2 of 2 gives depth = 2, histories = 4, waiting = 1, waiting with assumption = 1.

At x = 2, record 3 of 3 gives depth = 3, histories = 8, waiting = 1, waiting with assumption = 0.

The common rows agree up to this point. The first unmatched depth is 3, present only at x = 2.

### Account for the result

Two ticks give four histories and only 00 is still waiting. At three ticks there are eight unrestricted histories. Only 000 still waits and it violates the assumption. The constrained waiting count therefore falls to zero.

At x = 1, the result for waiting under assumption was 1. At x = 2, it was 0. The first two ticks can remain silent under the stated assumption. At the third tick silence is excluded by the environment.

The guarantee is conditional on a particular environment contract.

<a id="s309"></a>

# Lab 56    /    Implementation

## How Lab 56 works

The product function lists binary histories. A waiting history contains no ones. The conditional test allows short prefixes and checks the third position only once it exists.

```python
def lab56(x):
    # A pending request must be served on the first ready cycle, including tick 3.
    rows = []
    for d in range(1,x+2):
        misses = sum(not any(seq) for seq in product((0,1),repeat=d))
        fair_misses = sum(not any(seq) and (d<3 or seq[2]) for seq in product((0,
            1),repeat=d))
        rows.append([d,2**d,misses,fair_misses])
    return trace("depth|histories|waiting|waiting with assumption",rows,rows[-1][
            -1])
```

### Check every setting

Each pair gives the setting followed by the result for waiting under assumption. Check both rows against Compare all eight settings.

```
0 -> 1   1 -> 1   2 -> 0   3 -> 0
4 -> 0   5 -> 0   6 -> 0   7 -> 0
```

### Your third setting

At x = 5, Waiting under assumption = 0. Only 000000 remains waiting among 64 histories. Its third position violates the guarantee, so the conditional count is zero.

### Extend the investigation

Remove the assumption and supply a waiting history of length six.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/56-1.json. The second compares the model against the recorded sweep. See labs/56.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 56 --x 1
.\.venv\Scripts\python.exe lab.py test --lab 56
```

<a id="s310"></a>

# Chapter 23    /    Discussion

## Check your reasoning

### Lab 55. Publish during reset

Can passing this check prove the controller is correct?

It proves this combinational property for eight assignments. A controller that never publishes also passes. Add a progress requirement.

Construct a second property that rejects a controller whose output is permanently zero.

Require publication for valid and ready high with reset low. This is assignment three in the model.

### Lab 56. A promise to eventually respond

Does a two-tick counterexample refute the third-tick guarantee?

A prefix of two zeros still permits service at tick three. Unbounded progress requires an explicit assumption or a separate proof.

Remove the assumption and supply a waiting history of length six.

Six consecutive zeros remain a valid waiting history. The controller cannot guarantee progress without a readiness condition.

### Chapter review

Does a successful search to depth ten establish unbounded progress?

It checks the chosen bound. A general claim needs an argument about every reachable continuation and explicit assumptions about the environment.

### What to remember

A finite counterexample can refute a universal safety claim. A bounded progress result must retain its deadline and its assumptions about the environment.

<a id="s311"></a>

# Chapter 23    /    Design problem

## Who made the promise about tick three?

A specification says that every pending request will be served by tick three. An exhaustive search over three ready bits finds no failure after an assumption is enabled. A reviewer asks whether the controller or its environment supplied the guarantee. Reconstruct the search in Lab 56.

### Worked solution

Each tick admits two ready values. There are eight histories of length three. Under the rule that service occurs at the first one, only 000 leaves the request waiting. With no restriction, one counterexample is enough to reject the unconditional claim.

The assumption fixes the third bit to one. It admits 001, 011, 101 and 111. All four succeed. It also excludes 010, 100 and 110, even though they already received service. A test that reports only zero failures conceals this loss of scope.

### Weaken the assumption

It suffices to require at least one ready tick among the three. That admits seven histories and excludes only 000. The controller must still serve on the first ready tick. Check 100 to distinguish it from a controller that ignores early opportunities and checks only the last tick.

### Allocate responsibility

Ask the supplier of the ready signal to justify the timing guarantee. If no such promise is available, specify the required behavior for 000. Reporting a timeout may be appropriate, but it is a different outcome from successful service. Count it separately in a requirements test.

### Records for this problem

[Lab 56. A promise to eventually respond](#s307)    295

<a id="s312"></a>

# Chapter 24

## Make a failure easy to repeat

### Before you start

Return to the permission rule of Chapter 1. The golden column is an independent expected result. A regression test checks whether a specified behavior has changed.

### Learning objectives

Construct an independent expected table, reproduce a mismatch and distinguish the fraction of inputs exercised from the fraction of defects detected.

Use Table 24 to compare a candidate rule with the required permission decision.

Table 24. Lab 58 at x = 3. Compare a candidate with the contract.

| case | golden | candidate | difference |
| ---: | ---: | ---: | ---: |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 |
| 6 | 0 | 0 | 0 |
| 7 | 1 | 1 | 0 |

Case 3 fails while case 7 succeeds. Both have a valid value and an idle device. Only case 7 has service authority. The golden rule distinguishes them. Cases 2 and 6 check a different reason for refusal.

### Decide from the evidence

A suite runs all eight cases but asserts only that the last case succeeds. Which two claims about coverage and correctness can you defend?

### Worked answer

Input execution is eight out of eight. The single checked answer agrees for case 7. No assertion detects the excess grant in case 3. Compare each observed value with an independently prepared expectation, save the witness and repeat the comparison after enabling all guards.

[Design problem. Can four requests diagnose three omissions?](#s323)

[Lab 57. Coverage that leaves out success](#s316)

[Lab 58. Compare a candidate with the contract](#s319)

<a id="s313"></a>

# Chapter 24    /    Principles

## Coverage and independent expectations

A report says the logger passed seven tests. Which seven? A missing approval case could conceal a system that denies every request. Let the requirement determine the cases before counting them.

### Keep the expected decision independent

For this logger the golden policy is a short statement. Only the all-one input can commit. An independent test can express that as a single comparison with seven. Reusing the implementation as the oracle would reproduce its mistakes.

A parameterized test runs the same check on named cases. Save the exact case index, inputs, expected outcome and observation. Record the tool version and configuration beside the result. For a signal experiment include the data generator and initialization. For firmware preserve the image and compiler options.

### Decide what should run when

A quick check can run on every edit. A scheduled integration job can rebuild firmware, start emulators and run the hardware test bench. Continuous integration is useful when a failure leaves enough evidence for a second person to reproduce it offline. Keep generated results separate from working logs and measured durations.

### Review

Which is more useful, a coverage number or the missing cases?

Use [[5]](#s378) for board selection, [[12]](#s379) for signal checks, [[15]](#s380) for repeating tests with different arguments and [[18]](#s381) for software verification practices.

<a id="s314"></a>

# Chapter 24    /    Worked tutorial

## Give another person a test they can repeat

A colleague writes that the permission test failed. Ask for the shortest record that would let you reproduce the difference. You need the model, its setting, the particular request, the expected outcome and the observation. A screenshot showing only a count of one leaves too many possibilities.

### Prepare the expected answer first

Make a row of eight boxes. Above the boxes put request numbers 0 through 7. Under each write its required result from the policy sentence. Only the last box gets a one. Fold the paper to hide this row while you record the candidate. Unfold it and mark differences. Another student can review the expectation without reading the implementation.

### Give two tests meaningful names

The name visitor with valid value while idle tells a reader why case 3 matters. The name authorized service while idle tells a reader what case 7 protects. If only the first test runs, a device that refuses everyone could pass. If only the second runs, a device that admits everyone could pass. The two cases are useful early checks. With only eight requests available, complete the enumeration as well.

### Keep a replay record

For the missing service check record Lab 58, mask 3, case 3, expected 0, observed 1. Save the exported rows. Repeat with mask 7 and keep both files. A regression test should still reproduce the known disagreement for the deliberately incomplete rule. A passing course test can therefore accompany an unsafe design example.

For an unfamiliar project identify what a coverage percentage counts. Executed inputs, visited branches and detected faults have different denominators. Record a missing test in words before deciding whether another percentage point would change the decision.

### At the bench

[Lab 57. Coverage that leaves out success](#s316)    304

[Lab 58. Compare a candidate with the contract](#s319)    307

<a id="s315"></a>

# Chapter 24    /    Calculations

## Work through the numbers

Use Equation (24.1) to calculate the fault detection coverage,

    C = 100 H / F     (24.1)

where C is coverage in percent. H counts detected faults in the defined campaign and F counts all evaluated faults, with F positive. Count each fault once. Use a separate denominator for the percentage of inputs exercised.

### One campaign, two denominators

A test bench exercises all eight voter patterns. A separate campaign introduces each of seven nonzero channel fault masks exactly once. The disagreement alarm fires for six of those masks.

A summary claims complete coverage. Decide which sentence you can defend. Draw one column for the input space and a second for the fault campaign. Enter the numerator and denominator in each column.

The input fraction is eight of eight. Detection is six of seven, about 85.7 percent. The mask that changes every channel keeps them unanimous. A report that gives only the first fraction would hide the most informative failure.

### Check your units

Add one duplicate observation of the same detected fault. The set of distinct faults has not grown. Keep the distinct-fault count at seven and report repeated executions separately.

<a id="s316"></a>

<a id="lesson-57"></a>

# Lab 57    /    Finite enumeration

## Coverage that leaves out success

A test suite reports high coverage. Determine whether it exercises both denial and approval.

### Predict before opening the trace

Could a test suite find a defect while never observing the intended success?

Run permission cases zero through x. Divide the executed count by eight. Mark the test that exposes the missing service check and the one that demonstrates approval.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 24 and Lab 57. Read the control labeled Last executed case.

2. Set x to 6 and choose Run experiment. Expand Raw observations. Read the executed column through case 6. Mark the row exposing the missing service check. Search for a one in approval seen and inspect the execution flag beside case 7.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Add the last case. Count executed rows again. Divide by eight and multiply by 100. List the new requirement demonstrated by the extra case.

4. Save the second CSV. Which two cases deserve separate regression names?

### If the result looks wrong

Unexecuted cases are still displayed so that omissions remain visible. Count the execution flags instead of the number of table rows.

### Try a third setting, x = 3

Stop at case 3. What can this smaller suite demonstrate?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 3 and record the value labeled Coverage percent before checking the worked example.

<a id="s317"></a>

# Lab 57    /    Evidence

## Read the trace for Lab 57

Figure 57 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled defect exposed. Each strip has its own scale. The heading compares the two summaries.

![Figure 57](../figures/57.svg)

Figure 57. Coverage that leaves out success. Finite enumeration. The traces show x = 6.

### Check two records

At x = 6, record 8 of 8 gives case = 7, executed = 0, approval seen = 0, defect exposed = 0.

At x = 7, record 8 of 8 gives case = 7, executed = 1, approval seen = 1, defect exposed = 0.

The first differing row has case = 7. Read across from the left. The first field to change is executed, from 0 to 1.

### Account for the result

Executing cases 0 through 6 gives seven of eight, or 87.5 percent. The added case accounts for another 12.5 percentage points and supplies the one approval. The defect was already visible at case 3.

At x = 6, the result for coverage percent was 87.5. At x = 7, it was 100.0. The last case supplies the only authorized approval. A test set can expose a defect without demonstrating allowed service.

Input enumeration is distinct from source branch coverage.

<a id="s318"></a>

# Lab 57    /    Implementation

## How Lab 57 works

The inequality includes the endpoint x. Separate flags record case 7 for approval and case 3 for the known defect when each is included.

```python
def lab57(x):
    rows = [(n,int(n<=x),int(n==7 and n<=x),int(n==3 and n<=x)) for n in range(8)]
    return trace("case|executed|approval seen|defect exposed",rows,100*(x+1)/8)
```

### Check every setting

Each pair gives the setting followed by the result for coverage percent. Check both rows against Compare all eight settings.

```
0 -> 12.5   1 -> 25.0   2 -> 37.5   3 -> 50.0
4 -> 62.5   5 -> 75.0   6 -> 87.5   7 -> 100.0
```

### Your third setting

At x = 3, Coverage percent = 50.0. Four of eight inputs were executed. The visitor defect is exposed, but none of those inputs establishes authorized approval.

### Extend the investigation

Construct a two-case suite that detects the missing role check and allows authorized service.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/57-6.json. The second compares the model against the recorded sweep. See labs/57.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 57 --x 6
.\.venv\Scripts\python.exe lab.py test --lab 57
```

<a id="s319"></a>

<a id="lesson-58"></a>

# Lab 58    /    Finite enumeration

## Compare a candidate with the contract

A change passes its own unit checks. Compare its outputs with an independently stated policy.

### Predict before opening the trace

If two candidates each make one mistake, should they receive the same repair?

Use the requirement that case seven alone can commit. Read candidate decisions under guard mask x. Preserve the index of every mismatch alongside the total.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 24 and Lab 58. Read the control labeled Candidate mask.

2. Set x to 3 and choose Run experiment. Expand Raw observations. Before viewing the candidate, write a one only beside case 7. Compare this expectation with golden, then compare the candidate and circle each difference. Record its input bits.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Require all guards. Repeat both the previously failing row and the intended approval. Check the other six rows before accepting the new comparison.

4. Save the second CSV. Why avoid deriving the expected result from the same code?

### If the result looks wrong

The mask names required checks. A case names actual facts. The same number in both roles can hide a mistake if only one setting is inspected.

### Try a third setting, x = 5

Try mask five. Which input should be retained in a regression report?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Regressions before checking the worked example.

<a id="s320"></a>

# Lab 58    /    Evidence

## Read the trace for Lab 58

Figure 58 shows the first setting. The bottom axis is labeled case. Follow the last strip, labeled difference. Each strip has its own scale. The heading compares the two summaries.

![Figure 58](../figures/58.svg)

Figure 58. Compare a candidate with the contract. Finite enumeration. The traces show x = 3.

### Check two records

At x = 3, record 4 of 8 gives case = 3, golden = 0, candidate = 1, difference = 1.

At x = 7, record 4 of 8 gives case = 3, golden = 0, candidate = 0, difference = 0.

The first differing row has case = 3. Read across from the left. The first field to change is candidate, from 1 to 0.

### Account for the result

Mark every candidate approval. Mask three accepts 3 and 7. The policy accepts 7 alone. The extra 3 accounts for the entire mismatch count. Under mask seven the two approval lists coincide.

At x = 3, the result for regressions was 1. At x = 7, it was 0. The independent oracle permits exactly one case. Compare disagreement locations before considering their total.

The oracle covers one transaction type.

<a id="s321"></a>

# Lab 58    /    Implementation

## How Lab 58 works

The expected value uses a single comparison with seven. The candidate calls the permission model. Keeping these separate lets a missing guard appear as a disagreement.

```python
def lab58(x):
    rows = []
    for i in range(8):
        expected = int(i==7)
        observed = lab01(x)["rows"][i][5]
        rows.append([i,expected,observed,int(expected!=observed)])
    return trace("case|golden|candidate|difference",rows,sum(r[3] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for regressions. Check both rows against Compare all eight settings.

```
0 -> 7   1 -> 3   2 -> 3   3 -> 1
4 -> 3   5 -> 1   6 -> 1   7 -> 0
```

### Your third setting

At x = 5, Regressions = 1. Case 5 has service and idle but lacks validity. The candidate incorrectly approves it. The earlier mask failed for a different request.

### Extend the investigation

Compare candidates three and five. What would a summary count conceal?

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/58-3.json. The second compares the model against the recorded sweep. See labs/58.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 58 --x 3
.\.venv\Scripts\python.exe lab.py test --lab 58
```

<a id="s322"></a>

# Chapter 24    /    Discussion

## Check your reasoning

### Lab 57. Coverage that leaves out success

Which two cases deserve separate regression names?

Case three isolates a missing service check and case seven proves that authorized changes remain possible. They serve different purposes.

Construct a two-case suite that detects the missing role check and allows authorized service.

Use cases three and seven. They exercise only one quarter of the eight assignments, so retain the complete sweep too.

### Lab 58. Compare a candidate with the contract

Why avoid deriving the expected result from the same code?

A shared defect could produce matching results. Write the contract as an independent truth table and review the allowed row.

Compare candidates three and five. What would a summary count conceal?

Both make one mistake. The first accepts a visitor and the second accepts an invalid setting. Preserve the failing input.

### Chapter review

Which is more useful, a coverage number or the missing cases?

Both answer different questions. The fraction summarizes reach. The missing cases show which requirements remain untested.

### What to remember

Report what was executed and what was checked. A test that reproduces an intentionally defective example can pass while the example still violates its policy.

<a id="s323"></a>

# Chapter 24    /    Design problem

## Can four requests diagnose three omissions?

A controller should require service authority, a valid value and an idle device. Consider four faulty alternatives. Three each omit exactly one of these checks. The fourth always refuses. Choose a small set of requests that distinguishes all four alternatives from the correct design and from one another.

### Worked solution

Begin with case 7, where all conditions are true. The correct rule and the three single omissions accept. The always-refusing design fails here. Every other case should be refused by the correct rule.

Now remove one true condition at a time. Case 3 lacks service authority, case 5 lacks validity and case 6 lacks idleness. Among the alternatives, each is accepted only by the design missing that particular check. In Lab 58 compare masks 3, 5 and 6 with mask 7.

### Why four are necessary

The always-refusing design differs from the correct rule only at case 7. Each single omission likewise differs from the correct rule at just one of cases 3, 5 and 6. Leaving out any of those four requests leaves one faulty design indistinguishable from the correct one.

### Report coverage precisely

These four requests cover half the eight inputs and detect all four specified alternatives. Lab 57 can instead reach seven inputs while still omitting case 7. Its 87.5 percent input coverage would leave the always-refusing design undetected. A defect confined to case 0 would escape the four-request suite. List the fault assumptions next to the coverage claim.

### Records for this problem

[Lab 57. Coverage that leaves out success](#s316)    304

[Lab 58. Compare a candidate with the contract](#s319)    307

<a id="s324"></a>

# Chapter 25

## Decide whether to accept the logger

### Before you start

Use the minimum version and commitment rule from Chapter 15 and the independent comparison from Chapter 24. A veto is a condition that blocks commitment.

### Learning objectives

Trace a refusal to the responsible gate, distinguish two different incident masks and write a decision with a concrete retest.

Use Table 25 to locate a framing failure even when a version is eligible.

Table 25. Lab 59 at x = 2. A release decision with three vetoes.

| version | signature | current and signed | frame ok | healthy | commit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 0 | 0 | 1 | 0 |
| 3 | 1 | 1 | 0 | 1 | 0 |
| 4 | 1 | 1 | 0 | 1 | 0 |
| 7 | 1 | 1 | 0 | 1 | 0 |

With mask 2 every signature is valid, but frame ok is zero. Version 2 also misses the floor. Versions 3, 4 and 7 meet it and still cannot commit. An eligible signature and version are insufficient for the integrated decision.

### Decide from the evidence

If framing alone is restored, which rows in the table should now commit? Which extra cases are needed to check the full count? What can this establish about field use?

### Worked answer

Select mask 0. Versions 3, 4 and 7 in this excerpt now commit. Add versions 5 and 6 to account for all five approvals. Versions 0, 1 and 2 stay ineligible. This supports the classroom decision rule. Device behavior under a real interruption still requires independent evidence.

[Design problem. Can two teams agree for different reasons?](#s334)

[Lab 59. A release decision with three vetoes](#s327)

[Lab 60. Write the disposition](#s330)

<a id="s325"></a>

# Chapter 25    /    Principles

## Evidence for an acceptance decision

You receive a folder containing a firmware image, a trace and a reassuring summary. Your task is to decide whether another class can use the logger. Start by defining what that decision would authorize.

### Build an evidence trail

Draw the path from request to settings, from sensor to report and from update file to active slot. For each boundary identify the assumption, expected decision and evidence that could show a violation. Confirm that the image inspected is the one used by the emulator. Preserve a checksum to identify that particular file.

Check a valid transaction alongside a refusal. Compare a complete update with cuts before and after confirmation. Examine the response to an invalid frame. Repeat the public sensor comparison under the null condition. Test one faulty channel and two channels with a common problem. Keep each result tied to its original model.

### Write the disposition

A useful finding gives a condition, an observation, a consequence, a proposed correction and a specific retest. For example, a visitor could change the threshold when only value and device state were checked. Require service authority and repeat cases three and seven. Record the corrected outcomes and the remaining assumption about the origin of the role.

A student can recommend another controlled trial once the relevant defects are corrected. A decision about field use needs a different body of evidence, including hardware, maintenance and operational requirements.

### Try it on paper

Pick one failed check and draft its disposition. Identify the original case, the observed value, its consequence and the condition that would close the finding. Give one reason that another decision would require more evidence.

### Review

Which single score can replace this reasoning?

Compare recovery guidance [[1]](#s377) with the review and test activities in [[18]](#s381). The classroom findings do not constitute product approval.

<a id="s326"></a>

# Chapter 25    /    Worked tutorial

## Write a decision someone could challenge

Imagine you are the reviewer at the end of the course. The question is whether the simulated logger is ready for a further classroom trial. You may allow a limited exercise, request a correction or ask for more evidence. Write the proposed use at the top of your report. Revisit it before signing the recommendation.

### Follow a candidate through the gates

Take version two with a good signature, a complete frame and a successful health check. It still fails the minimum version of three. Now use version four with an unsuitable frame. A different gate prevents commitment. A count of rejected versions cannot identify which check caused either refusal. Keep each decision beside its input.

### Example of a defensible finding

Under guard mask 3 the model accepts case 3, an idle visitor submitting a valid setting. The policy requires refusal. An unapproved threshold could change when the simulated alarm responds. Restore the service check. Repeat cases 3 and 7 and the complete eight-case sweep. Close the finding for this rule only when case 3 is refused, case 7 succeeds and no other mismatch remains. The role signal still comes from the model.

### Decide what to do next

For each open item name a person or role responsible for the next check. A firmware maintainer can correct a guard. A test designer can repeat the public sensor comparison. A system designer must decide whether simultaneous voter faults are inside the required operating conditions. Those actions answer different questions, even if the summary counts each item once.

Keep a short conclusion on the first page and the records that could overturn it immediately behind it. If a new reader cannot reconstruct your decision from those records, identify the missing observation before recommending a wider trial.

### At the bench

[Lab 59. A release decision with three vetoes](#s327)    315

[Lab 60. Write the disposition](#s330)    318

<a id="s327"></a>

<a id="lesson-59"></a>

# Lab 59    /    Library verification

## A release decision with three vetoes

An update must pass signature, version, frame and health checks. Find which evidence explains a refusal.

### Predict before opening the trace

Does a refusal identify whether the image, the version or another prerequisite failed?

Use bit zero to represent an edited image, bit one a frame error and bit two a health failure. Require version three or newer. Toggle one bit at a time and inspect all decisions.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 25 and Lab 59. Read the control labeled Incident mask.

2. Set x to 0 and choose Run experiment. Expand Raw observations. With no incident selected, locate the first eligible version. Compare signature and current and signed on versions 2 and 3. Count commitments across all versions.

3. Save the first CSV. Select Compare x = 1 or set x to 1 and run again. Select the edited-image incident. Inspect version 3 again. Find the first decision that changed. Confirm the frame and health inputs separately before explaining the veto.

4. Save the second CSV. How do you diagnose two simultaneous failures?

### If the result looks wrong

A zero in current and signed may follow a failed signature even for a large version. Read the signature column before diagnosing an old version.

### Try a third setting, x = 6

Combine frame and health failures but leave the image intact. What survives at version 4?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 6 and record the value labeled Committed versions before checking the worked example.

<a id="s328"></a>

# Lab 59    /    Evidence

## Read the trace for Lab 59

Figure 59 shows the first setting. The bottom axis is labeled version. Follow the last strip, labeled commit. Each strip has its own scale. The heading compares the two summaries.

![Figure 59](../figures/59.svg)

Figure 59. A release decision with three vetoes. Library verification. The traces show x = 0.

### Check two records

At x = 0, record 4 of 8 gives version = 3, signature = 1, current and signed = 1, frame ok = 1, healthy = 1, commit = 1.

At x = 1, record 4 of 8 gives version = 3, signature = 0, current and signed = 0, frame ok = 1, healthy = 1, commit = 0.

The first differing row has version = 0. Read across from the left. The first field to change is signature, from 1 to 0.

### Account for the result

With valid evidence the versions passing the floor are 3 through 7. These five all commit. With the edited-image incident all eight fail the signature decision, so none can meet the combined condition.

At x = 0, the result for committed versions was 5. At x = 1, it was 0. Each independent veto prevents commitment. The same count can represent a failed signature, a bad frame or poor health.

The model reports frame and health flags even if verification fails. Eligibility requires a valid signature before the version comparison. Some real paths stop at the first error.

<a id="s329"></a>

# Lab 59    /    Implementation

## How Lab 59 works

The three incident bits select different checks. The version helper returns signature and combined eligibility. The last column requires eligibility, framing and health together.

```python
def lab59(x):
    rows = []
    for v in range(8):
        signed,current = boot(v,changed=bool(x&1),floor=3)
        framed = int(not (x&2))
        healthy = int(not (x&4))
        rows.append([v,signed,current,framed,healthy,current&framed&healthy])
    return trace("version|signature|current and signed|frame ok|healthy|commit",
            rows,sum(r[-1] for r in rows))
```

### Check every setting

Each pair gives the setting followed by the result for committed versions. Check both rows against Compare all eight settings.

```
0 -> 5   1 -> 0   2 -> 0   3 -> 0
4 -> 0   5 -> 0   6 -> 0   7 -> 0
```

### Your third setting

At x = 6, Committed versions = 0. Signature and version eligibility remain true. Both remaining checks are false and commitment is refused.

### Extend the investigation

Compare incident masks two and four using the per-check columns.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/59-0.json. The second compares the model against the recorded sweep. See labs/59.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 59 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 59
```

<a id="s330"></a>

<a id="lesson-60"></a>

# Lab 60    /    Mixed classroom evidence

## Write the disposition

A review board asks whether to accept the logger for another classroom trial. Deliver a decision with evidence and an explicit scope.

### Predict before opening the trace

What evidence would justify withholding a classroom trial?

Use the low bit for a missing role check, the middle bit for an artificial group effect and the high bit for two faulty voter channels. Examine the seven named checks before aggregating.

### Follow the two settings

1. In Start Here.html or the live workbench, choose Chapter 25 and Lab 60. Read the control labeled Incident mask.

2. Set x to 0 and choose Run experiment. Expand Raw observations. Read the seven names in order below the chart. Copy the name beside each check number, starting with zero. Inspect pass and investigate. Keep the scope limited to the named checks.

3. Save the first CSV. Select Compare x = 7 or set x to 7 and run again. Select all three incidents. Identify each flagged row before counting. Reopen Labs 01, 41 and 54 to locate the changed evidence. Return to Lab 60 and write a separate action for each finding.

4. Save the second CSV. Should a zero count authorize deployment?

### If the result looks wrong

The public sensor check uses the magnitude of a statistic below three as a classroom rule. A flagged comparison alone cannot establish a physical cause. Each check needs its own interpretation.

### Try a third setting, x = 5

Remove the public group effect while keeping the other incidents. Which checks still need action?

### What to keep

Keep your prediction and the two rows that support your answer. Run x = 5 and record the value labeled Findings before checking the worked example.

<a id="s331"></a>

# Lab 60    /    Evidence

## Read the trace for Lab 60

Figure 60 shows the first setting. The bottom axis is labeled check. Follow the last strip, labeled investigate. Each strip has its own scale. The heading compares the two summaries.

![Figure 60](../figures/60.svg)

Figure 60. Write the disposition. Mixed classroom evidence. The traces show x = 0.

### Check two records

At x = 0, record 5 of 7 gives check = 4, pass = 1, investigate = 0.

At x = 7, record 5 of 7 gives check = 4, pass = 0, investigate = 1.

The first differing row has check = 0. Read across from the left. The first field to change is pass, from 1 to 0.

### Account for the result

The incident flags affect check numbers 0, 4 and 5. The other four checks still pass. At setting seven, four passes plus three findings account for the full seven. Do not describe the three as equally severe.

At x = 0, the result for findings was 0. At x = 7, it was 3. Each selected incident changes one check in this constructed assessment. The count offers no ordering of severity.

No physical or organizational security conclusion follows from this report.

<a id="s332"></a>

# Lab 60    /    Implementation

## How Lab 60 works

The list stores seven Boolean decisions. The three input bits change access, the public sensor setting and the voter fault pattern. The summary counts false decisions without assigning severity.

```python
def lab60(x):
    checks = [lab01(7 if not x&1 else 3)["summary"]==0,
              lab20(1)["summary"]==1,lab35(4)["summary"]==1,
              lab37(4)["summary"]==3,abs(lab41(6 if x&2 else 0)["summary"])<3,
              lab54(3 if x&4 else 1)["summary"]==0,lab55(1)["summary"]==0]
    rows = [(i,int(ok),int(not ok)) for i,ok in enumerate(checks)]
    return trace("check|pass|investigate",rows,sum(r[2] for r in rows),
                 checks=["access","UART parity","signature","restart",
            "public sensor groups","voter","reset"])
```

### Check every setting

Each pair gives the setting followed by the result for findings. Check both rows against Compare all eight settings.

```
0 -> 0   1 -> 1   2 -> 1   3 -> 2
4 -> 1   5 -> 2   6 -> 2   7 -> 3
```

### Your third setting

At x = 5, Findings = 2. Check 0 concerns the missing service guard and check 5 concerns the two-channel fault. Require separate retests for access and voting.

### Extend the investigation

Write a disposition for mask five and identify the evidence needed to close the findings.

### Optional live check

Use the Windows terminal described in Run the Models Yourself. The first line saves work/60-0.json. The second compares the model against the recorded sweep. See labs/60.md for the full command sequence.

```
.\.venv\Scripts\python.exe lab.py run --lab 60 --x 0
.\.venv\Scripts\python.exe lab.py test --lab 60
```

<a id="s333"></a>

# Chapter 25    /    Discussion

## Check your reasoning

### Lab 59. A release decision with three vetoes

How do you diagnose two simultaneous failures?

Record the separate decisions before combining them. A single refusal cannot distinguish a frame fault from an unhealthy device.

Compare incident masks two and four using the per-check columns.

Mask two clears the frame indicator. Mask four clears health. Signature decisions remain valid in both cases.

### Lab 60. Write the disposition

Should a zero count authorize deployment?

It establishes that seven teaching checks met their rules. Deployment would require an actual threat model, independent testing, hardware evidence and operational approval.

Write a disposition for mask five and identify the evidence needed to close the findings.

Restore the role requirement and address the two-channel fault. Replay the permission table and the voter campaign separately. Retain the deployment limitation.

### Chapter review

Which single score can replace this reasoning?

No aggregate count identifies the severity of the individual failures or the assumptions behind each check. Attach the evidence and give a scoped decision.

### What to remember

A decision should name the permitted use, unresolved conditions and observations that would change it. A count of findings cannot supply those judgments.

<a id="s334"></a>

# Chapter 25    /    Design problem

## Can two teams agree for different reasons?

Two teams both recommend holding a release. Team A used Lab 59 at x = 2. Team B used Lab 60 at x = 2. The same setting and decision appear in both reports. Decide whether the teams have independently confirmed the same defect.

### Worked solution

Start with the names of the controls. Lab 59 treats bit 1 of the incident mask as a framing failure. At x = 2 the frame check is false for every version. Even the five signed versions meeting the minimum fail to commit. The result is zero committed versions.

Lab 60 assigns a different meaning to that bit. It selects the shifted public sensor groups. The magnitude of the statistic from Lab 41 at x = 6 exceeds the classroom cutoff of 3. The review records one finding at check 4. It has not tested the frame failure from Lab 59.

### Request two retests

For Team A, restore the frame condition while preserving the version rule and check that versions 3 through 7 can commit. For Team B, keep the group labels and compare the unshifted and shifted sensor records. Explain why the exercise treats the shift as grounds for investigation.

### Record a defensible decision

Keep two separate entries, each with a lab number, input meaning, failing row and closure condition. A common recommendation can be justified by distinct evidence. Combining the entries into one confirmed cause would erase the distinction the next reviewer needs.

### Records for this problem

[Lab 59. A release decision with three vetoes](#s327)    315

[Lab 60. Write the disposition](#s330)    318

<a id="s335"></a>

# Part 5    /    Review across chapters

## Should the class accept the logger?

Return to the opening shipment. A valid threshold was entered by a visitor. The operator now offers a successful restart and a quiet alarm as evidence that the temperature record can be trusted. Write a decision for an instructor deciding whether to use this example in class. Then give the receiving team a separate answer.

### Worked solution

For the class, reconstruct the disputed decision with Lab 01. At mask 3, case 3 is accepted despite the missing service role. At mask 7 the same request is refused, while case 7 is still accepted. This is a repeatable example of how a requirement can be violated even when the value itself is legal.

### Connect the evidence

A successful restart tells us which image was selected under the modeled update rule. It cannot reconstruct the earlier threshold. A correct majority vote cannot establish the independence of three channels. A sampled trace cannot recover every event between observations. Each of those limits leaves a different question open.

### Two decisions

Use the logger as a classroom example, with the failure visible and the control case preserved. Ask students to predict which observation would change their conclusion before they run the next test.

For the receiving team, the supplied information is insufficient to establish the shipment's temperature history. Seek an independently identified record covering the journey, evidence of the threshold in force over time and the status of missing readings. The virtual experiments demonstrate why those records matter. They cannot determine the condition of an actual shipment.

### Records for this problem

[Lab 01. Who changed the alarm threshold?](#s16)    4

[Lab 37. Pull the power at every step](#s203)    191

[Lab 54. When two copies agree on the wrong bit](#s295)    283

<a id="s336"></a>

# Comparative reading

## Compare the same row across settings

### Identify an excess grant

Use Figure 61 to compare the accepted column in Lab 01. The heading gives the whole-run results.

![Figure 61](../figures/61.svg)

Figure 61. Lab 01. The upper strip shows x = 3 and the lower strip shows x = 7.

Follow case 3 vertically across the two settings. The upper trace rises to 1 and the lower remains at 0. Case 7 stays high in both traces. Adding the service check removed exactly one unauthorized decision and preserved the authorized request.

### Locate the lost events

Use Figure 62 to compare the merged column in Lab 08. The heading gives the whole-run results.

![Figure 62](../figures/62.svg)

Figure 62. Lab 08. The upper strip shows x = 2 and the lower strip shows x = 6.

At ticks 3 and 6 the lower trace rises to 1. In both rows the pending flag was already set when another event arrived. The upper trace shows no merge. A later service cannot reconstruct the number of events from that single flag.

<a id="s337"></a>

# Comparative reading

## Read a pulse and a permission

### Identify a missing edge

Use Figure 63 to compare the pulse column in Lab 50. The heading gives the whole-run results.

![Figure 63](../figures/63.svg)

Figure 63. Lab 50. The upper strip shows x = 5 and the lower strip shows x = 6.

The pulse at edge 1 survives in both traces. The later pulse at edge 8 disappears when the initial high interval extends through edge 7. There is no low sample between the two requests.

### Test both sides of an interlock

Use Figure 64 to compare the publish column in Lab 55. The heading gives the whole-run results.

![Figure 64](../figures/64.svg)

Figure 64. Lab 55. The upper strip shows x = 0 and the lower strip shows x = 1.

Read cases 3 and 7 together. The lower trace stays high at case 3 and falls to 0 at case 7. A permanently disconnected output would also prevent publication during reset, but it would fail case 3.

<a id="s338"></a>

# Project 1    /    Integration

## Assess the virtual logger

Use the interpreter described in Run the Models Yourself for the commands below, or use the recorded solution in capstone/1.json. Write your own decision before reading the worked one.

Begin with labs 01, 16, 20, 28 and 31. Draw the request path through the frame decoder, permission decision, copy routine and settings page. Establish whether one ordinary visitor can make a change. Check whether a damaged serial character can arrive without an alarm. Then inspect the optimized firmware and determine how many bytes belong to its code section. Keep the image evidence separate from the behavioral models.

Run python lab.py capstone --project 1. Each triple gives the laboratory number, the setting and the reported result. Reproduce each triple with the run command before writing the conclusion.

### Worked decision

The visitor in case three changes the threshold when the role check is missing. Mask seven removes that disagreement and preserves service. With two changed data bits the parity alarm remains quiet. This is a missed error, even though the output is zero. A request for five bytes exceeds capacity by one. Requiring the data page alone leaves no page-permission disagreement. The optimized .text section starts at address 8 and ends before 116, so its length is 108 bytes. The three corrective actions address distinct paths. None can replace the other two.

For 20 marks, award 4 for the architecture map, 4 for reproducible firmware evidence, 4 for the parity counterexample, 4 for a no-partial-write test and 4 for prioritizing a repair with a retest.

<a id="s339"></a>

# Project 2    /    Integration

## Survive an interrupted update

Use the interpreter described in Run the Models Yourself for the commands below, or use the recorded solution in capstone/2.json. Write your own decision before reading the worked one.

Use labs 32 and 35–37. Design two slots. Maintain version three as the confirmed copy, build a version-four candidate and sign the big-endian version and image together. Draw the states before and after each durable action. Test all eight interruption points under a healthy image, a modified image and an unsuccessful trial. Separately check eligibility with a wrong verification key and a correctly signed old version. These cases stop before the cut campaign.

Run python lab.py capstone --project 2. In auth_and_policy each pair gives signature validity followed by eligibility. In cut_good_changed_unhealthy the first column is the interruption point. The other three columns identify the restart version under the named conditions.

### Worked decision

The authentic candidate passes both checks. A changed payload and a wrong key each fail verification. A signed version below the minimum passes verification but remains ineligible. During the write keep the active slot unchanged. A complete candidate at step three still needs verification. A successful check at four permits a trial at five. Only a healthy trial permits the atomic switch at six. At every earlier cut and in both failure campaigns the restart uses three. The 24 cases rely on a reliable commit operation. A device engineer would need to test interrupted metadata writes separately.

For 20 marks, award 4 each for defining signed bytes, key and version negative tests, all cut points, trial failure handling and the remaining persistence assumption.

<a id="s340"></a>

# Project 3    /    Integration

## Evaluate a synthetic group effect

Use the interpreter described in Run the Models Yourself for the commands below, or use the recorded solution in capstone/3.json. Write your own decision before reading the worked one.

Use labs 38–42. Treat an alternating public label as a group assignment. Generate 64 readings with independent Gaussian noise. Compare offsets of six quarters, two quarters and zero. Use the same disturbances when changing the offset to isolate the modeled effect. Before opening the output, specify the sign of the expected difference and an alarm rule of absolute t greater than three. Count alarms separately in the 80 null records. Explain why the three conditions are paired comparisons.

Run python lab.py capstone --project 3. Each row contains the setting, Pearson coefficient, Welch statistic and approximate interval for the difference. Retain the arbitrary amplitude units of that interval. Use the named null count as a numerator and 80 as its denominator.

### Worked decision

The group-one mean moves toward the group-zero mean as the added offset falls. Each group retains the same noise spread because adding a constant does not change variance. The largest shift crosses the chosen screening threshold. The smaller shift and the zero condition do not. Report the interval beside each estimate. A lack of alarms in a small null campaign gives limited information about a rare event. This is a public sensor exercise. No result measures a physical device or the security of a cryptographic implementation.

For 20 marks, award 4 each for the generator, controlled pairing, statistic reconstruction, uncertainty and separation of null alarms from detection power.

<a id="s341"></a>

# Project 4    /    Integration

## Build a fault-resilient controller

Use the interpreter described in Run the Models Yourself for the commands below, or use the recorded solution in capstone/4.json. Write your own decision before reading the worked one.

Use labs 49–54. Start from hardware/monitor.sv. Compare one direct channel with the supplied majority of three and its separate disagreement output. Predict the eight vote and alarm outputs before opening hardware/simulation.csv. Simulate the RTL when available with python scripts/rtl.py iverilog verilator cocotb. Check pulse history separately. Select the invalid state in the separate controller model and verify that it suppresses publication and restarts acquisition.

Run python lab.py capstone --project 4. The first array describes a three-bit fault mask, whether a single direct channel is wrong, whether a majority is wrong and whether disagreement is visible. The second trace describes recovery. This project consumes the separate RTL table for all eight voter inputs. The sequential recovery controller remains a behavioral model.

### Worked decision

For the three single-channel masks the majority is right and the alarm is active. The direct channel fails for the one mask affecting its own line. For the three double-channel masks the majority is wrong and the alarm remains active. All three inverted channels produce a wrong unanimous answer. Among the seven equally weighted nonzero masks the alarm detects six. Voting alone gives no reduction in the count of failures under that uniform distribution. Its advantage is concentrated in isolated faults. Preserve the alarm and specify a safe maintenance response.

For 20 marks, award 4 each for the RTL prediction, simulation agreement, correct denominators, reset behavior and common-cause limitation.

<a id="s342"></a>

# Project 5    /    Integration

## Chair an acceptance review

Use the interpreter described in Run the Models Yourself for the commands below, or use the recorded solution in capstone/5.json. Write your own decision before reading the worked one.

Use the four component reports and labs 57–60. Assign one reviewer the firmware evidence and one the sensor evidence. Ask a third to reproduce the digital checks. A single student can do these as separate passes. If the board tools are available, run python scripts/board.py qemu renode and attach both mailbox dumps. Record the image checksum so the reader can identify the exact build. Separate saved emulator observations from any new execution.

Run python lab.py capstone --project 5. The components array contains the first four solutions. The release_gate array counts eligible versions under the eight incident masks. The findings array counts flagged classroom checks. The two arrays use different masks. Use the corresponding lab definitions.

### Worked decision

The no-incident update condition admits versions three through seven. Any modeled veto prevents commitment. In the assessment exercise, mask seven combines a missing role check, a public sensor difference and wrong majority decisions. Remove one problem at a time and preserve the remaining failures. For a further classroom trial require a passing repaired policy, an intact verified image, a documented restart decision, explicit reporting of synthetic effects and a plan for common-channel faults. A different decision about real equipment requires physical and operational evidence.

For 20 marks, award 4 each for the evidence manifest, reproducible integration, distinction between the two masks, prioritized disposition and a clearly scoped retest.

<a id="s343"></a>

# Case studies

## Engineering decisions in the field

Six documented accounts lead to separate classroom calculations. Read the cited account before attempting each workshop. The museum exercises and design challenges use fictional systems.

### Documented cases

[Field case 1. Voyager 1 and the missing block of memory](#s344)    332

[Field case 2. What the two-wire decoder missed](#s346)    334

[Field case 3. Curiosity changes computers](#s348)    336

[Field case 4. The clock that ran backward](#s350)    338

[Field case 5. Schiaparelli and a measurement at the limit](#s352)    340

[Field case 6. Android and the age of an accepted image](#s354)    342

### A museum audio guide

[Museum 1. Who can replace a recording?](#s356)    344

[Museum 2. Will the caption arrive in time?](#s358)    346

[Museum 3. Which recording survives a restart?](#s360)    348

[Museum 4. Did the new guide really pause less?](#s362)    350

[Museum 5. Should the museum replace all its guides?](#s364)    352

### Independent design challenges

[Design challenge 1. One wrong register write](#s366)    354

[Design challenge 2. A label printer with a finite queue](#s367)    355

[Design challenge 3. A power cut during a ticket sale](#s368)    356

[Design challenge 4. Two clocks on a sorting line](#s369)    357

[Design challenge 5. A shared error in two inspections](#s370)    358

Open the course homepage and choose Visual experiments to vary the conditions. All questions can also be answered on paper.

<a id="s344"></a>

# Field case 1    /    Record

## Voyager 1 and the missing block of memory

A spacecraft can still receive instructions while its reports become impossible to interpret. To understand the distinction, follow a reading from the instrument through the program that packages it for transmission. A failure in the packaging program can make many independent readings unusable at once.

### The engineering record

In April 2024, the Jet Propulsion Laboratory reported a failure of a memory chip in Voyager 1's flight data system. No remaining single location could hold all the displaced code. The recovery plan called for separating the affected routines, moving them and changing references to the relocated instructions [[24]](#s382).

The first priority was the software that packaged information about the spacecraft itself. On April 20 the team could again assess its condition. The same report described further work to recover science data. The ability to read engineering data was a specific milestone with a defined scope.

### What a successful move requires

A reference is a value used to find another instruction or an item of data. If a routine moves, an instruction that still directs the processor to the old address can make a correct copy useless. A review therefore needs both an inventory of the bytes and a list of the paths that reach them.

### Questions for a design review

Suppose a status report arrives after a change. Name one part of the system known to have worked, one that could still be unavailable and one observation that would distinguish a fresh report from a replay. Compare your answers with the separate counts of instructions and image bytes in Chapters 7 and 11.

The following problem uses a small invented memory map. It illustrates placement and evidence. Its addresses, sizes and data do not describe Voyager.

<a id="s345"></a>

# Field case 1    /    Workshop

## Can three short gaps hold the program?

A classroom controller has three unused regions. Region A starts at byte 100 and holds 12 bytes. Region B starts at 200 and holds 10. Region C starts at 300 and holds 8. A program has three routines of 10, 8 and 6 bytes. Each must stay in one region. Placing a routine costs two extra bytes in that region for a transfer instruction. Every byte address is allowed.

### Decide before adding

Can the program fit? What if the last routine grows by one byte? Could adding one byte to region A alone then solve the problem? Write the first and last address occupied by each original routine, including its transfer instruction.

### Worked decision

Add the transfer cost once per routine. The three footprints are 12, 10 and 8 bytes. The largest must use A. Only B remains large enough for the middle routine. The last fits C. Starting at the first byte of each region gives inclusive ranges 100 through 111, 200 through 209 and 300 through 307.

After the change the smallest footprint is 9 bytes. An extra byte in A brings the total capacity to 31 bytes, equal to the total demand. C still cannot hold any routine. Even the two smallest would take 19 bytes together, more than A or B can hold. Giving that extra byte to C instead would work.

### Evidence after relocation

Trace one call into each routine and its return to the intended caller. To test freshness, vary a known input and check a response that depends on it. A changing counter alone could belong to a separate reporting task. Preserve the image map with the response.

### Lab connection

Use Lab 16 to distinguish occupied space from a file position. In the memory visualization, move a spare byte from the largest region to the smallest and explain why the total never changes.

<a id="s346"></a>

# Field case 2    /    Record

## What the two-wire decoder missed

On a two-wire bus, a digital recorder may show a line changing from low to high in a single step. An oscilloscope can show how long the voltage takes to rise. The difference matters when the receiver has only a short interval to recognize the new level.

### Read the instrument before the data

Texas Instruments defines a rise interval from 30 percent to 70 percent of the supply voltage. In its application note, Figure 3-5 gives maximum intervals of 1,000 nanoseconds at 100 kilohertz, 300 nanoseconds at 400 kilohertz and 120 nanoseconds at 1,000 kilohertz [[25]](#s383). One microsecond contains 1,000 nanoseconds.

The cursor displays in the published oscilloscope examples report an interval of 2.1336 microseconds in Figure 3-6 and 153.60 nanoseconds in Figure 3-7 [[25]](#s383). These are readings from published screen images. They are the evidence available here, without a raw sample file or an independently calibrated copy of the setup.

### The limits of a decoded trace

Read a transfer in Lab 23. A sequence of ones and zeros can support a statement about the decoded bits at the recorded sample times. It omits the two voltage crossing times needed for this particular test. Repeating the digital computation at another setting does not supply that missing observation.

### A practical comparison

Imagine that a colleague presents the faster edge as proof that the device meets every bus speed in the table. Choose a single counterexample. Then consider a second question. Does the slower example identify the component responsible for its rise time?

The next page compares the cursor intervals with three stated limits. The comparisons are classroom calculations and make no assumption about which clock frequency the instrument actually captured.

<a id="s347"></a>

# Field case 2    /    Workshop

## When does the same edge change verdict?

Convert both displayed intervals to nanoseconds before comparing them. Treat an interval exactly equal to the stated maximum as meeting that limit. Consider rise time alone and keep the full displayed precision until the comparison is complete.

### Worked comparison

The longer interval is 2,133.6 nanoseconds. It exceeds even the 1,000 nanosecond limit by 1,133.6 nanoseconds. The shorter interval is 153.60 nanoseconds. It is 846.40 nanoseconds below the first limit and 146.40 below the second. It exceeds the 120 nanosecond limit by 33.60 nanoseconds. The same interval can support different decisions because the requirement changed.

### Why the evidence is conditional

Before treating a cursor interval as a formal rise time, check the supply reference, the chosen signal and the voltage thresholds. A screenshot alone does not establish probe accuracy, repeatability or performance over all transfers. Two displays also leave open the roles of loading and the resistor that pulls the line high.

### Compare a board record

Open the edge visualization. Select each published example and change only the limit. For an existing board capture, identify the supply and the channel. Record the times when the same rising edge first crosses 30 and 70 percent. Express both in nanoseconds relative to the same origin. Enter them in order and save the comparison. Keep the original trace and its instrument settings with your notes.

If no capture is available, use the published intervals. Label your work as a comparison of reported cursor readings. Record a range of possible times when a crossing falls between samples. If that range straddles the limit, request finer evidence.

### A test that separates explanations

Compare captures with the load changed and the resistor held fixed. Then change the resistor at a fixed load. A difference in decoded bytes alone cannot tell you how the voltage changed.

<a id="s348"></a>

# Field case 3    /    Record

## Curiosity changes computers

A remote system can answer its operator while failing to return the information the operator needs. A useful recovery plan states which services must work, which can wait and what would demonstrate that the backup is ready for a second failure.

### The engineering record

On February 28, 2013, the Jet Propulsion Laboratory reported a switch from the A-side computer to the B-side computer on the Curiosity rover after a problem involving memory. The rover had communicated current status during scheduled contacts but had omitted recorded data. The deliberate switch brought it into a reduced activity state called safe mode [[26]](#s383).

The team also described its work to make the A-side available as a backup again [[26]](#s383). This distinction matters. A computer that can respond to commands may still lack the ability to retrieve an earlier file. A working primary computer can also be the only working computer left.

### Three claims to separate

First ask whether the operator can get a fresh response. A test should vary something whose return value the operator can predict. Next ask whether a previously stored record can be located and read in full. Finally ask whether the alternate computer can take over under defined conditions.

### Consider a competing explanation

Suppose the backup reports a sequence number that continues to rise. It could be reading the archive. It could also be counting new status messages while the archive remains unavailable. Name a test that would distinguish these behaviors without destroying the only copy of a record.

Use Chapters 6 and 15 to examine the difference between a stored record and a successful restart. The classroom case on the next page is a separate system with an explicit recovery rule.

<a id="s349"></a>

# Field case 3    /    Workshop

## Which service has actually returned?

A fictional observatory has two independent processors and a shared archive. A changeover log contains these observations. The active processor B returns a fresh request identifier. It stores and reads a new test record. An attempt to retrieve old record 41 times out. Processor A is unavailable for a test. The archive index lists 50 old records.

### Set the acceptance rule

Limited operation requires command response and a successful new write followed by a read. Full operation also requires checking the contents of every old record against a preserved copy, plus a demonstrated changeover to the alternate processor. Decide which mode the evidence supports.

### Worked decision

The two positive observations meet the stated limited rule. The timeout leaves record 41 unresolved. The other 49 records have index entries but no content checks. Consequently, none of the 50 content checks has yet succeeded. The second processor also remains untested. Full operation would exceed the evidence.

### Design the next observation

Request a known old record through a separate read-only path and compare it byte for byte with the preserved copy. Log whether the request reached the archive, yielded bytes and passed comparison. A successful read of record 41 on that path would weaken a claim that its contents were destroyed. It would leave the original path unexplained.

### A harder constraint

Suppose the team can perform ten old-record comparisons per contact. At least five contacts are necessary to compare 50 records, even if each succeeds and none is repeated. After one timeout that consumes a comparison slot, at least 51 slots are necessary for 50 successes. Six contacts are then necessary. The changeover test has its own cost.

Use Lab 37 to find the first restart at which the selected version changes. Explain why that observation alone says nothing about the archive contents.

<a id="s350"></a>

# Field case 4    /    Record

## The clock that ran backward

A reading on a clock can answer two different questions. What time did a request arrive? How long did it take to finish? The first calls for a shared time reference. For the second, a clock adjustment between readings can be a source of error.

### A documented failure

Cloudflare described an incident involving its Domain Name System service around the leap second at the end of 2016. The service measured how quickly other servers answered. During the adjustment a later clock reading could be smaller than an earlier one. Smoothing successive measurements allowed an estimated response time to turn negative. A selection routine then failed when it received an invalid argument [[27]](#s383).

Smoothing combines observations to reduce fluctuations. Here it also connected the faulty measurement to a later decision. A test of the selection routine using only sensible timings could miss the way its caller violated an assumption.

### Trace the assumption

Write down the earliest place where the program could know something went wrong. An end reading smaller than the start is a warning. In a system with a counter that wraps back to zero, a decrease might instead represent ordinary operation. What evidence about the clock would you need before correcting the interval?

### Bring the question back to a device

An embedded controller might need calendar time to label a log and a separate count to enforce a delay. A monotonic clock never moves backward. A finite counter can still wrap, so the software must know how many ticks can pass between observations.

Revisit the counter in Chapter 2. The following numerical exercise illustrates how one implausible value can contaminate a later estimate. Its averaging rule and times are invented. The reported incident does not establish those particular numbers.

<a id="s351"></a>

# Field case 4    /    Workshop

## How long does a bad sample matter?

A time display reads 10,000 milliseconds at the start of a request. The request takes 4 milliseconds according to a separate timer. An adjustment moves the display back by 1,000 milliseconds during the request. A program subtracts the original display reading from the later one.

### Predict the effect

A fictional filter starts with an estimate of 8 milliseconds. It gives the old estimate three quarters of the weight and the new sample one quarter. It receives the interval from the display and then two ordinary samples of 4 milliseconds. When can it safely supply a nonnegative duration?

### Worked trace

The final display reading is 9,004 milliseconds. Subtracting 10,000 gives negative 996 milliseconds. Three quarters of 8 is 6. One quarter of negative 996 is negative 249. Together they give negative 243 milliseconds.

The next good observation contributes 1 millisecond. Three quarters of negative 243 is negative 182.25. The updated estimate is negative 181.25 milliseconds. Repeating the step gives negative 134.9375 milliseconds. None of these three estimates can serve as a nonnegative duration.

### A policy is part of the calculation

Under a policy that discards an invalid interval before it enters the filter, the estimate would stay at 8. The next two observations would bring it to 7 and then 6.25 milliseconds. Replacing the invalid interval with zero would instead lower the initial estimate to 6, rewarding an observation whose duration is unknown.

### Test the explanation

Repeat the trace with the independent timer. Its first 4 millisecond sample would produce an estimate of 7 immediately. Keep a count of discarded observations. Excluding a noisy source without disclosing how often it fails could make two devices appear equally reliable.

<a id="s352"></a>

# Field case 5    /    Record

## Schiaparelli and a measurement at the limit

A sensor can deliver a perfectly ordinary number at the edge of its range while the quantity being measured is already beyond it. A receiving program must know whether the value is an estimate, a bound or a sign that the instrument can no longer follow the motion.

### The inquiry

The European Space Agency described unexpected rotation rates after parachute deployment during the descent of Schiaparelli. The inertial measurement unit briefly exceeded its measurement range. The software formed a large error in attitude, the orientation of the vehicle. Combining this estimate with later radar measurements led to an altitude calculation below ground level. The inquiry summary describes free fall from about 3.7 kilometres [[28]](#s383).

The distinction between attitude and altitude is central. An instrument can report a distance along one direction. Using that distance as a vertical separation requires information about the orientation. An error in the latter can change the meaning assigned to a later measurement.

### When an endpoint conceals a range

A saturated reading has reached the limit the instrument can report. If positive readings stop at 10, a displayed 10 might represent exactly 10 or a larger value. Repeated readings of 10 can therefore coexist with changing motion.

### What to test

Ask the team to distinguish an input just below the limit, one at the limit and one far beyond it. Also vary the number of consecutive samples beyond the limit. A test that checks only an isolated sample need not expose errors that persist after the instrument returns to range.

The paper model on the next page uses a simple accumulator. It does not reconstruct the spacecraft software or estimate the vehicle's motion.

<a id="s353"></a>

# Field case 5    /    Workshop

## What can a clipped trace prove?

A classroom instrument reports at most 10 degrees per second. It samples four successive intervals of one tenth of a second each. Assume constant nonnegative rotation within each interval. The displayed rates are 6, 10, 10 and 4 degrees per second. An independent constraint limits the true rate to 16 degrees per second.

### Challenge

A reviewer integrates the displayed rates and reports exactly 3 degrees. Can the evidence distinguish a total of 3 degrees from one of 4 degrees? State the complete range consistent with the assumptions.

### Worked bounds

The first and last intervals contribute 0.6 and 0.4 degree. Each middle interval contributes at least 1 degree and at most 1.6 degrees. The four contributions can therefore total anywhere from 3 to 4.2 degrees. Each endpoint can actually occur under the model.

For a total of 4 degrees, use middle rates of 15 and 15. They contribute 1.5 degrees each and display as 10. The lower endpoint comes from true middle rates of 10 and 10. The trace alone cannot distinguish those two histories.

### Change one assumption

Without the independent upper bound the displayed trace supplies no finite upper bound in this model. If instead a separate flag guarantees that neither middle reading clipped, both must equal 10. The total then becomes exactly 3 degrees, subject to the stipulated timing and constant rates.

### A decision under uncertainty

A policy calls for review whenever rotation might exceed 4 degrees. The upper endpoint triggers review. A different policy requiring proof that rotation exceeded 4 degrees would need a lower endpoint above 4. A single comparison against the integrated display cannot answer both questions.

<a id="s354"></a>

# Field case 6    /    Record

## Android and the age of an accepted image

An operating system image can pass a content check yet still belong to an earlier release. A device owner may require that a machine never return to a version below an accepted minimum. This requirement adds a question about history to the question about the bytes.

### A platform policy

The Android Open Source Project describes rollback protection as commonly using tamper-evident storage for the recorded version. The device refuses to boot a version below the recorded one. Version records are typically maintained separately for individual partitions [[29]](#s384). A partition is a designated part of storage with a defined role.

Tamper-evident means that a prohibited change can be detected under the assumptions of the storage mechanism. The documentation describes a policy. It does not tell us the stored values on a particular phone or establish that every device has identical storage behavior.

### Which number belongs to which object?

A partition version refers to that partition. Taking the largest version number anywhere in an image and comparing it with one number for the entire machine would discard information about the other components. A successful comparison also leaves open whether the selected components work together.

### Relate this to recovery

In Chapter 15 the virtual logger can test a candidate and fall back to an earlier confirmed version. Explain why raising an accepted minimum too soon could make the previous choice unusable. Identify which stored facts you would want after an interruption.

The next problem uses fictional partitions and an explicit classroom rule. Its version numbers, compatibility test and transaction assumptions belong only to the exercise.

<a id="s355"></a>

# Field case 6    /    Workshop

## Two minimum versions and one decision

A classroom device stores minimum versions of 4 for its startup partition and 9 for its system partition. Assume that all supplied components have passed the required content checks. Policy permits a pair only when each version meets its own minimum and the pair appears on a tested compatibility list.

The list contains the pairs (4, 9), (5, 9) and (5, 10). The first number always identifies the startup partition. Consider (4, 10), (5, 9), (6, 8) and (5, 10).

### Worked review

The pair (4, 10) clears both minimum versions but lacks a listed compatibility result. The pair (5, 9) meets both minima and appears on the list. The pair (6, 8) fails the system minimum despite its higher startup version. The pair (5, 10) meets both conditions. Thus two of the four choices satisfy this particular policy.

### An interruption changes the question

The confirmed pair is (4, 9). The new pair (5, 10) is undergoing a trial. Suppose the device increases both minimum versions to match the trial and then loses power before it records a successful trial. The earlier pair now fails both minimum tests. A loader that requires a confirmed, permitted pair has no eligible choice among these two.

### Design the test before choosing a remedy

For each interruption point, list the durable minima, the confirmed pair and the readable candidates. Require at least one confirmed pair satisfying both checks at every supported restart. A mechanism that changes all three records in one indivisible operation would still need evidence that the storage provides this guarantee.

Compare the rule with Lab 37. A complete set of restart observations for one classroom model cannot establish that a separate device updates its records indivisibly.

<a id="s356"></a>

# Museum 1    /    Exercise

## Who can replace a recording?

This is a fictional museum exercise. Use the stated conditions. The companion worksheets leave space for your reasoning.

A museum lends visitors an audio guide. Staff can load a new description for each exhibit. The guide should change the recording only if a staff member requests it, the exhibit number is valid and the guide is idle.

The controller checks a fixed subset of these three conditions. It approves a request exactly when every condition it checks is true. There are no other tests. Record 1 gives staff status, validity and idle status in that order. A 1 means yes.

### Record 1. Requests in the order tested

```
1 1 1     accepted
0 1 1     refused
1 1 0     refused
```

### Your decision

1. Which conditions must the controller check? Give the observation that rules out each simpler explanation.

2. Write one more request that distinguishes the remaining rules. Predict how each rule responds to that request.

3. Suppose the guide becomes busy after it approves the request but before it changes the recording. What would you need to observe to decide whether the change was permitted?

After your first attempt, compare the reasoning in Labs 01 and 04.

<a id="s357"></a>

# Museum 1    /    Reasoning

## The one request that matters

### Separate the rules

The first and second requests differ only in staff status. Removing that check would make the second request pass. The first and third requests similarly force an idle check. Both surviving rules check staff status and idle status. Only one also checks the exhibit number.

### Test a single difference

Use 1 0 1. The shorter rule accepts it. The full rule refuses it. Repeating 1 1 1 cannot settle this question because both rules already accept that request.

### Locate the decision

Record idle status at approval and at the actual write. Ask whether the requirement applies at approval, at the write or throughout the interval. If it applies at the write, a request approved while idle must wait or be checked again when the guide becomes busy.

<a id="s358"></a>

# Museum 2    /    Exercise

## Will the caption arrive in time?

Use the conditions of this museum exercise. The numbers are classroom examples.

A dock sends one caption to an audio guide during each 20 millisecond interval. The dock reserves the first 2 milliseconds for a reply from the guide. The caption must fit into the rest of that interval. Splitting a caption across intervals is forbidden.

One transmitted byte takes 10 bits on the wire. The dock sends 10,000 bits per second with no gaps between bytes. Each frame has three extra bytes for the exhibit number, the length and a check value. Only the caption itself occupies storage. Record 2 gives the proposed caption, storage limit and an alternative bit rate.

### Record 2. Caption and dock specifications

```
Proposed caption     16 bytes
Available storage    28 bytes
Faster dock          20,000 bits per second
```

### Your decision

1. Will the proposed caption fit in storage? Will it arrive before the deadline? Account for all the time used.

2. Give the largest caption that meets both requirements. Check your boundary by trying one more byte.

3. Repeat the calculation for the faster dock. Which requirement now determines the largest caption?

After your first attempt, compare the reasoning in Labs 16 and 19.

<a id="s359"></a>

# Museum 2    /    Reasoning

## A byte of storage and a byte on the wire

### Count the frame

At 10,000 bits per second, sending 10 bits takes 1 millisecond. The caption occupies 16 of the 28 storage bytes. Its 19 transmitted bytes take 19 milliseconds. With the 2 milliseconds reserved for the reply, the interval lasts 21 milliseconds, one too many.

### Test the boundary

There are 18 milliseconds for the frame. Eighteen transmitted bytes leave 15 caption bytes after the three extra bytes. A 15-byte caption fits exactly. A 16-byte caption misses the deadline.

### Change the limiting condition

At twice the rate, 36 transmitted bytes fit in 18 milliseconds. The frame could carry 33 caption bytes. Storage limits the caption to 28. Its 31 transmitted bytes take 15.5 milliseconds. The reply brings the total to 17.5 milliseconds.

<a id="s360"></a>

# Museum 3    /    Exercise

## Which recording survives a restart?

Use the conditions of this museum exercise. The numbers are classroom examples.

The guide keeps two copies of a tour. It starts with tour A confirmed. A staff member loads tour B. The guide can play B once as a trial before it makes B the permanent choice.

At a restart the guide selects the most recent confirmed tour. Confirmation takes effect only when its record is durably stored. Treat that write as a single event. Power can fail between events. Both tours remain intact. Record 3 shows when the screen message appears.

### Record 3. Order of events

```
Step 1    Store and check B
Step 2    Finish trial playback of B and display success
Step 3    Store the confirmation record for B
```

### Your decision

1. Which tour starts if power fails immediately after Step 2? What changes if it fails immediately after Step 3?

2. A technician reports that B played and the screen displayed success. Which fact is still missing?

3. Design two restart trials that isolate the effect of the confirmation record. State what you would hold fixed and what you would record.

After your first attempt, compare the reasoning in Labs 36 and 37.

<a id="s361"></a>

# Museum 3    /    Reasoning

## Playback and permanent selection

### Predict the restart

After Step 2, A is still the most recent confirmed tour. After Step 3, B is the most recent confirmed tour. This conclusion assumes the single durable write described in the problem.

### Read the message narrowly

The display establishes that the trial reached the success message. It gives no evidence that the confirmation record reached storage.

### Control the comparison

Begin both trials with the same confirmed A, identical B and the same starting state. Stop one trial after Step 2 and the other after Step 3. Inspect the durable record and identify the first tour actually played after each restart. Changing the contents of B as well would make the comparison ambiguous.

<a id="s362"></a>

# Museum 4    /    Exercise

## Did the new guide really pause less?

Use the conditions of this museum exercise. The numbers are classroom examples.

The museum compares two versions of the playback software on the same four routes. Each route has ten scheduled stops. At each stop a pause either occurs or does not occur. A missing record leaves both possibilities open.

The older version has a complete record. The newer one loses three records on the fourth route. Record 4 gives pause counts among recorded stops. The question concerns the 40 scheduled stops for each version.

### Record 4. Playback by route

```
Route               1       2       3       4
Older pauses        2       1       0       3
Newer pauses        1       1       0       2
Newer stops seen   10      10      10       7
```

### Your decision

1. Calculate the two pause rates among recorded stops. State both denominators.

2. Find the smallest and largest possible pause rates for the new version across all scheduled stops.

3. Does the direction of the change survive every completion of the record? Give the missing outcomes that would produce a tie.

After your first attempt, compare the reasoning in Labs 40 and 41.

<a id="s363"></a>

# Museum 4    /    Reasoning

## The missing stops can reverse the comparison

### Use the observed denominators

The older version pauses 6 times in 40 observed stops, or 15 percent. The newer version pauses 4 times in 37 observed stops, about 10.81 percent. The smaller denominator matters because the other stops might include pauses.

### Allow every completion

If none of the three missing stops had a pause, the new rate is 4 in 40, or 10 percent. If all three had pauses, it is 7 in 40, or 17.5 percent. These bounds describe missing observations in these routes. They are not a statistical confidence interval.

### Test a tie

Exactly two pauses and one pause-free stop give six pauses in 40, a tie. Three pauses make the new version worse. The observed rates alone cannot establish the direction across all 40 stops.

<a id="s364"></a>

# Museum 5    /    Exercise

## Should the museum replace all its guides?

Use the conditions of this museum exercise. The numbers are classroom examples.

Use the results from museum exercises 1, 3 and 4 to interpret the new record.

The museum is considering the new guide for all its galleries. Its acceptance rule requires three things. An invalid exhibit must never replace a recording. After a restart, the last confirmed tour must play. The new software must have strictly fewer pauses over the same 40 scheduled stops.

Assume the fixed-subset rule from the first sheet. Record 5 adds a fourth request and two restart results. The pause records are unchanged. A technician and a curator each checked the display, both using the same exported log.

### Record 5. Results available to the museum

```
Staff, invalid exhibit, idle    Refused
Before confirmation             A played after restart
After confirmation              B played after restart
Older and newer pauses          6 of 40 and 4 of 37 seen
```

### Your decision

1. For each requirement, state what the evidence supports and the assumptions your conclusion needs.

2. Explain one way both reviewers could agree and still be wrong. Choose a genuinely different observation.

3. Would you authorize the rollout? How many individual missing stops would you need to recover at a minimum to establish an improvement? Which outcomes would suffice?

After your first attempt, compare the reasoning in Labs 54, 57 and 60.

<a id="s365"></a>

# Museum 5    /    Reasoning

## What would change the recommendation?

### Separate the claims

Refusing 1 0 1 eliminates the shorter rule on sheet 1. Within the fixed-subset model the controller must check all three conditions. The two restart observations agree with the contract on the two tested paths. They leave other interruption points and storage failures open. The pause requirement remains undecided.

### Challenge agreement

A recorder that omits pauses during a restart can give both reviewers the same incomplete history. A second export of that log repeats the omission. A separate recording of the audio output matched to a list of all scheduled stops can supply independent observations.

### Make a decision

Defer the rollout. A strict improvement requires at most five pauses because the older total is six. If independent evidence shows that any two of the three missing stops had no pause, the third could raise the total only to five. One pause-free result leaves a possible tie. Evidence of two more pauses is enough to rule out strict improvement.

### State what remains

Resolving the pause count settles only that requirement. Before making a broader reliability claim, specify the restart points and failure conditions that must be covered. Give credit for a more cautious decision when it identifies a concrete gap in the evidence.

<a id="s366"></a>

# Design challenge 1    /    Part 1

## One wrong register write

A library checkout station keeps a flag for an open door and another for an item in transit. A 1 means active. Both start at zero. Two tasks each read both flags, alter their own local copy and replace the entire register. Starting from zero, the door task would write the binary value 10 and the transport task would write 01. Both events have occurred and neither has been cleared.

### Challenge

Which final values are possible when each task reads before it writes? Give a schedule that loses each event. Design a rule that preserves both. Then explain how a test could pass a faulty program.

### Worked solution

When both reads precede either write, the last writer replaces the entire earlier value. Writing 10 then 01 loses the door event. Reversing the two writes loses the transport event. These are the only outcomes when both copies start at zero.

If each task sets its own bit in the value it reads, completing one task before the other reads gives 11. The second task then sees the first change and preserves it. These two serial schedules explain why a test can succeed even if the program allows the unsafe interleaving.

### State the assumption

The values 10 and 01 above describe writes from the initial zero value. A task that always wrote a constant would lose an event even in a serial schedule. Require each update to read, change and write as one indivisible action relative to the other updater. Check every order permitted by the implementation, including an interruption between the read and write. Use Lab 10 to explain the distinction.

<a id="s367"></a>

# Design challenge 2    /    Part 2

## A label printer with a finite queue

A warehouse printer starts empty and can hold two waiting labels. At ticks 0, 1, 2 and 3, the numbers of incoming labels are 2, 1, 0 and 2. One waiting label can leave at each of ticks 1, 2 and 3. A label counts as waiting until it leaves. If a new label would exceed capacity, the printer rejects it immediately.

### Challenge

The supplier promises no losses because the four ticks bring five arrivals and allow three departures. Test the promise with departures first, then with arrivals first. Find the smallest capacity that makes the promise true for both orders.

### Worked solution

With departures first, tick 0 ends with two labels. At tick 1 one leaves and one arrives. At tick 2 one leaves. At tick 3 the last waiting label leaves before two arrive. The ending counts are 2, 2, 1 and 2. Every arrival succeeds.

With arrivals first and only two places, tick 1 rejects its new label before serving one. Tick 2 empties the queue. At tick 3 two enter before one leaves. The ending counts are 2, 1, 0 and 1. One label was lost despite the smaller final count.

### Prove the bound

In an unlimited queue with arrivals first, the largest instantaneous count is three at ticks 1 and 3. Three places therefore suffice. Tick 1 alone proves that two cannot guarantee success. A log of ending counts misses both peaks. Label the point of observation when comparing the result with Lab 08.

<a id="s368"></a>

# Design challenge 3    /    Part 3

## A power cut during a ticket sale

A ticket machine must issue at most one ticket for each sale number. It records a pending sale, tells the printer to print, then records completion. A restart preserves the sale record but erases memory. The printer initially keeps no history accessible to the machine.

### Challenge

The restart record says pending. Can software guarantee that a paid customer receives one ticket and never receives two? Give two histories that force different choices. Propose an additional observation that would separate them.

### Worked solution

The first power cut occurs before the printer receives the command. The second occurs after it prints but before the machine records completion. Both leave an identical pending record. Reprinting serves the first customer but duplicates the second ticket. Suppressing the retry avoids duplication but leaves the first customer without a ticket.

### Change the contract

A printer that durably associates a unique sale number with a completed job and can recognize repeated requests might support a retry. Its contract must settle what happens if power fails between marking the job and producing the physical ticket. A durable software flag alone does not settle that question.

An alternative service policy holds an uncertain sale for reconciliation. It prevents an automatic duplicate at the price of delayed service. State which guarantee has been relaxed. Compare the distinction between a successful trial and a durable record with Lab 37.

<a id="s369"></a>

# Design challenge 4    /    Part 4

## Two clocks on a sorting line

Two controllers record when a parcel passes each gate. The second timestamp is 8 milliseconds later than the first. Each clock can differ from a common reference by at most 3 milliseconds in either direction. Treat those individual bounds as exact limits. The requirement is a transit time of at most 10 milliseconds.

### Challenge

Does the observation establish compliance? Find the largest common error bound for each clock that would settle the question if the observed gap stays at 8 milliseconds. Consider separately what happens when both events use the same clock with a fixed offset.

### Worked solution

A fast first clock and slow second clock can hide 6 milliseconds. The true interval can reach 14 milliseconds. The opposite errors can reduce it to 2 milliseconds. Either endpoint is attainable. The data permit a duration on either side of the limit.

Only 2 milliseconds of margin remain. If the two independent error bounds are equal, each may contribute at most 1 millisecond to guarantee a true interval no greater than 10. This includes equality. No averaging is justified by the given bounds.

### Compare instruments

With one clock and a constant offset, subtraction cancels the offset. Drift, timestamp quantization or a change of clock would require separate limits. To investigate the two-clock system, record a shared event on both devices and keep track of how far apart such checks occur. Contrast this bound with the sampling uncertainty studied in Chapter 17.

<a id="s370"></a>

# Design challenge 5    /    Part 5

## A shared error in two inspections

Two packaging stations compare a carton label with a dispatch record. Both stations obtain the expected label from one shared file. A manager says two agreeing stations establish correctness. The acceptance rule concerns the actual order placed by the customer.

### Challenge

Describe a failure that both stations miss. Evaluate a proposed third station that uses the same file and the same comparison program. Construct the smallest set of yes or no observations needed to separate a wrong shared file from a single faulty station in the simplified model below.

### Model and solution

Assume exactly one of three faults. Either the shared file is wrong and both stations agree with it, station A alone gives a wrong label, or station B alone gives a wrong label. A trusted order record is available independently. Compare each station's proposed label with that record.

Two mismatches identify the shared-file case under the assumptions. A mismatch only at A or only at B identifies the corresponding station. One yes or no comparison has only two possible results and cannot distinguish three cases. The two observations are sufficient and necessary.

### Try to break the conclusion

A third station using the same file can reproduce the common error. If both stations can fail independently at once, two mismatches no longer uniquely identify the file. Check the file against the order itself and preserve its revision number. In Lab 54, ask which errors change the voted value while leaving agreement intact.

<a id="s371"></a>

# Laboratory directory    /    1 of 3

## Laboratories 01 to 20

<a id="lab-directory"></a>

[Lab 01. Who changed the alarm threshold?](#s16)    4

[Lab 02. Permission after reset](#s19)    7

[Lab 03. A carry that changes the alarm](#s29)    17

[Lab 04. One clock late](#s32)    20

[Lab 05. When a counter looks new](#s35)    23

[Lab 06. Three instructions and a stubborn zero](#s44)    32

[Lab 07. The last safe stack frame](#s47)    35

[Lab 08. Three arrivals and one pending bit](#s50)    38

[Lab 09. The last byte is a legal address](#s58)    46

[Lab 10. Change one field and keep the rest](#s61)    49

[Lab 11. Waiting for a ready bit](#s70)    58

[Lab 12. The timer phase you never sample](#s73)    61

[Lab 13. Why programming twice fails](#s83)    71

[Lab 14. Repair a corrupted page word](#s86)    74

[Lab 15. A worn settings cell](#s89)    77

[Lab 16. Where does the code actually live?](#s97)    85

[Lab 17. First two words after reset](#s100)    88

[Lab 18. A line that no longer adds up](#s103)    91

[Lab 19. Read a letter from a wire](#s112)    100

[Lab 20. A quiet parity alarm](#s115)    103

<a id="s372"></a>

# Laboratory directory    /    2 of 3

## Laboratories 21 to 40

[Lab 21. Two bytes on one clock](#s123)    111

[Lab 22. The ninth clock](#s126)    114

[Lab 23. When both controllers begin](#s129)    117

[Lab 24. Find reset from an unknown TAP state](#s137)    125

[Lab 25. A four-bit scan register](#s140)    128

[Lab 26. A label among instructions](#s149)    137

[Lab 27. Recover the decision in accept](#s152)    140

[Lab 28. One request beyond capacity](#s160)    148

[Lab 29. The total becomes smaller](#s163)    151

[Lab 30. A missing sample is not a cold sample](#s166)    154

[Lab 31. Protect the settings page](#s175)    163

[Lab 32. Power fails halfway through a setting](#s178)    166

[Lab 33. A fingerprint for a reading](#s186)    174

[Lab 34. Accept only an intact message](#s189)    177

[Lab 35. Which image may start?](#s197)    185

[Lab 36. Yesterday's authentic update](#s200)    188

[Lab 37. Pull the power at every step](#s203)    191

[Lab 38. Two tones with identical samples](#s214)    202

[Lab 39. How loud is the signal?](#s217)    205

[Lab 40. Does a public label predict amplitude?](#s226)    214

<a id="s373"></a>

# Laboratory directory    /    3 of 3

## Laboratories 41 to 60

[Lab 41. A difference and its uncertainty](#s229)    217

[Lab 42. An alarm with no injected effect](#s232)    220

[Lab 43. How much work does the loop do?](#s240)    228

[Lab 44. When timing ranges overlap](#s243)    231

[Lab 45. Edges in a pickup trace](#s251)    239

[Lab 46. A smaller peak with a longer tail](#s254)    242

[Lab 47. Same number of flips, different damage](#s262)    250

[Lab 48. The fault your tests miss](#s265)    253

[Lab 49. An illegal state on the publish path](#s268)    256

[Lab 50. One pulse for a long request](#s277)    265

[Lab 51. Three opinions and one decision](#s280)    268

[Lab 52. A heartbeat just in time](#s289)    277

[Lab 53. Count every parity blind spot](#s292)    280

[Lab 54. When two copies agree on the wrong bit](#s295)    283

[Lab 55. Publish during reset](#s304)    292

[Lab 56. A promise to eventually respond](#s307)    295

[Lab 57. Coverage that leaves out success](#s316)    304

[Lab 58. Compare a candidate with the contract](#s319)    307

[Lab 59. A release decision with three vetoes](#s327)    315

[Lab 60. Write the disposition](#s330)    318

<a id="s374"></a>

# Reference    /    Glossary

## Bits, memory and programs

### Bit, byte and word

A bit represents one of two values. Eight bits make a byte. A word is a group handled together. In the supplied mailbox a word occupies four bytes. See Chapters 2 and 4.

### Mask and flag

A mask selects bit positions. A flag reports one condition. In Lab 01 the mask chooses required checks and the unsafe flag records an unwanted decision.

### State, clock and edge

State is the information retained from earlier events. A clock provides repeated timing points. A rising edge is a change from low to high. Check whether the row records values before or after that edge in Lab 04.

### Register and address

A register holds a small value. An address identifies a location. A memory-mapped register has an address with a device-specific meaning. Chapter 3 separates storage, instructions and peripherals.

### Offset and alignment

An offset is a distance from a stated origin. Alignment restricts allowed starting positions. A four-byte boundary is an address divisible by four. In Chapter 7 distinguish file offsets from memory addresses.

### Stack and frame

The stack holds unfinished work. A frame is one call's allocation on that stack. An interrupt may require further storage while that allocation is still in use. See Lab 07.

### Compiler, linker and symbol

A compiler translates source into lower-level instructions. A linker arranges the program and connects references. A symbol associates a name with information such as the location of a function. See Labs 16 and 27.

### Firmware, emulator and model

Firmware is software for a device. An emulator can execute a compiled image for a modeled platform. A behavioral model can produce a decision without running that image. See Chapter 5.

<a id="s375"></a>

# Reference    /    Glossary

## Communication and integrity

### Frame, payload and parity

A frame groups transmitted information with the fields needed for interpretation. The payload is the carried data. A parity bit imposes an even or odd count of ones. See Labs 19 and 20.

### Sampling edge and acknowledgment

A sampling edge tells a receiver when to read a value. An acknowledgment indicates a particular protocol event. In Lab 22 the receiver can pull low on the ninth clock. This event alone supplies no sender identity.

### Authentication and authorization

Authentication checks evidence about a claimed source or identity. Authorization decides whether an operation is allowed. A genuine older package can fail the version policy in Lab 36.

### Digest and signature

A digest summarizes bytes. A signature is checked over a message using a public key. The verifier needs a reason to trust the key. See Chapters 14 and 15.

### Nonce, tag and associated data

A nonce is an input to an operation. Use a distinct nonce for every encryption with a given AES-GCM key. An authentication tag is checked with the protected data. Associated data is authenticated while remaining visible in Lab 34.

### Commit and recovery

A commit makes a candidate the durable choice. Recovery determines what to use after an interruption. In Lab 37 a running trial can precede a durable change.

### Atomic operation

For this book, a restart sees either the state before an atomic operation or the complete state after it. The two-slot examples assume an atomic selector change. They do not test an interrupted physical write.

### Error mask and syndrome

An error mask marks changed positions. A syndrome records which checks failed. Interpreting a syndrome as a unique error location needs an explicit limit on the possible errors. See Lab 14.

<a id="s376"></a>

# Reference    /    Glossary

## Measurement and verification

### Trace, sample and sweep

A trace is an ordered set of records. A sample is one observation. A sweep repeats an experiment over settings. The horizontal axis may mean time, input, location or trial. Check its label.

### Mean, variance and standard error

The mean is the arithmetic average. Variance describes squared departures from a center. A standard error estimates how a statistic would vary across repeated samples. Chapter 17 distinguishes the spread of readings from uncertainty in their mean.

### Correlation and pairing

Correlation here describes linear association. Pairing identifies measurements that share a trial or experimental unit. In Lab 44 paired jobs share a disturbance by construction.

### Fault, error and failure

A fault is a specified defect or disturbance. It may produce an incorrect value, an error. A service fails when it violates its required behavior. A fault can remain unobserved under a limited test set. See Lab 48.

### Oracle and counterexample

An oracle supplies an expected result. A counterexample is one allowed input or history that contradicts a claim. Save the complete witness, including its assumptions. See Labs 55 and 58.

### Regression test and coverage

A regression test repeats a named check to detect changes. Coverage reports a fraction of a defined set that was exercised. A passing test can correctly reproduce a demonstration of a defect. See Chapter 24.

### Safety and progress

A safety claim rules out a forbidden event. A progress claim requires a desired event eventually or by a deadline. A deadline can depend on another component's behavior. See Lab 56.

### Evidence and scope

Evidence is the record supporting a decision. Scope names the system, conditions and uses to which that decision applies. Chapter 25 asks you to preserve both when recommending another classroom trial.

<a id="s377"></a>

# Reading guide

## Sources and evidence

### [1] Platform Firmware Resiliency Guidelines

Andrew Regenscheid (2018). NIST SP 800-193 distinguishes protection, detection and recovery for platform firmware.

NIST SP 800-193, §3.1, printed p. 10, PDF p. 18. See also §3.2 and §§4.2–4.4. DOI 10.6028/NIST.SP.800-193

https://csrc.nist.gov/pubs/sp/800/193/final

### [2] Project 1: Boolean Logic

Nand2Tetris (undated). Nand2Tetris project 1 builds Boolean gates using HDL and a hardware simulator.

From Nand to Tetris, Project 1, Objective, Chips, Contract and Resources.

https://www.nand2tetris.org/project01

### [3] The RISC-V Instruction Set Manual, Volume I: Unprivileged Architecture

RISC-V International (2026). The RISC-V RV32I base ISA has 32 integer registers, x0 hardwired to zero and a program counter.

Official release 20260120, RV32I Base Integer Instruction Set v2.1. Programmers' Model for Base Integer ISA, HTML §1.1.1, Table 1. PDF §2.1, p. 23, Table 2.

https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html

### [4] AddressSanitizer

The Clang Team (undated). AddressSanitizer instruments compiled code to detect out-of-bounds memory accesses.

Clang documentation, Introduction, first bullet, and Usage, opening paragraph.

https://clang.llvm.org/docs/AddressSanitizer.html

<a id="s378"></a>

# Reading guide

## Sources and evidence

### [5] Arm System emulator

QEMU Project (undated). QEMU Arm system emulation requires choosing a board model.

QEMU system emulation documentation, master version 11.2.50, Choosing a board model, first two paragraphs.

https://www.qemu.org/docs/master/system/target-arm.html

### [6] Working with machines

Antmicro (updated 24 December 2026). Renode monitor supports loading a platform description and an ELF before starting simulation.

Renode documentation, Loading platforms and Loading binaries. See also Using Renode, Basic interactive workflow, https://renode.readthedocs.io/en/latest/introduction/using.html#basic-interactive-workflow

https://renode.readthedocs.io/en/latest/basic/machines.html

### [7] ELF Object File Format (Version 4.3 draft)

Xinuos, Inc. (2025). ELF section headers distinguish file offsets, addresses and sizes, including NOBITS.

Version 4.3 DRAFT, §§3.2–3.3, sh_addr, sh_offset, sh_size and SHT_NOBITS. Dated cover at https://gabi.xinuos.com/elf.pdf

https://gabi.xinuos.com/elf/03-sheader.html

### [8] I²C-bus specification and user manual

NXP Semiconductors (2021). In a conventional bidirectional I2C transfer, an acknowledgment clock follows each eight-bit byte.

UM10204, Rev. 7.0, 1 October 2021, §§3.1.4–3.1.6, pp. 9–10, Figs. 5–6. Ultra Fast-mode exception in §3.2.6, p. 25.

https://www.nxp.com/docs/en/user-guide/UM10204.pdf

<a id="s379"></a>

# Reading guide

## Sources and evidence

### [9] OpenOCD User's Guide, Chapter 10. TAP Declaration

The OpenOCD Project (2026). OpenOCD describes JTAG test access ports and their instruction register lengths.

OpenOCD User’s Guide, ch. 10, opening and §10.3, jtag newtap, -irlen. PDF p. 82 at https://openocd.org/doc/pdf/openocd.pdf

https://openocd.org/doc/html/TAP-Declaration.html

### [10] Ed25519 signing

The Python Cryptographic Authority and individual contributors (2026). cryptography documents Ed25519 sign, verify and InvalidSignature.

cryptography 51.0.1, Signing & Verification and Key interfaces, Ed25519PrivateKey.sign and Ed25519PublicKey.verify.

https://cryptography.io/en/51.0.1/hazmat/primitives/asymmetric/ed25519/

### [11] e-Handbook of Statistical Methods, §1.3.5.3. Two-Sample t-Test for Equal Means

NIST/SEMATECH (accessed 25 December 2026). For independent samples, the unequal-variance t statistic uses the Welch-Satterthwaite approximation for degrees of freedom.

§1.3.5.3, Definition, Test Statistic and Critical Region. Institutional citation at https://www.itl.nist.gov/div898/handbook/index2.htm DOI 10.18434/M32189

https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm

### [12] Writing Testbenches (cocotb 2.1.0)

cocotb contributors (2026). cocotb uses Python coroutines to drive and monitor HDL signals.

cocotb 2.1.0, Signed and unsigned values, Reading values from signals, Identifying tests, Concurrent and sequential execution.

https://docs.cocotb.org/en/v2.1.0/writing_testbenches.html

<a id="s380"></a>

# Reading guide

## Sources and evidence

### [13] Overview

Wilson Snyder and Verilator contributors (undated). Verilator translates Verilog/SystemVerilog to C++ or SystemC models.

Verilator User’s Guide, Devel 5.055, Overview, opening and steps 1–3.

https://verilator.org/guide/latest/overview.html

### [14] venv — Creation of virtual environments

Python Software Foundation (updated 9 December 2026). Python venv separates project packages from system packages by default.

Python 3.12.16 documentation, Library Reference, opening and Creating virtual environments.

https://docs.python.org/3.12/library/venv.html

### [15] How to parametrize fixtures and test functions

Holger Krekel and the pytest-dev team (undated). pytest parameterization runs a test with multiple argument sets.

pytest documentation, @pytest.mark.parametrize: parametrizing test functions, first test_eval example.

https://docs.pytest.org/en/stable/how-to/parametrize.html

### [16] Computation Structures

Chris Terman (2017). MIT 6.004 Computation Structures includes digital logic and processor design with lab exercises.

MIT OpenCourseWare, 6.004, Spring 2017, Syllabus, opening course description, Learning Objectives and Labs.

https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/syllabus/

<a id="s381"></a>

# Reading guide

## Sources and evidence

### [17] Welcome to Wokwi!

Wokwi (CodeMagic LTD) (undated). Wokwi offers online simulation of microcontrollers and virtual peripherals.

Wokwi Docs, opening, Unique Features, and How much does it cost?

https://docs.wokwi.com/

### [18] Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities

Murugiah Souppaya, Karen Scarfone, Donna Dodson (2022). SSDF PW.7 and PW.8 address the selection and use of source review or analysis and executable testing.

NIST SP 800-218, Table 1, practices PW.7 and PW.8, tasks PW.7.1–PW.7.2 and PW.8.1–PW.8.2, printed pp. 14–15. DOI 10.6028/NIST.SP.800-218

https://csrc.nist.gov/pubs/sp/800/218/final

### [19] The GNU Binary Utilities (GNU Binutils)

Roland H. Pesch, Jeffrey M. Osier (2026). GNU objdump -d decodes sections expected to contain instructions and -h summarizes section headers.

Version 2.47, §4, objdump, entries -d / --disassemble, -D / --disassemble-all and -h / --section-headers. Cover at https://sourceware.org/binutils/docs/binutils.pdf

https://sourceware.org/binutils/docs/binutils/objdump.html

### [20] Edwards-Curve Digital Signature Algorithm (EdDSA)

Simon Josefsson, Ilari Liusvaara (2017). RFC 8032 includes Ed25519 test vectors.

IRTF, RFC 8032, §7.1, Test Vectors for Ed25519, pp. 24–27, especially tests 1 and 2 on p. 24. RFC Editor record at https://www.rfc-editor.org/info/rfc8032/ DOI 10.17487/RFC8032

https://www.rfc-editor.org/rfc/rfc8032.html

<a id="s382"></a>

# Reading guide

## Sources and evidence

### [21] Arm MPS2 and MPS3 boards

QEMU Project (version 9.2.4). The AN385 board model places static random-access memory at address zero.

AN385 board description and low-memory remapping exception. See hw/arm/mps2.c, the AN385 branch in the same release.

https://github.com/qemu/qemu/blob/v9.2.4/docs/system/arm/mps2.rst

### [22] Procedure Call Standard for the Arm Architecture

Arm Limited and its affiliates (2026Q3). For the illustrated single-word function, register r0 holds the first argument and its word result. Branch with link saves a return address.

AAPCS32, §§6.3–6.5, subroutine calls, result return and argument passing.

https://github.com/ARM-software/abi-aa/blob/2026Q3/aapcs32/aapcs32.rst

### [23] Authenticated encryption

The Python Cryptographic Authority and individual contributors (2026). Each AES-GCM encryption under a given key needs a distinct nonce. Verification requires the corresponding associated data and rejects an invalid tag.

cryptography 51.0.1, AESGCM.encrypt and AESGCM.decrypt, nonce warning, associated data and InvalidTag.

https://cryptography.io/en/51.0.1/hazmat/primitives/aead/

### [24] NASA’s Voyager 1 Resumes Sending Engineering Updates to Earth

NASA Jet Propulsion Laboratory (2024). Voyager 1 engineers planned to divide displaced code among several regions. Engineering reports resumed while recovery of science data remained pending.

22 April, release 2024-046. Paragraphs on flight data system memory and the April 20 response.

https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth/

<a id="s383"></a>

# Reading guide

## Sources and evidence

### [25] How to Debug I2C

Kenneth Montgomery and Duy (Bobby) Nguyen (2023). Digital decoding can hide edge timing. The report defines rise time between 30 and 70 percent of the supply and illustrates two different transitions.

Texas Instruments, SCPA063, March. See pp. 5 and 7 to 9, section 3.6 and Figures 3-5 to 3-7.

https://www.ti.com/lit/an/scpa063/scpa063.pdf

### [26] Computer Swap on Curiosity Rover

NASA Jet Propulsion Laboratory (2013). Curiosity sent current status without the stored data. The switch to the backup computer put the rover in safe mode.

28 February, release 2013-078. See the account of the A-side memory problem, communications and the B-side transition.

https://www.jpl.nasa.gov/news/computer-swap-on-curiosity-rover/

### [27] How and why the leap second affected Cloudflare DNS

John Graham-Cumming (2017). A backward clock adjustment allowed negative duration estimates to reach the resolver selection code and cause failures.

Cloudflare Blog, 1 January. See the discussion of time.Now(), smoothing and weighted resolver selection.

https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/

### [28] Schiaparelli landing investigation completed

European Space Agency (2017). Rotation measurements exceeded the instrument range. A faulty orientation estimate combined with radar measurements led to an incorrect altitude estimate.

24 May. See the account of parachute deployment, saturation, attitude estimation and free fall.

https://www.esa.int/articles/schiaparelli-landing-investigation-completed

<a id="s384"></a>

# Reading guide

## Sources and evidence

### [29] Use Verified Boot

Android Open Source Project (2026). Android describes a common policy of keeping a version record in tamper-evident storage and refusing older versions, typically by partition.

Android platform documentation, section on rollback protection. Consulted 25 December 2026.

https://source.android.com/docs/security/features/verifiedboot/verified-boot

<a id="s385"></a>

# Subject index    /    1 of 5

## Absolute error to Controller recovery

<a id="subject-index"></a>

[Absolute error, bit flip](#s263)    251

[Acceptance review](#s330)    318

[Access control, required and accepted writes](#s16)    4

[Acknowledgment, ninth clock](#s127)    115

[Aliasing](#s214)    202

[Arbitration, shared line](#s129)    117

[Atomic commit, two slots](#s179)    167

[Authenticated encryption](#s189)    177

[Authorization, missing service check](#s17)    5

[Binary addition, carry](#s29)    17

[Bit masks, field replacement](#s61)    49

[Bit order, serial character](#s113)    101

[Bounds, last legal byte](#s59)    47

[Buffer capacity](#s160)    148

[Bus contention, active controllers](#s130)    118

[Byte order, two-byte read](#s58)    46

[Cache, last valid reading](#s167)    155

[Channel disagreement](#s281)    269

[Checksum, record residue](#s104)    92

[Clock edges, stored value](#s32)    20

[Clocked input, sample positions](#s124)    112

[Commit, independent vetoes](#s328)    316

[Confidence interval, normal approximation](#s230)    218

[Controller recovery, publish signal](#s269)    257

<a id="s386"></a>

# Subject index    /    2 of 5

## Copy operation to Hamming code

[Copy operation, refusal](#s161)    149

[Correlation, public groups](#s226)    214

[Counters, wrap and saturation](#s35)    23

[Coupling, simulated](#s251)    239

[Coverage, executed inputs](#s316)    304

[Deadline, competing events](#s290)    278

[Decibels, mean square power](#s218)    206

[Digital signature](#s197)    185

[Disassembly, function boundaries](#s152)    140

[Early termination](#s240)    228

[Edges, pickup amplitude](#s252)    240

[Erasure, bit transitions](#s84)    72

[Error detection, paired changes](#s116)    104

[Error masks, parity](#s292)    280

[Executable and Linkable Format (ELF)](#s97)    85

[False alarms](#s232)    220

[Fault exposure, input range](#s266)    254

[Faults, bit significance](#s262)    250

[Filtering, peak duration](#s255)    243

[Findings, disposition](#s331)    319

[Firmware update, trial](#s203)    191

[Flash, programming and erasure](#s83)    71

[Group membership, centered observations](#s227)    215

[Hamming code](#s86)    74

<a id="s387"></a>

# Subject index    /    3 of 5

## Hamming distance to Power interruption

[Hamming distance, digest bytes](#s187)    175

[Hash, comparison of message digests](#s186)    174

[Hexadecimal records](#s103)    91

[Illegal states](#s268)    256

[Instruction execution, ADDI](#s44)    32

[Instruction widths](#s153)    141

[Integer overflow](#s163)    151

[Interrupts, masked arrivals](#s50)    38

[Jitter, paired timings](#s243)    231

[Latency, readiness to observation](#s71)    59

[Liveness, eventual service](#s307)    295

[Majority vote](#s280)    268

[Missing samples](#s166)    154

[Moving average](#s254)    242

[Multiplexer, selected input](#s33)    21

[Operation counts, full scan](#s241)    229

[Overflow, three-bit sum](#s30)    18

[Overlap, timing ranges](#s244)    232

[Page permissions](#s175)    163

[Parity, even](#s115)    103

[Pending bit, merged events](#s51)    39

[Policy comparison, mismatched cases](#s320)    308

[Polling, ready bit](#s70)    58

[Power interruption, settings](#s178)    166

<a id="s388"></a>

# Subject index    /    4 of 5

## Printable bytes to Stack capacity

[Printable bytes, image offsets](#s150)    138

[Publication, forbidden assignment](#s305)    293

[Pulse detector](#s277)    265

[Readiness assumption, third tick](#s308)    296

[Recovery, interrupted update](#s204)    192

[Redundancy, three copies](#s295)    283

[Register writes, preserved fields](#s62)    50

[Regression tests](#s319)    307

[Release criteria](#s327)    315

[Reset interlock](#s304)    292

[Reset vector](#s100)    88

[Reset, service permission](#s19)    7

[Rising edges, request count](#s278)    266

[Rollback policy](#s200)    188

[Sampling, repeated phases](#s74)    62

[Saturation, event counts](#s36)    24

[Scan register](#s140)    128

[Sections, offsets and addresses](#s98)    86

[Serial frames, start and stop](#s112)    100

[Serial Peripheral Interface (SPI)](#s123)    111

[Shift order, outgoing bits](#s141)    129

[Signal-to-noise ratio](#s217)    205

[Sine waves, equal samples](#s215)    203

[Stack capacity, signed margin](#s48)    36

<a id="s389"></a>

# Subject index    /    5 of 5

## Stack frames to Zero register

[Stack frames](#s47)    35

[Stack pointer, initial value](#s101)    89

[Stale grants](#s20)    8

[State transitions, test reset](#s138)    126

[Strings, minimum length](#s149)    137

[Stuck-low faults](#s265)    253

[Success path, omitted case](#s317)    305

[Syndrome, position of an error](#s87)    75

[Test access port (TAP)](#s137)    125

[Thresholds, simulated null trials](#s233)    221

[Timer phase](#s73)    61

[Truncation, byte sum](#s164)    152

[Trust, verification key](#s198)    186

[Two-wire addressing](#s126)    114

[Undetected errors, enumeration](#s293)    281

[Verification, original and changed records](#s190)    178

[Version floor, permitted images](#s201)    189

[Voter, unanimous error](#s296)    284

[Watchdog, heartbeat](#s289)    277

[Wear, maximum cell count](#s90)    78

[Welch statistic](#s229)    217

[Write isolation](#s176)    164

[Write rotation](#s89)    77

[Zero register](#s45)    33

<a id="s390"></a>

# About the Author

### Dr. Ali Al Bataineh

[Associate Professor, Computer Information Science](https://hct.ac.ae/en/programs/computer-information-science/)

Chair, Research Committee, Ras Al Khaimah Campuses (RAKC)

[Higher Colleges of Technology, Ras Al Khaimah, United Arab Emirate](https://hct.ac.ae/en/)

In this textbook, Dr. Ali Al Bataineh uses a temperature logger to connect digital logic, embedded programming and the evaluation of security decisions. The accompanying laboratories allow readers to compare a requirement with a program and its observed behavior.

### Academic correspondence

[aalbataineh@hct.ac.ae](mailto:aalbataineh@hct.ac.ae)

[ORCID 0000-0001-9530-7950](https://orcid.org/0000-0001-9530-7950)

When reporting a correction, please identify the publication date, chapter and laboratory number. For a numerical discrepancy, include the selected setting, the row you inspected and the result you expected.
