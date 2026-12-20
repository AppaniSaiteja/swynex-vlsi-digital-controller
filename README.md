# SWYNEX VLSI Internship — Task 01: Specify Logic

## Objective
Specify the fictional digital controller using the supplied synthetic practice data. Deliver a truth table, clock/reset assumptions, validation evidence and a reproducible workflow.

## Dataset fields
`case_id` is a synthetic text identifier. `reset`, `enable`, `input_a`, `input_b`, and `expected_output` are fictional binary practice values (0 or 1). The source files specify no physical units.

## Logic inferred from the 16 practice records
Only reset=0, enable=1, input_a=1 and input_b=1 produces expected_output=1.
Boolean equation: `Y_next = NOT(reset) AND enable AND input_a AND input_b`.
See `truth-table.csv` for all 16 combinations.

## Clock and reset assumptions
The CSV has no clock field and does not define reset polarity/timing. For the RTL example, assumptions are explicitly made:
1. External clock; inputs sampled on rising edge.
2. Active-high synchronous reset.
3. Reset has priority and forces registered output low.
4. Otherwise, output captures `enable AND input_a AND input_b` on each rising edge.
5. Clock frequency, setup/hold constraints and asynchronous reset behavior are unspecified.

The truth table describes the output value captured at the active clock edge.

## Files and reproduction
- `digital_controller.v`: synthesizable Verilog RTL.
- `tb_digital_controller.v`: simulation testbench.
- `validate.py`: CSV validation script.
- `working-output.csv`: observed outputs for the 16 supplied practice rows.
- `truth-table.csv`: complete truth table.
- `validation-results.csv`: three acceptance tests.
- Original CSV inputs are retained unchanged.

Run data validation:
`python3 validate.py practice-data.csv working-output-reproduced.csv`

If Icarus Verilog is installed, run HDL simulation:
`iverilog -g2012 -o sim digital_controller.v tb_digital_controller.v`
`vvp sim`

## Validation
V01 normal active case: expected 1, observed 1, PASS.
V02 missing `input_b`: rejected as `INVALID_MISSING_INPUT`; no default substitution.
V03 `input_a=2`: rejected as `INVALID_NON_BINARY_INPUT`.
All 16 supplied practice records match the supplied expected outputs. The validation log is data-level evidence, not a claim that an HDL simulator was run.

## Original-to-output workflow
Preserve source CSVs; read the data dictionary; document the binary assumption; infer the rule from practice data; generate the truth table and working output separately; run normal, missing-input and invalid-domain checks; retain evidence and report.

## Limitations
This is an inferred specification for fictional practice data, not a verified product design. Clock frequency and detailed timing constraints were not supplied. Missing and non-binary inputs are rejected rather than silently changed.
