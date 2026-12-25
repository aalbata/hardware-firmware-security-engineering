# Verification scope

The course was exercised locally on a Windows 11 Pro x64 system with Python 3.12.16. The recorded configurations are in results/environment.json.

- The regression suite covers 60 modeled investigations and 480 parameter settings. Its tests include the five project checks, known refusals, input boundaries, startup states, record checksums, SVG coordinates, question keys and a separate restart campaign.
- The two Cortex-M3 emulator runs used the same compiled ELF and returned the same nine mailbox words. The image digest and words appear in results/emulators.json. Only the mailbox program was emulated. The sensor, storage, bus and recovery activities are separate models.
- The HDL checks include Icarus simulation across eight channel patterns, a 16-clock cocotb sequence using Icarus and Verilator lint. The optional combined path could not start on the Windows bundle. The Verilator driver and matching cocotb interface are absent. The RTL observations are in hardware/simulation.csv. No FPGA board was involved.
- The separate host C check exercised 81 pairs of source availability and requested length, with warnings treated as errors and undefined-behavior traps enabled.
- Local Edge tests used a static project subdirectory, an offline folder and the Python server. In each mode they checked all 480 standard views, 16 alternative restart views and all 530 question prompts with feedback. They compared the tables with records, inspected the cursor and exercised completion state, exports and narrow viewports. This was not a full accessibility or user study.
- The textbook also contains 25 design problems and five reviews across chapters. These worked examples are separate from the scored bank. Their checks cover selected numerical results, assumptions and example decisions, including the timing, section layout, interval and finite enumeration exercises.
- The bank has 300 automatically scored numerical and trace exercises, 60 diagnostic choices with worked reasons and 170 written tasks. The numerical and trace keys are compared with the relevant records. Diagnostic keys are checked against the authored solutions. The 170 written responses were matched to the lesson solutions. A teacher must assess the reasoning. Question difficulty, time allowances and instructional effectiveness have not been empirically calibrated.
- The 23 reading records and their particular claims received two independent checks. The reports distinguish source evidence from classroom assumptions. The bibliography is selective. It does not establish an exhaustive review of hardware security literature.
- The four book formats derive from common content. Print text was checked against the chapter and investigation records. The EPUB container and its XML were parsed. Individual reading systems, screen readers and all page sizes have not been tested.
- The Windows path was tested locally. Linux, WSL2, macOS, optional Ghidra and radare2 interfaces, and the combined Verilator test runner remain unverified. The simulator examples do not establish physical security or timing.

Use this edition for supervised evaluation before adopting assessments for credit.
