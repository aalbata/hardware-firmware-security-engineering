# Hardware and Firmware Security Engineering

## [Open the live course website →](https://aalbata.github.io/hardware-firmware-security-engineering/)

[Read the textbook](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html) · [Start Lab 01](https://aalbata.github.io/hardware-firmware-security-engineering/Start%20Here.html#lab-01) · [Visual experiments](https://aalbata.github.io/hardware-firmware-security-engineering/experiments.html) · [Student workbook](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/workbook.html) · [Instructor resources](https://aalbata.github.io/hardware-firmware-security-engineering/instructor/index.html)

[Download the complete offline course (ZIP)](https://github.com/aalbata/hardware-firmware-security-engineering/releases/latest/download/hardware-firmware-security-engineering.zip) · [Verify the download (SHA-256)](https://github.com/aalbata/hardware-firmware-security-engineering/releases/latest/download/hardware-firmware-security-engineering.zip.sha256)

*From Digital Logic to Advanced Embedded Security Through Virtual Laboratories*

**Dr. Ali Al Bataineh**

Associate Professor, [Computer Information Science](https://hct.ac.ae/en/programs/computer-information-science/)

Chair, Research Committee, Ras Al Khaimah Campuses (RAKC)

[Higher Colleges of Technology](https://hct.ac.ae/en/), Ras Al Khaimah, United Arab Emirate

[ORCID 0000-0001-9530-7950](https://orcid.org/0000-0001-9530-7950) · [aalbataineh@hct.ac.ae](mailto:aalbataineh@hct.ac.ae)

A visitor changes the alarm threshold on a temperature logger. The new value is legal. The visitor has no authority to change it. Follow that single decision from a three-bit truth table through compiled firmware, memory, communications, update recovery and a final acceptance review.

[Textbook PDF](textbook/book.pdf) · [Student workbook PDF](textbook/design-workbook.pdf) · [Lab 01 instructions](labs/01.md) · [Installation help](docs/installation.md) · [Instructor guide](instructor/README.md)

[Browser laboratory](https://aalbata.github.io/hardware-firmware-security-engineering/Start%20Here.html) · [EPUB](textbook/book.epub) · [Textbook Markdown](textbook/book.md) · [Reproduction guide](docs/reproduction.md)

The two volumes connect 30 chapters with 90 labs, 60 worksheets and 10 capstone projects. The 1,010 public practice questions include 720 scored responses and 290 written tasks for self-review or instructor feedback.

## Study tools

- [Open the study desk](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html) to plan a session, return to a lab or review missed questions. Save a prediction, capture a pair of runs and export your engineering report. Open the report in a browser to print or save a PDF.
- [Read Volume II](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/volume-two.html) or [download the 65-page PDF](textbook/volume-two.pdf) for Chapters 26–30. Try [Lab 61](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#lab-61) to compare two alarm limits. Run `python studio.py --lab 61 --x 6` to calculate a trace locally.
- [Explore the board](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#board) to follow a simulated reading through memory, a serial frame and an alarm circuit. The board uses simplified teaching instructions. Its timing does not represent a physical device.
- Try the [five interactive instruments](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#instruments) to explore binary addition, serial timing, memory layout, sampling and clocked registers.
- Select text within a paragraph in either volume and choose **Highlight selection** or press Alt + H. Return to it through **Find in book → Passages** in Volume I or **Passages** in Volume II.
- [Browse the case directory](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#cases) to compare six published field records with 19 fictional application scenarios grounded in primary technical sources.
- [Open the teaching resources](https://aalbata.github.io/hardware-firmware-security-engineering/instructor/classroom.html) for the [editable slides](instructor/course-slides.pptx), [Moodle XML](instructor/moodle.xml), [Canvas QTI package](instructor/canvas-qti.zip) and evaluation materials. The slide deck contains 16 weekly sessions and 30 laboratory workshops. The web slides cover the core sessions.

Use the same browser and site for shared progress. Some browsers keep separate storage for each file when opening the ZIP offline. Export individual reports and workbook answers before leaving. Keep your [backup](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#settings) private. Use only your own files when restoring progress. Reading aloud uses the browser's speech service when available.

## Field cases and classroom resources

[Volume I, the 390-page core textbook](textbook/book.pdf) includes [six field cases](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s343), a museum audio guide project and five advanced design tasks. Separate the observations reported by each source from the data supplied for classroom practice. In the [nine visual experiments](https://aalbata.github.io/hardware-firmware-security-engineering/experiments.html), predict a result, change a setting and explain what the model leaves out.

Students can download the [design workbook](textbook/design-workbook.pdf) and [museum worksheets](textbook/museum-worksheets.pdf). Instructors can [browse the weekly plans](https://aalbata.github.io/hardware-firmware-security-engineering/instructor/index.html), [present 80 slides with notes](https://aalbata.github.io/hardware-firmware-security-engineering/instructor/slides.html), or print the [teaching guide](instructor/teaching-guide.pdf) and [museum solutions](instructor/museum-audio-guide.pdf). Extract the [teaching kit](instructor/teaching-kit.zip) and open `index.html` to teach offline. It includes the reader, recorded labs and teaching resources. Use the complete course for Python and simulator work. All answers are public.

## Where to begin

[Contents](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s3) · [Preface](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s5) · [Who this book is for](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s6) · [How to use this book](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s7) · [Book outline](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s8) · [First session](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s9)

The five parts follow a single decision from logic to verification. The opening pages use Roman numerals. Chapter 1 starts on page 1 in the PDF. Each chapter ends with a worked design problem. Each part closes with a review that brings several investigations together. Try these 30 problems before reading the solutions. They are separate from the practice bank. The [lab directory](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s371) lists the 60 core investigations. [Volume II](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/volume-two.html) adds Labs 61–90. The [subject index](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/book.html#s385) links terms to examples and evidence.

## Student workbook

Open the [browser workbook](https://aalbata.github.io/hardware-firmware-security-engineering/textbook/workbook.html) online or open `textbook/workbook.html` in the extracted folder. Choose a chapter problem or a review. Enter your answers, check the linked lab records and compare your reasoning with the worked solution. Use **Save my answers** before closing the tab. Your responses stay on your computer.

Use [Worksheets 31–60](https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#worksheets) for the additional labs. The printable sheets are in [Volume II](textbook/volume-two.pdf).

For handwriting, [download the 32-page workbook](textbook/design-workbook.pdf). Page 2 lists all 30 exercises, their worksheet numbers and their printed textbook pages. For example, try “Which program is smaller?” on workbook page 15. Compare your reasoning with textbook page 144.

## First five minutes

1. [Download the ZIP](https://github.com/aalbata/hardware-firmware-security-engineering/releases/latest/download/hardware-firmware-security-engineering.zip) and extract the entire folder. In Windows File Explorer choose **Extract All**. Open the extracted folder that contains README.md.
2. Open **index.html** for the full course. Select **Start Lab 01** or open **Start Here.html** for Labs 01–60. Keep the webapp folder beside it. The page replays all 480 recorded settings, including the 60 default views, plus the two alternative recovery scenarios. No server, package installation or account is needed.
3. Choose **Field guide** to see the steps. Return to **Experiment**, save a prediction or select **Explore freely**, inspect **Raw observations** and select **Compare x = 7** in Lab 01. At case 3 the unauthorized approval should disappear. Case 7 must still work.
4. Use **Save notes** and **CSV** to keep evidence. The exports identify the lab and setting. The browser can remember progress when local storage is available.

Read the [PDF](textbook/book.pdf) alongside the viewer or open `textbook/book.html` or `textbook/book.epub` locally.

## Install the live laboratory

To recalculate results, install 64-bit Python 3.12, unpack this folder and open a terminal beside lab.py. The first setup downloads Python packages. No physical board, account, GPU or paid software is needed.

The simplest route on Windows is `python start.py`. It creates an isolated environment, installs missing course packages on first use and opens the browser. This path works without PowerShell script permission. For a setup check without opening the browser, use `python start.py --check`.

If local PowerShell scripts are permitted, these two commands perform the same installation and startup separately.

```powershell
.\bootstrap.ps1
.\.venv\Scripts\python.exe lab.py serve --open
```

On Linux, macOS or a Linux terminal in WSL2 use the following equivalent commands.

```sh
sh bootstrap.sh
.venv/bin/python lab.py serve --open
```

If local scripts are restricted, [follow the manual instructions](docs/installation.md). Keep the terminal open while learning. Stop the server with Ctrl+C. No login is needed. Quiz progress and notes remain in this browser.

## What to try first

1. Open [Lab 01](https://aalbata.github.io/hardware-firmware-security-engineering/Start%20Here.html#lab-01). The default rule requires a valid setting and an idle device. Look at case 3 in the trace. The visitor can write.
2. Select Service. The guard mask becomes 7. Compare cases 3 and 7. Only the authorized request should succeed.
3. Open [Lab 37](https://aalbata.github.io/hardware-firmware-security-engineering/Start%20Here.html#lab-37). Stop the update after step five, then step six. Compare a healthy candidate, a damaged file and a failed trial. Each path tells a different story about what happened.
4. Save the traces as CSV and explain exactly which evidence justified changing the active version.

The [first Python example](examples/README.md) reconstructs the two decisions using named columns. Its four output lines can be checked against the offline table.

## Selected results

These are course-model outputs. The full [results file](results/processed/summary.csv) contains one row for each of eight settings per investigation.

| Lab | Setting | Metric | Value |
| --- | ---: | --- | ---: |
| 01 | 3 | Unsafe writes | 1 |
| 01 | 7 | Unsafe writes | 0 |
| 37 | 5 | Restart version | 3 |
| 37 | 6 | Restart version | 4 |
| 54 | 3 | Wrong votes | 2 |
| 60 | 7 | Findings | 3 |

Lab identifies the investigation. Setting is its integer input x, defined in that lab. Metric names the observed quantity. Value is the result in those units. The two wrong votes refer to both possible correct input bits under two inverted channels. The final count is a set of classroom findings, never a rating of a real device.

## Choose a route

- [Student pathways and 16-week plan](docs/pathways.md) connect the first 25 chapters and 60 investigations.
- [Laboratory guide](docs/instruments.md) explains the CLI, instruments, compiled image, simulator commands and tool limitations.
- [Capstone projects](capstone/README.md) include five design briefs, worked solutions and scoring criteria.
- [Course map](docs/traceability.csv) links each objective with its results, lab, questions and test.
- [Reproduction](docs/reproduction.md) covers rebuilding the book, firmware, RTL checks and the package inventory.
- [Reading guide](references/reading.md) and [reference records](references/validation.json) identify the particular claims checked.
- [Teaching comparison](docs/comparison.md) explains the intended audience and scope.

## Reproduce the course

Use the environment's Python. From the extracted directory, run `python scripts/verify.py` to check file integrity and `python lab.py test --all` to test the models. Run `python reproduce.py` in a working copy to regenerate the course using the supplied images. Run `python reproduce.py --book` to include the extended models, both volumes, worksheets and teaching banks. The editable PowerPoint is a supplied teaching asset. Verify the manifest again. The optional `python reproduce.py --full --book` rebuilds the firmware, exercises the external simulators and regenerates the textbook, both workbooks and the site. Follow the [tool setup](docs/installation.md) before using this option. All experiment inputs are included or generated locally.

## Static course site

The [live course website](https://aalbata.github.io/hardware-firmware-security-engineering/) opens the textbook, labs and teaching resources in your browser. For offline use, open `index.html` in the extracted folder. The site uses relative paths and the root .nojekyll file. A GitHub Pages deployment uses the root of the main branch. The browser laboratory plays back recorded controls and requires no server-side Python. To recompute locally, download and extract the entire repository. Open the textbook in its original folder so that its links to the laboratory and home page work.

## Tested environment and scope

The local CPU run on a Dell XPS 17 9730 used Windows 11 Pro, build 26300, an Intel Core i9-13900H, 64 GiB installed memory and 64-bit Python 3.12.16. Windows is the tested host. The portable Unix setup and optional combined Verilator and cocotb route require checks on those hosts. The [test record](docs/verification.md) distinguishes model checks from separate simulator runs. No physical measurements, classroom efficacy study or product assurance claim is implied.

The original course is supplied under the [MIT license](LICENSE). External tools retain their own terms. See [responsible use](SECURITY.md), [contributions](CONTRIBUTING.md) and [citation details](CITATION.cff).
