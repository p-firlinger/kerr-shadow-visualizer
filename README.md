BLACK HOLE SHADOW SIMULATION / SPIN ESTIMATION

This visualization tool was developed as part of my Bachelor's thesis at the University of Vienna (2025). The text can be made available upon request.

This project aims to calculate null geodesics in Kerr spacetimes of different spins by solving the Hamiltonian form of the geodesic equation numerically. By tracing multiple rays from the position of a stationary observer, images of the black hole shadow are created. As these images are just scatter plots that are computationally expensive, machine learning methods are used to increase resolution. From the produced high-resolution images, a CNN is trained to predict the value of the spin parameter from a given black hole shadow image. This is done only for a fixed observer position in the equatorial plane (r=50). The project is structured in the following way:

- src: contains files necessary for calculation and visualization of geodesics and shadows
    - calculations.py: calculates necessary values, such as metric, Christoffel symbols, etc. 
    - integration.py: implements the geodesic equation and integrates it using a Runge-Kutta method, paying attention to numerical error sources
    - visualization.py: visualizes the spatial part of the resulting geodesic as 3D embedding into euclidean R3
    - observer.py: calculates values necessary to describe the local frame of a stationary observer, such as local tetrad, etc. 
    - shadow_visualization.py: plots the shadow image as a scatter plot in p2 p3 phase space and allows to save initial conditions and the information, whether the event horizon was reached or not, in a csv file

- main.py: asks for user input to either visualize 3D geodesics, record geodesic data and save to a csv file, or visualize the black hole shadow for any spacetime parameters and initial conditions

DISCLAIMER:

- This project implements an illustrative computational approach to visualize effects of general relativity in Kerr spacetimes. The methods and results are intended for demonstration and educational purposes only; they are not claimed to be physically exact or validated beyond the examples shown.