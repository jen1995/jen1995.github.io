# The quantum road — act three of the blog

Goal: a **minimal but rigorous** path to four solved problems — particle in
a well, tunneling, harmonic oscillator, hydrogen orbitals — without
building the full axiomatic apparatus. Deep basic principles, with proofs;
companion notebooks with interactive visualizations wherever a concept can
be *played with*.

Primary sources:
- Eugenia's notes: ~/Desktop/smth/notion_exports/quantum_calculations
  ("Математические основы" §1–13 + "Кубит, сфера Блоха") — the backbone;
  built on the Quantum Sense series (https://youtu.be/3nvbBEzfmE8)
- Susskind & Friedman, *QM: The Theoretical Minimum* (local PDF) — the
  Stern–Gerlach measurement story, spin, ch. 1–4
- Susskind & Hrabovsky, *The Theoretical Minimum* (classical) + Bolotin et
  al., *Теоретическая механика* — the Lagrangian/Hamiltonian interlude
- Panov, linear algebra lectures (higeom.math.msu.su) — proofs for the
  finite-dimensional theorems
- ipetr0v's draft "From Kronecker Delta to Dirac Delta" (PR #2,
  drafts/dirac_delta/) — the continuous-basis bridge
- Fermi, *Лекции по квантовой механике* (Chicago 1954 notes; Russian
  edition at https://publ.lib.ru/ARCHIVES/F/FERMI_Enriko_(fizik)/_Fermi_E..html
  — recommended by Eugenia's dad): the physicist's-eye counterpart to our
  route. Three roles: (1) the optical–mechanical analogy as a SECOND
  bridge to the Schrödinger equation in QM-5 (section or big cut);
  (2) cross-check and tricks for the four problem posts; (3) Fermi-style
  order-of-magnitude estimates via uncertainty for asides/notebooks.
  Terse, assumes classical mechanics — a seasoning, not a first textbook.

Standing assets from the Fourier road (reuse, don't rebuild): the delta
built honestly in Part 1; Fourier pair machinery from Four Shades; the
time–frequency trade-off from Part 3. The blog's Onward already promised:
position–momentum is a Fourier pair, uncertainty is Δf·Δt in a lab coat —
these are the payoff bridges of this act.

Rigor policy (inherited from the Fourier road): main flow honest, classical
fine print flagged and pointed to; the genuinely hard functional analysis
(unbounded operators, continuous spectra, rigged Hilbert spaces) gets
*named* in details-cuts with references, not rebuilt. Physicist junctures
declared in each post's intro.

---

## QM-1. The apparatus and the arrow (measurement first)

Experiment before mathematics — the house move (Part 1 started from sound).
The Stern–Gerlach story from Susskind ch. 1 + the qubit notes: a black-box
apparatus with an orientation arrow; only ±1 ever appears; repeating
confirms; flipping negates; turning by θ gives ±1 at random with mean
cos θ. The apparatus *prepares* rather than *reveals*; measurement is not
reading off a preexisting vector. Ends with the wishlist: discrete
outcomes, probabilities, a state object that measurement disturbs — and
the observation that classical (value ↔ state) bookkeeping dies here.
No formulas beyond ⟨m,n⟩ = cos θ. Figures: apparatus strips (frames like
the wagon-wheel strips). Notebook: **nb-spin-lab** — simulated apparatus
the reader can rotate and fire, statistics converging to cos²(θ/2).

## QM-2. States are vectors (the language, part I)

Her notes §1–3, 5: why linear spaces (outcome objects M_A, superposition
with weights), kets, inner product axioms, orthonormal bases, norm/length,
Hilbert space (completeness as the reason infinite superpositions stay
states — details-cut: separability, Гильберт–Шмидт pointer), bras as
functionals, Riesz theorem (her careful "бра = сопряжённая строка только в
ортонормированном базисе" remark deserves its own cut), resolution of
identity Σ|i⟩⟨i| = I. Proofs: finite-dim Riesz (Panov), completeness
examples (ℂⁿ, L²). Notebook: **nb-state-space** — 2D complex vectors,
change of basis, inner products as overlaps.

## QM-2½. From Kronecker delta to Dirac delta (ipetr0v's post — PR #2)

The guest/joint post slots HERE: it answers the open questions of notes §4
(what is the continuous basis |x⟩, why ⟨x|y⟩ = δ(x−y), why the 1/√dx
normalization) by the continuum limit of the Kronecker delta, with the
weak-convergence reading of sifting. Cross-links both ways: Fourier Part 1
built the same delta as a limit of averaging bumps (analysis route); this
post builds it as a limit of orthonormality (linear-algebra route) — two
roads to one object, map-style. Review + house figures + publication
protocol as usual. Depends only on QM-2 (inner products, bases).

## QM-3. Observables and the Born rule (the language, part II)

Notes §6–8: observables as operators, eigenvalues = outcomes (postulate,
stated honestly as the codification of QM-1's experiments), eigenstates,
degeneracy; the Born-rule *derivation* from basis-invariance of
probability (her §7 — the differential-equation argument is a gem and
becomes the post's centerpiece), expectation values ⟨ψ|Ê|ψ⟩; Hermitian
operators: E = Σ E_i|E_i⟩⟨E_i|, self-adjointness ⇔ real spectrum +
orthonormal eigenbasis (finite-dim proof via Panov; Hilbert–Schmidt named
in a cut). Notebook: **nb-born** — measure a qubit state many times,
histogram → |c_i|², rotate the basis and watch probabilities change while
the state doesn't.

## QM-4. The qubit and the Bloch sphere (everything, applied)

The smallest quantum system carries every concept from QM-1..3 at once —
and takes the three pairs u/d, l/r, i/o from post 51, where deriving
|i⟩, |o⟩ forces imaginary amplitudes. Explains the sign choice of |i⟩. global phase does not matter →
two real parameters → the Bloch sphere with θ/2 (why HALF the angle — the
sphere-vs-Hilbert-space geometry, her "Замечание" about orthogonal-in-ℂ² =
antipodal-on-sphere); the spin operator along an arbitrary axis n·σ and
its eigenstates, computed from the matrix (promised in post 51); apparatus
at angle θ ⇒ P(+1) = cos²(θ/2), closing the loop to QM-1's cos θ average. Geometric emphasis: what the device's
*position in space* selects — the measurement basis. Notebook:
**nb-bloch** — interactive sphere: drag the state, drag the apparatus
axis, fire measurements, see the collapse jump.

## QM-5. Dynamics: from unitarity to Schrödinger (and the Fourier payoff)

The longest post; notes §9–13 + the classical interlude.
1. Unitary operators: preserve probabilities (§10).
2. Classical interlude (Bolotin + Susskind classical + §11): Lagrangian,
   stationary action, Euler–Lagrange ⇒ Newton; the generator table
   (∂L/∂x = dp/dt, ∂L/∂t = −dE/dt) — as a details-heavy but self-contained
   section, only what the generator story needs.
2½. Fermi's second bridge (cut or section): the optical–mechanical
   analogy — geometrical optics : wave optics = classical mechanics :
   quantum mechanics; eikonal → de Broglie → the same Schrödinger
   equation from the wave side. Two roads, one equation — map-style.
3. Evolution operator U(t): three physical requirements ⇒ unitarity
   (her §12 proof), Taylor step ⇒ i d/dt|ψ⟩ = Ĥ|ψ⟩, the generator
   argument for Ĥ = energy, ħ for dimensions — flagged honestly as the
   act's physicist juncture (her own "натягивание совы" note becomes the
   post's honesty cut).
(Post 51 derives x̂ as multiplication by x from the spectral decomposition,
   taking the integral form by analogy; the dynamics post can start from it.)
   (Promised in post 51's table: name, in a cut, unbounded operators with
   dense domains and the difference between symmetric and self-adjoint.)
4. Translation operator ⇒ momentum operator p̂ = −iħ d/dx (§13),
   Schrödinger in the coordinate basis.
5. **The Fourier payoff**: ⟨x|p⟩ = plane wave ⇒ the momentum wavefunction
   is the Fourier transform of the position one — the bridge promised in
   Three Names' Onward, now proved. Fills the notes' open question "почему
   |p⟩ — собственный вектор p̂".
6. Commutator [x̂,p̂] = iħ (computed!), common-eigenbasis theorem (§9
   proof), generalized uncertainty σ_A σ_B ≥ |⟨[A,B]⟩/2i| — WITH the
   Cauchy–Schwarz proof (gap in the notes: stated there without proof),
   Heisenberg as corollary; side-by-side with Part 3's Δf·Δt.
   Notebook: **nb-wavepackets** — ψ(x) with phase-as-color, its Fourier
   twin ψ̃(p), squeeze one and watch the other spread (the uncertainty
   trade-off, interactive; reuses the Fourier road's machinery).

## Status (2026-11-15): a spin-off before dynamics, for her club talk

- Post 51 published 2026-11-03. Post 52 (measurement) is a draft she has
  not read yet.
- Her decision: three posts as a SPIN-OFF, not a change of the road's
  order; to be woven in more smoothly later. Published early with a
  [DRAFT] disclaimer is fine (no regular readership to upset).
  1. QM-4 the qubit and the Bloch sphere (as planned; n·σ, θ/2, the sign
     choice of |i⟩).
     DRAFT written 2026-11-17: content/quantum/the-qubit-and-the-bloch-sphere
     (weight 53). n·σ is derived, not assumed: experiment three (average
     m·n) + "every state is prepared along some axis" (Susskind's
     spin-polarization principle) + the polarization lemma. Also: the
     Pauli matrices as 180° turns of the sphere; the sign of |i⟩ via
     (a·σ)(b·σ) = a·b + i(a×b)·σ (handedness; fixed by rotations, owed to
     the dynamics post). Six figures, generator gen_qubit.py in scratchpad.
  2. Uncertainty for observables, on the spin: commutator, Robertson
     ΔA ΔB ≥ ½|⟨[A,B]⟩| with the Cauchy–Schwarz proof, variance from post
     51; [σ_x, σ_y] = 2iσ_z ⇒ Δσ_x Δσ_y ≥ |⟨σ_z⟩|, equality in |u⟩; the
     first post's "a new axis erases the old answer". x–p stays in QM-5
     after p̂ (her call), this post is its teaser.
  3. Two qubits and entanglement: tensor product (new), product vs
     entangled states, measuring one qubit = the degenerate measurement of
     post 52, Bell/CHSH with n·σ from post 1; optionally unitary gates
     (CNOT makes entanglement) and the density matrix (the reduced state;
     promised since Heisenberg's Table). Schrödinger's cat as the closing
     section: an entangled atom+cat state; the cat alone is a mixture, not
     a superposition (post 50's "superposition is not a mixture");
     decoherence as the bridge to quantum computing.
     Also (2026-11-17): a parity measurement of two qubits ("are they
     equal?") as the degenerate case of post 52 at work. The outcome +1
     belongs to the subspace spanned by |00⟩, |11⟩; by the Lüders rule
     ½(|00⟩+|01⟩+|10⟩+|11⟩) becomes (|00⟩+|11⟩)/√2: a measurement that
     creates entanglement. The same idea underlies syndrome measurements
     in quantum error correction (and it is the Lüders rule, not von
     Neumann's mixture, that makes them work). If experiments are cited
     (parity measurements on superconducting qubits), find and verify the
     papers first. Verify the 1935
     history (EPR; Schrödinger's cat paper and "Verschränkung") against
     sources before writing it.
- Order of dependence: 3 needs 1 (n·σ) and 52 (measurement); 2 is
  independent. Weights to assign when the posts exist (52 is taken).

## Status (2026-11-01): measurement is its own post again; eigenfunctions post added

- `observables-are-hermitian-operators` (weight 51) ends with
  "## Beyond the spin": "Degeneracy and the continuous spectrum"
  (kept as the teaser + the finite/infinite table) and "The recipe,
  and the qubit as its first case" (theorem ⇒ method: find the
  eigenbasis first; σ_z and σ_x from the definite states by spectral
  decomposition, pauli_from_bases.png; then the reverse: eigenbasis of
  σ_x from its matrix returns |r⟩, |l⟩). No measurement here.
- `what-a-measurement-does` (weight 52) is a post again: applying ≠
  measuring (operator_machine.png), the Measurement box, projection
  (measurement_projection.png), the three experiments. Short post.
- NEW post before the problems (after QM-5 dynamics, before the box;
  weight to be assigned): **"Finding the eigenfunctions"** — how step 2
  of the recipe is done when the state space is L²: no characteristic
  polynomial; the eigenvalue equation is a differential equation;
  boundary conditions select the spectrum; normalization (discrete vs
  delta); degenerate and continuous cases with the examples; the
  promise in post 51's recipe subsection points here. The teaser
  "Degeneracy and the continuous spectrum" in post 51 stays as is.
- Then QM-4 qubit (weight 53).
- Later on 2026-11-01: the derivation of |i⟩, |o⟩ and sigma_y moved from
  QM-4 into post 51, recipe subsection, right after σ_x (anchor #sigma-y,
  figure y_phase.png). States Are Vectors and Heisenberg's Table now link
  there. QM-4 keeps the Bloch sphere, θ/2, cos²(θ/2), n·σ, and owes the
  explanation of the sign choice: |i⟩ = (1, i)/√2 makes x, y, z right-handed.
- Post 51 promises that the qubit post shows: the spin along an arbitrary
  direction is n·σ = n_x σ_x + n_y σ_y + n_z σ_z, and its definite states
  are computed from that matrix (no separate experiment for each axis).

## Status (2026-10-28): measurement folded into post 51; post 52 dissolved

- `observables-are-hermitian-operators` (weight 51) now ends with
  "## What a measurement does" (applying ≠ measuring with
  operator_machine.png; the Measurement box, projection,
  measurement_projection.png, the three experiments) and pays
  wishlist item 4. Figures added today: road_map, spectral_decomposition,
  two_roads, variance_spin, spectra_kinds, conjugate_transpose,
  hermitian_matrix. Table "what carries over to infinite dimensions".
- `what-a-measurement-does` is dissolved into
  drafts/quantum/what-a-measurement-does/: "Two of the three Pauli
  matrices" (+ pauli_from_bases.png) → opening of QM-4; "The Born rule
  on a line" (+ born_density.png) → particle-in-a-box post.
- Next post after 51 is QM-4, the qubit (weight 52).

## Status (2026-10-27): QM-3 is now three posts

- `heisenbergs-table` (weight 50, "Heisenberg's Table: Where the
  Matrices Come From"): averages → Heisenberg's table → table/operator
  → diagonal assumption (normal matrices) → outcomes → weights are
  probabilities (LL argument, polarization, interference) → Born rule
  → spin: σ_z, average, interference, mixture vs superposition,
  two-slit experiment. Ends at interference.
- `observables-are-hermitian-operators` (weight 51, "Observables Are
  Hermitian Operators"): diagonal basis = eigenbasis, spectral
  decomposition → real outcomes ⇒ Hermitian; "and back" (polarization
  → spectral theorem); the worry about non-Hermitian tables → definite
  states ⇔ eigenvectors (variance) → degeneracy, continuous spectrum,
  Hilbert–Schmidt → Shankar's recipe and the bridge to the problems.
- `what-a-measurement-does` (weight 52): unchanged content; references
  updated to "the last two posts".
- Promised in post 1's mixture paragraph: the density matrix "in a
  later post" — slot it into QM-4 (qubit) or a short post after it.
- Promised in post 1's two-slit paragraph: "the road returns to the
  two slits with exact formulas when it has the Schrödinger
  equation" — in QM-5 (or the free-particle/tunneling post), redo
  Feynman III ch. 1 §1 with his eq. (1.7), the free-particle
  amplitude e^{ipr/ħ}/r (wavenumber p/ħ), and compute the fringes
  explicitly; notebook candidate.

## Status (2026-10-25, evening): Born rule derived once

- The Born rule has ONE derivation now, in `heisenbergs-table`: the
  average computed in the diagonal basis, the three conditions on the
  weights, bilinearity (Landau–Lifshitz §2 postulate; our reasons:
  phase invariance, basis independence, additivity over exclusive
  outcomes; what it denies: additivity in the state = interference),
  the three-step argument ⇒ |c_i|². Dimension 2 keeps bilinearity as an
  assumption (Gleason needs ≥ 3).
- The basis-independence derivation (Quantum Sense video 8, f(c) = c²)
  is parked in `drafts/quantum/born_basis_independence.md` with its
  figure in `drafts/quantum/figures/`.
- The variance converse (definite states ⇔ eigenvectors) moved into
  post 1, section "Definite states are eigenvectors".
- Post 2 renamed: folder `what-a-measurement-does`, title "What a
  Measurement Does" (weight 51): Born rule on a line → operators at
  work (applying ≠ measuring; σ_z, σ_x) → measurement, completed.

## Status (2026-10-25, QM-3 split and reordered)

- QM-3 is two drafts: `heisenbergs-table` (weight 50) and
  `the-born-rule-earned` (weight 51).
- Post 1's second half now runs: assume an orthonormal basis in which
  the table is diagonal (cut: not free — Jordan block, normal ⇔
  orthonormally diagonalizable, Panov Thm 4.7.3) → average =
  Σλ|c|² → weights are probabilities via the yes/no question (Dirac
  §§11–12; the Born rule moved here from post 2) → diagonal basis =
  eigenbasis, spectral decomposition → real outcomes ⇒ Hermitian
  (adjoint of the spectral decomposition) → "and back": real averages
  ⇒ Hermitian (polarization, cut) ⇒ spectral theorem → definite states
  are eigenvectors (easy direction) → degeneracy/continuous → Shankar
  §4.2 recipe and the bridge to the problem posts.
- Post 2 keeps the basis-independence derivation (now its only one),
  the continuous menu, the variance converse, applying ≠ measuring,
  σ_z/σ_x, measurement.
- Uncertainty principle stays in QM-5 item 6 (candidate for its own
  short post if QM-5 grows too long).

## Status (2026-10-18)

- QM-1 *The Apparatus and the Arrow* (weight 47) and QM-2 *States Are
  Vectors* (48) published 2026-09-06; QM-2½ *From Kronecker Delta to Dirac
  Delta* (49, with Ivan Petrov) published 2026-10-18 with the companion
  notebook `notebooks/kronecker_to_dirac.ipynb`. Transformers/VAE moved to
  weights 80/90; next quantum posts take 50, 51, …
- Material cut from the delta post and kept for later posts is in
  `drafts/quantum/delta_post_cuts.md` (Born-rule/density remark, separability
  remark, the very-large-box section).
- QM-3 drafted 2026-10-18, rewritten along the averages-first road and on
  2026-10-25 split in two: content/quantum/heisenbergs-table/ (weight 50,
  'Heisenberg's Table: Where the Matrices Come From' — up to the diagonalized
  average) and content/quantum/the-born-rule-earned/ (weight 51 — Born rule two
  ways, definite states, σ_z/σ_x, measurement). Original single-post plan: operators from the spin, the three conditions,
  the Born rule from basis independence (her §7), expectation values,
  Hermitian operators, σ_z and σ_x from the experiments (σ_y waits for the
  i/o states in QM-4), measurement as projection. Under review.

## QM-6. Particle in a box (problem #1)

Stationary Schrödinger equation (separation of time), infinite well:
boundary conditions ⇒ sin(nπx/L) eigenmodes, E_n ∝ n² — and the
eigenbasis is literally the Fourier sine basis: Part 1's series returns as
the energy representation. Superpositions, time evolution as rotating
phases, revivals. Notebook: **nb-box** — eigenmodes, |ψ|² animations,
measurement collapse simulation.

The Born rule on a line goes here (text and born_density.png parked in
drafts/quantum/what-a-measurement-does/). Remark for it, from the
2026-11-17 discussion: write the probability as a measure on the set of
outcomes, μ_ψ(B) = ⟨ψ|P̂_B|ψ⟩ = ∫_B |ψ(x)|² dx. On a line a single point
has probability zero, so only sets of outcomes make sense; in the
discrete case P̂_B = Σ_{λ_i ∈ B} P̂_i and nothing new happens, which is
why post 52 does not need this language. For position, P̂_B multiplies
ψ(x) by the indicator 1_B(x) (link the cell states of the delta post).
The family P̂_B is the projection-valued measure of von Neumann's
spectral theorem (post 51's table names the theorem). The same remark
answers "what is the state after a position measurement": |x⟩ is not
normalizable, so a real measurement of position has finite resolution,
and the state becomes P̂_B ψ / ‖P̂_B ψ‖, the definition of post 52 with
an interval in place of a point. Also say plainly that the distribution
lives on the outcomes, depends on both the state and the observable, and
that |ψ(x)|² is the density only for position.

## QM-7. Tunneling (problem #2)

Finite well as the warm-up (bound states, transcendental equation), then
the barrier: piecewise solutions, matching, transmission/reflection
coefficients, the evanescent exponential inside the wall. Real-world
hooks: alpha decay, STM. Notebook: **nb-tunnel** — a wave packet hitting
a barrier (split-step Fourier integrator — the FFT earns its keep in the
quantum world!), T(E) curves.

## QM-8. Harmonic oscillator (problem #3)

The algebraic solution: ladder operators from [x̂,p̂] alone (the
commutator machinery of QM-5 pays off), spectrum ħω(n+½), Hermite
functions as the coordinate faces, ground state saturating the
uncertainty bound. Coherent states as the classical limit. Notebook:
**nb-oscillator** — Hermite gallery, coherent state wobbling like a
classical pendulum.

## QM-9. Hydrogen (problem #4, the finale)

The heaviest new machinery (not in the notes): 3D Schrödinger, central
potential, separation in spherical coordinates, angular momentum
operators and their algebra, spherical harmonics (derived at the depth of
the oscillator's ladder treatment — L±), the radial equation, E_n ∝ −1/n²
— closing the circle to QM-1's discrete hydrogen lines from notes §1.
Orbitals as |ψ|² geometry. Notebook: **nb-hydrogen** — spherical-harmonic
gallery, orbital cross-sections and isosurfaces.

---

## Thread: spectra — discrete, continuous, mixed (added 2026-09-06)

Eugenia's find while reviewing QM-2: the hydrogen energy spectrum is
*mixed* — countably many bound levels E_n ∝ −1/n² crowding toward the
ionization threshold, and a continuous spectrum above it (ionized
electron). These are exactly the point/continuous spectra of
self-adjoint operators from functional analysis, and the four problem
posts form a natural taxonomy: box = purely discrete, tunneling =
purely continuous, hydrogen = both. Not a separate post — a thread with
one home:

- **QM-3 (observables)**: when stating "eigenvalues = outcomes", name
  the word *spectrum* and say honestly that in infinite dimensions it
  need not be pure point; cut with a pointer to the spectral theorem for
  self-adjoint operators (discrete vs continuous spectrum).
- **QM-2½ / QM-5**: position and momentum as the first operators with
  purely continuous spectrum — the "eigenvectors" |x⟩, |p⟩ are not
  normalizable, live outside the Hilbert space, and are normalized to a
  delta, ⟨x|y⟩ = δ(x−y) (rigged Hilbert space *named*, not built).
- **QM-7 (tunneling) — the thread's home**: unbound (scattering) states
  as the physics of the continuous spectrum; plane waves vs wave packets;
  why T(E) is a function of a continuous variable while the box had a
  discrete list.
- **QM-9 (hydrogen) — the payoff**: one operator, both kinds of spectrum;
  the ionization threshold as the boundary; bound orbitals vs scattering
  states. Closes the circle to QM-2's "countably many outcomes" example.

## Notes from Eugenia's dad (consultation 2026-10-11), mapped to the road

Source: a physicist's view of "any QM problem". Where each remark lands:

- **Scope.** All problems split into one-particle (barrier, levels, wells —
  "the domain of QM proper") and many-particle (beyond it). Our four
  problems are all one-particle; say so in QM-6's intro. Many-body / QFT
  stays deferred (his pointers: A. Zee, *QFT in a Nutshell* — has problems
  and solutions; Peskin & Schroeder, *Introduction to QFT* — "with a
  teacher").
- **QM-2½ (the box) — written, then cut from the delta post on 2026-10-18;
  text kept in drafts/quantum/delta_post_cuts.md.** "Physicists always mean
  a discretized Hilbert space": a very large box quantizes momentum
  (k_n = 2πn/L), box-normalized plane waves are Kronecker-orthonormal, and
  L → ∞ gives Σ_n → (L/2π)∫dk and ⟨k|k′⟩ = δ(k−k′) — our grid construction
  with position ↔ momentum swapped (box ↔ grid, 2π/L ↔ Δx, 1/√L ↔ 1/√Δx).
  New home: QM-3 or QM-5, next to eigenbases of operators — it answers why
  practice talks in boxes and discrete momenta rather than in deltas.
- **QM-3 (observables).** Kets are chosen by solving the one-particle problem:
  the eigenbasis of the Hamiltonian; observables are averages ⟨ψ|A|ψ⟩; a
  concrete representation = bra times ket, ⟨p|1⟩ "take the first function
  in the p-representation". History pointers for references: Dirac's
  *Principles* and Pauli's lectures (how the operator table arose).
- **QM-5 (dynamics).** His "scheme for mathematicians": start from the
  transformation operator (translation, rotation, time shift) → its
  infinitesimal version (Taylor around the identity) → the generator → the
  Lie algebra of the symmetry group; momentum is conserved only with
  translation symmetry, angular momentum with rotational, energy with time
  translation. This IS the generator section of QM-5 (§11 of the notes) —
  present it as "the three symmetries from which all operators of QM are
  built". Exercise idea (for nb-tunnel / QM-7): rewrite the barrier problem
  in the p-representation, p²/2m, then in the energy basis — practice
  changing bases without clinging to any one.
- **QM-6 (box).** Physical framing: quantization comes from boundary
  conditions (zero at the walls = infinite potential). A qubit in hardware
  is "a large potential well for electrons"; a crystal is a 3D well
  (silicon, germanium — flat inside, barrier at the boundary); a quantum
  dot = a 3D well ("circular harmonics"); hydrogen is a Coulomb potential,
  NOT a well. Mesoscopics as a cut: once the well is smaller than microns
  the shape of the boundary matters (graphene edges: armchair vs zigzag);
  larger — it does not. Box quantization of momentum for a cm-sized
  imaginary cube → discrete momenta → momentum representation as the
  infinite-box limit (ties back to the box text in delta_post_cuts.md).
- **QM-7 (tunneling).** Slowly varying potential → locally constant → piece
  together box solutions: the WKB idea, as a cut.
- **Contraction mapping (Banach fixed-point) theorem** — his general
  remark: "a very important theorem of functional analysis, important in
  practice", not tied to one place. Natural landings on our road: QM-5, a
  cut on *why* time evolution exists and is unique — Picard iteration for
  i d/dt|ψ⟩ = H|ψ⟩ is a contraction on a short time interval, and its limit
  is the exponential U(t) = e^{−iHt}; QM-7, the Born series for scattering
  as a fixed-point iteration (Lippmann–Schwinger). Also the honest reason
  iterative numerical solvers in the notebooks converge.
- **QM-9 (hydrogen).** Rotations → angular momentum as the generator →
  SO(3), Casimir operator L² — his route to spherical harmonics; aligns
  with the plan to derive them at the depth of the oscillator's ladder.
- **General.** "The physicist's criterion is the experiment, not whether the
  mathematics converges" (his aside on SR paradoxes) — a candidate sentence
  for a rigor-policy cut. Textbooks he recommends (all two-volume, Russian
  editions exist): von Neumann, *Mathematical Foundations of QM* (Nauka
  1964; English 1955 on archive.org); Richtmyer, *Principles of Advanced
  Mathematical Physics* (Mir 1982/84); Messiah, *Quantum Mechanics* (Nauka
  1978/79); also Kato, *Perturbation Theory for Linear Operators* (Mir 1972)
  for the spectral-theory side; Mackey, *Mathematical Foundations of QM*
  (1963, free on archive.org) — compact axiomatics, good for QM-3.

## Deferred (not on the minimal path)

- Tensor products & entanglement (notes §14, multi-qubit) — act four
  material (quantum computing proper: gates, Deutsch, Grover, Shor, QFT —
  the rest of the notes are waiting).
- Spin-orbit coupling, identical particles, perturbation theory.
- Deep functional analysis of unbounded operators / rigged Hilbert spaces
  — named in cuts, never rebuilt.

## Practical notes

- New conda env `quantum-blog` for the notebooks (numpy/scipy/matplotlib,
  house palette; ipywidgets for interactivity where it helps).
- Weights: continue the ladder after Three Names (45) — QM posts at
  47, 48, ... or renumber by decades; decide at first publication.
- ipetr0v's PR #2 reviewed jointly, published in the QM-2½ slot with the
  usual protocol.
