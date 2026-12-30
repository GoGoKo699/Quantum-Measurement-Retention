# Learning route

How well can an instrument return every copy of an unknown pure qubit after reporting the direction it found?

## Start with one source

[John Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 prepublication edition. Read §§2.2.2 and 2.3 for channel representations and measurements, §3.2 for fidelity, Chapter 4 for majorization and §7.1.1 for permutation-invariant vectors.

## Connect it to the experiment

On a two-spin sample, a report defines three symmetric basis states with zero, one or two spins opposite the guess. Write a filter with just the first two entries. The first entry alone records a direction and re-prepares the sample. Keeping the second entry preserves an amplitude that cannot be reconstructed from the guess alone.

The book's root fidelity is squared for the pure-target scores used here. Its Kraus representation becomes a rank bound because the receiver must factor the operation through an actual memory. The new steps are to optimize both scores with a common filter and examine its growing-dimension limit.

Start the [30 milestones](milestones.md) with these ideas in hand. The first ten establish the physical and mathematical inputs. The rest follow the proof and its limits. Each row uses the preceding milestone unless a more specific prerequisite is listed.

[Physical model](../science/model.md) · [Full proof](../science/result.md) · [Overview](../README.md)
