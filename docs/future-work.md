# Proposed research: reversible binding and stability

**Status: literature scoping only. No new simulation results or verified novelty claim.**

Candidate addition: X+Y ⇌ Z, with forward rate kxy and reverse rate ℓz. The corresponding three-variable model would be

$$\dot x=1-(b+1)x+ax^2y-kxy+\ell z,$$
$$\dot y=bx-ax^2y-kxy+\ell z,$$
$$\dot z=kxy-\ell z.$$

Parameterize k=sK, ℓ=s, keeping K fixed. The equilibrium (1,b/a,Kb/a) is independent of s, so one can ask how binding speed changes stability without moving the equilibrium.

Questions: derive a stability boundary; determine whether varying s suppresses or restores oscillations; compare slow/fast binding; investigate additional attractors only if evidence warrants it. More species do not guarantee chaos or greater effective dimension. Fast-binding reduction requires care about stored material and cannot simply assume the original dynamics are recovered.

## Closest literature identified

- Smith & Dalchau (2018), *Model reduction enables Turing instability analysis of large reaction–diffusion models*, §3.1: three-species intermediate Brusselator, with a spatial-pattern focus. https://pmc.ncbi.nlm.nih.gov/articles/PMC5908523/
- Banaji (2020), *Building oscillatory chemical reaction networks by adding reversible reactions*: oscillation inheritance under specified enlargements; existence for suitable rates, not preservation for all rates. https://arxiv.org/abs/1906.09070
- Dolnik et al. (1999), *Frequency Control of an Oscillatory Reaction by Reversible Binding of an Autocatalyst*: binding-based frequency control in a different chemical oscillator. https://doi.org/10.1103/PhysRevLett.82.1582
- Banaji (2023), *Splitting reactions preserves nondegenerate behaviours in chemical reaction networks*. https://arxiv.org/abs/2201.13105
- Banaji & Boros (2023), *The smallest bimolecular mass action reaction networks admitting Andronov-Hopf bifurcation*: classification within a restricted minimal-network class. https://arxiv.org/abs/2207.04971
- Banaji, Boros & Hofbauer (2022), *Adding species to chemical reaction networks: preserving rank preserves nondegenerate behaviours*. https://arxiv.org/abs/2112.06801
- Banaji, Boros & Hofbauer (2025), *The Inheritance of Local Bifurcations in Mass Action Networks*. https://pmc.ncbi.nlm.nih.gov/articles/PMC12085349/

This is a focused preliminary review, not an exhaustive systematic search. The existence of a third species, retained oscillations, or changed frequency alone is not a novelty claim. The exact reactions and rescaled equations must be compared against prior models before claiming an original contribution.
