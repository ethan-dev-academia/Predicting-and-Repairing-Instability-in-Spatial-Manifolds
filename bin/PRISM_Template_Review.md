# PRISM template review record

The review checks that each rendering keeps the same premises and Boolean rules, asks for the same three values, and leaves the downstream question until after the delimiter.

| Review | Reviewer | Bank | Verdict |
| --- | --- | --- | --- |
| Existing audit | Independent LLM audit as reported by the project owner. Identity and item-level record unavailable in this checkout. | Original | 32/32 reported equivalent |
| Blind replication | Independent Codex LLM agent `blind_templates`, GPT-6 family, exact variant unavailable | Original shuffled packet | 30 equivalent, 1 changed meaning, 1 unclear |
| Blind check of corrected wording | Independent Codex LLM agent `blind_revised_bank`, GPT-6 family, exact variant unavailable | Revised shuffled packet | 32/32 equivalent |

## Original packet

SHA-256 `a7eeda5061d0bd184a8718ad2be64c43c7e015892fd17b92b851146cd7a881c7`.

- Equivalent: IDs 01–25, 27–30, and 32.
- Changed meaning: ID 26, template index 14. “Resolve the named values … including v1, v2, and v3” could ask for the context values as additional results.
- Unclear: ID 31, template index 8. “Trace the dependencies” could be answered with a dependency description without computing the bits.

The blind reviewer confirmed the premise and rule body was identical across all items, every item ended at the delimiter, and none introduced a downstream question. The two wording judgments differ from the reported first audit. The original bank remains in the notebook for reproduction.

## Revised packet

SHA-256 `0086ab5a6b30ec18d4317286c59ecf7d1a0e20089b79fd77fb5afcf3a3251748`.

- Index 8 now explicitly asks to calculate the values of v1, v2, and v3.
- Index 14 now asks to resolve only the definitions needed to determine those values.
- Equivalent: IDs 01–32. The reviewer found no change to the premises, rules, requested results, or timing of the downstream question.

Neither blind reviewer saw the reference order, prior judgments, notebook, or run evidence. The corrected bank is the bank used for new experiments.
