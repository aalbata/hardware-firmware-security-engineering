# Five engineering projects

Work in the project root. Each project has a design brief, a negative control and a decision that another group must be able to reproduce. After setup use the virtual environment interpreter wherever a command says python. Use the indicated command to execute the reference implementation in projects.py. It writes a JSON report in work/. Compare the report with the numbered JSON file in this directory. To check the five saved outputs against the implementations, run `python -m pytest -q tests/test_models.py -k projects`. This selects the five end-to-end checks.

Keep the inputs, expected outcomes and observed outcomes in separate columns in your report. Include the device boundary, a diagram of the affected path, the evidence file, the decision, a proposed change and a retest. A group may divide implementation tasks but each student should be able to defend the conclusion.

## 1. Assess the virtual logger

Begin with labs 01, 16, 20, 28 and 31. Draw the request path through the frame decoder, permission decision, copy routine and settings page. Establish whether one ordinary visitor can make a change. Check whether a damaged serial character can arrive without an alarm. Then inspect the optimized firmware and determine how many bytes belong to its code section. Keep the image evidence separate from the behavioral models.

Run `python lab.py capstone --project 1`. Each triple gives the laboratory number, the setting and the reported result. Reproduce each triple with the run command before writing the conclusion.

### Worked decision

The visitor in case three changes the threshold when the role check is missing. Mask seven removes that disagreement and preserves service. With two changed data bits the parity alarm remains quiet. This is a missed error, even though the output is zero. A request for five bytes exceeds capacity by one. Requiring the data page alone leaves no page-permission disagreement. The optimized .text section starts at address 8 and ends before 116, so its length is 108 bytes. The three corrective actions address distinct paths. None can replace the other two.

For 20 marks, award 4 for the architecture map, 4 for reproducible firmware evidence, 4 for the parity counterexample, 4 for a no-partial-write test and 4 for prioritizing a repair with a retest.

## 2. Survive an interrupted update

Use labs 32 and 35–37. Design two slots. Maintain version three as the confirmed copy, build a version-four candidate and sign the big-endian version and image together. Draw the states before and after each durable action. Test all eight interruption points under a healthy image, a modified image and an unsuccessful trial. Separately check eligibility with a wrong verification key and a correctly signed old version. These cases stop before the cut campaign.

Run `python lab.py capstone --project 2`. In auth_and_policy each pair gives signature validity followed by eligibility. In cut_good_changed_unhealthy the first column is the interruption point. The other three columns identify the restart version under the named conditions.

### Worked decision

The authentic candidate passes both checks. A changed payload and a wrong key each fail verification. A signed version below the minimum passes verification but remains ineligible. During the write keep the active slot unchanged. A complete candidate at step three still needs verification. A successful check at four permits a trial at five. Only a healthy trial permits the atomic switch at six. At every earlier cut and in both failure campaigns the restart uses three. The 24 cases rely on a reliable commit operation. A device engineer would need to test interrupted metadata writes separately.

For 20 marks, award 4 each for defining signed bytes, key and version negative tests, all cut points, trial failure handling and the remaining persistence assumption.

## 3. Evaluate a synthetic group effect

Use labs 38–42. Treat an alternating public label as a group assignment. Generate 64 readings with independent Gaussian noise. Compare offsets of six quarters, two quarters and zero. Use the same disturbances when changing the offset to isolate the modeled effect. Before opening the output, specify the sign of the expected difference and an alarm rule of absolute t greater than three. Count alarms separately in the 80 null records. Explain why the three conditions are paired comparisons.

Run `python lab.py capstone --project 3`. Each row contains the setting, Pearson coefficient, Welch statistic and approximate interval for the difference. Retain the arbitrary amplitude units of that interval. Use the named null count as a numerator and 80 as its denominator.

### Worked decision

The group-one mean moves toward the group-zero mean as the added offset falls. Each group retains the same noise spread because adding a constant does not change variance. The largest shift crosses the chosen screening threshold. The smaller shift and the zero condition do not. Report the interval beside each estimate. A lack of alarms in a small null campaign gives limited information about a rare event. This is a public sensor exercise. No result measures a physical device or the security of a cryptographic implementation.

For 20 marks, award 4 each for the generator, controlled pairing, statistic reconstruction, uncertainty and separation of null alarms from detection power.

## 4. Build a fault-resilient controller

Use labs 49–54. Start from hardware/monitor.sv. Compare one direct channel with the supplied majority of three and its separate disagreement output. Predict the eight vote and alarm outputs before opening hardware/simulation.csv. Simulate the RTL when available with `python scripts/rtl.py iverilog verilator cocotb`. Check pulse history separately. Select the invalid state in the separate controller model and verify that it suppresses publication and restarts acquisition.

Run `python lab.py capstone --project 4`. The first array describes a three-bit fault mask, whether a single direct channel is wrong, whether a majority is wrong and whether disagreement is visible. The second trace describes recovery. This project consumes the separate RTL table for all eight voter inputs. The sequential recovery controller remains a behavioral model.

### Worked decision

For the three single-channel masks the majority is right and the alarm is active. The direct channel fails for the one mask affecting its own line. For the three double-channel masks the majority is wrong and the alarm remains active. All three inverted channels produce a wrong unanimous answer. Among the seven equally weighted nonzero masks the alarm detects six. Voting alone gives no reduction in the count of failures under that uniform distribution. Its advantage is concentrated in isolated faults. Preserve the alarm and specify a safe maintenance response.

For 20 marks, award 4 each for the RTL prediction, simulation agreement, correct denominators, reset behavior and common-cause limitation.

## 5. Chair an acceptance review

Use the four component reports and labs 57–60. Assign one reviewer the firmware evidence and one the sensor evidence. Ask a third to reproduce the digital checks. A single student can do these as separate passes. If the board tools are available, run `python scripts/board.py qemu renode` and attach both mailbox dumps. Record the image checksum so the reader can identify the exact build. Separate saved emulator observations from any new execution.

Run `python lab.py capstone --project 5`. The components array contains the first four solutions. The release_gate array counts eligible versions under the eight incident masks. The findings array counts flagged classroom checks. The two arrays use different masks. Use the corresponding lab definitions.

### Worked decision

The no-incident update condition admits versions three through seven. Any modeled veto prevents commitment. In the assessment exercise, mask seven combines a missing role check, a public sensor difference and wrong majority decisions. Remove one problem at a time and preserve the remaining failures. For a further classroom trial require a passing repaired policy, an intact verified image, a documented restart decision, explicit reporting of synthetic effects and a plan for common-channel faults. A different decision about real equipment requires physical and operational evidence.

For 20 marks, award 4 each for the evidence manifest, reproducible integration, distinction between the two masks, prioritized disposition and a clearly scoped retest.
