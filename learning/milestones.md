# Thirty milestones

[Background and notation](README.md) · [Science](../science/README.md)

Read in order. Each target identifies the step that makes the next question possible. The cited sections give the details.

## Physical and mathematical foundations

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M01 | What is a direction?  | Represent a pure qubit by a point on the sphere and compare rays by squared overlap. | Start | [Source](README.md#start-with-one-source) |
| M02 | What does replication preserve? | Show that identical copies lie in the symmetric spin sector. | M01 | [Source](README.md#start-with-one-source) |
| M03 | What do Dicke indices count? | Resolve the sample by the number of spins opposed to a guessed direction. | M02 | [Bridge](README.md#connect-it-to-the-experiment) |
| M04 | Why use a whole-block test? | Contrast a projection on the original product with a marginal test on one survivor. | M03 | [Model](../science/model.md) |
| M05 | What does the report earn? | Translate the angle between the direction and guess into a probability. | M04 | [Model](../science/model.md) |
| M06 | What is free to the instrument? | Separate its classical branch index from the register crossing the storage interval. | M05 | [Model](../science/model.md) |
| M07 | How does a channel split into branches? | Use Kraus operators to retain both outcome probabilities and conditional changes. | M06 | [Source](README.md#start-with-one-source) |
| M08 | Why is rank the constraint? | Factor a branch through the actual memory and bound its number of nonzero singular values. | M07 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M09 | What does a common rotation do? | Average the protocol over orientations to turn the mean guarantee into a uniform one. | M08 | [Model](../science/model.md) |
| M10 | How can spectra be compared? | Relate partial sums of ordered eigenvalues to the largest projector traces. | M09 | [Source](README.md#start-with-one-source) |

## The argument and its consequences

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M11 | Can the output leave the symmetric space? | Replace the orthogonal component and check both payoffs. | M04, M07 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M12 | How much weight has each branch? | Use the integrated product projector to normalize its squared matrix norm. | M11 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M13 | Why use two absolute values? | Apply Cauchy–Schwarz to the input and output singular vectors separately. | M12 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M14 | What is a squared symbol? | Read the diagonal matrix element as a function of orientation and square it before averaging. | M13 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M15 | How does adding a spin help? | Describe the two occupation-weighted creation operators and check trace preservation. | M03, M10 | [Why the sorting step works](../science/result.md#why-the-sorting-step-works) |
| M16 | Where does the partial-sum bound come from? | Find the trace and maximum possible eigenvalue of the pulled-back projection. | M15 | [Why the sorting step works](../science/result.md#why-the-sorting-step-works) |
| M17 | Why does ordering persist? | Show that the adjacent-weight update preserves descending entries and saturates the bound. | M16 | [Why the sorting step works](../science/result.md#why-the-sorting-step-works) |
| M18 | How is the continuum recovered? | Compare spins drawn from a symmetric occupation sector with sampling with replacement. | M17 | [Why the sorting step works](../science/result.md#why-the-sorting-step-works) |
| M19 | What does the ordering prove? | Pass the ordered trace-square inequality to the sphere for the fixed branch spectrum. | M14, M18 | [Why the sorting step works](../science/result.md#why-the-sorting-step-works) |
| M20 | What matrix controls the return? | Integrate the product of two binomial probabilities to obtain each kernel entry. | M19 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M21 | Why align the report and the filter? | Rank the report operator eigenvalues and pair them with the same ordered spectrum. | M20 | [From channels to short vectors](../science/result.md#from-channels-to-short-vectors) |
| M22 | How is equality physical? | Normalize the rotated instrument and embed its short vector into the output sector. | M21 | [Realizing the bound](../science/result.md#realizing-the-bound) |
| M23 | Can a finite record work? | Preserve completeness and score polynomials by a finite convex combination. | M22 | [Realizing the bound](../science/result.md#realizing-the-bound) |
| M24 | How is the report priced? | Vary a diagonal penalty and track the cost of its positive leading eigenvector. | M23 | [Realizing the bound](../science/result.md#realizing-the-bound) |
| M25 | What happens at the endpoints? | Recover the re-preparation limit and the full-memory identity protocol. | M24 | [Model](../science/model.md) |
| M26 | How can the finite answer be checked? | Recalculate the two-spin example from quadrature independently of the factorial expression. | M25 | [Test](../verification/README.md) |
| M27 | Which operator measures roughness? | Compare the leading polynomial coefficients of the stochastic and difference operators. | M26 | [The price of finite memory](../science/result.md#the-price-of-finite-memory) |
| M28 | Why does a Laguerre zero enter? | Impose a zero boundary at the last unused level and derive the tridiagonal recurrence. | M27 | [The price of finite memory](../science/result.md#the-price-of-finite-memory) |
| M29 | Can high oscillations evade the bound? | Smooth with a resolvent and restore a nearby zero boundary with negligible norm loss. | M28 | [The price of finite memory](../science/result.md#the-price-of-finite-memory) |
| M30 | What controls the leading loss? | Combine the two bounds and explain the small-memory regime of the Bessel constant. | M24, M28, M29 | [The price of finite memory](../science/result.md#the-price-of-finite-memory) |

## Applying M19 and M20 after a late choice

In the [two-use experiment](../science/late-choice.md), calculate how the largest
eigenvalue changes on average when a decoder's Kraus outcomes are resolved.
Use the [worked example](README.md#keeping-track-of-the-decoder) to decide
which direction of the inequality can rule out high fidelity.

## Applying the final milestone to [decoding without the direction report](../science/direction-retention.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (Cambridge, 2018) for unitary averaging and the symmetric subspace. Explain why a rank-one report effect constrains the encoder but still leaves a quantum decoding problem. Compare your calculation with the [finite check](../verification/check_direction_retention.py).
