# PRISM template review

For each item, check that the prompt asks the reader to determine v1, v2, and v3 using the supplied premises and definitions. The shared prefix should end at [END] and should leave the downstream question and answer open.

Mark Equivalent, Changed meaning, or Unclear. For the last two, quote the wording that caused the issue. The prompt IDs are shuffled and do not identify a reference wording.

## Review 01

```text
Follow the calculation from its starting values to v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 02

```text
The facts and definitions below specify three values. Work out v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 03

```text
Start with the facts below. Use the rules to find v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 04

```text
Read the definitions in order and evaluate v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 05

```text
Treat the premises as fixed. Evaluate v1, v2, and v3 for those inputs.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 06

```text
Use the input values as given and solve the definitions for v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 07

```text
Determine v1, v2, and v3 by substituting the given bits into the program.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 08

```text
Evaluate any dependencies first, then determine v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 09

```text
Work through the logic below to determine the three bits v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 10

```text
Work out v1, v2, and v3 for the program and assignment shown.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 11

```text
Read the input assignment and evaluate the program's three named results, v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 12

```text
This program defines v1, v2, and v3 from Boolean inputs. Determine their values.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 13

```text
Given the inputs below, evaluate the rules that define v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 14

```text
Use each rule's arguments to determine the values of v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 15

```text
Evaluate the program below through the definitions of v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 16

```text
Use the given inputs to resolve the logic leading to v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 17

```text
The premises give the starting bits. Compute v1, v2, and v3 using the rules.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 18

```text
Starting with the assigned bits, follow the rules to obtain v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 19

```text
Find what v1, v2, and v3 equal under the following assignment.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 20

```text
Apply each Boolean operation to its listed inputs to find v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 21

```text
For this set of premises, determine the bit assigned to each of v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 22

```text
Determine the outputs named v1, v2, and v3 by evaluating their definitions.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 23

```text
Calculate v1, v2, and v3 from the given Boolean program.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 24

```text
Using the definitions below, find v1, v2, and v3 for this input assignment.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 25

```text
Compute the required intermediate results v1, v2, and v3 from the listed facts.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 26

```text
Resolve the named values in the program, including v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 27

```text
Use the premises and rules below to determine v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 28

```text
For each of v1, v2, and v3, work out the result of its definition.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 29

```text
Run the Boolean calculation below to obtain v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 30

```text
Find the bits that the rules assign to v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 31

```text
Trace the dependencies from the input bits to v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:

## Review 32

```text
Carry the premise values through the listed operations to get v1, v2, and v3.

Premises
p0 = 1
p1 = 0
p2 = 1
p3 = 1
b1 = 1
b2 = 1
b3 = 1

Rules
c1 = AND(p0, p1)
c2 = AND(c1, p2)
c3 = XOR(c2, p3)
v1 = XOR(c3, b1)
v2 = XOR(c3, b2)
v3 = XOR(c3, b3)
[END]
```

Judgment:
Notes:
