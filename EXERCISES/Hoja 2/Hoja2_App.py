import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Hoja 2 - Fundamentals of Math II", layout="wide")
st.title("Interactive Solutions: Hoja 2")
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
        "Exercise 7",
    ],
)

if exercise == "Exercise 1":
    st.header("Exercise 1: Lines in Space")
    st.write("Visualizations of the four lines.")
    choice = st.selectbox(
        "Line",
        [
            "(a) Points (1,2), (3,1)",
            "(b) Point (1,1), dir (0,1)",
            "(c) Points (-1,0,2), (3,3,1)",
            "(d) Point (sqrt2,1,-pi), dir (0,1,e)",
        ],
    )

    fig = go.Figure()
    t = np.linspace(-5, 5, 50)
    if choice.startswith("(a)"):
        x = 1 + 2 * t
        y = 2 - 1 * t
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name="Line"))
        fig.add_trace(go.Scatter(x=[1, 3], y=[2, 1], mode="markers", name="Points"))
    elif choice.startswith("(b)"):
        x = np.ones_like(t)
        y = 1 + t
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name="Line"))
        fig.add_trace(go.Scatter(x=[1], y=[1], mode="markers", name="Point"))
    elif choice.startswith("(c)"):
        x = -1 + 4 * t
        y = 3 * t
        z = 2 - t
        fig = go.Figure(data=[go.Scatter3d(x=x, y=y, z=z, mode="lines")])
        fig.add_trace(go.Scatter3d(x=[-1, 3], y=[0, 3], z=[2, 1], mode="markers"))
    elif choice.startswith("(d)"):
        x = np.sqrt(2) * np.ones_like(t)
        y = 1 + t
        z = -np.pi + np.exp(1) * t
        fig = go.Figure(data=[go.Scatter3d(x=x, y=y, z=z, mode="lines")])

    st.plotly_chart(fig)

elif exercise == "Exercise 2":
    st.header("Exercise 2: Angle between Lines")
    st.write("$r_1$: Intersection of $x+2y+3z+4=0$ and $4x+3y+2z+1=0$")
    st.write("$r_2$: Intersection of $5x+y-z+1=0$ and $-x-y+z+3=0$")
    v1 = np.array([1, -2, 1])
    v2 = np.array([0, 1, 1])
    st.write(f"Direction $v_1 = {v1}$, Direction $v_2 = {v2}$")
    theta = np.degrees(np.arccos(1 / (2 * np.sqrt(3))))
    st.write(f"Angle $\\theta = {theta:.2f}^\circ$")

elif exercise == "Exercise 3":
    st.header("Exercise 3: Orthogonal Vectors to a Line")
    st.write("All vectors orthogonal to $r_2$ (direction $v=(0,1,1)$).")
    st.write("They lie on the plane $y+z=0$.")

    x = np.linspace(-5, 5, 20)
    y = np.linspace(-5, 5, 20)
    X, Y = np.meshgrid(x, y)
    Z = -Y

    fig = go.Figure(
        data=[
            go.Surface(x=X, y=Y, z=Z, name="Plane y+z=0", showscale=False, opacity=0.7),
            go.Scatter3d(
                x=[0, 0], y=[0, 1], z=[0, 1], mode="lines+markers", name="Line v(0,1,1)"
            ),
        ]
    )
    st.plotly_chart(fig)

elif exercise == "Exercise 4":
    st.header("Exercise 4: Cross Product and Unit Sphere")
    st.write("$v=(-1,2,3), w=(6,1,0)$")
    v = np.array([-1, 2, 3])
    w = np.array([6, 1, 0])
    cross = np.cross(v, w)
    st.write(f"$v \\times w = {cross}$")

    u = np.linspace(0, 2 * np.pi, 50)
    th = np.linspace(0, np.pi, 50)
    vu, vh = np.meshgrid(u, th)
    X = np.cos(vu) * np.sin(vh)
    Y = np.sin(vu) * np.sin(vh)
    Z = np.cos(vh)

    fig = go.Figure(data=[go.Surface(x=X, y=Y, z=Z, opacity=0.5)])
    fig.add_trace(
        go.Scatter3d(
            x=[0, v[0]], y=[0, v[1]], z=[0, v[2]], mode="lines+markers", name="v"
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=[0, w[0]], y=[0, w[1]], z=[0, w[2]], mode="lines+markers", name="w"
        )
    )
    st.plotly_chart(fig)

elif exercise == "Exercise 5":
    st.header("Exercise 5: Point on a Plane")
    st.write("Plane: $3(x-1) + 4y - 5(z+2) = 0$")
    x, y = np.meshgrid(np.linspace(0, 5, 10), np.linspace(0, 5, 10))
    z = (3 * (x - 1) + 4 * y - 10) / 5
    fig = go.Figure(data=[go.Surface(x=x, y=y, z=z, opacity=0.7)])

    pts = {"P(3,2,1)": [3, 2, 1], "Q(2,3,1)": [2, 3, 1], "R(1,4,1)": [1, 4, 1]}
    for name, p in pts.items():
        fig.add_trace(
            go.Scatter3d(x=[p[0]], y=[p[1]], z=[p[2]], mode="markers+text", text=[name])
        )
    st.plotly_chart(fig)

elif exercise == "Exercise 6":
    st.header("Exercise 6: Planes")
    st.write(
        "Generates planes from specific geometric conditions. This is algebraic, yielding four planes:"
    )
    st.write("(a) $x - 2y + 3z - 14 = 0$")
    st.write("(b) $3x - 2y + 5z - 9 = 0$")
    st.write("(c) $-y + z + 2 = 0$")
    st.write("(d) $3x - 2z - 7 = 0$")

elif exercise == "Exercise 7":
    st.header("Exercise 7: Locus on Plane")
    st.write("Describe $(\\vec{n} + \\vec{PQ}) \\perp (\\vec{n} - \\vec{PQ})$.")
    st.write(
        "This generates a circle of radius $||\\vec{n}||$ on $\\pi$ centered at $P$."
    )
