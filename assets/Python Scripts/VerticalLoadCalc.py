def WarrenCalc():
  #local Varibales (Material and cross-sectional properties)
  E = 70000       # Young's modulus (MPa)
  A = 624         # Cross-sectional area (mm^2)
  L = 3000        # Member length (mm)
  DeltaMax = 25  # Allowable deflection (mm)
  DeltaTotal = 0

  """
  Simple lists containing members of each brige design.
  List containing: [Actual force (N), virtual coefficient, quantity]
  """
  MembersWarren = {
      "ab": [-6495,   -0.577350, 2],
      "ac": [3247.5,   0.288675, 2],
      "bc": [6495,     0.577350, 2],
      "bd": [-6495,   -0.577350, 2],
      "cd": [-2165,   -0.577350, 2],
      "ce": [7577.5,   0.866025, 2],
      "de": [2165,     0.577350, 2],
      "df": [-8660,   -1.154701, 1]
  }

  for Member, Values in MembersWarren.items():

      N = Values[0]
      n = Values[1]
      q = Values[2]

      Delta = (N * n * L * q) / (A * E)

      DeltaTotal += Delta

      print(f"{Member}: {Delta:.3f} mm")

  print(f"\nTotal deflection: {DeltaTotal:.3f} mm")

  if abs(DeltaTotal) <= DeltaMax:
      print("Valid: Deflection within amount.")
  else:
      print("Invalid: Deflection exceeds allowable amount.")

WarrenCalc()