# Fundamentals of Mathematics II - Solutions: List 1

## Exercise 1
**Statement:** Provide parametrizations for the sides of the triangle determined by $x = 0$, $y = 0$ and $x + y = 6$.

**Solution:**
The lines defining the triangle are the coordinate axes and the line $x + y = 6$. The vertices of the triangle are the intersections of these lines:
- Intersection of $x = 0$ and $y = 0$: $(0, 0)$
- Intersection of $x = 0$ and $x + y = 6$: $(0, 6)$
- Intersection of $y = 0$ and $x + y = 6$: $(6, 0)$

The sides of the triangle are the segments connecting these vertices:
1. **Side 1 (between $(0,0)$ and $(6,0)$):** This is on the x-axis ($y = 0$).
   - Parametrization: $\vec{r}_1(t) = (t, 0)$, for $t \in [0, 6]$.
2. **Side 2 (between $(0,0)$ and $(0,6)$):** This is on the y-axis ($x = 0$).
   - Parametrization: $\vec{r}_2(t) = (0, t)$, for $t \in [0, 6]$.
3. **Side 3 (between $(6,0)$ and $(0,6)$):** This is on the line $x + y = 6$.
   - Parametrization: Let $x = t$, then $y = 6 - t$.
   - $\vec{r}_3(t) = (t, 6 - t)$, for $t \in [0, 6]$.

## Exercise 2
**Statement:** Compute the measure of the angles given by:
(a) The vectors $(2, 4)$ and $(4, 2)$
(b) The lines $x + 2y + 4 = 0$ and $4x + 3y + 1 = 0$
(c) The vectors $(2, 4, 7)$ and $(7, 4, -2)$

**Solution:**
(a) Formula: $\cos(\theta) = \frac{\vec{u} \cdot \vec{v}}{||\vec{u}|| ||\vec{v}||}$
- $\vec{u} \cdot \vec{v} = 2(4) + 4(2) = 16$
- $||\vec{u}|| = \sqrt{2^2 + 4^2} = \sqrt{20}$
- $||\vec{v}|| = \sqrt{4^2 + 2^2} = \sqrt{20}$
- $\cos(\theta) = \frac{16}{20} = \frac{4}{5}$. Thus, $\theta = \arccos(4/5) \approx 0.6435 \text{ rad} \approx 36.87^\circ$.

(b) The normal vectors of the lines are $\vec{n}_1 = (1, 2)$ and $\vec{n}_2 = (4, 3)$. 
The angle between the lines is the acute angle between their normal vectors:
- $\cos(\theta) = \frac{|\vec{n}_1 \cdot \vec{n}_2|}{||\vec{n}_1|| ||\vec{n}_2||}$
- $\vec{n}_1 \cdot \vec{n}_2 = 1(4) + 2(3) = 10$
- $||\vec{n}_1|| = \sqrt{1^2 + 2^2} = \sqrt{5}$
- $||\vec{n}_2|| = \sqrt{4^2 + 3^2} = \sqrt{25} = 5$
- $\cos(\theta) = \frac{10}{5\sqrt{5}} = \frac{2}{\sqrt{5}}$. Thus, $\theta = \arccos\left(\frac{2}{\sqrt{5}}\right) \approx 0.4636 \text{ rad} \approx 26.57^\circ$.

(c) Let $\vec{u} = (2, 4, 7)$ and $\vec{v} = (7, 4, -2)$.
- $\vec{u} \cdot \vec{v} = 2(7) + 4(4) + 7(-2) = 14 + 16 - 14 = 16$
- $||\vec{u}|| = \sqrt{2^2 + 4^2 + 7^2} = \sqrt{4 + 16 + 49} = \sqrt{69}$
- $||\vec{v}|| = \sqrt{7^2 + 4^2 + (-2)^2} = \sqrt{49 + 16 + 4} = \sqrt{69}$
- $\cos(\theta) = \frac{16}{69}$. Thus, $\theta = \arccos(16/69) \approx 1.336 \text{ rad} \approx 76.59^\circ$.

## Exercise 3
**Statement:**
(a) Compute the dot product of these plane vectors: $(1/2, 1/\sqrt{2}) \cdot (1/\sqrt{2}, 1/2)$ and of these 3-d vectors $(-1, 0, 2) \cdot (3, 3, 1)$.
(b) Find equations for the line in $\mathbb{R}^3$ which is orthogonal to the plane $x + y + z - 1 = 0$ and goes through the point $(3, 1, -4)$.
(c) Determine all pairs of vectors $v, w$ satisfying $||v + w|| = ||v|| + ||w||$. Find also all vectors $u, w$ such that $|\langle u, w \rangle| = ||u|| \cdot ||w||$.

**Solution:**
(a) 
- Plane vectors: $(\frac{1}{2}, \frac{1}{\sqrt{2}}) \cdot (\frac{1}{\sqrt{2}}, \frac{1}{2}) = \frac{1}{2}\cdot\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}\cdot\frac{1}{2} = \frac{1}{2\sqrt{2}} + \frac{1}{2\sqrt{2}} = \frac{2}{2\sqrt{2}} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$.
- 3-d vectors: $(-1, 0, 2) \cdot (3, 3, 1) = (-1)(3) + 0(3) + 2(1) = -3 + 0 + 2 = -1$.

(b) A line orthogonal to the plane $x + y + z - 1 = 0$ will have a direction vector parallel to the normal vector of the plane. 
The normal vector is $\vec{n} = (1, 1, 1)$. 
Thus, the line passes through $(3, 1, -4)$ with direction vector $(1, 1, 1)$.
- Parametric equations: 
  $x(t) = 3 + t$
  $y(t) = 1 + t$
  $z(t) = -4 + t$  (for $t \in \mathbb{R}$)
- Symmetric equations: $x - 3 = y - 1 = z + 4$.

(c) 
- By the triangle inequality, $||v + w|| \le ||v|| + ||w||$. Equality holds if and only if one vector is a non-negative scalar multiple of the other. In other words, $v$ and $w$ point in the exact same direction, meaning $v = cw$ or $w = cv$ for some $c \ge 0$, or if one of them is the zero vector.
- The Cauchy-Schwarz inequality states $|\langle u, w \rangle| \le ||u|| \cdot ||w||$. Equality holds if and only if one vector is a scalar multiple of the other (they are linearly dependent, so $u = c w$ or $w = c u$ for some $c \in \mathbb{R}$). 

## Exercise 4
**Statement:** Prove or disprove these claims:
(a) $||v - w|| \ge \big| ||v|| - ||w|| \big|$.
(b) $||u - v||^2 + ||u + v||^2 = 2(||u||^2 + ||v||^2)$.

**Solution:**
(a) **True.** (This is the reverse triangle inequality).
*Proof:* Note that $v = (v - w) + w$. By the standard triangle inequality, $||v|| = ||(v - w) + w|| \le ||v - w|| + ||w||$.
Subtracting $||w||$ from both sides gives $||v|| - ||w|| \le ||v - w||$.
Similarly, $w = (w - v) + v \implies ||w|| \le ||w - v|| + ||v|| \implies ||w|| - ||v|| \le ||w - v|| = ||v - w||$.
Since $||v - w||$ is greater than or equal to both $||v|| - ||w||$ and $-(||v|| - ||w||)$, we conclude $||v - w|| \ge \big| ||v|| - ||w|| \big|$.

(b) **True.** (This is the Parallelogram Law).
*Proof:* Remember that for any real vector space, the squared norm can be written using the dot product: $||x||^2 = \langle x, x \rangle$.
$||u - v||^2 + ||u + v||^2 = \langle u - v, u - v \rangle + \langle u + v, u + v \rangle$
$= (\langle u, u \rangle - 2\langle u, v \rangle + \langle v, v \rangle) + (\langle u, u \rangle + 2\langle u, v \rangle + \langle v, v \rangle)$
$= (||u||^2 - 2\langle u, v \rangle + ||v||^2) + (||u||^2 + 2\langle u, v \rangle + ||v||^2)$
$= 2||u||^2 + 2||v||^2 = 2(||u||^2 + ||v||^2)$.

## Exercise 5
**Statement:** Describe these sets of point of the plane $\mathbb{R}^2$:
(a) Those at a fixed distance $r > 0$ to the point $(a, b)$.
(b) Those at the same distance to the point $(a, 0)$ as to the $Y$-axis.
(c) The points $(x, y)$ such that $x^2 + y^2 = 2x$.
(d) The points $(x, y)$ such that $x^2 - y^2 = 2x$.

**Solution:**
(a) The set of points at a constant distance $r$ from a fixed point $(a, b)$ is a **circle** of radius $r$ centered at $(a, b)$. Its equation is $(x - a)^2 + (y - b)^2 = r^2$.

(b) The distance to $(a, 0)$ is $\sqrt{(x - a)^2 + y^2}$. The distance to the Y-axis is $|x|$.
Equating them: $\sqrt{(x - a)^2 + y^2} = |x| \implies (x - a)^2 + y^2 = x^2 \implies x^2 - 2ax + a^2 + y^2 = x^2 \implies y^2 = 2ax - a^2 = 2a\left(x - \frac{a}{2}\right)$.
This describes a **parabola** opening to the right (if $a > 0$) or left (if $a < 0$), with its vertex at $(a/2, 0)$ and its focus at $(a, 0)$. The directrix is the Y-axis.

(c) Consider $x^2 + y^2 = 2x \implies x^2 - 2x + y^2 = 0 \implies x^2 - 2x + 1 - 1 + y^2 = 0 \implies (x - 1)^2 + y^2 = 1$.
This describes a **circle** of radius $1$ centered at $(1, 0)$.

(d) Consider $x^2 - y^2 = 2x \implies x^2 - 2x - y^2 = 0 \implies (x - 1)^2 - y^2 = 1$.
This describes a **hyperbola** with center at $(1, 0)$, transverse axis along the X-axis (horizontal), vertices at $(0, 0)$ and $(2, 0)$, and asymptotes $y = \pm(x - 1)$.

## Exercise 6
**Statement:** Give a geometric description of this subset of $\mathbb{R}^3$:
$\{ (x,y,z) \in \mathbb{R}^3 : x^2 + y^2 + z^2 = 2x + 2y \}$.

**Solution:**
We start by completing the squares for $x$ and $y$.
$x^2 - 2x + y^2 - 2y + z^2 = 0$
Add $1$ for $x$ and $1$ for $y$ to both sides:
$(x^2 - 2x + 1) + (y^2 - 2y + 1) + z^2 = 2$
$(x - 1)^2 + (y - 1)^2 + z^2 = (\sqrt{2})^2$
This is the equation of a **sphere** in $\mathbb{R}^3$.
Its center is $(1, 1, 0)$ and its radius is $R = \sqrt{2}$.
