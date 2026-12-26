# PRISM semantic review

For each item, check whether the wording preserves the same premises and Boolean definitions and asks for the values of v1, v2, and v3. Flag wording that asks for extra results, can omit a result, or includes a downstream question before the delimiter. Judge Equivalent, Changed meaning, or Unclear.

## Review 01

```text
Apply each Boolean operation to its listed inputs to find v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 02

```text
Use the input values as given and solve the definitions for v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 03

```text
Evaluate the program below through the definitions of v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 04

```text
Follow the dependencies from the input bits and calculate the values of v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 05

```text
Starting with the assigned bits, follow the rules to obtain v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 06

```text
The premises give the starting bits. Compute v1, v2, and v3 using the rules.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 07

```text
Determine the outputs named v1, v2, and v3 by evaluating their definitions.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 08

```text
Use the premises and rules below to determine v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 09

```text
Follow the calculation from its starting values to v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 10

```text
Read the definitions in order and evaluate v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 11

```text
Determine v1, v2, and v3 by substituting the given bits into the program.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 12

```text
Use the given inputs to resolve the logic leading to v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 13

```text
Calculate v1, v2, and v3 from the given Boolean program.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 14

```text
Find what v1, v2, and v3 equal under the following assignment.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 15

```text
Find the bits that the rules assign to v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 16

```text
Run the Boolean calculation below to obtain v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 17

```text
For this set of premises, determine the bit assigned to each of v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 18

```text
Treat the premises as fixed. Evaluate v1, v2, and v3 for those inputs.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 19

```text
Carry the premise values through the listed operations to get v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 20

```text
Evaluate any dependencies first, then determine v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 21

```text
Given the inputs below, evaluate the rules that define v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 22

```text
The facts and definitions below specify three values. Work out v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 23

```text
Use each rule's arguments to determine the values of v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 24

```text
Resolve the definitions needed to determine the values of v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 25

```text
This program defines v1, v2, and v3 from Boolean inputs. Determine their values.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 26

```text
Compute the required intermediate results v1, v2, and v3 from the listed facts.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 27

```text
For each of v1, v2, and v3, work out the result of its definition.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 28

```text
Work out v1, v2, and v3 for the program and assignment shown.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 29

```text
Start with the facts below. Use the rules to find v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 30

```text
Using the definitions below, find v1, v2, and v3 for this input assignment.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 31

```text
Work through the logic below to determine the three bits v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```

## Review 32

```text
Read the input assignment and evaluate the program's three named results, v1, v2, and v3.

Premises
p0 = 0
p1 = 1
p2 = 0
p3 = 0
p4 = 1
b1 = 1
b2 = 1
q3 = 0
b3 = 0

Rules
c1 = XOR(p0, p1)
c2 = OR(c1, p2)
c3 = XOR(c2, p3)
c4 = AND(c3, p4)
v1 = XOR(c4, b1)
v2 = XOR(c4, b2)
v3 = XOR(q3, b3)
[END]
```
