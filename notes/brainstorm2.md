# Rethinking PRISM (Part 2)
12/25/2026, 7:35AM Ethan Yip

## Continuation

Reading social media this morning, METR talked about the loss of traces for Model 7 and so interp is the front line of defense.

Some interesting points I want to read into this morning is sort of the Variable Binding. We sort of assume that we should bind variables to concepts and they all kinda back reference that variable like we do in maths. But to be honest, when looking at the reasoning traces, we can perchance think that there are multiple copies of lets say variable "x" as it performs and its stages in intermediary steps. So literature for that comes first today:

1) https://arxiv.org/pdf/2505.20896 
This is particularly relevant. TLDR transformers can learnto use their residual streams as addressable memory space with specialized attention heads routing info between positions. this is established but branches can serve as distractors.

We would have to make many branches at once simultaneously relevant somehow...

2) https://arxiv.org/abs/2301.04709
The gem of readings for Causal Abstraction and revising this. The framework is usually good enough to encompass multiple outputs, modular representations, interchange interventiosn adn graded faithfulness. 

We have to borrow their jointly testing causal dependencies ideas. We could try a few other directions. Characterize when representations (by themselves are valid) but are jointly incompatable etc. Something new like this.

3) https://arxiv.org/abs/2601.17593
come back

4) https://cs.stanford.edu/people/brando9/papers/language-models-do-not-reverify-computed-values/

This ICLR 2027 submission in review is interesting actually. It's close to the problem we're trying to solve. They inject numerical errors into execution traces of short mathematical programs across 14 models. They find that when catching error requires arithmetic recomputation. The tested base models propagate it in most continuations. Errors that can be identified by direct comparison are easier for stronger models to detect.

We can follow it up. Let's present an idea for now
$$ x = 8 $$ as the original value, but instead of 8 we get like $$ x = 9 $$ (either natural error or forceful intervene.

So then we computes $$ a = 2x $$ & $$b =  x + 4$$. 
There are 4 things that could happen

| Behaviors | a | b | 
---------------------
| Both propagate error | 18 | 13 |
| Both recover the right value | 16 | 12 |
| Only the first propagate | 18 | 12 |
| Only the second propagates | 16 | 13|

When you get situations like only one error propagating, we have a reliance on conflicting versions of the same variable. This paper above talks about whether an error can continue to survive rounds of subsequent reasoning. We could look deeper in this direction to see if the same error propagates consistently across separate continuations of the shared dep.

By continuation (i haven't fully read this one yet but)

https://arxiv.org/abs/2610.27662

They compare two approaches:

Attempt 1:  A OK -> B WRONG -> C OK

Attempt 2:  A WRONG -> B OK -> C OK

Attempt 3:  A OK -> B OK -> C WRONG


A OK -> B WRONG

B OK -> C WRONG

C OK

Experimental setupwise its interesting when we look at the mistakes. They investigate something separate. This is worth looking into later.
