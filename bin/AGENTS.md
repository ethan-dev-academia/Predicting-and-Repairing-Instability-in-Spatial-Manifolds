# Working on the PRISM notebook

This guide applies to the notebooks and code in this directory. Use the review brief in `../notes/SwarmNotes/` for the experiment design and `../notes/brainstorm1.md` and `../notes/brainstorm2.md` for the writing voice.

## Code conventions

- Keep the pilot in the Jupyter notebook. Write cells that run top to bottom in a fresh kernel. Keep checkpoint downloads and model runs behind an explicit switch so the symbolic checks can run on their own.
- Use four spaces and descriptive names like `premises`, `truth_triple`, and `prefix_cache`. Use short names where they match the math or the program, such as `v1` or `layer`. Put settings such as seeds, split sizes, model revisions, and numerical tolerances where they are easy to find.
- Use plain functions and data structures by default. Pull a repeated operation into a helper if the name makes the calling code easier to read. Keep model-specific details in the reader.
- Keep the generator and symbolic solver independent. Assign splits by graph family before making assignments or renderings. Put semantic changes in the graph or premises and wording changes in the templates.
- Preserve the model and tokenizer revisions, answer IDs, tie rule, and tolerances for a given run. If any of these change, say what changed and record which results use the new settings.
- Give each query its own copy of the prefix cache. For an edit, hook the input to the chosen block at the last delimiter token and replay that token so its later keys and values reflect the edit. Use the same token IDs for the fork and the full forward reference.
- Record what actually ran. Give the checkpoint, sample size, edit layers, device, and precision when reporting cache checks. Keep a small architecture check distinct from a run with the actual checkpoint.

## Writing style

- Write notebook prose like a research notebook. Start from the concrete setup, then say what we want to find out and why the check answers that question. First person is fine when it reads naturally. For example: “I want to see if the same prefix gives us the same answer when we ask the questions in a different order.”
- Use the words already in the project: graph, premise, delimiter, fork, edit, and cache. Introduce notation where it helps connect the code to the notes. Keep headings short and specific, such as “What do we rerun after an edit?”
- In code comments, explain the reason for a line when the reason is easy to miss. “Copy the cache here because the model appends to it” is useful. A comment that repeats the assignment adds clutter.
- Keep uncertainty where it belongs. Say what the pilot passed, what is still open, and what would need more evidence. Use plain phrasing and clean spelling. Skip generic introductions, inflated claims, and boilerplate comments.
