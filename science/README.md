# Scientific route

How well can an instrument return every copy of an unknown pure qubit after reporting the direction it found? Start with the [assumptions and exact guarantee](model.md).

The instrument selects a direction and filters in order of the number of spins pointing against it. The filter keeps at most D amplitudes. Its shape sets the balance between a precise classical report and coherent recovery. With no reporting constraint, the leading loss is about 1.446 divided by D when D grows much more slowly than the sample size.

## Proof sequence

1. [From channels to short vectors](result.md#from-channels-to-short-vectors)
2. [Why the sorting step works](result.md#why-the-sorting-step-works)
3. [Realizing the bound](result.md#realizing-the-bound)
4. [The price of finite memory](result.md#the-price-of-finite-memory)
5. [Choosing whether to return the sample](late-choice.md) — Apply the whole-block
   bound when the encoder must also support a never-false comparison.

The output test projects the entire block onto the original product state. The receiver has a shared laboratory frame, unrestricted classical memory and no prior entanglement.

[Sources](../references/README.md) · [Numerical checks](../verification/README.md) · [Project overview](../README.md)
