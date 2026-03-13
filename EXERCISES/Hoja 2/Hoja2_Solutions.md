# Fundamentals of Mathematics II - Solutions: List 2

## Exercise 1
**Statement:** Find cartesian and parametric equations for these lines:
(a) The line through the points $(1, 2)$ and $(3, 1)$;
(b) The line through $(1, 1)$ with direction vector equal to $(0, 1)$.
(c) The line through the points $(-1, 0, 2)$ and $(3, 3, 1)$;
(d) The line through $(\sqrt{2}, 1, -\pi)$ with direction vector equal to $(0, 1, e)$.

**Solution:**
(a) 
- Direction vector $\vec{v} = (3, 1) - (1, 2) = (2, -1)$.
- Parametric equations: $x(t) = 1 + 2t$, $y(t) = 2 - t$, for $t \in \mathbb{R}$.
- Cartesian equation: $\frac{x - 1}{2} = \frac{y - 2}{-1} \implies -x + 1 = 2y - 4 \implies x + 2y - 5 = 0$.

(b) 
- Direction vector $\vec{v} = (0, 1)$.
- Parametric equations: $x(t) = 1$, $y(t) = 1 + t$, for $t \in \mathbb{R}$.
- Cartesian equation: Since $x$ is constant, the cartesian equation is simply $x = 1$.

(c) 
- Direction vector $\vec{v} = (3, 3, 1) - (-1, 0, 2) = (4, 3, -1)$.
- Parametric equations: $x(t) = -1 + 4t$, $y(t) = 3t$, $z(t) = 2 - t$, for $t \in \mathbb{R}$.
- Cartesian/Symmetric equations: $\frac{x + 1}{4} = \frac{y}{3} = \frac{z - 2}{-1}$.

(d) 
- Direction vector $\vec{v} = (0, 1, e)$.
- Parametric equations: $x(t) = \sqrt{2}$, $y(t) = 1 + t$, $z(t) = -\pi + et$, for $t \in \mathbb{R}$.
- Cartesian equations: $x = \sqrt{2}$ and $\frac{y - 1}{1} = \frac{z + \pi}{e} \implies ex - e = z + \pi$ is not correct because $x$ is independent. The intersection is the planes $x = \sqrt{2}$ and $e(y - 1) = z + \pi$.

## Exercise 2
**Statement:** Compute the measure of the angles given by the lines $r_1$ and $r_2$ given by these equations:
$r_1 : x + 2y + 3z + 4 = 0, \ 4x + 3y + 2z + 1 = 0$
$r_2 : 5x + y - z + 1 = 0, \ -x - y + z + 3 = 0$

**Solution:**
We must first find the direction vectors of $r_1$ and $r_2$ by taking the cross product of the normal vectors of their defining planes.
For $r_1$:
- $\vec{n}_{11} = (1, 2, 3)$, $\vec{n}_{12} = (4, 3, 2)$
- $\vec{v}_1 = \vec{n}_{11} \times \vec{n}_{12} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 1 & 2 & 3 \\ 4 & 3 & 2 \end{vmatrix} = (4 - 9)\mathbf{i} - (2 - 12)\mathbf{j} + (3 - 8)\mathbf{k} = (-5, 10, -5)$
- We can simplify this direction vector by dividing by $-5$: $\vec{v}_1' = (1, -2, 1)$.

For $r_2$:
- $\vec{n}_{21} = (5, 1, -1)$, $\vec{n}_{22} = (-1, -1, 1)$
- $\vec{v}_2 = \vec{n}_{21} \times \vec{n}_{22} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 5 & 1 & -1 \\ -1 & -1 & 1 \end{vmatrix} = (1 - 1)\mathbf{i} - (5 - 1)\mathbf{j} + (-5 + 1)\mathbf{k} = (0, -4, -4)$
- We can simplify this direction vector by dividing by $-4$: $\vec{v}_2' = (0, 1, 1)$.

Now find the angle $\theta$:
$\cos(\theta) = \frac{|\vec{v}_1' \cdot \vec{v}_2'|}{||\vec{v}_1'|| ||\vec{v}_2'||} = \frac{|1(0) - 2(1) + 1(1)|}{\sqrt{1^2 + (-2)^2 + 1^2} \sqrt{0^2 + 1^2 + 1^2}} = \frac{|-1|}{\sqrt{6}\sqrt{2}} = \frac{1}{\sqrt{12}} = \frac{1}{2\sqrt{3}}$
$\theta = \arccos\left(\frac{1}{2\sqrt{3}}\right) \approx 73.22^\circ$ or $1.278 \text{ radians}$.

## Exercise 3
**Statement:** Find all vectors in $\mathbb{R}^3$ which are perpendicular to the line given by the equations:
$5x + y - z + 1 = 0, \ -x - y + z + 3 = 0$

**Solution:**
This is the same line $r_2$ from the previous problem. Its direction vector is $\vec{v} = (0, 1, 1)$.
A vector $\vec{u} = (x, y, z)$ is perpendicular to this line if $\vec{u} \cdot \vec{v} = 0$:
$(x, y, z) \cdot (0, 1, 1) = 0 \implies y + z = 0 \implies z = -y$.
Therefore, all such vectors are of the form $(x, y, -y)$ for any real numbers $x$ and $y$. This describes a 2-dimensional vector subspace (a plane through the origin).

## Exercise 4
**Statement:** Compute $v \times w$ for $v = (-1, 2, 3)$ and $w = (6, 1, 0)$. Find all vectors which are orthogonal to $v$. Provide a description of all vectors of modulus 1 in $\mathbb{R}^3$ as well as the subset of those which are orthogonal to $w$. (Here all vectors are supposed to start at $(0,0,0) \in \mathbb{R}^3$).

**Solution:**
1. Cross product:
$v \times w = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -1 & 2 & 3 \\ 6 & 1 & 0 \end{vmatrix} = (0 - 3)\mathbf{i} - (0 - 18)\mathbf{j} + (-1 - 12)\mathbf{k} = (-3, 18, -13)$.
2. All vectors $\vec{u} = (x,y,z)$ orthogonal to $v$:
$\vec{u} \cdot \vec{v} = 0 \implies -x + 2y + 3z = 0$. These vectors form a plane through the origin with normal vector $v$.
3. All vectors of modulus 1 in $\mathbb{R}^3$:
These vectors satisfy $||\vec{u}||^2 = x^2 + y^2 + z^2 = 1$. This traces out the unit sphere $S^2$ centered at the origin.
4. Subset of unit vectors orthogonal to $w$:
They must satisfy both $x^2 + y^2 + z^2 = 1$ and $(x, y, z) \cdot (6, 1, 0) = 0 \implies 6x + y = 0$.
The intersection of the unit sphere and the plane $6x + y = 0$ forms a great circle on the sphere.

## Exercise 5
**Statement:** Which of the points $P = (3, 2, 1)$, $Q = (2, 3, 1)$ and $R = (1, 4, 1)$ lie on the plane
$3(x - 1) + 4y - 5(z + 2) = 0$?

**Solution:**
Substitute the coordinates of each point into the plane equation. Let $f(x,y,z) = 3(x - 1) + 4y - 5(z + 2)$.
- For $P(3, 2, 1)$: $f(3,2,1) = 3(3 - 1) + 4(2) - 5(1 + 2) = 3(2) + 8 - 5(3) = 6 + 8 - 15 = -1 \neq 0$. (Does not lie on plane).
- For $Q(2, 3, 1)$: $f(2,3,1) = 3(2 - 1) + 4(3) - 5(1 + 2) = 3(1) + 12 - 5(3) = 3 + 12 - 15 = 0$. (**Lies on plane**).
- For $R(1, 4, 1)$: $f(1,4,1) = 3(1 - 1) + 4(4) - 5(1 + 2) = 0 + 16 - 15 = 1 \neq 0$. (Does not lie on plane).

## Exercise 6
**Statement:** Find an equation for the plane which satisfies the given conditions:
(a) Passes through the point $P = (1, -2, 3)$ and is perpendicular to $\vec{OP}$.
(b) Passes through the point $P = (2, 1, 1)$ and it is parallel to the plane $3x - 2y + 5z - 2 = 0$.
(c) Passes through the point $P = (1, 3, 1)$ and contains the line $L(t) = (t, t, -2 + t)$.
(d) Passes through the points $P_1 = (3, -4, 1)$, $P_2 = (3, 2, 1)$, $P_3 = (1, 1, -2)$.

**Solution:**
(a) The normal vector is $\vec{n} = \vec{OP} = (1, -2, 3)$. 
The equation is $(x - 1) - 2(y + 2) + 3(z - 3) = 0 \implies x - 2y + 3z - 14 = 0$.
(b) Parallel planes share the same normal vector. Thus $\vec{n} = (3, -2, 5)$.
The equation is $3(x - 2) - 2(y - 1) + 5(z - 1) = 0 \implies 3x - 2y + 5z - 9 = 0$.
(c) The line passes through $A = (0, 0, -2)$ (when $t=0$) and has direction $\vec{v} = (1, 1, 1)$.
We find another directional vector on the plane by connecting $A$ on the line to $P$: $\vec{AP} = P - A = (1, 3, 3)$.
The normal vector is $\vec{n} = \vec{v} \times \vec{AP} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 1 & 1 & 1 \\ 1 & 3 & 3 \end{vmatrix} = (0, -2, 2)$.
We can scale this to $\vec{n}' = (0, -1, 1)$.
Using point $A(0,0,-2)$: $-(y - 0) + 1(z + 2) = 0 \implies -y + z + 2 = 0$.
(d) Find two vectors in the plane: $\vec{P_1P_2} = (0, 6, 0)$ and $\vec{P_1P_3} = (-2, 5, -3)$.
The normal vector is $\vec{n} = \vec{P_1P_2} \times \vec{P_1P_3} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 0 & 6 & 0 \\ -2 & 5 & -3 \end{vmatrix} = -18\mathbf{i} - 0\mathbf{j} + 12\mathbf{k} = (-18, 0, 12)$.
Scale by $-1/6$: $\vec{n}' = (3, 0, -2)$.
Using point $P_2(3,2,1)$: $3(x - 3) - 2(z - 1) = 0 \implies 3x - 2z - 7 = 0$.

## Exercise 7
**Statement:** Let $\pi$ be a plane with normal vector $\vec{n}$, and fix a point $P$ in $\pi$. Describe the sets of all points $Q$ in $\pi$ such that 
$(\vec{n} + \vec{PQ}) \perp (\vec{n} - \vec{PQ})$

**Solution:**
Two vectors are perpendicular if their dot product is zero:
$(\vec{n} + \vec{PQ}) \cdot (\vec{n} - \vec{PQ}) = 0$
Expanding the dot product gives:
$\vec{n} \cdot \vec{n} - \vec{n} \cdot \vec{PQ} + \vec{PQ} \cdot \vec{n} - \vec{PQ} \cdot \vec{PQ} = 0$
$||\vec{n}||^2 - ||\vec{PQ}||^2 = 0 \implies ||\vec{PQ}||^2 = ||\vec{n}||^2 \implies ||\vec{PQ}|| = ||\vec{n}||$
Since $Q$ is restricted to lie in the plane $\pi$, the set of points $Q$ satisfying this condition are all points in $\pi$ that are at a constant distance $||\vec{n}||$ from the fixed point $P$. This geometrically describes a **circle** on the plane $\pi$, centered at $P$, with radius equal to the magnitude of the normal vector $||\vec{n}||$.
