# Fundamentals of Mathematics II - Exercises

This repository contains step-by-step solutions to four sets of problems ("Hojas") for the Fundamentals of Mathematics II course (2025/2026), along with interactive visualizations built with Streamlit.

## Structure

The repository has been structured logically by "Hoja" (Problem List). Inside the `EXERCISES` directory, you will find a folder for each Hoja:

- **`EXERCISES/Hoja 1/`**
- **`EXERCISES/Hoja 2/`**
- **`EXERCISES/Hoja 3/`**
- **`EXERCISES/Hoja 4/`**

Each of these folders is self-contained and includes:
1. **The Problem Statement:** `HojaX_Statement.pdf`
2. **The Step-by-Step Solutions:** `HojaX_Solutions.md` (detailed markdown solutions containing formulas and full derivations).
3. **The Interactive Visual App:** `HojaX_App.py` (a Python application using Streamlit and Plotly to visualize the geometric concepts, vectors, planes, directional derivatives and paths covered in that specific list of problems).

## How to Run the Interactive Apps

The visual apps dynamically show visualizations of the math solutions (such point plots, 3D vector visualizations, surfaces, domains, and contour plots of level curves).

### Prerequisites
Make sure you have Python installed, along with the required libraries:
```bash
pip install streamlit plotly matplotlib numpy sympy
```

### Running an App
To run any of the applications locally, navigate to the root of the repository and execute `streamlit run` pointing to the script of the Hoja you want to visualize:

```bash
streamlit run "EXERCISES/Hoja 1/Hoja1_App.py"
```
*(Replace `Hoja 1/Hoja1_App` with `Hoja 2/Hoja2_App`, etc., for the other exercises).*

A browser window will open automatically with a sidebar where you can switch between the interactive visual representations for the different exercises of that list.
