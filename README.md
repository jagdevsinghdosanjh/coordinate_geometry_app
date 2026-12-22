# Geometry Shape Builder (Streamlit + Python)

A flexible, interactive geometry visualization tool built with **Streamlit**, **Matplotlib**, and **Python**.  
Users can construct shapes using coordinate inputs or auto-generate regular polygons, then apply transformations such as translation, rotation, scaling, and reflection.

---

## ✨ Features

- Input custom coordinates to draw any polygon
- Generate regular polygons (triangle → 12 sides)
- Apply geometric transformations:
  - Translation (shift)
  - Rotation
  - Scaling
  - Reflection across axes
- Visualize shapes using Matplotlib
- Interactive Streamlit UI
- Extendable architecture (`shapes.py`, `utils.py`)

---

## 📁 Project Structure

geometry_app/
│── app.py
│── shapes.py
│── utils.py
│── requirements.txt
│── .gitignore
│── README.md


---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/geometry-app.git
cd geometry-app

2. Install dependencies

pip install -r requirements.txt

3. Run the Streamlit app

streamlit run app.py

The app will open automatically in your browser.


🧱 Requirements

streamlit
matplotlib
numpy

🛠 Extending the Project
You can easily add:

Circles, ellipses, Bézier curves

3D shapes using Plotly

CSV upload for coordinates

Multi-shape plotting

Export to SVG or PNG

📜 License
MIT License (or any license you prefer)

🤝 Contributing
Pull requests are welcome!
Feel free to open issues for feature requests or bug reports.

Code

Copy

---

## 📘 Project Description (for documentation or GitHub)

Here is a polished description you can use anywhere:

> **Geometry Shape Builder** is an interactive visualization tool designed to help users construct geometric shapes using either manual coordinate inputs or automated shape generation. Built with Streamlit and Matplotlib, the app allows users to apply transformations such as translation, rotation, scaling, and reflection, making it ideal for learning geometry, experimenting with coordinate systems, or building custom shape datasets.  
>  
> The project is modular and extendable, with separate components for shape generation (`shapes.py`) and geometric transformations (`utils.py`). This makes it easy to add new shapes, transformation types, or visualization features.
