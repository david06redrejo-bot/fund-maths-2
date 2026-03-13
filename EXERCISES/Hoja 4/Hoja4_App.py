import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Hoja 4 - Fundamentals of Math II", layout="wide")
st.title("Interactive Solutions: Hoja 4")
st.sidebar.header("Select Exercise")
exercise = st.sidebar.radio("Go to", [f"Exercise {i}" for i in range(1, 8)])

if exercise == "Exercise 1":
    st.header("Exercise 1: Directional Derivatives")
    st.write("Compute the directional derivative $D_v f(P) = \\nabla f(P) \cdot v$")
    choice = st.selectbox(
        "Function",
        [
            "(a) f(x,y)=x+2xy-3y^2",
            "(b) g(x,y)=log(sqrt(x^2+y^2))",
            "(c) h(x,y)=sinx+cosy",
            "(d) k(x,y)=e^(2xy^2)",
        ],
    )

    if "(a)" in choice:
        st.write("$P=(1,2), v=(3/5, 4/5)$. $D_v f(1,2) = -5$")
        x, y = np.meshgrid(np.linspace(-1, 3, 20), np.linspace(0, 4, 20))
        z = x + 2 * x * y - 3 * y**2
        fig = go.Figure(data=go.Surface(x=x, y=y, z=z))
        fig.add_trace(go.Scatter3d(x=[1], y=[2], z=[-7], mode="markers", name="P(1,2)"))
        st.plotly_chart(fig)

elif exercise == "Exercise 2":
    st.header("Exercise 2: Tangent Planes to Plots")
    st.write("Tangent plane $z - z_0 = f_x(P)(x-x_0) + f_y(P)(y-y_0)$")
    choice = st.selectbox(
        "Function", ["(a) f(x,y)=arctan(x/y)", "(b) g(x,y)=1/sqrt(x^2+y^2)"]
    )
    if "(b)" in choice:
        x, y = np.meshgrid(np.linspace(-2, 2, 30), np.linspace(-2, 2, 30))
        z = 1 / np.sqrt(x**2 + y**2 + 1e-5)
        fig = go.Figure(data=go.Surface(x=x, y=y, z=z, opacity=0.8, name="Function"))

        # Tangent plane: x + z - 2 = 0 => z = 2 - x
        z_plane = 2 - x
        fig.add_trace(
            go.Surface(x=x, y=y, z=z_plane, opacity=0.5, name="Tangent Plane")
        )
        fig.add_trace(go.Scatter3d(x=[1], y=[0], z=[1], mode="markers", name="P(1,0)"))
        st.plotly_chart(fig)

elif exercise == "Exercise 3":
    st.header("Exercise 3: Tangent Planes to Surfaces")
    st.write("Find tangent plane to implicitly defined surfaces.")
    choice = st.selectbox(
        "Surface", ["(a) Sphere", "(c) Paraboloid", "(f) Hyperboloid"]
    )
    if "(a)" in choice:
        st.write("$x^2+y^2+z^2=3$ at $P=(1,-1,1)$")
        u, v = np.mgrid[0 : 2 * np.pi : 40j, 0 : np.pi : 20j]
        x = np.sqrt(3) * np.cos(u) * np.sin(v)
        y = np.sqrt(3) * np.sin(u) * np.sin(v)
        z = np.sqrt(3) * np.cos(v)
        fig = go.Figure(data=go.Surface(x=x, y=y, z=z, opacity=0.5))

        xx, yy = np.meshgrid(np.linspace(0, 2, 10), np.linspace(-2, 0, 10))
        zz = 3 - xx + yy
        fig.add_trace(
            go.Surface(x=xx, y=yy, z=zz, opacity=0.7, name="Tangent Plane x-y+z=3")
        )
        st.plotly_chart(fig)

elif exercise == "Exercise 4":
    st.header("Exercise 4: Jacobian Matrix")
    st.write("Displays the symbolically computed Jacobian.")
    st.write("(a) f(x,y) = (y,x) $\\implies$ J = [[0, 1], [1, 0]]")
    st.write(
        "(b) g(x,y) = (xe^y+cosy, x, x+e^y) $\\implies$ J = [[e^y, xe^y-siny], [1, 0], [1, e^y]]"
    )

elif exercise == "Exercise 5":
    st.header("Exercise 5: Chain Rule")
    st.write("Compute $\\frac{\\partial h}{\\partial x} = f_u u_x + f_v v_x$")
    st.write(
        "All specific derivations are analytically shown in the markdown solutions."
    )

elif exercise == "Exercise 6":
    st.header("Exercise 6: Composition Gradients")
    st.write("$g(x,y) = (x^2+y, x-y^2), h(x,y) = (x^2+y)^3 - (x-y^2)^4$")
    st.write("Jacobian and gradient verified: $\\nabla h(1,0) = (2,3)$")

elif exercise == "Exercise 7":
    st.header("Exercise 7: Ideal Gas Law & Van Der Waals")
    st.write(
        "Proving $\\frac{\\partial V}{\\partial T}\\frac{\\partial T}{\\partial P}\\frac{\\partial P}{\\partial V} = -1$"
    )
    st.write(
        "This relies on the implicit function theorem: $( -F_T/F_V ) ( -F_P/F_T ) ( -F_V/F_P ) = -1$"
    )
