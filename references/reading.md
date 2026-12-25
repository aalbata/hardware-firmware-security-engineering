# Reading guide

Each entry identifies a statement and where to check it. Course measurements and calculated examples have separate evidence in the laboratory records.

## 1. Platform Firmware Resiliency Guidelines

Andrew Regenscheid, 2018. [Read the source](https://csrc.nist.gov/pubs/sp/800/193/final).

NIST SP 800-193 distinguishes protection, detection and recovery for platform firmware. NIST SP 800-193, §3.1, printed p. 10, PDF p. 18. See also §3.2 and §§4.2–4.4.

Chapter 1, Chapter 6, Chapter 13, Chapter 15, Chapter 25.

DOI 10.6028/NIST.SP.800-193

## 2. Project 1: Boolean Logic

Nand2Tetris, undated. [Read the source](https://www.nand2tetris.org/project01).

Nand2Tetris project 1 builds Boolean gates using HDL and a hardware simulator. From Nand to Tetris, Project 1, Objective, Chips, Contract and Resources.

Chapter 2, Chapter 23, Course comparison, Book outline.

## 3. The RISC-V Instruction Set Manual, Volume I: Unprivileged Architecture

RISC-V International, 2026. [Read the source](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html).

The RISC-V RV32I base ISA has 32 integer registers, x0 hardwired to zero and a program counter. Official release 20260120, RV32I Base Integer Instruction Set v2.1. Programmers' Model for Base Integer ISA, HTML §1.1.1, Table 1. PDF §2.1, p. 23, Table 2.

Chapter 3.

## 4. AddressSanitizer

The Clang Team, undated. [Read the source](https://clang.llvm.org/docs/AddressSanitizer.html).

AddressSanitizer instruments compiled code to detect out-of-bounds memory accesses. Clang documentation, Introduction, first bullet, and Usage, opening paragraph.

Chapter 12.

## 5. Arm System emulator

QEMU Project, undated. [Read the source](https://www.qemu.org/docs/master/system/target-arm.html).

QEMU Arm system emulation requires choosing a board model. QEMU system emulation documentation, master version 11.2.50, Choosing a board model, first two paragraphs.

Chapter 5, Chapter 24, Course comparison.

## 6. Working with machines

Antmicro, updated 24 December 2026. [Read the source](https://renode.readthedocs.io/en/latest/basic/machines.html).

Renode monitor supports loading a platform description and an ELF before starting simulation. Renode documentation, Loading platforms and Loading binaries. See also Using Renode, Basic interactive workflow, https://renode.readthedocs.io/en/latest/introduction/using.html#basic-interactive-workflow

Chapter 5, Course comparison.

## 7. ELF Object File Format (Version 4.3 draft)

Xinuos, Inc., 2025. [Read the source](https://gabi.xinuos.com/elf/03-sheader.html).

ELF section headers distinguish file offsets, addresses and sizes, including NOBITS. Version 4.3 DRAFT, §§3.2–3.3, sh_addr, sh_offset, sh_size and SHT_NOBITS. Dated cover at https://gabi.xinuos.com/elf.pdf

Chapter 7, Chapter 11.

## 8. I²C-bus specification and user manual

NXP Semiconductors, 2021. [Read the source](https://www.nxp.com/docs/en/user-guide/UM10204.pdf).

In a conventional bidirectional I2C transfer, an acknowledgment clock follows each eight-bit byte. UM10204, Rev. 7.0, 1 October 2021, §§3.1.4–3.1.6, pp. 9–10, Figs. 5–6. Ultra Fast-mode exception in §3.2.6, p. 25.

Chapter 8, Chapter 9.

## 9. OpenOCD User's Guide, Chapter 10. TAP Declaration

The OpenOCD Project, 2026. [Read the source](https://openocd.org/doc/html/TAP-Declaration.html).

OpenOCD describes JTAG test access ports and their instruction register lengths. OpenOCD User’s Guide, ch. 10, opening and §10.3, jtag newtap, -irlen. PDF p. 82 at https://openocd.org/doc/pdf/openocd.pdf

Chapter 10.

## 10. Ed25519 signing

The Python Cryptographic Authority and individual contributors, 2026. [Read the source](https://cryptography.io/en/51.0.1/hazmat/primitives/asymmetric/ed25519/).

cryptography documents Ed25519 sign, verify and InvalidSignature. cryptography 51.0.1, Signing & Verification and Key interfaces, Ed25519PrivateKey.sign and Ed25519PublicKey.verify.

Chapter 14, Chapter 15.

## 11. e-Handbook of Statistical Methods, §1.3.5.3. Two-Sample t-Test for Equal Means

NIST/SEMATECH, accessed 25 December 2026. [Read the source](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm).

For independent samples, the unequal-variance t statistic uses the Welch-Satterthwaite approximation for degrees of freedom. §1.3.5.3, Definition, Test Statistic and Critical Region. Institutional citation at https://www.itl.nist.gov/div898/handbook/index2.htm

Chapter 16, Chapter 17, Chapter 18, Chapter 19, Course comparison.

DOI 10.18434/M32189

## 12. Writing Testbenches (cocotb 2.1.0)

cocotb contributors, 2026. [Read the source](https://docs.cocotb.org/en/v2.1.0/writing_testbenches.html).

cocotb uses Python coroutines to drive and monitor HDL signals. cocotb 2.1.0, Signed and unsigned values, Reading values from signals, Identifying tests, Concurrent and sequential execution.

Chapter 20, Chapter 21, Chapter 22, Chapter 24.

## 13. Overview

Wilson Snyder and Verilator contributors, undated. [Read the source](https://verilator.org/guide/latest/overview.html).

Verilator translates Verilog/SystemVerilog to C++ or SystemC models. Verilator User’s Guide, Devel 5.055, Overview, opening and steps 1–3.

Chapter 21, Chapter 23.

## 14. venv — Creation of virtual environments

Python Software Foundation, updated 9 December 2026. [Read the source](https://docs.python.org/3.12/library/venv.html).

Python venv separates project packages from system packages by default. Python 3.12.16 documentation, Library Reference, opening and Creating virtual environments.

First session.

## 15. How to parametrize fixtures and test functions

Holger Krekel and the pytest-dev team, undated. [Read the source](https://docs.pytest.org/en/stable/how-to/parametrize.html).

pytest parameterization runs a test with multiple argument sets. pytest documentation, @pytest.mark.parametrize: parametrizing test functions, first test_eval example.

Chapter 24.

## 16. Computation Structures

Chris Terman, 2017. [Read the source](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/syllabus/).

MIT 6.004 Computation Structures includes digital logic and processor design with lab exercises. MIT OpenCourseWare, 6.004, Spring 2017, Syllabus, opening course description, Learning Objectives and Labs.

Book outline, Course comparison.

## 17. Welcome to Wokwi!

Wokwi (CodeMagic LTD), undated. [Read the source](https://docs.wokwi.com/).

Wokwi offers online simulation of microcontrollers and virtual peripherals. Wokwi Docs, opening, Unique Features, and How much does it cost?

Book outline, Course comparison.

## 18. Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities

Murugiah Souppaya, Karen Scarfone, Donna Dodson, 2022. [Read the source](https://csrc.nist.gov/pubs/sp/800/218/final).

SSDF PW.7 and PW.8 address the selection and use of source review or analysis and executable testing. NIST SP 800-218, Table 1, practices PW.7 and PW.8, tasks PW.7.1–PW.7.2 and PW.8.1–PW.8.2, printed pp. 14–15.

Chapter 12, Chapter 13, Chapter 24, Chapter 25.

DOI 10.6028/NIST.SP.800-218

## 19. The GNU Binary Utilities (GNU Binutils)

Roland H. Pesch, Jeffrey M. Osier, 2026. [Read the source](https://sourceware.org/binutils/docs/binutils/objdump.html).

GNU objdump -d decodes sections expected to contain instructions and -h summarizes section headers. Version 2.47, §4, objdump, entries -d / --disassemble, -D / --disassemble-all and -h / --section-headers. Cover at https://sourceware.org/binutils/docs/binutils.pdf

Chapter 4, Chapter 7, Chapter 11.

## 20. Edwards-Curve Digital Signature Algorithm (EdDSA)

Simon Josefsson, Ilari Liusvaara, 2017. [Read the source](https://www.rfc-editor.org/rfc/rfc8032.html).

RFC 8032 includes Ed25519 test vectors. IRTF, RFC 8032, §7.1, Test Vectors for Ed25519, pp. 24–27, especially tests 1 and 2 on p. 24. RFC Editor record at https://www.rfc-editor.org/info/rfc8032/

Chapter 14, Chapter 15.

DOI 10.17487/RFC8032

## 21. Arm MPS2 and MPS3 boards

QEMU Project, version 9.2.4. [Read the source](https://github.com/qemu/qemu/blob/v9.2.4/docs/system/arm/mps2.rst).

The AN385 board model places static random-access memory at address zero. AN385 board description and low-memory remapping exception. See hw/arm/mps2.c, the AN385 branch in the same release.

Chapter 3, Chapter 5, Lab 16.

## 22. Procedure Call Standard for the Arm Architecture

Arm Limited and its affiliates, 2026Q3. [Read the source](https://github.com/ARM-software/abi-aa/blob/2026Q3/aapcs32/aapcs32.rst).

For the illustrated single-word function, register r0 holds the first argument and its word result. Branch with link saves a return address. AAPCS32, §§6.3–6.5, subroutine calls, result return and argument passing.

Chapter 4.

## 23. Authenticated encryption

The Python Cryptographic Authority and individual contributors, 2026. [Read the source](https://cryptography.io/en/51.0.1/hazmat/primitives/aead/).

Each AES-GCM encryption under a given key needs a distinct nonce. Verification requires the corresponding associated data and rejects an invalid tag. cryptography 51.0.1, AESGCM.encrypt and AESGCM.decrypt, nonce warning, associated data and InvalidTag.

Chapter 14.

## 24. NASA’s Voyager 1 Resumes Sending Engineering Updates to Earth

NASA Jet Propulsion Laboratory, 2024. [Read the source](https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth/).

Voyager 1 engineers planned to divide displaced code among several regions. Engineering reports resumed while recovery of science data remained pending. 22 April, release 2024-046. Paragraphs on flight data system memory and the April 20 response.

Field case 1.

## 25. How to Debug I2C

Kenneth Montgomery and Duy (Bobby) Nguyen, 2023. [Read the source](https://www.ti.com/lit/an/scpa063/scpa063.pdf).

Digital decoding can hide edge timing. The report defines rise time between 30 and 70 percent of the supply and illustrates two different transitions. Texas Instruments, SCPA063, March. See pp. 5 and 7 to 9, section 3.6 and Figures 3-5 to 3-7.

Field case 2.

## 26. Computer Swap on Curiosity Rover

NASA Jet Propulsion Laboratory, 2013. [Read the source](https://www.jpl.nasa.gov/news/computer-swap-on-curiosity-rover/).

Curiosity sent current status without the stored data. The switch to the backup computer put the rover in safe mode. 28 February, release 2013-078. See the account of the A-side memory problem, communications and the B-side transition.

Field case 3.

## 27. How and why the leap second affected Cloudflare DNS

John Graham-Cumming, 2017. [Read the source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/).

A backward clock adjustment allowed negative duration estimates to reach the resolver selection code and cause failures. Cloudflare Blog, 1 January. See the discussion of time.Now(), smoothing and weighted resolver selection.

Field case 4.

## 28. Schiaparelli landing investigation completed

European Space Agency, 2017. [Read the source](https://www.esa.int/articles/schiaparelli-landing-investigation-completed).

Rotation measurements exceeded the instrument range. A faulty orientation estimate combined with radar measurements led to an incorrect altitude estimate. 24 May. See the account of parachute deployment, saturation, attitude estimation and free fall.

Field case 5.

## 29. Use Verified Boot

Android Open Source Project, 2026. [Read the source](https://source.android.com/docs/security/features/verifiedboot/verified-boot).

Android describes a common policy of keeping a version record in tamper-evident storage and refusing older versions, typically by partition. Android platform documentation, section on rollback protection. Consulted 25 December 2026.

Field case 6.
