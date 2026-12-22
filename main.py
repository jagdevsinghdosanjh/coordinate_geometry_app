import streamlit as st
import importlib

st.title("Coordinate Geometry App – Version Selector")

st.sidebar.header("Choose App Version")

version = st.sidebar.selectbox(
    "Select a version to run:",
    [
        "Version 1",
        "Version 2",
        "Version 3",
        "Experimental",
        "Legacy"
    ]
)

# Mapping version names to module filenames
version_map = {
    "Version 1": "app_v1",
    "Version 2": "app_v2",
    "Version 3": "app_v3",
    "Experimental": "app_experimental",
    "Legacy": "app_legacy"
}

module_name = version_map[version]

# Dynamically import the selected app
app_module = importlib.import_module(module_name)

# Run the selected app's main() function
app_module.main()