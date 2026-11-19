---
title: "The Qubit and the Bloch Sphere"
date: 2026-11-17
draft: true
tags: ["quantum", "math"]
summary: "Every state of a spin is a point on a sphere, and the point is the direction along which the state answers +1 with certainty. Counting the parameters of a state gives two angles; the averages of the three Pauli matrices are the coordinates of the point; the spin along any axis is n·σ, derived from the first post's cosine; the probability of +1 is cos²(Θ/2), because the sphere doubles the angles of the state space; and each Pauli matrix, applied to a state, turns the sphere by 180°."
math: true
weight: 53
---

By now the spin of the first post has a full mathematical description:
its states are unit vectors of $\mathbb C^2$
([*States Are Vectors*](/quantum/states-are-vectors/)), its measurable
quantities are Hermitian operators, the three Pauli matrices among them
([*Observables Are Hermitian Operators*](/quantum/observables-are-hermitian-operators/#sigma-y)),
and a measurement projects a state onto a definite state
([*What a Measurement Does*](/quantum/what-a-measurement-does/)). One
item of the
[first post's wishlist](/quantum/the-apparatus-and-the-arrow/#the-wishlist)
is still open, item 5: *geometry must enter*. The apparatus has an arrow
that points in ordinary space, and the one number the experiments gave
us is about the angle between two such arrows. In
[experiment three](/quantum/the-apparatus-and-the-arrow/#experiment-three-turning-the-arrow)
a spin prepared along one direction and measured with the apparatus
turned by an angle $\Theta$ from it shows $\sigma = +1$ or
$\sigma = -1$ in the window, at random, and the average of these
readings is $\langle \sigma \rangle = \cos\Theta$. The states, on the
other hand, live in $\mathbb C^2$. This
post builds the dictionary between the two: every state of the spin is a
point on an ordinary sphere, and the point is the direction of an
arrow.

A system whose states form a two-dimensional complex space is called a
**qubit**. The spin is one; a photon's polarization and an atom with two
relevant levels are others. The counting of parameters and the sphere
below hold for any qubit. The link between the points of the sphere and
directions in the lab is special to the spin, and it comes from the
experiments of the first post.

## Two angles are enough

A state of the spin is $|\psi\rangle = a\,|u\rangle + b\,|d\rangle$
with two complex coordinates. Write each of them in polar form,

$$
a = |a|\, e^{i\alpha}, \qquad b = |b|\, e^{i\beta} ,
$$

which gives four real numbers: $|a|$, $|b|$, $\alpha$ and $\beta$. Two
conditions remove two of them.

**Unit length.** The condition $|a|^2 + |b|^2 = 1$ says that the point
$(|a|, |b|)$ lies on the unit circle, and both numbers are not
negative, so it lies on the quarter of the circle in the first quadrant.
Such a point is $(\cos\chi, \sin\chi)$, where $\chi$ is its angle
from the horizontal axis and $0 \le \chi \le \pi/2$. We write this
angle as $\chi = \theta/2$:

$$
|a| = \cos\tfrac{\theta}{2}, \qquad |b| = \sin\tfrac{\theta}{2}, \qquad 0 \le \theta \le \pi .
$$

The reason for the half is where the ends of the quarter circle go. Its
two ends are $|u\rangle$, with $|a| = 1$ and $\chi = 0$, and
$|d\rangle$, with $|b| = 1$ and $\chi = 90°$. In the next section
every state becomes a point of a sphere, with $\theta$ as the angle
from the north pole. That angle runs from $0$ to $180°$, from pole to
pole. Doubling $\chi$ gives $\theta$ exactly this range, and puts the
orthogonal states $|u\rangle$ and $|d\rangle$ at opposite poles.

![Angles in state space and on the sphere: |u⟩ and |d⟩ are at 90° in the plane of real coordinates and at 180° on the sphere; |r⟩ is at 45° from |u⟩ in the plane and at 90° on the sphere](half_angle.png)

**Global phase.** Multiplying the state by a number $e^{i\gamma}$
[changes nothing measurable](/quantum/states-are-vectors/#global-phase).
Take $\gamma = -\alpha$:

$$
e^{-i\alpha} |\psi\rangle = |a|\, |u\rangle + |b|\, e^{i(\beta - \alpha)} |d\rangle .
$$

Only the difference of the two phases remains. Call it
$\varphi = \beta - \alpha$, and the state takes the form

$$
|\psi\rangle = \cos\tfrac{\theta}{2}\, |u\rangle + e^{i\varphi} \sin\tfrac{\theta}{2}\, |d\rangle , \qquad 0 \le \theta \le \pi , \quad 0 \le \varphi \lt 2\pi .
$$

The angle $\varphi$ is the relative phase of the two coordinates. It is
the same phase that, in
[*Observables Are Hermitian Operators*](/quantum/observables-are-hermitian-operators/#sigma-y),
ran around a circle and took the values $0$, $\pi/2$, $\pi$ and
$3\pi/2$ at the states $|r\rangle$, $|i\rangle$, $|l\rangle$ and
$|o\rangle$.

## The Bloch sphere

So a state of the spin, up to a global phase, is fixed by two real
numbers: $\theta$ between $0$ and $\pi$, and $\varphi$ between $0$ and
$2\pi$. We started from four real numbers, $|a|$, $|b|$, $\alpha$ and
$\beta$, and the two conditions removed two of them. With two numbers
left, all the states can be drawn as the points of a two-dimensional
surface.

Take the unit sphere: read $\theta$ as the angle from the $z$ axis and
$\varphi$ as the angle around it, counted from the $x$ axis.

![The parameters of a qubit and the sphere: the rectangle of values of θ and φ, whose top edge θ = 0 is the single state |u⟩, whose bottom edge θ = π is |d⟩, and whose left and right edges φ = 0 and φ = 2π are the same states; on the sphere these become the north pole, the south pole and one meridian, and a point (θ, φ) becomes a unit vector at angle θ from the z axis and angle φ around it](param_to_sphere.png)

The sphere is the natural surface here, for three reasons:

- **The same ranges.** On the sphere the angle from the $z$ axis runs
  from $0$ to $\pi$, and the angle around it runs from $0$ to $2\pi$:
  the ranges of $\theta$ and $\varphi$.
- **The same special points.** At $\theta = 0$ the state is $|u\rangle$
  for every $\varphi$, because $\sin\tfrac{\theta}{2} = 0$. At
  $\theta = \pi$ it is $e^{i\varphi}|d\rangle$, which is $|d\rangle$ up
  to a global phase for every $\varphi$. On the sphere the angle around
  the axis stops mattering at the two poles in the same way. And
  $\varphi = 0$ and $\varphi = 2\pi$ give the same state, just as one
  full turn around the axis returns to the same point.
- **Points are directions.** Every point of the unit sphere is the end
  of a unit vector from the center, that is, a direction in ordinary
  space. The apparatus also points in a direction, and the rest of the
  post connects the two.

> **The Bloch sphere.** The state
> $\cos\tfrac{\theta}{2}|u\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}|d\rangle$
> corresponds to the point of the unit sphere with
> [spherical angles](https://en.wikipedia.org/wiki/Spherical_coordinate_system)
> $\theta$ and $\varphi$, that is, to the unit vector
> $\hat v = (\sin\theta\cos\varphi,\ \sin\theta\sin\varphi,\ \cos\theta)$,
> called its **Bloch vector**. Every state has one
> point, and every point has one state, up to a global phase.

The six states we know land on the six ends of the axes:

| state | $\theta$ | $\varphi$ | Bloch vector |
|---|---|---|---|
| $\lvert u\rangle$ | $0$ | any | $+z$ |
| $\lvert d\rangle$ | $\pi$ | any | $-z$ |
| $\lvert r\rangle = \tfrac{1}{\sqrt 2}(\lvert u\rangle + \lvert d\rangle)$ | $\pi/2$ | $0$ | $+x$ |
| $\lvert l\rangle = \tfrac{1}{\sqrt 2}(\lvert u\rangle - \lvert d\rangle)$ | $\pi/2$ | $\pi$ | $-x$ |
| $\lvert i\rangle = \tfrac{1}{\sqrt 2}(\lvert u\rangle + i\lvert d\rangle)$ | $\pi/2$ | $\pi/2$ | $+y$ |
| $\lvert o\rangle = \tfrac{1}{\sqrt 2}(\lvert u\rangle - i\lvert d\rangle)$ | $\pi/2$ | $3\pi/2$ | $-y$ |

The circle of relative phases from
[*Observables Are Hermitian Operators*](/quantum/observables-are-hermitian-operators/#sigma-y)
is the equator.

<details>
<summary>Computing the table</summary>

Compare each state with
$\cos\tfrac{\theta}{2}|u\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}|d\rangle$.

**The poles.** For $|u\rangle$ the coefficient of $|u\rangle$ is $1$, so
$\cos\tfrac{\theta}{2} = 1$ and $\theta = 0$; then
$\sin\tfrac{\theta}{2} = 0$ and $\varphi$ drops out. The Bloch vector is
$(\sin 0 \cos\varphi,\ \sin 0 \sin\varphi,\ \cos 0) = (0, 0, 1)$. For
$|d\rangle$ the coefficient of $|u\rangle$ is $0$, so
$\cos\tfrac{\theta}{2} = 0$ and $\theta = \pi$; the state is then
$e^{i\varphi}|d\rangle$, which is $|d\rangle$ up to a global phase for
every $\varphi$. The Bloch vector is $(0, 0, \cos\pi) = (0, 0, -1)$.

**The equator.** The other four states have both coefficients of modulus
$\tfrac{1}{\sqrt 2}$, so $\cos\tfrac{\theta}{2} = \sin\tfrac{\theta}{2} = \tfrac{1}{\sqrt 2}$
and $\theta = \pi/2$. Then $e^{i\varphi}$ is the coefficient of
$|d\rangle$ divided by the coefficient of $|u\rangle$, and the Bloch
vector is $(\cos\varphi,\ \sin\varphi,\ 0)$:

| state | $e^{i\varphi}$ | $\varphi$ | $(\cos\varphi, \sin\varphi, 0)$ |
|---|---|---|---|
| $\lvert r\rangle$ | $1$ | $0$ | $(1, 0, 0)$ |
| $\lvert l\rangle$ | $-1$ | $\pi$ | $(-1, 0, 0)$ |
| $\lvert i\rangle$ | $i$ | $\pi/2$ | $(0, 1, 0)$ |
| $\lvert o\rangle$ | $-i$ | $3\pi/2$ | $(0, -1, 0)$ |

</details>

The name of each state is its place on the sphere: $|u\rangle$ and
$|d\rangle$ are *up* and *down*, $|r\rangle$ and $|l\rangle$ are
*right* and *left*, $|i\rangle$ and $|o\rangle$ are *in* and *out*.

![The Bloch sphere: the states |u⟩ and |d⟩ at the poles, |r⟩, |l⟩, |i⟩, |o⟩ on the equator along ±x and ±y, and a general state at polar angle θ and azimuth φ](bloch_sphere.png)

## The averages are the coordinates

Compute the averages of the three Pauli matrices in the state
$|\psi\rangle = a|u\rangle + b|d\rangle$, with
$a = \cos\tfrac{\theta}{2}$ and $b = e^{i\varphi}\sin\tfrac{\theta}{2}$.
The average of an observable is the bracket
$\langle \psi | \hat A | \psi \rangle$ of its operator: this is what
[*Heisenberg's Table: Where the Matrices and the Born Rule Come From*](/quantum/heisenbergs-table/#what-the-operator-returns-and-what-the-brackets-mean)
built operators for. Each matrix is applied to $|\psi\rangle$ first,
and then the inner product with $|\psi\rangle$ is taken.

**Along $z$.** The matrix keeps the first coordinate and flips the
sign of the second:

$$
\sigma_z |\psi\rangle = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} a \\ -b \end{pmatrix} .
$$

The inner product with $|\psi\rangle$ conjugates the coordinates of
$|\psi\rangle$:

$$
\begin{aligned}
\langle \psi | \sigma_z | \psi \rangle &= a^* a - b^* b = \cos^2\tfrac{\theta}{2} - \sin^2\tfrac{\theta}{2} \\
&= \cos\theta .
\end{aligned}
$$

**Along $x$.** The matrix swaps the two coordinates:

$$
\sigma_x |\psi\rangle = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} b \\ a \end{pmatrix} .
$$

The inner product with $|\psi\rangle$ contains $a^* b$ and its
conjugate $b^* a$. With
$2\sin\tfrac{\theta}{2}\cos\tfrac{\theta}{2} = \sin\theta$,

$$
a^* b = \cos\tfrac{\theta}{2}\, e^{i\varphi} \sin\tfrac{\theta}{2} = \tfrac12 \sin\theta\, e^{i\varphi} , \qquad b^* a = \tfrac12 \sin\theta\, e^{-i\varphi} ,
$$

and so

$$
\begin{aligned}
\langle \psi | \sigma_x | \psi \rangle &= a^* b + b^* a = \tfrac12 \sin\theta \big( e^{i\varphi} + e^{-i\varphi} \big) \\
&= \sin\theta\cos\varphi ,
\end{aligned}
$$

since $e^{i\varphi} + e^{-i\varphi} = 2\cos\varphi$.

**Along $y$.** The matrix swaps the coordinates and multiplies them by
$-i$ and $i$:

$$
\sigma_y |\psi\rangle = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} -i b \\ i a \end{pmatrix} .
$$

The inner product contains the same $a^* b$ and $b^* a$ as along $x$:

$$
\begin{aligned}
\langle \psi | \sigma_y | \psi \rangle &= -i\, a^* b + i\, b^* a = -\tfrac{i}{2} \sin\theta \big( e^{i\varphi} - e^{-i\varphi} \big) \\
&= \sin\theta\sin\varphi ,
\end{aligned}
$$

since $e^{i\varphi} - e^{-i\varphi} = 2i\sin\varphi$ and
$-\tfrac{i}{2} \cdot 2i = 1$.

The three averages are the three coordinates of $\hat v$, so the Bloch
vector can be measured:

> **The averages are the Bloch vector.** In every state of the spin,
> the averages of $\sigma_x$, $\sigma_y$ and $\sigma_z$ are the three
> coordinates of the state's Bloch vector:
> $$\hat v = \big( \langle \sigma_x \rangle,\ \langle \sigma_y \rangle,\ \langle \sigma_z \rangle \big) .$$

![The averages of three measurements, along x, y and z, in one state: each is a number between −1 and +1, and together they are the coordinates of the Bloch vector of the state](averages_vector.png)

This also says what the axes of the sphere are. Until now $x$, $y$ and
$z$ were only names of coordinates. But $\sigma_x$, $\sigma_y$ and
$\sigma_z$ are the operators of the apparatus along the lab's $x$, $y$
and $z$ axes:
[*Observables Are Hermitian Operators*](/quantum/observables-are-hermitian-operators/#sigma-y)
built them from these measurements. So the first coordinate of a
point is the average shown by the apparatus along the lab's $x$ axis,
and the same holds for $y$ and $z$.

> **The axes of the sphere.** The $x$, $y$ and $z$ axes of the Bloch
> sphere are the axes of the lab: the coordinate of a point along an
> axis is the average shown by the apparatus along that axis.

<a id="prepared-state"></a>**The state prepared along a direction.** A spin
is prepared with $+1$ along a direction $\hat m$ of the lab. Which
vector $|\hat m\rangle$ of $\mathbb C^2$ describes it?

The state is fixed by its two angles $\theta$ and $\varphi$, still
unknown. To find them, take the averages of $|\hat m\rangle$ along the
three axes of the lab. They can be written in two ways: as measured
numbers and as formulas in $\theta$ and $\varphi$. Setting the two equal
gives equations for the angles.

**Measured.** In
[experiment three](/quantum/the-apparatus-and-the-arrow/#experiment-three-turning-the-arrow)
of the first post, a spin prepared along $\hat m$ and measured with the
apparatus turned by an angle $\Theta$ from $\hat m$ gives the average
$\cos\Theta$. With the apparatus along $\hat x$, this cosine is
$\hat m \cdot \hat x = m_x$. Along $\hat y$ and $\hat z$ it is $m_y$ and
$m_z$.

![A spin prepared with +1 along m and measured along the three axes of the lab: the averages are m_x, m_y and m_z, the components of m](prepared_state.png)

**Formulas.** By the box *The averages are the Bloch vector*, the
averages of a state with angles $\theta$ and $\varphi$ along $x$, $y$
and $z$ are $\sin\theta\cos\varphi$, $\sin\theta\sin\varphi$ and
$\cos\theta$.

**Equations.** Both describe the same averages of the same state:

$$
m_x = \sin\theta\cos\varphi , \qquad m_y = \sin\theta\sin\varphi , \qquad m_z = \cos\theta .
$$

**Solution.** The third equation, $\cos\theta = m_z$, gives $\theta$
between $0$ and $\pi$. The first two then give $\cos\varphi$ and
$\sin\varphi$, which fix $\varphi$; at the poles, where
$\sin\theta = 0$, $\varphi$ does not matter. The solution exists because
$m_x^2 + m_y^2 + m_z^2 = 1$. The equations are the formulas for the
coordinates of a unit vector through its spherical angles, so $\theta$
and $\varphi$ are the spherical angles of $\hat m$. With the angles
known, the state is known, and its Bloch vector is $\hat m$ itself.

The converse holds too: every state can be prepared by the apparatus
turned along some direction. A state has a Bloch vector $\hat v$, a
unit vector, and the apparatus can be turned along it. The state
$|\hat v\rangle$ sits at the same point $\hat v$, and each point of the
sphere has one state, up to a global phase. So the state is
$|\hat v\rangle$.

> **The prepared state.** A spin prepared with $+1$ along a direction
> $\hat m$ of the lab is in the state
> $$|\hat m\rangle = \cos\tfrac{\theta}{2}\,|u\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}\,|d\rangle ,$$
> where $\theta$ and $\varphi$ are the spherical angles of $\hat m$. Its
> Bloch vector is $\hat m$. Every state of the spin is prepared in this
> way along its own Bloch vector.

![The Bloch vector as the link between the lab and the state space: a spin prepared with +1 along a direction m of the lab has averages (m_x, m_y, m_z) along the axes, which make the Bloch vector m; its spherical angles θ, φ give the state in C². Back: the averages of the Pauli matrices in a state give its Bloch vector, and turning the apparatus along it prepares the state](bridge.png)

So the Bloch vector of a state is the unit vector along which it is
prepared. The classical model of the first post also described the spin
by a vector, $\vec\sigma$, whose components the apparatus would read.
The window never shows such components, only $\pm 1$. But the
*averages* of the three readings are the components of a unit vector,
the Bloch vector.

Many texts take the equality
$\hat v = (\langle \sigma_x \rangle, \langle \sigma_y \rangle, \langle \sigma_z \rangle)$
as the definition of the Bloch vector. Here it is a result, because the
sphere was built from the two angles alone. Nielsen and Chuang have
both: in their first chapter the sphere comes from the two angles, and
in an exercise of the second chapter the Bloch vector comes from the
averages (see the references).

## The operator of the spin along any axis

So far the operators were known only for the apparatus along $x$, $y$
or $z$. Now point it along any unit vector $\hat n$.

**Why an operator.** Experiment three already gives the average along
$\hat n$ in every state, since every state is prepared along some
direction. With two outcomes the average also fixes the probabilities.
The average is $\langle \sigma \rangle = (+1) P(+1) + (-1) P(-1)$, and
the probabilities add up to $P(+1) + P(-1) = 1$. Adding the two
equations gives $P(+1) = (1 + \langle \sigma \rangle)/2$. The operator gives what
averages cannot: *the state after a measurement along $\hat n$*, which
is an eigenvector of the operator, and *a way to combine measurements
along different axes*, which the next posts need for the uncertainty
relation and for pairs of spins.

Which operator $\sigma_{\hat n}$ belongs to this measurement? The answer
comes from experiment three again, now with the apparatus along
$\hat n$: a spin prepared along $\hat m$ gives the average
$\hat m \cdot \hat n$.

![Experiment three of the first post: a spin prepared with +1 along m, the apparatus turned to n at an angle Θ, single readings ±1, and their average following cos Θ](experiment_three.png)

The argument has two steps.

1. **The averages along $\hat n$.** Let $\sigma_{\hat n}$ be the
   operator of the apparatus along $\hat n$, not known yet. Experiment
   three gives its average in the state $|\hat m\rangle$ prepared along
   $\hat m$:
   $$\langle \hat m | \sigma_{\hat n} | \hat m \rangle = \hat m \cdot \hat n .$$
   The right side can be written through the averages along the axes,
   which are $m_x$, $m_y$, $m_z$ in this state
   ([*The state prepared along a direction*](#prepared-state)):
   $$\hat m \cdot \hat n = \sum_k n_k\, m_k = \sum_k n_k \langle \hat m | \sigma_k | \hat m \rangle = \langle \hat m | \hat n \cdot \vec\sigma | \hat m \rangle ,$$
   where $\vec\sigma = (\sigma_x, \sigma_y, \sigma_z)$ is the triple of
   Pauli matrices and
   $\hat n \cdot \vec\sigma = n_x \sigma_x + n_y \sigma_y + n_z \sigma_z$.
   The last step holds because the bracket is linear in the operator.
2. **The operator.** Every state is one of the $|\hat m\rangle$
   ([*The state prepared along a direction*](#prepared-state)), so
   $\sigma_{\hat n}$ and $\hat n \cdot \vec\sigma$ have the same average
   in every state. By the
   [polarization lemma](/quantum/heisenbergs-table/#polarization), two
   operators with the same averages in every state are equal:
   $\sigma_{\hat n} = \hat n \cdot \vec\sigma$.

The matrix of $\hat n \cdot \vec\sigma$ is the sum of
the three Pauli matrices with the weights $n_x$, $n_y$, $n_z$:

$$
\begin{aligned}
\hat n \cdot \vec\sigma &= n_x \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} + n_y \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} + n_z \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \\
&= \begin{pmatrix} n_z & n_x - i n_y \\ n_x + i n_y & -n_z \end{pmatrix} .
\end{aligned}
$$

> **The spin along $\hat n$.**
> $$\sigma_{\hat n} = \hat n \cdot \vec\sigma = \begin{pmatrix} n_z & n_x - i n_y \\ n_x + i n_y & -n_z \end{pmatrix} .$$

**The projection.** The classical model of the first post expected an
apparatus turned along $\hat n$ to read the projection of the vector
$\vec\sigma$ on $\hat n$. The readings are $\pm 1$ instead, but their
average behaves in this way. Take any state $|\psi\rangle$ with Bloch
vector $\hat v$. Applied to $|\psi\rangle$, the matrix
$\sigma_{\hat n} = n_x \sigma_x + n_y \sigma_y + n_z \sigma_z$ gives the
same combination of the three vectors $\sigma_k |\psi\rangle$:

$$
\sigma_{\hat n} |\psi\rangle = n_x\, \sigma_x |\psi\rangle + n_y\, \sigma_y |\psi\rangle + n_z\, \sigma_z |\psi\rangle .
$$

The inner product with $|\psi\rangle$ splits over this sum term by
term, and each term is an average along an axis:

$$
\begin{aligned}
\langle \psi | \sigma_{\hat n} | \psi \rangle &= n_x \langle \psi | \sigma_x | \psi \rangle + n_y \langle \psi | \sigma_y | \psi \rangle + n_z \langle \psi | \sigma_z | \psi \rangle \\
&= \hat n \cdot \big( \langle \sigma_x \rangle, \langle \sigma_y \rangle, \langle \sigma_z \rangle \big) = \hat n \cdot \hat v ,
\end{aligned}
$$

by the box *The averages are the Bloch vector*.

> **Averages along any axis.** In every state, the average shown by
> the apparatus along $\hat n$ is the projection of the Bloch vector on
> $\hat n$, as for the classical vector $\vec\sigma$.

**Outcomes.** Square the matrix. Its diagonal entries are
$n_z^2 + (n_x - i n_y)(n_x + i n_y) = n_x^2 + n_y^2 + n_z^2$, and its
off-diagonal entries are $n_z (n_x - i n_y) - (n_x - i n_y) n_z = 0$
and the same with $+i n_y$:

$$
(\hat n \cdot \vec\sigma)^2 = \begin{pmatrix} n_x^2 + n_y^2 + n_z^2 & 0 \\ 0 & n_x^2 + n_y^2 + n_z^2 \end{pmatrix} = \hat I ,
$$

since $\hat n$ has unit length. Now let $|e\rangle$ be an eigenvector,
$(\hat n \cdot \vec\sigma)\,|e\rangle = \lambda |e\rangle$, and apply
the operator twice. On one hand,

$$
(\hat n \cdot \vec\sigma)^2 |e\rangle = (\hat n \cdot \vec\sigma) \big( \lambda |e\rangle \big) = \lambda\, (\hat n \cdot \vec\sigma)\, |e\rangle = \lambda^2 |e\rangle .
$$

On the other hand, $(\hat n \cdot \vec\sigma)^2 |e\rangle = \hat I |e\rangle = |e\rangle$.
So $\lambda^2 |e\rangle = |e\rangle$, and since $|e\rangle$ is not
zero, $\lambda^2 = 1$ and $\lambda = \pm 1$.

> **Only $\pm 1$, along every axis.** Whatever the direction of the
> apparatus, the window shows $+1$ or $-1$, never anything in between.
> The [first post](/quantum/the-apparatus-and-the-arrow/#experiment-three-turning-the-arrow)
> saw this as a fact of experiment ("never $0$"); here it follows from
> the operator.

## The dictionary

The operator $\hat n \cdot \vec\sigma$ has two definite states, one
for $+1$ and one for $-1$. This section finds where they sit on the
sphere. The answer needs one more fact about the sphere: how the
overlap of two states depends on their points.

<a id="overlap-formula"></a>**The overlap formula.** The states $|u\rangle$ and $|d\rangle$ are
orthogonal: in $\mathbb C^2$ they are at $90°$ to each other. On the
sphere they are at the two poles, $180°$ apart. The same doubling
holds for any two states, not only these two. If their Bloch vectors
are $\hat m$ and $\hat n$, then

$$
|\langle \psi_{\hat n} | \psi_{\hat m} \rangle|^2 = \frac{1 + \hat m \cdot \hat n}{2} = \cos^2 \frac{\Theta}{2} ,
$$

where $\Theta$ is the angle between $\hat m$ and $\hat n$. So the sphere
doubles angles. Orthogonal states, with overlap $0$, sit at opposite
points, $\Theta = 180°$. A state at $45°$ to $|u\rangle$ in
$\mathbb C^2$, such as $|r\rangle$ with $|\langle u | r \rangle| = \cos 45°$,
sits on the equator, at $90°$ from the pole. This is half of what
[*States Are Vectors*](/quantum/states-are-vectors/) promised when it
noted that up and down are opposite in the lab but orthogonal in state
space: a rule that turns angles in $\mathbb C^2$ into angles on the
sphere. The other half, that the points of the sphere are directions in
the lab, is the dictionary below.

<details>
<summary>Proof of the overlap formula</summary>

Write $|\psi_{\hat n}\rangle = \cos\tfrac{\theta}{2}|u\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}|d\rangle$
and $|\psi_{\hat m}\rangle = \cos\tfrac{\theta'}{2}|u\rangle + e^{i\varphi'}\sin\tfrac{\theta'}{2}|d\rangle$.

**The inner product.** The bra conjugates the coordinates of
$|\psi_{\hat n}\rangle$, so $e^{i\varphi}$ becomes $e^{-i\varphi}$:

$$
\langle \psi_{\hat n} | \psi_{\hat m} \rangle = \cos\tfrac{\theta}{2}\cos\tfrac{\theta'}{2} + e^{i(\varphi' - \varphi)} \sin\tfrac{\theta}{2}\sin\tfrac{\theta'}{2} = A + B e^{i\delta} ,
$$

with $A = \cos\tfrac{\theta}{2}\cos\tfrac{\theta'}{2}$,
$B = \sin\tfrac{\theta}{2}\sin\tfrac{\theta'}{2}$ and
$\delta = \varphi' - \varphi$.

**The squared modulus.** Multiply the number by its conjugate:

$$
\begin{aligned}
|A + B e^{i\delta}|^2 &= (A + B e^{i\delta})(A + B e^{-i\delta}) \\
&= A^2 + B^2 + AB\,\big( e^{i\delta} + e^{-i\delta} \big) = A^2 + B^2 + 2AB\cos\delta .
\end{aligned}
$$

**From half angles to whole ones.** With
$\cos^2\tfrac{x}{2} = \tfrac{1 + \cos x}{2}$ and
$\sin^2\tfrac{x}{2} = \tfrac{1 - \cos x}{2}$,

$$
\begin{aligned}
A^2 + B^2 &= \tfrac14 (1 + \cos\theta)(1 + \cos\theta') + \tfrac14 (1 - \cos\theta)(1 - \cos\theta') \\
&= \tfrac12 \big( 1 + \cos\theta\cos\theta' \big) ,
\end{aligned}
$$

and with $2\sin\tfrac{x}{2}\cos\tfrac{x}{2} = \sin x$,

$$
2AB = \tfrac12 \big( 2\sin\tfrac{\theta}{2}\cos\tfrac{\theta}{2} \big) \big( 2\sin\tfrac{\theta'}{2}\cos\tfrac{\theta'}{2} \big) = \tfrac12 \sin\theta\sin\theta' .
$$

Together:

$$
|\langle \psi_{\hat n} | \psi_{\hat m} \rangle|^2 = \tfrac12 \big( 1 + \cos\theta\cos\theta' + \sin\theta\sin\theta'\cos(\varphi' - \varphi) \big) .
$$

**The dot product.** In spherical angles,

$$
\begin{aligned}
\hat m \cdot \hat n &= \sin\theta\cos\varphi\,\sin\theta'\cos\varphi' + \sin\theta\sin\varphi\,\sin\theta'\sin\varphi' + \cos\theta\cos\theta' \\
&= \sin\theta\sin\theta'\cos(\varphi' - \varphi) + \cos\theta\cos\theta' ,
\end{aligned}
$$

by $\cos\varphi\cos\varphi' + \sin\varphi\sin\varphi' = \cos(\varphi' - \varphi)$.
This is the bracket above, so the squared overlap is
$\tfrac12 (1 + \hat m \cdot \hat n)$. With $\hat m \cdot \hat n = \cos\Theta$,
it is $\tfrac{1 + \cos\Theta}{2} = \cos^2\tfrac{\Theta}{2}$.

</details>

**Definite states.** [*The state prepared along a direction*](#prepared-state)
placed the state prepared with $+1$ along $\hat n$ at the point $\hat n$. The matrix agrees: the state with Bloch
vector $\hat n$ is its eigenvector with eigenvalue $+1$. With
$\hat n = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta)$,
the off-diagonal entries are $n_x \mp i n_y = \sin\theta\, e^{\mp i\varphi}$,
and applying the matrix to
$(\cos\tfrac{\theta}{2},\ e^{i\varphi}\sin\tfrac{\theta}{2})^{\mathsf T}$
gives

$$
\begin{aligned}
\cos\theta\cos\tfrac{\theta}{2} + \sin\theta\sin\tfrac{\theta}{2} &= \cos\tfrac{\theta}{2} , \\
e^{i\varphi}\big( \sin\theta\cos\tfrac{\theta}{2} - \cos\theta\sin\tfrac{\theta}{2} \big) &= e^{i\varphi}\sin\tfrac{\theta}{2} ,
\end{aligned}
$$

by the formulas for $\cos(\theta - \tfrac{\theta}{2})$ and
$\sin(\theta - \tfrac{\theta}{2})$. The vector comes back unchanged. The
eigenvector with eigenvalue $-1$ is orthogonal to it, and by the [overlap formula](#overlap-formula)
orthogonal states sit at
opposite points, so it is $-\hat n$.

> **The dictionary.** The point $\hat n$ of the Bloch sphere is the
> state that gives $+1$ with certainty when the apparatus points along
> $\hat n$. Its antipode $-\hat n$ is the state that gives $-1$ along
> the same axis.

![An apparatus with its arrow along a direction n in the lab, and the Bloch sphere: the definite state +1 of this apparatus is the point n, and the definite state −1 is the opposite point −n](axis_dictionary.png)

<a id="sign-of-i"></a>
### The sign of $|i\rangle$

The table puts $\tfrac{1}{\sqrt 2}(|u\rangle + i|d\rangle)$ at $+y$:
these are its spherical angles. That it is also the state an apparatus
along the lab's $y$ axis confirms is a separate statement.
[*Observables Are Hermitian Operators*](/quantum/observables-are-hermitian-operators/#sigma-y)
had two candidates for that state,
$\tfrac{1}{\sqrt 2}(|u\rangle + i|d\rangle)$ and
$\tfrac{1}{\sqrt 2}(|u\rangle - i|d\rangle)$, took the first, and
promised that this post would say why. The other candidate changes the
sign of $\sigma_y$. The average of $\sigma_y$ in
[*The averages are the coordinates*](#the-averages-are-the-coordinates)
then becomes $-\sin\theta\sin\varphi$, and the averages are the
coordinates of the mirror image of the sphere in the $xz$ plane.

Probabilities cannot decide between the two. They come from overlaps
$(1 + \hat m \cdot \hat n)/2$, which depend only on dot products, and a
mirror keeps them.

The difference is in how the Pauli matrices multiply. With the standard
choice,

$$
\sigma_x \sigma_y = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} = i\sigma_z ,
$$

the matrix version of $\hat x \times \hat y = \hat z$. With the other
candidate $\sigma_y$ changes sign, and then
$\sigma_x \sigma_y = -i\sigma_z$: the matrices describe the mirror
image of the lab. Measurements of a single spin cannot tell the two
apart. The difference shows when the spin is rotated, because the
operators that rotate the spin must combine as rotations of the lab do.
The dynamics post builds these operators.

## The cosine and its half

Now prepare along $\hat m$ and measure along $\hat n$, at an angle
$\Theta$ between them; the first post called this angle $\theta$, a
letter that here belongs to the polar angle. By the
[definition of a measurement](/quantum/what-a-measurement-does/#the-definition),
the probability of $+1$ is the squared overlap with the definite state
$|\hat n\rangle$, and the [overlap formula](#overlap-formula)
gives it at once:

$$
P(+1) = |\langle \hat n | \hat m \rangle|^2 = \cos^2 \frac{\Theta}{2} , \qquad P(-1) = \sin^2 \frac{\Theta}{2} .
$$

The average is $P(+1) - P(-1) = \cos\Theta$, the first post's formula.
The two formulas describe two different things. The cosine of the
whole angle is the average reading, which the first post saw as the
classical projection. The squared cosine of half the angle is the
probability of a single $+1$. An apparatus turned by $90°$ gives $+1$
half the time; turned by $180°$, never; turned by $60°$, three times in
four.

![The probability of +1, cos²(Θ/2), and the average reading, cos Θ, as functions of the angle Θ between the preparation and the apparatus](cos_half.png)

## What the Pauli matrices do to the sphere

The Pauli matrices were built as observables, but they can also be
applied to a state, as $\sigma_z$ was applied to $|r\rangle$ in
[*What a Measurement Does*](/quantum/what-a-measurement-does/#applying-is-not-measuring).
Each of them squares to the identity, $\sigma_k^2 = \hat I$, and is
Hermitian, so $\sigma_k^\dagger \sigma_k = \hat I$. A matrix with this
property is called **unitary**: it keeps inner products, so it sends
unit vectors to unit vectors, and states to states. Where on the sphere
does it send them?

Apply $\sigma_z$ to the state with angles $\theta$ and $\varphi$. It
keeps the coordinate along $|u\rangle$ and changes the sign of the
coordinate along $|d\rangle$:

$$
\sigma_z \big( \cos\tfrac{\theta}{2}|u\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}|d\rangle \big) = \cos\tfrac{\theta}{2}|u\rangle + e^{i(\varphi + \pi)}\sin\tfrac{\theta}{2}|d\rangle .
$$

The angle $\theta$ stays and $\varphi$ grows by $\pi$: the point turns
by $180°$ around the $z$ axis. In the same way $\sigma_x$ turns the
sphere by $180°$ around the $x$ axis and $\sigma_y$ around the $y$ axis.

<details>
<summary>Why $\sigma_x$ and $\sigma_y$ turn the sphere around their axes</summary>

The Bloch vector of $\sigma_x|\psi\rangle$ is made of the averages
$\langle \psi | \sigma_x \sigma_k \sigma_x | \psi \rangle$. Multiplying
the matrices gives $\sigma_x \sigma_x \sigma_x = \sigma_x$,
$\sigma_x \sigma_y \sigma_x = -\sigma_y$ and
$\sigma_x \sigma_z \sigma_x = -\sigma_z$. So if $|\psi\rangle$ has the
Bloch vector $(n_x, n_y, n_z)$, then $\sigma_x|\psi\rangle$ has
$(n_x, -n_y, -n_z)$: the $x$ coordinate stays and the other two change
sign, which is a turn by $180°$ around $x$. The same computation for
$\sigma_y$ gives $(-n_x, n_y, -n_z)$. For the operator of any axis,
$\hat n \cdot \vec\sigma$, the result is a turn by $180°$ around
$\hat n$.

</details>

![The three Pauli matrices applied to a state: each turns the Bloch sphere by 180° around its own axis, σ_x around x, σ_y around y, σ_z around z](pauli_rotations.png)

This is the picture behind $\sigma_z|r\rangle = |l\rangle$: the state
$|r\rangle$ sits at $+x$, and a turn by $180°$ around $z$ takes it to
$-x$, which is $|l\rangle$. It also shows once more that applying an
operator is not measuring. A measurement along $z$ sends every state to
one of the two poles. The matrix $\sigma_z$ turns the sphere around the
$z$ axis and leaves each state at its own height.

## What we built

Wishlist item 5 is paid: the geometry of the lab is in the state space.

- **Counting.** A state of the spin is fixed by two angles, $\theta$
  and $\varphi$, after unit length and global phase remove two of the
  four real coordinates.
- **The sphere.** The two angles place each state at a point of a unit
  sphere. Orthogonal states sit at opposite points, so the sphere
  doubles angles.
- **The averages.** The averages of $\sigma_x$, $\sigma_y$, $\sigma_z$
  in a state are the coordinates of its point, and the point is the
  direction in the lab along which the state is prepared.
- **The operator along any axis.** From the first post's cosine, the
  operator of the apparatus along $\hat n$ is $\hat n \cdot \vec\sigma$.
  Its outcomes are $\pm 1$, and its definite states are the points
  $\pm\hat n$.
- **The sign of $|i\rangle$.** Both signs give the same probabilities;
  the standard one gives $\sigma_x\sigma_y = i\sigma_z$, the matrix
  version of $\hat x \times \hat y = \hat z$.
- **The cosine and its half.** The probability of $+1$ is
  $\cos^2(\Theta/2)$, and the average is $\cos\Theta$.
- **The Pauli matrices as maps.** Applied to a state, each Pauli matrix
  turns the sphere by $180°$ around its own axis.

## Onward

Next stop: uncertainty on the spin. The $z$ and $x$ measurements have no
definite state in common, and the first post saw the $x$ measurement
erase the $z$ answer. The next post turns this into an inequality: the
spreads of two measurements cannot both be small, and how small they
can be is set by the commutator of their operators. After that comes
a pair of spins, and entanglement.

## References

- Leonard Susskind, Art Friedman. *Quantum Mechanics: The Theoretical
  Minimum*. Basic Books, 2014 — lecture 2, §2.5 "Counting Parameters",
  pp. 45–46; lecture 3, §3.6 "3-Vector Operators Revisited",
  pp. 83–84, where $\sigma_{\hat n} = \vec\sigma \cdot \hat n$ is taken
  from the analogy with a classical vector; §3.7 "Reaping the Results",
  pp. 85–87: the eigenvectors of $\sigma_{\hat n}$ and
  $P(+1) = \cos^2\tfrac{\theta}{2}$, Eq. (3.24); §3.8 "The
  Spin-Polarization Principle", pp. 90–91: every state of the spin is
  $+1$ along some direction, and
  $\langle\sigma_x\rangle^2 + \langle\sigma_y\rangle^2 + \langle\sigma_z\rangle^2 = 1$,
  Eq. (3.27).
- M. A. Nielsen, I. L. Chuang. *Quantum Computation and Quantum
  Information*, 10th anniversary ed. Cambridge University Press, 2010 —
  §1.2, p. 15, Eq. (1.4) and Figure 1.3: the Bloch sphere from the two
  angles; Exercise 2.72, p. 105: the Bloch vector $\vec r$ through the
  density matrix $\rho = (\hat I + \vec r \cdot \vec\sigma)/2$, whose
  components are the averages of the Pauli matrices.
