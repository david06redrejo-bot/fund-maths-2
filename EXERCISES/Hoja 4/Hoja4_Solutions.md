# Fundamentals of Mathematics II - Solutions: List 4

## Exercise 1
**Statement:** Compute the directional derivatives of the following functions at the given points in the indicated directions:
a) $f(x,y) = x + 2xy - 3y^2, \quad P = (1, 2), \quad v = (3/5, 4/5)$.
b) $g(x,y) = \log\sqrt{x^2 + y^2}, \quad P = (1, 0), \quad v = \frac{1}{\sqrt{5}}(2, 1)$.
c) $h(x,y) = \sin x + \cos y, \quad P = (0, \pi), \quad v = (0, 1)$.
d) $k(x,y) = e^{2xy^2}, \quad P = (0, 1), \quad v = (1, 0)$.

**Solution:**
The directional derivative is $D_v f(P) = \nabla f(P) \cdot v$, as long as $v$ is a unit vector.
(a) $\nabla f = (1 + 2y, 2x - 6y)$.
At $P(1,2)$, $\nabla f(1,2) = (1+4, 2-12) = (5, -10)$.
$v = (3/5, 4/5)$ is a unit vector.
$D_v f(1,2) = (5, -10) \cdot (3/5, 4/5) = 3 - 8 = -5$.

(b) $g(x,y) = \frac{1}{2} \log(x^2+y^2)$. $\nabla g = \left(\frac{x}{x^2+y^2}, \frac{y}{x^2+y^2}\right)$.
At $P(1,0)$, $\nabla g(1,0) = (1, 0)$.
$v = (2/\sqrt{5}, 1/\sqrt{5})$ is a unit vector.
$D_v g(1,0) = (1, 0) \cdot (2/\sqrt{5}, 1/\sqrt{5}) = \frac{2}{\sqrt{5}}$.

(c) $\nabla h = (\cos x, -\sin y)$.
At $P(0,\pi)$, $\nabla h(0,\pi) = (1, 0)$.
$v = (0, 1)$ is a unit vector.
$D_v h(0,\pi) = (1, 0) \cdot (0, 1) = 0$.

(d) $\nabla k = (2y^2 e^{2xy^2}, 4xy e^{2xy^2})$.
At $P(0,1)$, $\nabla k(0,1) = (2 e^0, 0 e^0) = (2, 0)$.
$v = (1, 0)$ is a unit vector.
$D_v k(0,1) = (2, 0) \cdot (1, 0) = 2$.

## Exercise 2
**Statement:** Find the cartesian equations of the tangent planes to the plots of the following functions at the given points.
a) $f(x,y) = \arctan(x/y), \quad P = (1, \sqrt{3}, \pi/6)$.
b) $g(x,y) = \frac{1}{\sqrt{x^2 + y^2}}, \quad P = (1, 0, 1)$.

**Solution:**
The tangent plane to $z = f(x,y)$ at $(x_0, y_0, z_0)$ is $z - z_0 = f_x(x_0,y_0)(x - x_0) + f_y(x_0,y_0)(y - y_0)$.
(a) $f_x = \frac{1}{1+(x/y)^2} \cdot \frac{1}{y} = \frac{y}{x^2+y^2}$.
$f_y = \frac{1}{1+(x/y)^2} \cdot \left(-\frac{x}{y^2}\right) = \frac{-x}{x^2+y^2}$.
Evaluating at $(1, \sqrt{3})$: $x^2+y^2 = 4$. $f_x(1, \sqrt{3}) = \frac{\sqrt{3}}{4}$. $f_y(1, \sqrt{3}) = -\frac{1}{4}$.
Equation: $z - \frac{\pi}{6} = \frac{\sqrt{3}}{4}(x - 1) - \frac{1}{4}(y - \sqrt{3})$.
Simplifying: $\frac{\sqrt{3}}{4}x - \frac{1}{4}y - z = \frac{\sqrt{3}}{4} - \frac{\sqrt{3}}{4} - \frac{\pi}{6} \implies \sqrt{3}x - y - 4z + \frac{2\pi}{3} = 0$.

(b) $g_x = -\frac{1}{2}(x^2+y^2)^{-3/2} (2x) = \frac{-x}{(x^2+y^2)^{3/2}}$.
$g_y = \frac{-y}{(x^2+y^2)^{3/2}}$.
Evaluating at $(1, 0)$: $g_x = -1$, $g_y = 0$.
Equation: $z - 1 = -1(x - 1) + 0(y - 0) \implies z - 1 = -x + 1 \implies x + z - 2 = 0$.

## Exercise 3
**Statement:** For each of the following surfaces in $\mathbb{R}^3$ find the tangent plane and the normal line at the given points:
a) $x^2 + y^2 + z^2 = 3, \quad P = (1, -1, 1)$.
b) $\cos z = \sin(x+y), \quad P = (\pi/2, \pi/2, \pi/2)$.
c) $x^2 + z^2 = 4y, \quad P = (4, 8, 4)$.
d) $xyz = 1, \quad P = (1, 1, 1)$.
e) $z = \cos x \cos y, \quad P = (0, \pi/2, 0)$.
f) $x^2 - y^2 = z^2, \quad P = (-3, 1, 2\sqrt{2})$.

**Solution:**
For a surface $F(x,y,z) = c$, the normal vector is $\vec{n} = \nabla F(P)$. The tangent plane is $\vec{n} \cdot (\vec{r} - P) = 0$, and normal line is $\vec{r}(t) = P + t\vec{n}$.
(a) $F = x^2+y^2+z^2$. $\nabla F = (2x, 2y, 2z)$. At $P$: $(2,-2,2) \sim (1,-1,1)$.
Plane: $1(x-1) - 1(y+1) + 1(z-1) = 0 \implies x - y + z = 3$.
Line: $(1,-1,1) + t(1,-1,1)$.

(b) $F = \sin(x+y) - \cos z$. $\nabla F = (\cos(x+y), \cos(x+y), \sin z)$.
At $P$: $\cos(\pi) = -1, \sin(\pi/2) = 1$. $\vec{n} = (-1, -1, 1)$.
Plane: $-(x - \pi/2) - (y - \pi/2) + (z - \pi/2) = 0 \implies x + y - z = \pi/2$.
Line: $(\pi/2, \pi/2, \pi/2) + t(-1,-1,1)$.

(c) $F = x^2 - 4y + z^2$. $\nabla F = (2x, -4, 2z)$. At $P$: $(8,-4,8) \sim (2,-1,2)$.
Plane: $2(x-4) - 1(y-8) + 2(z-4) = 0 \implies 2x - y + 2z = 8$.
Line: $(4,8,4) + t(2,-1,2)$.

(d) $F = xyz$. $\nabla F = (yz, xz, xy)$. At $P$: $(1,1,1)$.
Plane: $1(x-1) + 1(y-1) + 1(z-1) = 0 \implies x + y + z = 3$.
Line: $(1,1,1) + t(1,1,1)$.

(e) $F = \cos x \cos y - z$. $\nabla F = (-\sin x \cos y, -\cos x \sin y, -1)$.
At $P(0, \pi/2, 0)$: $\nabla F = (0 \cdot 0, -1 \cdot 1, -1) = (0, -1, -1)$.
Plane: $0(x) - 1(y-\pi/2) - 1(z) = 0 \implies y + z = \pi/2$.
Line: $(0, \pi/2, 0) + t(0, -1, -1)$.

(f) $F = x^2 - y^2 - z^2$. $\nabla F = (2x, -2y, -2z)$. At $P(-3, 1, 2\sqrt{2})$: $\nabla F = (-6, -2, -4\sqrt{2}) \sim (3, 1, 2\sqrt{2})$.
Plane: $3(x+3) + 1(y-1) + 2\sqrt{2}(z-2\sqrt{2}) = 0 \implies 3x + y + 2\sqrt{2}z = 0$.
Line: $(-3, 1, 2\sqrt{2}) + t(3, 1, 2\sqrt{2})$.

## Exercise 4
**Statement:** Compute the Jacobian matrix of each of these maps:
a) $f: \mathbb{R}^2 \to \mathbb{R}^2, (x,y) \to (y, x)$.
b) $g: \mathbb{R}^2 \to \mathbb{R}^3, (x,y) \to (x e^y + \cos y, x, x + e^y)$.

**Solution:**
(a) $J = \begin{pmatrix} \frac{\partial f_1}{\partial x} & \frac{\partial f_1}{\partial y} \\ \frac{\partial f_2}{\partial x} & \frac{\partial f_2}{\partial y} \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.

(b) $J = \begin{pmatrix} \frac{\partial g_1}{\partial x} & \frac{\partial g_1}{\partial y} \\ \frac{\partial g_2}{\partial x} & \frac{\partial g_2}{\partial y} \\ \frac{\partial g_3}{\partial x} & \frac{\partial g_3}{\partial y} \end{pmatrix} = \begin{pmatrix} e^y & x e^y - \sin y \\ 1 & 0 \\ 1 & e^y \end{pmatrix}$.

## Exercise 5
**Statement:** Use the chain rule to compute $\partial h / \partial x$, where $h(x,y) = f(u(x,y), v(x,y))$ and $f, u, v$ are given as follows:
(a) $f(u,v) = u^2 + v^2, \ u(x,y) = xy, \ v(x,y) = x + y$.
(b) $f(u,v) = \frac{u^2+v^2}{u^2-v^2}, \ u(x,y) = -x - y, \ v(x,y) = xy$.
(c) $f(u,v) = \sqrt{u^2 + 2uv}, \ u(x,y) = \cos(xy), \ v(x,y) = \sin(xy)$.
(d) $f(u,v) = \sqrt{v^2 + 2uv}, \ u(x,y) = \sin(xy), \ v(x,y) = \cos(xy)$.
(e) $f(u,v) = \log(u^2 + v^2), \ u(x,y) = \sqrt{xy}, \ v(x,y) = \sqrt{x^2 + y^2 - xy}$.
(f) $f(u,v) = e^{uv}, \ u(x,y) = e^{xy}, \ v(x,y) = x^2y - xy^2$.

**Solution:**
Rule: $\frac{\partial h}{\partial x} = \frac{\partial f}{\partial u}\frac{\partial u}{\partial x} + \frac{\partial f}{\partial v}\frac{\partial v}{\partial x}$.
(a) $f_u = 2u, f_v = 2v$. $u_x = y, v_x = 1$. $\partial h/\partial x = 2uy + 2v = 2xy^2 + 2(x+y)$.
(b) $f_u = \frac{-4uv^2}{(u^2-v^2)^2}, f_v = \frac{4u^2v}{(u^2-v^2)^2}$. $u_x = -1, v_x = y$.
$\partial h/\partial x = \frac{4uv^2}{(u^2-v^2)^2} + \frac{4u^2vy}{(u^2-v^2)^2}$.
(c) $f_u = \frac{u+v}{\sqrt{u^2+2uv}}, f_v = \frac{u}{\sqrt{u^2+2uv}}$. $u_x = -y\sin(xy), v_x = y\cos(xy)$.
$\partial h/\partial x = \frac{-y(u+v)\sin(xy) + yu\cos(xy)}{\sqrt{u^2+2uv}}$.
(d) $f_u = \frac{v}{\sqrt{v^2+2uv}}, f_v = \frac{u+v}{\sqrt{v^2+2uv}}$. $u_x = y\cos(xy), v_x = -y\sin(xy)$.
$\partial h/\partial x = \frac{yv\cos(xy) - y(u+v)\sin(xy)}{\sqrt{v^2+2uv}}$.
(e) Note that $u^2+v^2 = xy + x^2+y^2-xy = x^2+y^2$. So $h(x,y) = \log(x^2+y^2)$.
By chain rule directly on it: $\partial h/\partial x = \frac{2x}{x^2+y^2}$.
(f) $f_u = v e^{uv}, f_v = u e^{uv}$. $u_x = y e^{xy}, v_x = 2xy - y^2$.
$\partial h/\partial x = e^{uv} (v u_x + u v_x) = e^{e^{xy}(x^2y - xy^2)} [ (x^2y-xy^2)y e^{xy} + e^{xy}(2xy-y^2) ]$.

## Exercise 6
**Statement:** Consider the maps $g: \mathbb{R}^2 \to \mathbb{R}^2$ and $h: \mathbb{R}^2 \to \mathbb{R}$ given by
$g(x,y) = (x^2+y, x-y^2)$ and $h(x,y) = (x^2+y)^3 - (x-y^2)^4$.
(a) Compute the differential matrix $Dg(1,0)$.
(b) Find a function $f(u,v)$ such that $h(x,y) = f(g(x,y))$ and compute the gradient vector $\nabla f(1,1)$.
(c) Check that $\nabla h(1,0) = (2,3)$.
(d) Find the equation of the tangent plane to the plot $z = h(x,y)$ at the point $(1, 0, 0)$.

**Solution:**
(a) $Dg(x,y) = \begin{pmatrix} 2x & 1 \\ 1 & -2y \end{pmatrix} \implies Dg(1,0) = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$.
(b) Given $g_1 = x^2+y$ and $g_2 = x-y^2$, we can see $f(u,v) = u^3 - v^4$.
$\nabla f(u,v) = (3u^2, -4v^3)$. At $(1,1)$, $\nabla f(1,1) = (3, -4)$.
(c) Using the chain rule $\nabla h = \nabla f(g(x,y)) Dg(x,y)$.
For $(1,0)$, $g(1,0) = (1,1)$.
$\nabla h(1,0) = \nabla f(1,1) Dg(1,0) = (3, -4) \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix} = (3(2)-4(1), 3(1)-4(0)) = (2, 3)$. Correct.
(d) The tangent plane is $z - z_0 = h_x(P)(x-x_0) + h_y(P)(y-y_0)$.
$z_0 = h(1,0) = 0$. $\nabla h(1,0) = (2,3)$.
$z - 0 = 2(x-1) + 3(y-0) \implies 2x + 3y - z = 2$.

## Exercise 7
**Statement:** The *ideal gas law* is $PV = nRT$. Prove that:
$\frac{\partial V}{\partial T} \frac{\partial T}{\partial P} \frac{\partial P}{\partial V} = -1$.
The Van der Waals equation extends the ideal gas law:
$P = \frac{RT}{V-\beta} - \frac{\alpha}{V^2}$
Check that the previous formula still holds for the Van der Waals equation.

**Solution:**
For the ideal gas law:
$V = \frac{nRT}{P} \implies \frac{\partial V}{\partial T} = \frac{nR}{P}$.
$T = \frac{PV}{nR} \implies \frac{\partial T}{\partial P} = \frac{V}{nR}$.
$P = \frac{nRT}{V} \implies \frac{\partial P}{\partial V} = -\frac{nRT}{V^2}$.
Multiplying them: $\left(\frac{nR}{P}\right) \left(\frac{V}{nR}\right) \left(-\frac{nRT}{V^2}\right) = \frac{V}{P} \left(-\frac{P}{V}\right) = -1$.

For the Van der Waals equation (or any implicit function $F(P, V, T) = 0$):
Let $F(P, V, T) = P - \frac{RT}{V-\beta} + \frac{\alpha}{V^2} = 0$.
The implicit function theorem gives $\frac{\partial x}{\partial y} = -\frac{F_y}{F_x}$.
$\frac{\partial V}{\partial T} = -\frac{F_T}{F_V}$.
$\frac{\partial T}{\partial P} = -\frac{F_P}{F_T}$.
$\frac{\partial P}{\partial V} = -\frac{F_V}{F_P}$.
Multiplying them: $\left(-\frac{F_T}{F_V}\right) \left(-\frac{F_P}{F_T}\right) \left(-\frac{F_V}{F_P}\right) = (-1)^3 = -1$.
Thus it holds generically for the Van der Waals equation independently of taking explicit partials.
