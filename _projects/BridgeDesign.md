---
layout: project
title: Bridge Design
description: Small scale bridge design using information we learned from my statics and mechanics class.
technologies:
  - Autodesk Fusion
featured: false   # change to true to always show this project on your home page
image: /assets/images/radio-machine-cad.jpg
imagealt: Line-art CAD drawing of a vintage tabletop radio, with four vacuum tubes and a tuning coil mounted above the dial and speaker grilles
---

For my statics and mechanics class we were asked to compare bridge types, and figure out what bridge design would be the best to create. 

**We were given:**
Bridge Span: 12m
Truss Height 2.0-3.0m
Bridge Width: 2.0m
Max Vertical Load 30KN
Minimum FOS: 2.0
Max Allowable Deflection: 25mm
Types of Support: Pin and Roller
Structural Configuration: Planar, Pin-jointed Truss

We were told to find a bridge system that can safetly handle all 30KN of vertical load that could meet the minimum FOS and maximum deflection amount.

Plan:
**Handwritten:**
I will first make preliminary sketches of different truss systems and compare them. I am specifically comparing structural characteristics, material requirements and manufacturing complexity. Once I have selected the two most promising configurations I will establish their geometries, joint positions, member lengths and supports.

I will then evaluate their static determinacy and figure out the distribution of pedestrian loading. Using global equibrium and the method of joints, I will calculate the support reactions and internal member forces. 

Then I will compare different types of metals based on their mechanical properties which inclueds, specific sterngth and stiffness. Once I have chosen the one I believe to be best I will determine a good cross-sectional area using axial stress and Euler buckling equations.

Finally I will use the virtual work equations and determine the virtual member forces required for the midspan deflection.

**Computational Analysis - Python**
I will write a python script to evaluate midpoint deflection and using the previously calculated actual and virtual member forces. I will then calculate the structural mass,, self-weight, and the new joint loads.

Using the joint coordinates, member connectivity and directional coefficients, I will construct an equilibrium matrix and external load vector for each truss configuration. Using linear algebra will be helpful to determine the new internal member forces and support reactions.

I will use these updates forces to recalculate the axial stress, yield and buckling FOS, and midspan deflection. I will calculate numerical consistancy through maxtrix rank, force symmetry, support reactions and equilibrium residuals.

**Design Selection and Development**
Using these numbers and data I will compare the two configurations, and choose which one performs well in more categories.

Once that has occured I will create a mockup design to be view in a CAD assembly using Autodesk Inventor.


**Solve**
The original structural anaylsis was conducted by hand to establish the geometry, loading conditions, material choice and feasability of structural design and truss configuration. 

The document contains FBDs, member force calculations, material comparisions, cross-sectional area parameters, buckling anaylsys and virtual work.

[View Handwritten Calculations](assets/Calcs/HandCalculations.pdf)

Next a computaitional model was created using Python and NumPY to automate the calculations and factor in the self-weight of each trss. THe following section will have the general eqauions, computational methodology and the results given and used to figure out the structural performaces.

**Preliminary Defelction**
PurposeL Determine the preliminary midspan delefection of the truss configurations under 30KN of load using the actual and virtual member forces.

Equation: 
\[
\delta=\sum_{i=1}^{m}\frac{N_i n_i L_i q_i}{AE}
\]

\(N_i\)	Actual member force	N
\(n_i\)	Virtual member force coefficient	Dimensionless
\(L_i\)	Member length	mm
\(q_i\)	Symmetrical member quantity	Dimensionless
\(A\)	Cross-sectional area	mm²
\(E\)	Young's modulus	MPa
\(\delta\)	Midspan deflection	mm