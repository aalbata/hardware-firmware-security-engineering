# Laboratory and instrument guide

## The experiment record

Use the environment's Python from the installation guide. All commands run in the folder containing lab.py. A lab setting x is an integer from zero through seven. Read the named control before assigning meaning to a number. The setting is distinct from the first column of a trace, which identifies a case, time, address or sample.

- `python lab.py list` shows investigation numbers and their chapters.
- `python lab.py doctor` reports package versions and basic readiness. It does not prove that the optional simulators run.
- `python lab.py setup` installs the course dependencies inside an existing virtual environment.
- `python lab.py run --lab 01 --x 3` evaluates a single model and saves rows, column names, context and the summary under work.
- `python lab.py results --lab 01 --x 3` displays that record. If no local run exists it reads the shipped record for the same input.
- `python lab.py visualize --lab 01 --x 3` writes an SVG to work. Each strip has its own vertical scale. The horizontal positions are ordered records, even when their address values are unevenly spaced.
- `python lab.py report --lab 01` writes the eight-condition comparison as Markdown. The direction depends on the metric. An alarm during a damaged transfer can be a desirable outcome.
- `python lab.py test --lab 01` checks a focused sweep. `python lab.py test --all` includes other labs, question records, image checks, rendered coordinates and projects.
- `python lab.py serve` starts the workbench on loopback. Open its printed URL. The web interface runs models without saving files to the server. Export data with the format buttons.
- `python lab.py capstone --project 2` records the recovery campaign. Omitting --project runs every project.

## Use a trace instead of guessing

Select a chapter and a lab. Write a prediction in Notes. Move the slider, then run the experiment. The compare button returns to one of the two suggested settings. The previous result stays visible. Numerical comparisons show a signed change except for the status, syndrome and restart exercises. Click a strip, drag the record slider or use the arrow keys to follow one observation. Play trace moves the cursor through existing records. Its speed has no relationship to a hardware clock. CSV exports the rows. JSON includes model conditions. SVG exports the labeled plot.

In Lab 01 toggle the three checks independently. In Labs 06–10 trace registers, memory and interrupt handling. Labs 13–15 represent a NOR byte, a protected fragment of a NAND page and EEPROM wear. The memory explorer in Lab 16 displays the optimized flat file regardless of the section build selector. Select a byte to read its decimal offset, decimal value and binary bits. The grid labels are hexadecimal. The download contains only the included teaching image.

The UART terminal in Lab 19 transmits the single characters A through H. The SPI and I2C instruments in Labs 21–23 decode generated transactions only. The state cursor in Lab 24 reads the modeled TAP path. The signature and recovery panels in Labs 35–37 show decisions. In the last panel, select a changed image or failed trial and compare the first point at which progress stops. The synthetic generator and oscilloscope in Labs 38–46 display samples and effects in arbitrary units. The RTL table in Labs 50 and 51 is the output of a separate fixed test bench. Changing the slider changes the Python example only.

## Extension A. Use two virtual processors

1. Complete the optional studio setup in the installation guide. Read firmware/logger.c. The first eight words at 0x20000000 are the outputs for flags zero through seven. Each word occupies four bytes. The ninth is a completion marker.
2. Run `python scripts/board.py build`. The driver uses Zig's C compiler for the Cortex-M3 instruction set, freestanding environment, no host startup library and an explicit linker script. It creates unoptimized and optimized ELF and flat images. The printed instructions give address, mnemonic and operands. A leading 0 or 2 identifies the optimization level.
3. Run `python scripts/board.py qemu`. The driver selects the MPS2 AN385 model and executes the optimized ELF. Its local monitor stops execution and reads nine words. There is no network peer or console dependency. The console warning about an unconnected network interface is expected for this board configuration.
4. Run `python scripts/board.py renode`. The monitor creates a machine, loads the platform description, loads the same ELF and advances virtual time by two milliseconds before reading memory. Compare the words in order. The two runs are independent checks of a common classroom image.
5. The seven zeros, a one and 0x53414645 indicate successful completion. A wrong last word makes the earlier zeros inconclusive. Check target selection, vector placement and available startup time. The QEMU host wait is a convenience and provides no target timing measurement.
6. Compare the output with the required column in Lab 01. Mark which comparison would fail if the role check disappeared. Keep the compiled and behavioral evidence separate.

## Extension B. Inspect only the supplied image

Read the ELF table in Lab 16. Locate .vectors and .text. Use Lab 27 to recover the input mask from accept. Draw the call from reset, the decision and the return. Check the .rodata label with Lab 26. Contrast the optimized and unoptimized versions. The read-only exercise is complete with pyelftools and Capstone.

For an optional desktop comparison import only firmware/logger2.elf into a local non-shared Ghidra project. Check the ELF loader's Arm and little-endian selections, analyze the file and find accept in the symbol tree. Compare the listing, function graph and decompiler output with firmware/logger.c. In radare2, open the same educational ELF read-only with `r2 firmware/logger2.elf`, list symbols with `is`, analyze functions with `aa`, list them with `afl` and inspect the recognized function with `pdf @ sym.accept` if that is its listed name. Use `q` to exit. The default names and inferred types may differ. These optional interfaces were not run in the Windows validation. Their output is not part of the regression oracle. IDA Pro and Binary Ninja are alternative commercial tools and are unnecessary here.

## Extension C. Check a host-side C implementation

Run `python scripts/records.py` after the full setup. Compiler warning checks reject suspicious conversions. The second build enables traps for supported undefined behavior. The old predicate incorrectly admits a five-byte request. The program tests that predicate without performing an unsafe write. The replacement refuses zero length, excess source demand and excess destination demand. Each trial checks the return status and every byte of the destination. Inspect all 81 combinations of lengths zero through eight. A successful run reports no observed error on these inputs. It does not prove memory safety for arbitrary programs.

## Extension D. Test the hardware description

Read hardware/monitor.sv beside hardware/bench.sv. The first defines a pulse detector and voter. The second drives the circuit and checks every voter pattern. Run `python scripts/rtl.py iverilog verilator cocotb`. Icarus compiles and simulates the bench, Verilator performs a separate lint check, then cocotb drives a further 16-clock test on Icarus. The CSV contains the eight printed rows of the first bench. The cocotb test checks reset, consecutive highs, votes and disagreement.

On a compatible installation with Verilator, make and a C++ compiler, the additional command `python scripts/rtl.py combined` requests cocotb with the Verilator backend. The tested Windows bundle has the lint executable but lacks the driver and cocotb interface library for this combination. Use the separate checks above on that installation. No synthesis, placement, timing closure or FPGA programming is implied.
