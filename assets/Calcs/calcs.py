import numpy as np
np.set_printoptions(precision=3, suppress=True, threshold=np.inf)


# Output controls: True prints every section; False uses the switches below.
# Calculations still run when their output is disabled.
Verbose = False
PrintSummary = False

# With Verbose = False, enable only the sections you want to inspect.
# For example: "member_forces": True prints member forces for both trusses.
VerboseSections = {
    "deflection": False,
    "mass": False,
    "self_weight": False,
    "joint_loads": False,
    "combined_loads": False,
    "directions": False,
    "equilibrium_matrix": False,  # Includes the full matrix and rank diagnostic.
    "load_vector": False,
    "member_forces": False,
    "stress": False,
    "buckling": False,
    "updated_deflection": True
}


def _verbose_enabled(section, verbose):
    """An explicit verbose=True/False on a function call overrides the switches."""
    if verbose is not None:
        return verbose
    return Verbose or VerboseSections.get(section, False)


"""
Material Properties - Aluminum 6061-T6
"""


E = 70000       # Young's modulus (MPa)
G = 26000       # Shear modulus (MPa)
rho = 2710      # Density (kg/m^3)
SigmaY = 240    # Yield strength (MPa)


"""
Design Constraints
"""

DeltaMax = 25   # Allowable deflection (mm)
FSMin = 2       # Minimum factor of safety
P = 30000       # Total pedestrian load (N)
g = 9.81        # Gravitational acceleration (m/s^2)


"""
Initial Cross-Sectional Geometry
"""

b = 55          # Outer width (mm)
t = 3           # Wall thickness (mm)

A = b**2 - (b - 2*t)**2
I = (b**4 - (b - 2*t)**4) / 12
h = (3000**2 - 1500**2)**0.5

"""
Each dictionary entry contains:[Actual force (N), virtual coefficient, quantity, member length (mm)]

+ force = Tension
- force = Compression

Actual forces currently exclude self-weight.

Note that because these Truss systems are symmetrical I have only included one half. The other half will have the same forces and properties.
"""

MembersWarren = {
    "ab": [-6495,  -0.577350, 2, 3000],
    "ac": [3247.5,  0.288675, 2, 3000],
    "bc": [6495,    0.577350, 2, 3000],
    "bd": [-6495,  -0.577350, 2, 3000],
    "cd": [-2165,  -0.577350, 2, 3000],
    "ce": [7577.5,  0.866025, 2, 3000],
    "de": [2165,    0.577350, 2, 3000],
    "df": [-8660,  -1.154701, 1, 3000]
}

MembersPratt = {
    "aj": [-7577.722, -0.577350, 2, 3000],
    "ab": [3788.861,   0.288675, 2, 1500],
    "bc": [3788.861,   0.288675, 2, 1500],
    "bj": [1875.000,   0.000000, 2, h],
    "jc": [5412.659,   0.577350, 2, 3000],
    "jk": [-6495.191, -0.577350, 2, 1500],
    "ck": [-2812.500, -0.500000, 2, h],
    "cd": [6495.191,   0.577350, 2, 1500],
    "kd": [3247.595,   0.577350, 2, 3000],
    "kl": [-8118.988, -0.866025, 2, 1500],
    "dl": [-937.500,  -0.500000, 2, h],
    "de": [8118.988,   0.866025, 2, 1500],
    "le": [1082.532,   0.577350, 2, 3000],
    "lm": [-8660.254, -1.154701, 2, 1500],
    "em": [0.000,      0.000000, 1, h]
}

"""
Connectivity dictionaries contain the lengths of each member in mm. These are used to calculate the self-weight of each member.
"""

ConnectivityWarren = {
    "ab": 3000,
    "ac": 3000,
    "bc": 3000,
    "bd": 3000,
    "cd": 3000,
    "ce": 3000,
    "de": 3000,
    "df": 3000,
    "ef": 3000,
    "eg": 3000,
    "fg": 3000,
    "fh": 3000,
    "gh": 3000,
    "gi": 3000,
    "hi": 3000
}

ConnectivityPratt = {

    # Bottom chord members (8)
    "ab": 1500,
    "bc": 1500,
    "cd": 1500,
    "de": 1500,
    "ef": 1500,
    "fg": 1500,
    "gh": 1500,
    "hi": 1500,

    # Top chord members (6)
    "jk": 1500,
    "kl": 1500,
    "lm": 1500,
    "mn": 1500,
    "no": 1500,
    "op": 1500,

    # Vertical members (7)
    "bj": h,
    "ck": h,
    "dl": h,
    "em": h,
    "fn": h,
    "go": h,
    "hp": h,

    # Diagonal members (8)
    "aj": 3000,
    "jc": 3000,
    "kd": 3000,
    "le": 3000,
    "ne": 3000,
    "of": 3000,
    "pg": 3000,
    "ip": 3000
}

"""
Pedestrian Load Dictionaries in N for each joint. These are used to calculate the combined load on each joint.
"""
PedestrianLoadWarren = {
    # Bottom chord joints
    "a": 1875,
    "c": 3750,
    "e": 3750,
    "g": 3750,
    "i": 1875,

    # Top chord joints
    "b": 0,
    "d": 0,
    "f": 0,
    "h": 0
}

PedestrianLoadPratt = {
    # Bottom chord joints
    "a": 937.5,
    "b": 1875,
    "c": 1875,
    "d": 1875,
    "e": 1875,
    "f": 1875,
    "g": 1875,
    "h": 1875,
    "i": 937.5,

    # Top chord joints
    "j": 0,
    "k": 0,
    "l": 0,
    "m": 0,
    "n": 0,
    "o": 0,
    "p": 0 
}

"""
Joint Coordinate Dictionaries

Each dictionary entry contains:
    Joint name: (x, y)

All coordinates are measured in millimeters.
Joint A is defined as the origin (0, 0).

These dictionaries are used for:
    - Truss visualization
    - Member length verification
    - Member direction coefficients
    - Equilibrium matrix construction
    - Computational member force analysis
"""
CoordinatesWarren = {
    "a": (0, 0),
    "b": (1500, h),
    "c": (3000, 0),
    "d": (4500, h),
    "e": (6000, 0),
    "f": (7500, h),
    "g": (9000, 0),
    "h": (10500, h),
    "i": (12000, 0)
}

CoordinatesPratt = {
    # Bottom chord joints
    "a": (0, 0),
    "b": (1500, 0),
    "c": (3000, 0),
    "d": (4500, 0),
    "e": (6000, 0),
    "f": (7500, 0),
    "g": (9000, 0),
    "h": (10500, 0),
    "i": (12000, 0),

    # Top chord joints
    "j": (1500, h),
    "k": (3000, h),
    "l": (4500, h),
    "m": (6000, h),
    "n": (7500, h),
    "o": (9000, h),
    "p": (10500, h)
}

def DeflectionCalc(Members, A, E, DeltaMax, Design, *, verbose=None):
    """
    Deflection Analysis
    """

    verbose = _verbose_enabled("deflection", verbose)
    DeltaTotal = 0

    if verbose:
        print(f"\n{Design} Truss Deflection Analysis")
        print("--------------------------------")

    for Member, Values in Members.items():

        N, n, q, L = Values

        Delta = (N * n * L * q) / (A * E)

        DeltaTotal += Delta

        if verbose:
            print(f"{Member}: {Delta:.3f} mm")

    if verbose:
        if abs(DeltaTotal) <= DeltaMax:
            print("Valid: Deflection within allowable limit.")
            print(f"{abs(DeltaTotal):.3f} mm <= {DeltaMax:.3f} mm")
        else:
            print("Invalid: Deflection exceeds allowable limit.")
            print(f"{abs(DeltaTotal):.3f} mm > {DeltaMax:.3f} mm")

    return DeltaTotal

def MassCalc(Members, A, rho, Design, *, verbose=None):
    """
    Mass Analysis
    """

    verbose = _verbose_enabled("mass", verbose)
    MassTotal = 0

    if verbose:
        print(f"\n{Design} Truss Mass Analysis")
        print("----------------------------")

    for Member, Values in Members.items():

        N, n, q, L = Values

        Mass = (A * L * q * rho) / 1e9

        MassTotal += Mass

        if verbose:
            print(f"{Member}: {Mass:.3f} kg")

    if verbose:
        print(f"Total Mass: {MassTotal:.3f} kg")
        print(f"Combined Truss Mass: {2 * MassTotal:.3f} kg")
    
    return MassTotal

def SelfWeightCalc(Members, A, rho, g, P, Design, *, verbose=None):
    """
    Self-Weight Analysis
    """

    verbose = _verbose_enabled("self_weight", verbose)
    WeightTotal = 0

    if verbose:
        print(f"\n{Design} Truss Self-Weight Analysis")
        print("----------------------------------")

    for Member, Values in Members.items():

        N, n, q, L = Values

        Weight = (A * L * q * rho * g) / 1e9

        WeightTotal += Weight

        if verbose:
            print(f"{Member}: {Weight:.3f} N")

    LoadTotal = (P/2) + WeightTotal
    Ay = LoadTotal / 2
    Ry = LoadTotal / 2

    if verbose:
        print(f"Updated Single Truss Load: {LoadTotal:.3f} N")
        print(f"Updated Combined Truss Load: {2 * LoadTotal:.3f} N")

        print(f"Support Reaction Ay: {Ay:.3f} N")
        print(f"Support Reaction Ry: {Ry:.3f} N")

    return WeightTotal

def JointLoadCalc(Connectivity, A, rho, g, Design, *, verbose=None):
    """
    Joint Load Analysis
    """

    verbose = _verbose_enabled("joint_loads", verbose)
    JointLoads = {}

    if verbose:
        print(f"\n{Design} Truss Joint Load Analysis")
        print("----------------------------------")

    for Member, L in Connectivity.items():

        Joint1 = Member[0]
        Joint2 = Member[1]

        Load = (A * L * rho * g) / 1e9

        JointLoads.setdefault(Joint1, 0)
        JointLoads.setdefault(Joint2, 0)

        JointLoads[Joint1] += Load/2
        JointLoads[Joint2] += Load/2

    if verbose:
        for Joint, Load in sorted(JointLoads.items()):
            print(f"{Joint}: {Load:.3f} N")

        LoadTotal = sum(JointLoads.values())

        print(f"Total Distributed Load: {LoadTotal:.3f} N")

    return JointLoads

def CombinedLoadCalc(JointLoads, PedestrianLoad, Design, *, verbose=None):
    """
    Combined Load Analysis
    """

    verbose = _verbose_enabled("combined_loads", verbose)
    CombinedLoads = {}

    if verbose:
        print(f"\n{Design} Truss Combined Load Analysis")
        print("------------------------------------")

    for Joint, Load in JointLoads.items():

        Pedestrian = PedestrianLoad.get(Joint, 0)

        Combined = Load + Pedestrian

        CombinedLoads[Joint] = Combined

        if verbose:
            print(f"{Joint}: {Combined:.3f} N")

    if verbose:
        LoadTotal = sum(CombinedLoads.values())

        print(f"Total Combined Load: {LoadTotal:.3f} N")

    return CombinedLoads

def MemberDirectionCalc(Connectivity, Coordinates, Design, *, verbose=None):
    """
    Member Direction Coefficient Analysis
    """

    verbose = _verbose_enabled("directions", verbose)
    DirectionCoefficients = {}

    if verbose:
        print(f"\n{Design} Truss Member Direction Coefficient Analysis")
        print("---------------------------------------------------")

    for Member, L in Connectivity.items():

        Joint1 = Member[0]
        Joint2 = Member[1]

        x1, y1 = Coordinates[Joint1]
        x2, y2 = Coordinates[Joint2]

        dx = x2 - x1
        dy = y2 - y1

        L_actual = (dx**2 + dy**2)**0.5
        if L_actual == 0:
            raise ValueError(f"Member {Member} has zero length. Check joint coordinates.")
        if abs(L_actual - L) > 1e-3:
            print(f"Warning: Length mismatch for member {Member}. Expected {L} mm, got {L_actual:.3f} mm.")

        c = dx / L_actual
        s = dy / L_actual

        if abs(c**2 + s**2 - 1) > 1e-3:
            raise ValueError(f"Direction coefficients for member {Member} do not satisfy c^2 + s^2 = 1.")

        DirectionCoefficients[Member] = (c, s)

        if verbose:
            print(f"{Member}: c = {c:.6f}, s = {s:.6f}")

    return DirectionCoefficients

def EquilibriumMatrixCalc(Connectivity, Coordinates, DirectionCoefficients, Design, *, verbose=None):
    """
    Equilibrium Matrix Construction
    """

    verbose = _verbose_enabled("equilibrium_matrix", verbose)
    Joints = list(Coordinates.keys())
    Members = list(Connectivity.keys())

    NumJoints = len(Joints)
    NumMembers = len(Members)
    NumReactions = 3

    NumEquations = 2 * NumJoints
    NumUnknowns = NumMembers + NumReactions

    # Initialize the empty matrix
    Matrix = np.zeros((NumEquations, NumUnknowns))

    # Populate member direction coefficients
    for j, Joint in enumerate(Joints):
        for m, Member in enumerate(Members):

            if Joint in Member:

                c, s = DirectionCoefficients[Member]

                if Joint == Member[0]:
                    Matrix[2*j, m] = c
                    Matrix[2*j + 1, m] = s

                else:
                    Matrix[2*j, m] = -c
                    Matrix[2*j + 1, m] = -s

    LeftSupport = Joints.index('a')
    RightSupport = Joints.index('i')

    Matrix[2*LeftSupport, NumMembers] = 1
    Matrix[2*LeftSupport + 1, NumMembers + 1] = 1
    Matrix[2*RightSupport + 1, NumMembers + 2] = 1

    if verbose:
        print(f"\n{Design} Truss Equilibrium Matrix")
        print("----------------------------------")

        print(f"Number of equations: {NumEquations}")
        print(f"Number of unknowns: {NumUnknowns}")
        print(f"Matrix dimensions: {Matrix.shape}")

        print("\nEquilibrium Matrix:")
        print(Matrix)

        Rank = np.linalg.matrix_rank(Matrix)
        Nullity = NumUnknowns - Rank

        print(f"\nMatrix Rank: {Rank}")
        print(f"Matrix Nullity: {Nullity}")
    return Matrix

def LoadVectorCalc(Coordinates, CombinedLoads, Design, *, verbose=None):
    """
    Load Vector Construction
    """

    verbose = _verbose_enabled("load_vector", verbose)
    Joints = list(Coordinates.keys())
    NumJoints = len(Joints)
    NumReactions = 3

    LoadVector = np.zeros((2 * NumJoints, 1))

    for j, Joint in enumerate(Joints):

        Load = CombinedLoads.get(Joint, 0)

        LoadVector[2*j + 1, 0] = Load

    if verbose:
        print(f"\n{Design} Truss Load Vector")
        print("--------------------------")

        print(f"Load Vector dimensions: {LoadVector.shape}")

        print("\nLoad Vector:")
        print(LoadVector)

    return LoadVector

def MemberForceCalc(Matrix, LoadVector, Connectivity, Design, *, verbose=None):
    """
    Member Force Analysis
    """

    verbose = _verbose_enabled("member_forces", verbose)
    if verbose:
        print(f"\n{Design} Truss Member Force Analysis")
        print("------------------------------------")

    try:
        Solution = np.linalg.solve(Matrix, LoadVector)
    except np.linalg.LinAlgError as e:
        print(f"Error solving the system: {e}")
        return None

    if verbose:
        Members = list(Connectivity.keys())
        Reactions = ['Ax', 'Ay', 'Ry']

        for i, Member in enumerate(Members):
            Force = Solution[i, 0]
            ForceType = "Tension" if Force > 1e-6 else "Compression" if Force < -1e-6 else "Zero Force"
            print(f"{Member}: {Force:.3f} N ({ForceType})")

        for i, Reaction in enumerate(Reactions):
            Force = Solution[len(Members) + i, 0]
            print(f"{Reaction}: {Force:.3f} N")

        Residual = Matrix @ Solution - LoadVector

        print(f"\nMaximum Equilibrium Error: "
              f"{np.max(np.abs(Residual)):.3e} N")
    
    return Solution

def StressCalc(Solution, Connectivity, A, SigmaY, FSMin, Design, *, verbose=None):
    """
    Stress Analysis
    """

    verbose = _verbose_enabled("stress", verbose)
    if verbose:
        print(f"\n{Design} Truss Stress Analysis")
        print("------------------------------")

    Members = list(Connectivity.keys())
    Stresses = {}
    FS = {}

    for i, Member in enumerate(Members):
        Force = Solution[i, 0]
        Stress = Force / A
        Stresses[Member] = Stress

        if Stress > 0:
            FS[Member] = SigmaY / Stress
        elif Stress < 0:
            FS[Member] = SigmaY / abs(Stress)
        else:
            FS[Member] = float('inf')

        if verbose:
            ForceType = "Tension" if Force > 1e-6 else "Compression" if Force < -1e-6 else "Zero Force"
            print(f"{Member}: Stress = {Stress:.3f} MPa ({ForceType}), "
                  f"Factor of Safety = {FS[Member]:.3f}")

    CriticalMembers = min(FS, key=FS.get)
    CriticalFS = FS[CriticalMembers]
    
    return Stresses, FS

def BucklingCalc(Solution, Connectivity, I, E, SigmaY, FSMin, Design, *, verbose=None):
    """
    Buckling Analysis
    """

    verbose = _verbose_enabled("buckling", verbose)
    if verbose:
        print(f"\n{Design} Truss Buckling Analysis")
        print("-------------------------------")

    Members = list(Connectivity.keys())
    BucklingFS = {}

    for i, Member in enumerate(Members):
        Force = Solution[i, 0]
        L = Connectivity[Member]
        K = 1.0
        Pcr = (np.pi**2 * E * I) / (K * L)**2

        if Force < -1e-6:
            BucklingFS[Member] = Pcr / abs(Force)
        else:
            BucklingFS[Member] = float('inf')

        if verbose:
            FSDisplay = (
            f"{BucklingFS[Member]:.3f}" if Force < -1e-6 else
                "N/A (Tension)" if Force > 1e-6 else
                "N/A (Zero Force)"
            )

            print(f"{Member}: Critical Load = {Pcr:.3f} N, "
                f"Applied Load = {Force:.3f} N, "
                f"Factor of Safety against Buckling = {FSDisplay}")

    return BucklingFS

def UpdatedDeflectionCalc(Solution, Connectivity, Members, A, E, DeltaMax, Design, *, verbose=None):
    """
    Updated Deflection Analysis Including Self-Weight
    """

    verbose = _verbose_enabled("updated_deflection", verbose)

    DeltaTotal = 0
    MemberOrder = list(Connectivity.keys())

    if verbose:
        print(f"\n{Design} Truss Updated Deflection Analysis")
        print("-----------------------------------------")

    for Member, Values in Members.items():

        N, n, q, L = Values

        # Retrieve updated member force from the solution
        i = MemberOrder.index(Member)
        Force = Solution[i, 0]

        # Calculate deflection using virtual work
        Delta = (Force * n * L * q) / (A * E)

        DeltaTotal += Delta

        if verbose:
            print(f"{Member}: {Delta:.3f} mm")

    if verbose:

        print(f"\nTotal Updated Deflection: {abs(DeltaTotal):.3f} mm")
        print(f"Allowable Deflection: {DeltaMax:.3f} mm")

        if abs(DeltaTotal) <= DeltaMax:
            print("Valid: Updated deflection within allowable limit.")
        else:
            print("Invalid: Updated deflection exceeds allowable limit.")

    return DeltaTotal


if __name__ == "__main__":

    WarrenDelta = DeflectionCalc(
        MembersWarren, A, E, DeltaMax, "Warren"
    )

    PrattDelta = DeflectionCalc(
        MembersPratt, A, E, DeltaMax, "Pratt"
    )

    WarrenMass = MassCalc(
        MembersWarren, A, rho, "Warren"
    )

    PrattMass = MassCalc(
        MembersPratt, A, rho, "Pratt"
    )

    WarrenWeight = SelfWeightCalc(
        MembersWarren, A, rho, g, P, "Warren"
    )

    PrattWeight = SelfWeightCalc(
        MembersPratt, A, rho, g, P, "Pratt"
    )

    WarrenLoad = JointLoadCalc(
        ConnectivityWarren, A, rho, g, "Warren"
    )

    PrattLoad = JointLoadCalc(
        ConnectivityPratt, A, rho, g, "Pratt"
    )

    WarrenCombined = CombinedLoadCalc(
        WarrenLoad, PedestrianLoadWarren, "Warren"
    )

    PrattCombined = CombinedLoadCalc(
        PrattLoad, PedestrianLoadPratt, "Pratt"
    )

    WarrenDirection = MemberDirectionCalc(
        ConnectivityWarren, CoordinatesWarren, "Warren"
    )

    PrattDirection = MemberDirectionCalc(
        ConnectivityPratt, CoordinatesPratt, "Pratt"
    )

    WarrenEquilibrium = EquilibriumMatrixCalc(
        ConnectivityWarren, CoordinatesWarren, WarrenDirection, "Warren"
    )

    PrattEquilibrium = EquilibriumMatrixCalc(
        ConnectivityPratt, CoordinatesPratt, PrattDirection, "Pratt"
    )

    WarrenLoadVector = LoadVectorCalc(
        CoordinatesWarren, WarrenCombined, "Warren"
    )

    PrattLoadVector = LoadVectorCalc(
        CoordinatesPratt, PrattCombined, "Pratt"
    )

    WarrenMemberForces = MemberForceCalc(
        WarrenEquilibrium, WarrenLoadVector, ConnectivityWarren, "Warren"
    )

    PrattMemberForces = MemberForceCalc(
        PrattEquilibrium, PrattLoadVector, ConnectivityPratt, "Pratt"
    )

    WarrenStresses, WarrenFS = StressCalc(
        WarrenMemberForces, ConnectivityWarren, A, SigmaY, FSMin, "Warren"
    )

    PrattStresses, PrattFS = StressCalc(
        PrattMemberForces, ConnectivityPratt, A, SigmaY, FSMin, "Pratt"
    )

    WarrenBucklingFS = BucklingCalc(
        WarrenMemberForces, ConnectivityWarren, I, E, SigmaY, FSMin, "Warren"
    )

    PrattBucklingFS = BucklingCalc(
        PrattMemberForces, ConnectivityPratt, I, E, SigmaY, FSMin, "Pratt"
    )

    WarrenUpdatedDelta = UpdatedDeflectionCalc(
        WarrenMemberForces, ConnectivityWarren, MembersWarren, A, E, DeltaMax, "Warren"
    )

    PrattUpdatedDelta = UpdatedDeflectionCalc(
        PrattMemberForces, ConnectivityPratt, MembersPratt, A, E, DeltaMax, "Pratt"
    )

    if PrintSummary:
        print("\nCalculation summary")
        print("-------------------")
        for Design, Delta, Mass, Forces in (
            ("Warren", WarrenDelta, WarrenMass, WarrenMemberForces),
            ("Pratt", PrattDelta, PrattMass, PrattMemberForces),
        ):
            DeflectionStatus = "within limit" if abs(Delta) <= DeltaMax else "EXCEEDS LIMIT"
            ForceStatus = "solved" if Forces is not None else "FAILED"
            print(f"{Design}: deflection {abs(Delta):.3f} mm ({DeflectionStatus}); "
                  f"single-truss mass {Mass:.3f} kg; member forces {ForceStatus}")
