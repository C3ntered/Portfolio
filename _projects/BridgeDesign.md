---
layout: project
math: true
title: Bridge Design
description: Comparative structural analysis of Warren and Pratt pedestrian trusses using hand calculations, Python, and numerical equilibrium.
technologies:
  - Structural Mechanics
  - Python
  - NumPy
  - Autodesk Inventor
featured: false
image: /assets/images/bridge-warren-schematic.svg
imagealt: Conceptual Warren truss schematic with pin and roller supports and a 12 m span
---

## Project overview

As part of my statics and mechanics of materials coursework at Cornell University, I evaluated two planar truss configurations for a 12 m pedestrian bridge. I combined hand calculations with a Python-based structural model to compare material efficiency, axial stress, Euler buckling, and midspan deflection under pedestrian loading and truss self-weight.

**Outcome:** I selected the Warren truss because it met the modeled requirements with fewer members, lower structural mass, and less midspan deflection than the Pratt alternative.

| Key result | Selected Warren design |
|:---|---:|
| Applied pedestrian load (bridge) | 30 kN |
| Combined mass of two side trusses | 152.194 kg |
| Minimum buckling factor of safety | 2.379 |
| Midspan deflection with self-weight | 3.795 mm |

## Design requirements

| Parameter | Requirement |
|:---|:---|
| Bridge span | 12 m |
| Truss height | 2.0–3.0 m |
| Bridge width | 2.0 m |
| Pedestrian load | 30 kN |
| Minimum factor of safety | 2.0 |
| Maximum allowable deflection | 25 mm |
| Supports | Pin and roller |
| Structural configuration | Planar, pin-jointed truss |

The analysis assumes two identical side trusses sharing the pedestrian load equally, giving 15 kN per truss before self-weight is included.

## Engineering approach

1. **Concept screening:** Compare truss geometries, material requirements, and fabrication complexity; select Warren and Pratt configurations for analysis.
2. **Hand calculations:** Establish geometry, check static determinacy, calculate support reactions and axial member forces, and evaluate material selection, buckling, and deflection using virtual work.
3. **Computational analysis:** Use Python and NumPy to incorporate member self-weight, assemble the joint equilibrium matrix, solve for updated forces, and evaluate stress, buckling, and deflection.
4. **Design selection:** Compare performance and material efficiency, then visualize the selected geometry in a conceptual CAD assembly.

<div class="d-flex flex-wrap gap-2 my-3">
  <a class="btn btn-outline-secondary" href="{{ '/assets/Calcs/HandCalculations.pdf' | relative_url }}"><i class="bi bi-file-earmark-pdf" aria-hidden="true"></i> Handwritten calculations</a>
  <a class="btn btn-outline-secondary" href="https://github.com/C3ntered/Portfolio/blob/main/assets/Calcs/calcs.py"><i class="bi bi-github" aria-hidden="true"></i> View Python source</a>
  <a class="btn btn-outline-secondary" href="{{ '/assets/Calcs/calcs.py' | relative_url }}" download="calcs.py"><i class="bi bi-download" aria-hidden="true"></i> Download Python script</a>
</div>

## Results at a glance

| Performance metric | Warren | Pratt | Requirement |
|:---|---:|---:|:---|
| Members per truss | 15 | 29 | — |
| Combined truss mass | 152.194 kg | 213.702 kg | — |
| Minimum yield factor of safety | 16.447 | 16.083 | ≥ 2.0 |
| Minimum buckling factor of safety | 2.379 | 2.661 | ≥ 2.0 |
| Updated midspan deflection | 3.795 mm | 4.218 mm | ≤ 25 mm |

Both designs meet the modeled requirements. Buckling, rather than yielding or deflection, governs the comparison.

## CAD assembly and design visualization

I developed a conceptual three-dimensional CAD assembly of the selected Warren truss to visualize the two parallel side trusses, triangular member arrangement, and transverse connections. The model illustrates the intended structural geometry rather than detailed connection or fabrication design.

## Computational methodology and detailed results

The model stores joint coordinates, member connectivity, material properties, and loads in Python dictionaries. These inputs are used to construct and solve the equilibrium equations and evaluate each member. The following sections document the equations, variable definitions, and reported numerical results.

### 1. Material and Cross-Sectional Properties


| Parameter | Value |
|:---|:---:|
| Material | Aluminum 6061-T6 |
| Young's Modulus | 70,000 MPa |
| Yield Strength | 240 MPa |
| Density | 2710 kg/m³ |
| Outer Section Width | 55 mm |
| Wall Thickness | 3 mm |
| Cross-Sectional Area | 624 mm² |
| Second Moment of Area | 282,152 mm⁴ |
| Effective Length Factor | 1.0 |

### 2. Preliminary Deflection

Determine the preliminary midspan deflection of the truss configurations under 30 kN of load using the actual and virtual member forces.

**Equation**

$$
\delta = \sum_{i=1}^{m}\frac{N_i n_i L_i q_i}{AE}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$N_i$$ | Actual member force | N |
| $$n_i$$ | Virtual member force coefficient | Dimensionless |
| $$L_i$$ | Member length | mm |
| $$q_i$$ | Symmetry multiplier | Dimensionless |
| $$A$$ | Cross-sectional area | mm² |
| $$E$$ | Young's modulus | MPa |
| $$\delta$$ | Midspan deflection | mm |
| $$m$$ | Number of representative members | Dimensionless |

**Results**

| Parameter | Warren | Pratt |
|:---:|:---|:---:|
| Midspan Deflection | 3.606 mm | 3.915 mm |
| Allowable Deflection | 25.000 mm | 25.000 mm | 
| Satisfied | Yes | Yes |

**Discussion**

Both trusses satisfy the midspan deflection requirement.

### 3. Structural Mass


Determine the structural mass of each truss configuration
for self-weight calculations and material comparison.

**Equations**

$$
m_i = \frac{\rho A L_i q_i}{10^9}
$$

$$
m_{\text{truss}} = \sum_{i=1}^{m}m_i
$$

$$
m_{\text{bridge}} = 2m_{\text{truss}}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$\rho$$ | Material density | kg/m³ |
| $$A$$ | Cross-sectional area | mm² |
| $$L_i$$ | Member length | mm |
| $$q_i$$ | Symmetry multiplier | Dimensionless |
| $$m_i$$ | Mass of represented members | kg |
| $$m$$ | Number of representative members | Dimensionless |
| $$m_{\text{truss}}$$ | Single truss mass | kg |
| $$m_{\text{bridge}}$$ | Combined truss mass | kg |

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Total Member Length per Truss | 45.000 m | 63.187 m |
| Single Truss Mass | 76.097 kg | 106.851 kg |
| Combined Truss Mass | 152.194 kg | 213.702 kg |

**Discussion**

The Warren configuration requires 28.8% less structural
member mass than the Pratt configuration.

### 4. Self-Weight


Determine the gravitational load produced by the structural
members of each truss configuration.

**Equation**

$$
W = m_{\text{truss}}g
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$W$$ | Structural self-weight | N |
| $$m_{\text{truss}}$$ | Single truss mass | kg |
| $$g$$ | Gravitational acceleration | m/s² |

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Single Truss Self-Weight | 746.510 N | 1048.208 N |
| Combined Truss Self-Weight | 1493.020 N | 2096.416 N |

**Discussion**

The Warren configuration produces less gravitational loading
due to its lower structural mass.

### 5. Joint Load Distribution


Distribute the self-weight of each structural member equally
between its two connecting joints.

**Equations**

$$
W_i = \frac{\rho A L_i g}{10^9}
$$

$$
P_{w,j} = \sum_{i\in C(j)}\frac{W_i}{2}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$W_i$$ | Individual member self-weight | N |
| $$\rho$$ | Material density | kg/m³ |
| $$A$$ | Cross-sectional area | mm² |
| $$L_i$$ | Individual member length | mm |
| $$g$$ | Gravitational acceleration | m/s² |
| $$C(j)$$ | Set of members connected to joint j | — |
| $$P_{w,j}$$ | Self-weight load at joint j | N |

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Minimum Joint Self-Weight Load | 49.767 N | 37.325 N |
| Maximum Joint Self-Weight Load | 99.535 N | 96.201 N |
| Total Joint Self-Weight Load | 746.510 N | 1048.208 N |

**Discussion**

Distributing member self-weight to the connecting joints
allows gravitational loading to be incorporated into the
idealized pin-jointed truss model.

### 6. Combined Loading


Determine the total external loading applied to each joint
by combining pedestrian loading and structural self-weight.

**Equations**

$$
P_j = P_{p,j} + P_{w,j}
$$

$$
P_{\text{total}} = \sum_{j=1}^{J}P_j
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$P_j$$ | Combined load at joint j | N |
| $$P_{p,j}$$ | Pedestrian load at joint j | N |
| $$P_{w,j}$$ | Self-weight load at joint j | N |
| $$J$$ | Total number of joints | Dimensionless |
| $$P_{\text{total}}$$ | Total applied load per truss | N |

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Pedestrian Load per Truss | 15000.000 N | 15000.000 N |
| Self-Weight per Truss | 746.510 N | 1048.208 N |
| Combined Load per Truss | 15746.510 N | 16048.208 N |
| Increase in Loading | 4.98% | 6.99% |

**Discussion**

Structural self-weight increases the total applied loading
on both truss configurations and will be incorporated into
the updated structural analysis.

### 7. Member Direction Coefficients


Determine the directional components of each structural
member using the established joint coordinates.

**Equations**

$$
L_i = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
$$

$$
c_i = \frac{x_2-x_1}{L_i}
$$

$$
s_i = \frac{y_2-y_1}{L_i}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$x_1,y_1$$ | Starting joint coordinates | mm |
| $$x_2,y_2$$ | Ending joint coordinates | mm |
| $$L_i$$ | Member length | mm |
| $$c_i$$ | Horizontal direction coefficient | Dimensionless |
| $$s_i$$ | Vertical direction coefficient | Dimensionless |

**Representative Results**

| Member Orientation (representative) | Horizontal Coefficient | Vertical Coefficient |
|:---|:---:|:---:|
| Horizontal (+x) | 1.000 | 0.000 |
| Vertical (+y) | 0.000 | 1.000 |
| Ascending Diagonal (+x) | 0.500 | 0.866 |
| Descending Diagonal (+x) | 0.500 | -0.866 |

**Discussion**

The diagonal coefficients shown correspond to members inclined at 60° to the horizontal; other members use their actual joint coordinates. The direction coefficients allow each axial member force
to be resolved into horizontal and vertical components
for the construction of the equilibrium matrix.

### 8. Equilibrium Matrix Construction


Construct a system of linear equations representing
static equilibrium at every joint in each truss.

**Equations**

$$
\sum F_x = 0
$$

$$
\sum F_y = 0
$$

$$
\sum_{i\in C(j)}\epsilon_{ji}c_iN_i+R_{x,j}=0
$$

$$
\sum_{i\in C(j)}\epsilon_{ji}s_iN_i+R_{y,j}=P_j
$$

The resulting system of equations can be represented as:

$$
\mathbf{A}\mathbf{x}=\mathbf{b}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$N_i$$ | Unknown axial member force | N |
| $$c_i$$ | Horizontal direction coefficient | Dimensionless |
| $$s_i$$ | Vertical direction coefficient | Dimensionless |
| $$\epsilon_{ji}$$ | Member orientation sign at joint j | Dimensionless |
| $$R_{x,j}$$ | Horizontal support reaction at joint j | N |
| $$R_{y,j}$$ | Vertical support reaction at joint j | N |
| $$P_j$$ | Applied downward joint load | N |
| $$\mathbf{A}$$ | Equilibrium coefficient matrix | Dimensionless |
| $$\mathbf{x}$$ | Unknown member forces and reactions | N |
| $$\mathbf{b}$$ | External load vector | N |

Each joint contributes two equilibrium equations, while
each structural member and support reaction contributes
one unknown.

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Number of Joints | 9 | 16 |
| Number of Members | 15 | 29 |
| Unknown Support Reactions | 3 | 3 |
| Equilibrium Equations | 18 | 32 |
| Matrix Dimensions | 18 × 18 | 32 × 32 |
| Matrix Rank | 18 | 32 |
| Matrix Nullity | 0 | 0 |

**Discussion**

Both equilibrium matrices are square and full rank,
indicating that each system has a unique solution within the established planar structural model.

### 9. Load Vector Construction


Construct an external load vector containing the combined
pedestrian and self-weight loading at each joint.

**Equation**

$$
\mathbf{b}=
\begin{bmatrix}
0\\
P_1\\
0\\
P_2\\
\vdots\\
0\\
P_J
\end{bmatrix}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$\mathbf{b}$$ | External load vector | N |
| $$P_j$$ | Downward load magnitude at joint j | N |
| $$J$$ | Total number of joints | Dimensionless |

Downward external loads are transferred to the right-hand
side of the equilibrium equations, resulting in positive
vertical load magnitudes.

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Load Vector Dimensions | 18 × 1 | 32 × 1 |
| Horizontal External Loading | 0 N | 0 N |
| Total Vertical Load Magnitude | 15746.510 N | 16048.208 N |

**Discussion**

The load vectors incorporate all modeled external loading
and correspond to the joint ordering of their respective
equilibrium matrices.

### 10. Member Force Analysis


Determine the updated internal member forces and support
reactions under combined pedestrian and self-weight loading.

**Equations**

$$
\mathbf{A}\mathbf{x}=\mathbf{b}
$$

$$
\mathbf{x}=\mathbf{A}^{-1}\mathbf{b}
$$

$$
\mathbf{r}=\mathbf{A}\mathbf{x}-\mathbf{b}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$\mathbf{A}$$ | Equilibrium coefficient matrix | Dimensionless |
| $$\mathbf{x}$$ | Member force and reaction vector | N |
| $$\mathbf{b}$$ | External load vector | N |
| $$\mathbf{r}$$ | Equilibrium residual vector | N |

The system of equations is solved directly using NumPy's
linear algebra solver without explicitly calculating
the matrix inverse.

**Implementation**

```python
Solution = np.linalg.solve(Matrix, LoadVector)
```

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Horizontal Support Reaction | 0.000 N | 0.000 N |
| Left Vertical Support Reaction | 7873.255 N | 8024.104 N |
| Right Vertical Support Reaction | 7873.255 N | 8024.104 N |
| Maximum Tensile Force | 7994.353 N | 8729.430 N |
| Maximum Compressive Force Magnitude | 9105.618 N | 9311.871 N |
| Maximum Absolute Equilibrium Residual | 3.638 × 10⁻¹² N | 1.862 × 10⁻¹² N |

**Discussion**

Both configurations demonstrate symmetric support reactions. The negligible equilibrium
residuals indicate numerical consistency within the
computational model.

### 11. Updated Stress Analysis


Determine the updated axial stresses and yield factors
of safety using the computationally determined member forces.

**Equations**

$$
\sigma_i=\frac{N_i}{A}
$$

$$
FS_{y,i}=\frac{\sigma_y}{|\sigma_i|}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$N_i$$ | Updated axial member force | N |
| $$A$$ | Cross-sectional area | mm² |
| $$\sigma_i$$ | Axial member stress | MPa |
| $$\sigma_y$$ | Material yield strength | MPa |
| $$FS_{y,i}$$ | Yield factor of safety | Dimensionless |

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Maximum Absolute Axial Stress | 14.592 MPa | 14.923 MPa |
| Material Yield Strength | 240 MPa | 240 MPa |
| Minimum Yield Factor of Safety | 16.447 | 16.083 |
| Required Factor of Safety | 2.000 | 2.000 |
| Requirement Satisfied | Yes | Yes |

**Discussion**

Both truss configurations satisfy the specified yield
factor of safety under combined loading.

### 12. Updated Buckling Analysis


Evaluate the resistance of compressive members to Euler
buckling under the updated loading conditions.

**Equations**

$$
P_{cr,i}=\frac{\pi^2EI}{(KL_i)^2}
$$

$$
FS_{b,i}=\frac{P_{cr,i}}{|N_i|}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$P_{cr,i}$$ | Critical buckling load | N |
| $$E$$ | Young's modulus | MPa |
| $$I$$ | Cross-sectional second moment of area | mm⁴ |
| $$K$$ | Effective length factor | Dimensionless |
| $$L_i$$ | Member length | mm |
| $$N_i$$ | Compressive member force | N |
| $$FS_{b,i}$$ | Buckling factor of safety | Dimensionless |

An effective length factor of K = 1 is assumed for
idealized pinned-pinned member conditions. Buckling
factors of safety are evaluated only for members
in compression.

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Critical Member(s) | DF | AJ, IP |
| Critical Member Length | 3000 mm | 3000 mm |
| Critical Euler Buckling Load | 21659 N | 21659 N |
| Minimum Buckling Factor of Safety | 2.379 | 2.661 |
| Required Factor of Safety | 2.000 | 2.000 |
| Requirement Satisfied | Yes | Yes |

**Discussion**

Both truss configurations satisfy the required Euler
buckling factor of safety. However, buckling governs
the structural design among the evaluated failure modes.

### 13. Updated Deflection Analysis


Determine the updated midspan deflection of each truss
configuration under combined pedestrian and self-weight
loading.

**Equation**

$$
\delta_{\text{updated}}=
\sum_{i=1}^{m}
\frac{N_{i,\text{updated}}n_iL_iq_i}{AE}
$$

| Symbol | Description | Units |
|:---:|:---|:---:|
| $$N_{i,\text{updated}}$$ | Updated actual member force | N |
| $$n_i$$ | Virtual member force coefficient | Dimensionless |
| $$L_i$$ | Member length | mm |
| $$q_i$$ | Symmetry multiplier | Dimensionless |
| $$A$$ | Cross-sectional area | mm² |
| $$E$$ | Young's modulus | MPa |
| $$m$$ | Number of representative members | Dimensionless |
| $$\delta_{\text{updated}}$$ | Updated midspan deflection | mm |

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Preliminary Midspan Deflection | 3.606 mm | 3.915 mm |
| Updated Midspan Deflection | 3.795 mm | 4.218 mm |
| Increase in Deflection | 5.24% | 7.74% |
| Allowable Deflection | 25.000 mm | 25.000 mm |
| Requirement Satisfied | Yes | Yes |

**Discussion**

Structural self-weight increases the midspan deflection
of both configurations. However, both designs remain
within the specified allowable deflection.

### 14. Final Computational Comparison


Compare the structural performance and material efficiency
of both truss configurations to support final design selection.

**Results**

| Parameter | Warren | Pratt |
|:---|:---:|:---:|
| Number of Members per Truss | 15 | 29 |
| Number of Joints per Truss | 9 | 16 |
| Span | 12 m | 12 m |
| Height | 2.598 m | 2.598 m |
| Member Length per Truss | 45.000 m | 63.187 m |
| Single Truss Mass | 76.097 kg | 106.851 kg |
| Combined Truss Mass | 152.194 kg | 213.702 kg |
| Combined Load per Truss | 15.747 kN | 16.048 kN |
| Maximum Absolute Axial Stress | 14.592 MPa | 14.923 MPa |
| Minimum Yield Factor of Safety | 16.447 | 16.083 |
| Minimum Buckling Factor of Safety | 2.379 | 2.661 |
| Midspan Deflection | 3.795 mm | 4.218 mm |
| Structural Requirements Satisfied | Yes | Yes |

**Discussion**

Both truss configurations satisfy the established yield,
Euler buckling, and midspan deflection requirements under
the modeled loading conditions.

The Warren configuration demonstrates lower structural mass,
fewer members, fewer joints, and reduced midspan deflection.
The Pratt configuration demonstrates a higher minimum
buckling factor of safety.

## Final design selection

The Warren truss was selected because both configurations meet the modeled requirements, while the Warren design achieves:

- **28.8% lower structural member mass.**
- **48.3% fewer structural members.**
- **43.8% fewer joints.**
- **10.0% lower midspan deflection.**

The Pratt configuration provides a higher minimum buckling factor of safety (2.661 versus 2.379). However, the Warren configuration exceeds the required minimum of 2.0 and offers a simpler, lighter structural concept.

## Limitations and next steps

This is a coursework-level preliminary design, not a construction-ready bridge. The analysis assumes ideal pin joints, axial member forces, equal load sharing between the side trusses, and pinned-pinned Euler buckling. The reported mass covers the two modeled trusses rather than the complete bridge. Decking, connections, transverse bracing, out-of-plane stability, local buckling, and other load cases require further evaluation before a real structure could be designed or fabricated.

The next step is to refine the conceptual CAD assembly and investigate connection details and three-dimensional stability.

## AI usage and disclosure

OpenAI’s ChatGPT was used as a supplementary resource to review equations, assist with developing and debugging Python functions, interpret computational results, identify potential errors, and improve the organization and readability of the report and portfolio page.

I performed the preliminary handwritten calculations, developed the computational model, and made the engineering design decisions with AI assistance when needed. The analysis remains my responsibility; AI-assisted editing and formatting do not constitute independent engineering validation.
