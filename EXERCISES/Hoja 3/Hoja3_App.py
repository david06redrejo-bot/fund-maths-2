import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Hoja 3 - Fundamentals of Math II", layout="wide")
st.title("Interactive Solutions: Hoja 3")
st.sidebar.header("Select Exercise")
exercise = st.sidebar.radio("Go to", [f"Exercise {i}" for i in range(1, 9)])

if exercise == "Exercise 1":
    st.header("Exercise 1: Plane Curves")
    choice = st.selectbox(
        "Curve",
        [
            "(b) t->(t,t)",
            "(c) t->(t,t^2)",
            "(d) t->(t^2,t^3)",
            "(e) t->(sin 2pi t, cos 2pi t)",
            "(f) t->(t-sint, 1-cost)",
            "(i) t->(e^-t cost, e^-t sint)",
        ],
    )
    t = np.linspace(-3, 3, 500)

    if "(b)" in choice:
        x, y = t, t
    elif "(c)" in choice:
        x, y = t, t**2
    elif "(d)" in choice:
        x, y = t**2, t**3
    elif "(e)" in choice:
        x, y = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
    elif "(f)" in choice:
        x, y = t - np.sin(t), 1 - np.cos(t)
    elif "(i)" in choice:
        t_pos = np.linspace(0, 10, 500)
        x, y = np.exp(-t_pos) * np.cos(t_pos), np.exp(-t_pos) * np.sin(t_pos)

    fig = go.Figure(data=go.Scatter(x=x, y=y, mode="lines"))
    fig.update_layout(xaxis_title="x", yaxis_title="y", aspectratio=dict(x=1, y=1))
    st.plotly_chart(fig)

elif exercise == "Exercise 2":
    st.header("Exercise 2: Tangent Vector and Line")
    st.write(
        "Curve (i): $r(t) = (e^{-t} \cos t, e^{-t} \sin t)$. Point $P=(1,0) \\implies t=0$."
    )
    st.write("Tangent vector $r'(0) = (-1, 1)$. Tangent line: $x + y = 1$")

    t = np.linspace(0, 5, 200)
    x, y = np.exp(-t) * np.cos(t), np.exp(-t) * np.sin(t)
    fig = go.Figure(data=go.Scatter(x=x, y=y, mode="lines", name="Curve"))

    # Tangent line
    t_lin = np.linspace(-1, 2, 50)
    fig.add_trace(
        go.Scatter(x=1 - t_lin, y=t_lin, mode="lines", name="Tangent Line at P")
    )
    fig.add_trace(
        go.Scatter(x=[1], y=[0], mode="markers", name="P(1,0)", marker=dict(size=10))
    )

    st.plotly_chart(fig)

elif exercise == "Exercise 3":
    st.header("Exercise 3: 3D Curves")
    choice = st.selectbox(
        "Curve",
        [
            "(1) t->(t,t,t)",
            "(2) t->(t,t^2,t^3)",
            "(3) t->(sin 2pi t, cos 2pi t, 1)",
            "(4) t->(sin 2pi t, cos 2pi t, t)",
            "(5) t->(e^-t sint, e^-t cost, e^-t)",
        ],
    )
    t = np.linspace(-2, 2, 500)

    if "(1)" in choice:
        x, y, z = t, t, t
    elif "(2)" in choice:
        x, y, z = t, t**2, t**3
    elif "(3)" in choice:
        x, y, z = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t), np.ones_like(t)
    elif "(4)" in choice:
        x, y, z = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t), t
    elif "(5)" in choice:
        t_pos = np.linspace(0, 10, 500)
        x, y, z = (
            np.exp(-t_pos) * np.sin(t_pos),
            np.exp(-t_pos) * np.cos(t_pos),
            np.exp(-t_pos),
        )

    fig = go.Figure(data=go.Scatter3d(x=x, y=y, z=z, mode="lines"))
    st.plotly_chart(fig)

elif exercise == "Exercise 4":
    st.header("Exercise 4: 3D Tangent Line")
    st.write(
        "Curve: $r(t) = (e^{-t} \sin t, e^{-t} \cos t, e^{-t})$. Point $P=(0,1,1) \\implies t=0$."
    )
    st.write("Tangent vector $r'(0) = (1, -1, -1)$. Line: $x = -(y-1) = -(z-1)$")

    t_pos = np.linspace(-1, 5, 200)
    x, y, z = (
        np.exp(-t_pos) * np.sin(t_pos),
        np.exp(-t_pos) * np.cos(t_pos),
        np.exp(-t_pos),
    )
    fig = go.Figure(data=go.Scatter3d(x=x, y=y, z=z, mode="lines", name="Curve"))

    t_lin = np.linspace(-1, 1, 50)
    fig.add_trace(
        go.Scatter3d(
            x=t_lin, y=1 - t_lin, z=1 - t_lin, mode="lines", name="Tangent Line at P"
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=[0], y=[1], z=[1], mode="markers", name="P(0,1,1)", marker=dict(size=5)
        )
    )

    st.plotly_chart(fig)

elif exercise == "Exercise 5":
    st.header("Exercise 5: Domains of Functions")
    st.write("Visualizations of valid domains.")
    choice = st.selectbox(
        "Function",
        [
            "f(x,y) = sqrt(1-x+y)",
            "f_1(x,y) = 1/sqrt(16-x^2-y^2)",
            "g(x,y) = 2xy/(x^2+y^2)",
        ],
    )
    if "sqrt(1-x+y)" in choice:
        st.write("Domain: $y \ge x - 1$")
        x = np.linspace(-5, 5, 50)
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=x,
                y=x - 1,
                mode="lines",
                name="y = x - 1",
                fill="tonexty",
                fillcolor="rgba(0,100,250,0.2)",
            )
        )
        fig.update_layout(yaxis=dict(range=[-5, 5]))
        st.plotly_chart(fig)
    elif "1/sqrt(16" in choice:
        st.write("Domain: $x^2 + y^2 < 16$ (Open disk of radius 4)")
        theta = np.linspace(0, 2 * np.pi, 100)
        fig = go.Figure(
            data=go.Scatter(
                x=4 * np.cos(theta), y=4 * np.sin(theta), mode="lines", fill="toself"
            )
        )
        st.plotly_chart(fig)

elif exercise == "Exercise 6":
    st.header("Exercise 6: Level Curves")
    st.write(
        "Level curves of $f(x,y) = \sqrt{1-x+y}$ and $f_1(x,y) = 1/\sqrt{16-x^2-y^2}$"
    )
    choice = st.radio("Function:", ["f", "f1"])

    x, y = np.meshgrid(np.linspace(-5, 5, 100), np.linspace(-5, 5, 100))
    if choice == "f":
        Z = np.where(1 - x + y >= 0, np.sqrt(1 - x + y), np.nan)
        fig = go.Figure(
            data=go.Contour(
                x=x[0], y=y[:, 0], z=Z, contours=dict(start=0, end=4, size=0.5)
            )
        )
    else:
        Z = np.where(x**2 + y**2 < 16, 1 / np.sqrt(16 - x**2 - y**2), np.nan)
        fig = go.Figure(
            data=go.Contour(
                x=x[0], y=y[:, 0], z=Z, contours=dict(start=0.25, end=2, size=0.25)
            )
        )
    st.plotly_chart(fig)

elif exercise == "Exercise 7":
    st.header("Exercise 7: Level Surfaces")
    st.write("Level surfaces of $F(x,y,z) = x^2+y^2+4z^2 = c$ (Ellipsoids for c>0)")
    c = st.slider("c", 0.1, 10.0, 4.0)
    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 50)
    x = np.sqrt(c) * np.outer(np.cos(u), np.sin(v))
    y = np.sqrt(c) * np.outer(np.sin(u), np.sin(v))
    z = (np.sqrt(c) / 2) * np.outer(np.ones(np.size(u)), np.cos(v))

    fig = go.Figure(data=[go.Surface(x=x, y=y, z=z)])
    st.plotly_chart(fig)

elif exercise == "Exercise 8":
    st.header("Exercise 8: Gradient")
    st.write("Compute the gradient. E.g., $f(x,y) = xy \\implies \\nabla f = (y, x)$.")
    x, y = np.meshgrid(np.linspace(-3, 3, 20), np.linspace(-3, 3, 20))
    fig = go.Figure(
        data=go.Cone(
            x=x.flatten(),
            y=y.flatten(),
            z=np.zeros_like(x.flatten()),
            u=y.flatten(),
            v=x.flatten(),
            w=np.zeros_like(x.flatten()),
        )
    )
    st.plotly_chart(fig)
