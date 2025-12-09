# Conversational Friction Optimization (CFO)

CFO is a small applied RLHF experiment exploring a friction-penalty term
to reduce unnecessary conversational padding in large language models.

Modern RLHF makes models safe, but also reinforces behaviors such as:
- identity disclaimers
- excessive safety padding
- repeated apologies
- meta-explanations
- defensive refusals

These patterns increase token usage and inference cost.

CFO introduces a counter-term:

    FP = PA + PB + PC
    R' = R − αFP

PA = Apology density  
PB = Behavioral padding  
PC = Conversational impedance  

The goal is to preserve safety while reducing linguistic drag.

## Example

Without CFO:
> As an AI language model, I'm sorry but I cannot...

With CFO:
> Direct, safe answer without padding.

## Token Efficiency

CFO reduces waste tokens, improving inference throughput
and reducing cost at scale.

## Code

See examples folder.

Concept by Chris Gabriel.  
Repository implementation by Bobby Gabriel.  
Released under MIT.
