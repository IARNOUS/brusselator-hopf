# Proposed research: reversible binding and stability

The next part of the project is still at the literature-review stage. One possibility is to let X and Y bind temporarily into a third species, Z.

For X+Y ⇌ Z, take the binding rate to be kxy and the release rate to be ℓz. This gives

$$\dot x=1-(b+1)x+ax^2y-kxy+\ell z,$$
$$\dot y=bx-ax^2y-kxy+\ell z,$$
$$\dot z=kxy-\ell z.$$

Write k=sK and ℓ=s, with K fixed. The equilibrium (1,b/a,Kb/a) is independent of s, so one can ask how binding speed changes stability without moving the equilibrium.

The first task would be to find the stability boundary and determine whether changing s can suppress or restore oscillations. Comparing slow and fast binding may help explain any transitions. In the fast-binding limit, material held in Z still has to be accounted for when reducing the equations. Adding a species alone does not ensure chaos or even another independent degree of freedom.

## Related papers

- Smith & Dalchau (2018), *Model reduction enables Turing instability analysis of large reaction–diffusion models*, §3.1: three-species intermediate Brusselator, with a spatial-pattern focus. https://pmc.ncbi.nlm.nih.gov/articles/PMC5908523/
- Banaji (2020), *Building oscillatory chemical reaction networks by adding reversible reactions*: oscillation inheritance under specified enlargements; existence for suitable rates, not preservation for all rates. https://arxiv.org/abs/1906.09070
- Dolnik et al. (1999), *Frequency Control of an Oscillatory Reaction by Reversible Binding of an Autocatalyst*: binding-based frequency control in a different chemical oscillator. https://doi.org/10.1103/PhysRevLett.82.1582
- Banaji (2023), *Splitting reactions preserves nondegenerate behaviours in chemical reaction networks*. https://arxiv.org/abs/2201.13105
- Banaji & Boros (2023), *The smallest bimolecular mass action reaction networks admitting Andronov-Hopf bifurcation*: classification within a restricted minimal-network class. https://arxiv.org/abs/2207.04971
- Banaji, Boros & Hofbauer (2022), *Adding species to chemical reaction networks: preserving rank preserves nondegenerate behaviours*. https://arxiv.org/abs/2112.06801
- Banaji, Boros & Hofbauer (2025), *The Inheritance of Local Bifurcations in Mass Action Networks*. https://pmc.ncbi.nlm.nih.gov/articles/PMC12085349/

These papers show that extra species, preserved oscillations, and frequency changes have already been studied. Before treating this model as a new contribution, its reactions and equations need to be compared with earlier models, allowing for changes of variables and parameter scaling. The literature search is still preliminary.
