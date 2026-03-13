import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Hoja 1 - Fundamentals of Math II", layout="wide")
st.title("Interactive Solutions: Hoja 1")
st.sidebar.header("Select Exercise")
exercise = st.sidebar.radio(
    "Go to",
    [
        "Exercise 1",
        "Exercise 2",
        "Exercise 3",
        "Exercise 4",
        "Exercise 5",
        "Exercise 6",
    ],
)

if exercise == "Exercise 1":
    st.header("Exercise 1: Triangle Parametrization")
    st.write("Parametrization for the sides of the triangle $x=0$, $y=0$, and $x+y=6$.")

    t = np.linspace(0, 6, 100)

    fig = go.Figure()
    # Side 1: y=0 (t, 0)
    fig.add_trace(
        go.Scatter(x=t, y=np.zeros_like(t), mode="lines", name="Side 1: (t, 0)")
    )
    # Side 2: x=0 (0, t)
    fig.add_trace(
        go.Scatter(x=np.zeros_like(t), y=t, mode="lines", name="Side 2: (0, t)")
    )
    # Side 3: x+y=6 (t, 6-t)
    fig.add_trace(go.Scatter(x=t, y=6 - t, mode="lines", name="Side 3: (t, 6-t)"))

    fig.update_layout(xaxis_title="X", yaxis_title="Y", aspectratio=dict(x=1, y=1))
    st.plotly_chart(fig)

elif exercise == "Exercise 2":
    st.header("Exercise 2: Measure of Angles")
    st.write("Compute angles between vectors or lines.")
    choice = st.selectbox(
        "Sub-exercise", ["(a) Vectors in 2D", "(b) Lines in 2D", "(c) Vectors in 3D"]
    )

    if choice.startswith("(a)"):
        v1 = np.array([2, 4])
        v2 = np.array([4, 2])
        st.write(f"**Vectors:** $v_1 = {v1}$, $v_2 = {v2}$")
        cos_theta = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
        st.write(
            f"$\cos(\\theta) = {cos_theta:.4f} \implies \\theta = {np.degrees(np.arccos(cos_theta)):.2f}^\circ$"
        )

        fig = go.Figure()
        fig.add_trace(
            go.Scatter(x=[0, v1[0]], y=[0, v1[1]], mode="lines+markers", name="v1(2,4)")
        )
        fig.add_trace(
            go.Scatter(x=[0, v2[0]], y=[0, v2[1]], mode="lines+markers", name="v2(4,2)")
        )
        fig.update_layout(
            xaxis_title="x",
            yaxis_title="y",
            xaxis=dict(range=[0, 5]),
            yaxis=dict(range=[0, 5]),
        )
        st.plotly_chart(fig)

    elif choice.startswith("(b)"):
        st.write("**Lines:** $r_1: x + 2y + 4 = 0$ and $r_2: 4x + 3y + 1 = 0$")
        n1, n2 = np.array([1, 2]), np.array([4, 3])
        cos_theta = np.abs(np.dot(n1, n2)) / (np.linalg.norm(n1) * np.linalg.norm(n2))
        st.write(
            f"Angle between normal vectors: $\cos(\\theta) = {cos_theta:.4f} \implies \\theta = {np.degrees(np.arccos(cos_theta)):.2f}^\circ$"
        )

        x_vals = np.linspace(-5, 5, 100)
        y1 = (-4 - x_vals) / 2
        y2 = (-1 - 4 * x_vals) / 3
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_vals, y=y1, mode="lines", name="r1"))
        fig.add_trace(go.Scatter(x=x_vals, y=y2, mode="lines", name="r2"))
        st.plotly_chart(fig)

    elif choice.startswith("(c)"):
        v1, v2 = np.array([2, 4, 7]), np.array([7, 4, -2])
        st.write(f"**Vectors:** $v_1 = {v1.tolist()}$, $v_2 = {v2.tolist()}$")
        cos_theta = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
        st.write(
            f"$\cos(\\theta) = {cos_theta:.4f} \implies \\theta = {np.degrees(np.arccos(cos_theta)):.2f}^\circ$"
        )

        fig = go.Figure(
            data=[
                go.Scatter3d(
                    x=[0, v1[0]],
                    y=[0, v1[1]],
                    z=[0, v1[2]],
                    mode="lines+markers",
                    name="v1",
                ),
                go.Scatter3d(
                    x=[0, v2[0]],
                    y=[0, v2[1]],
                    z=[0, v2[2]],
                    mode="lines+markers",
                    name="v2",
                ),
            ]
        )
        st.plotly_chart(fig)

elif exercise == "Exercise 3":
    st.header("Exercise 3: Dot Products & Orthogonality")
    st.write("This exercise involves direct computations.")
    st.write(
        "**(a)** Dot product of $(1/2, 1/\sqrt{2}) \cdot (1/\sqrt{2}, 1/2) = \sqrt{2}/2$"
    )
    st.write("**(b)** Line orthogonal to $x+y+z-1=0$, through $(3,1,-4)$.")
    st.write("Normal vector is $(1,1,1)$. Parametric: $(x,y,z) = (3+t, 1+t, -4+t)$")
    t = np.linspace(-5, 5, 20)
    fig = go.Figure(
        data=[go.Scatter3d(x=3 + t, y=1 + t, z=-4 + t, mode="lines", name="Line")]
    )
    fig.update_layout(scene=dict(xaxis_title="X", yaxis_title="Y", zaxis_title="Z"))
    st.plotly_chart(fig)

elif exercise == "Exercise 4":
    st.header("Exercise 4: Vector Inequalities")
    st.write("**(a)** Reverse Triangle Inequality: $||v-w|| \ge | ||v|| - ||w|| |$")
    st.write(
        "**(b)** Parallelogram Law: $||u-v||^2 + ||u+v||^2 = 2(||u||^2 + ||v||^2)$"
    )
    v_x = st.slider("v_x", -5.0, 5.0, 3.0)
    v_y = st.slider("v_y", -5.0, 5.0, 4.0)
    w_x = st.slider("w_x", -5.0, 5.0, 1.0)
    w_y = st.slider("w_y", -5.0, 5.0, 2.0)
    u = np.array([v_x, v_y])
    v = np.array([w_x, w_y])

    mag_u = np.linalg.norm(u)
    mag_v = np.linalg.norm(v)
    diff_mag_uv = np.abs(mag_u - mag_v)
    dist_uv = np.linalg.norm(u - v)

    st.write(f"Left side $||u-v||$ = {dist_uv:.2f}")
    st.write(f"Right side $| ||u|| - ||v|| |$ = {diff_mag_uv:.2f}")
    st.success("Inequality holds!" if dist_uv >= diff_mag_uv else "Error")

elif exercise == "Exercise 5":
    st.header("Exercise 5: Point Sets in $\mathbb{R}^2$")
    choice = st.selectbox(
        "Select Set",
        ["(a) Circle", "(b) Parabola", "(c) $x^2+y^2=2x$", "(d) $x^2-y^2=2x$"],
    )
    fig = go.Figure()

    if "(a)" in choice:
        st.write("Points at a fixed distance $r$ to $(a,b)$ form a circle.")
        a = st.slider("Center a", -5, 5, 0)
        b = st.slider("Center b", -5, 5, 0)
        r = st.slider("Radius r", 1, 10, 3)
        theta = np.linspace(0, 2 * np.pi, 100)
        x = a + r * np.cos(theta)
        y = b + r * np.sin(theta)
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines"))

    elif "(b)" in choice:
        st.write(
            "Points equidistant to $(a,0)$ and the Y-axis. This is a parabola: $y^2 = 2ax - a^2$"
        )
        a = st.slider("Focus offset a", 1, 10, 2)
        y = np.linspace(-10, 10, 100)
        x = (y**2 + a**2) / (2 * a)
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines"))

    elif "(c)" in choice:
        st.write(
            "$x^2+y^2=2x \implies (x-1)^2+y^2=1$. Circle centered at $(1,0)$ with radius $1$."
        )
        theta = np.linspace(0, 2 * np.pi, 100)
        x = 1 + np.cos(theta)
        y = np.sin(theta)
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines"))

    elif "(d)" in choice:
        st.write("$x^2-y^2=2x \implies (x-1)^2-y^2=1$. Hyperbola centered at $(1,0)$.")
        y1 = np.linspace(-5, 5, 100)
        x_right = 1 + np.sqrt(1 + y1**2)
        x_left = 1 - np.sqrt(1 + y1**2)
        fig.add_trace(go.Scatter(x=x_right, y=y1, mode="lines", name="Right branch"))
        fig.add_trace(go.Scatter(x=x_left, y=y1, mode="lines", name="Left branch"))

    fig.update_layout(
        xaxis_title="x", yaxis_title="y", xaxis=dict(scaleanchor="y", scaleratio=1)
    )
    st.plotly_chart(fig)

elif exercise == "Exercise 6":
    st.header("Exercise 6: Point set in $\mathbb{R}^3$")
    st.write("Subset of $\mathbb{R}^3$: $x^2+y^2+z^2 = 2x+2y$.")
    st.write(
        "This completes to a sphere: $(x-1)^2 + (y-1)^2 + z^2 = 2$. Center $(1,1,0)$ and radius $\sqrt{2}$."
    )

    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 50)
    x = 1 + np.sqrt(2) * np.outer(np.cos(u), np.sin(v))
    y = 1 + np.sqrt(2) * np.outer(np.sin(u), np.sin(v))
    z = 0 + np.sqrt(2) * np.outer(np.ones(np.size(u)), np.cos(v))

    fig = go.Figure(data=[go.Surface(x=x, y=y, z=z)])
    st.plotly_chart(fig)
