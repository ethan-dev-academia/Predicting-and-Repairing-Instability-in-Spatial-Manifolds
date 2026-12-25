# Rethinking PRISM
12/25/2026, 1:05AM
Ethan Yip

## Introduction

There have been a few attempts at PRISM back over the last two months. Post RSI application retrospective, I have a few thoughts that I want to approach as we come to the ICML due date and see if we can get a paper together.

Some of the ideas that I have tried:

- Voronoi partitions to separate activations. These did not necessarily separate computations. We also tried the venn diagram approach with the rubix cube notational permutation states.

- Refusal Geometry (Springer Nature UN Forum), coordinate frames can alter the behaviors without changing the underlying models.

- SAE impose sparsity on a representaiton without really establishing the causual autonomy of the constituent features. This is well... a problem

- TLDR the NeurIPS workshops (HAIC, UN Forum, and early PRISM) show us that reasoning trajectories (check my early page notes pre page 12) can look very different geometrically while showing and implementing functionally equivalent computations. check the ideas that i wrote down about "equivalency" and the recursive loop that would cause when using a functional definition of subgroups. too many problems in that approach would require some sort of asumptinos being made.

I really want to abandon this assumption (really in my RSI essays when I thought it through) that computational structures must not be always recoverable from the distribution within the latent activations alone. 

Instead, I want to check if computational structure can be reverse derived (in a way) recovered form the dynamics of causal influence within the activation layers.

> How is computational internally organized and how does that respond to certain perturbations. What circumstances does it cease to preserve a computation it is implimenting? 

This is how we kind of get to our "stability". How much perterb?

## Deviation from SAE.

When I first proposed PRISM, the core concepts came in 2025 where this was still pretty big in investigation. Though modernly (mostly through my pursuit via Neel Nanda), and GDM's work. moving away as foundations with SAE. But I think manifolds of the latent itself could offer some ideas.

Based on recent lit reviews, I have some reasons why beyond the fact that "neel said so". 

- Featuers can be sometimes excluded or 'oversplit' in the evaluation of SAE features.

- sparse probing found that SAE based methods actually underperform compared to simpler baselines (sometimes). its like Coordinate Geometry paper where we found that linear* worked pretty well without major influence. of course, we had a PNS and different coordinate frame but it was possible. 

- it limits computational equivalence (early problems check page 8-12 on notebook), does not consier/optimize for causal independence or preservation of reasoning observations.

If you reconstruct activation via SAE, it does not always constitute the explan. of the computation. Hmm...

Sparsity should be discovered instead of enforced/put into place.

- Activation Sparsity
- Sematnic Monosemanticity
- Causal Modularity

These should be potentially separate? (idk come back to this). A computational variable could be represented across various different neurons yet remakeably isolated in terms of its causal function right? (for reference, check the issue I had with grouping on Page 5 of my NB).

### BUT! 

I want to not completely get rid of SAEs either. I think there are some cases where it could be interesting. Instead of looking/manufacturing sparse representation of these activations, we should instead try to find the sparse strcutures in the causal behaviors itself.

## Back to Geometry
Math may not be fully right, but just concepting here.

Given two states:
$h_1$ and $h_2$

We might compare them with euclidian distance just by doing some sort of
$$d_euclidean(h_1, h_2) = ||h_1 - h_2||_2$$

Or somethign similar. That logically just makes sense (check distances and maybe do some sort of regional checks or computation?

But lets say we do some experiments or have some ideas

- change the internal representations of some concepts
- modify an intermediate result
- intervene on an attention output
- change what is written to external reasoning traces

We can based on these perterb. and how the computation can respond. Kind of draw this interventional map? (not sure if theres a term for this).

Mathwise, we should use the causual response signature (whatever form using discrete variables). We should also check the quotient space and group them by their consequences not proximity (which is still similar to functional definition we defined last month)

I do wonder?
> Can some abstraction like this even capture the evolving computational organizations of a resoning models and susceptibility to failure?

I can formalize the math later tonight but I have some other ideas worth exploring first.

## Idea Two: Relativity and Lorentzian Manifolds :) 
Not my favorite concept especially on exams, but physics offers some potentially interesting ideas. Credit to Kundana who always thinks of the latent as the space time continuum and her mentorship def shapes how I think in this way.

So I suppose the idea thats interesting here is to treat activations not in isolation but as a singular event within some sort of longer conputational history. 

A transformers right has two axes wihtin computation (layer depth and the token position). Each axis has a different interpreation. Depth we can treat as transformations of these representations during forward passing. then token progression is the other ideas like reusual of information and other things im not considering across generation over time (like token feedback ig) 

based on each intervention we gotta see where the feedback ais and kind of check. each depth against each token position. This geometrically is not that hard to do at all.

An intervention at one event of coruse influences the subsequent events. This suggests an analogy to causually connected regions. Create some sort of causal susceptibility tensor with the origin of perturb. the quentities, and influence? or how its transfered or propagated through the generated reasoning trace.

Math later.

## Metrics and Tangible Outputs when Evaluating Instability
Time for more geometry.Let's say the response signature is locally diffentiable with respect to intervenable neural states. We can do a couple different things to write the definition of the delta state and how it affect. future comp. 

Some way of graphically showing the contours of the displacement (equal causal response). Check the sensitivity to response. Large/Small Perterb. have small/big consequences.

If lets say f(x) function has large eigenvalues in any directions, therefore those directions are sensitive under the coordinate scale. if direct is none or null, then 
theres no detectable change (at least first order) in the response signature we select. They do the same stuff in dynamic systems.

Though this is nothing really new and we already established this in the early Pre-12pg notes. The issues I suppose would be the eigenvalues of the f(x) function still depend on the parameterization of the input (x). 

We need to do some math to sort of invert the linear changes. Actually to be frank i dont know exactly what i need to do here. I know this will not really work though (check notes).

## So what? 

Yes I talked a lot about various different geometries, perturb and definition using some of my old and some new. We should be able to have two types of perturb. semantic and nuisnace

So we need to be stable but keep the premise. If we give a LLM some reasoning problem, lets say its core to the problem (like changing this would change the answer pretty much) tahts like a semantic. Nuisnace is the variation within the reasoning that doesn't really afect the outputcome. Maximise robust reasoning with relavent sensitivity. Excess sensitivity and ignoring changes or worse, tracking irrelevant variations is what needs to be avoided.

But so what?

we have to find the cause of reasoning instability of course. So within PRISM and language models, we have this sort of autodynamical aspect and recursive. its at the end of the day, a feedback system. 

We start with internal state, we generate tokens, feedback to the next internal state etc and we go on and on.

The problem, or where instability could happen would therefore be in those 3 places.

- internal retention issue: some variable or premise gets halu or stops to exert the causal influence

- feedback issue: incorrect intermediate tokens conditions the computations that follow it astray

- the model changes its method to solving a problem or oh computational reognization.

strategy changes might be problematic because in theory it should be ok but it may no longer preserve the tasks computational requirements and in certain cases we want ot sort of steer the output in a way to maintain the similar strategy.


### thats all for tonight

