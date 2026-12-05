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

> 📄 **Example page.** Replace all of it with your own project. The Latin text below is
> filler, here to show what a finished page looks like.

For a class, we were asked to CAD a complex object. This design was...Lorem ipsum dolor sit amet, consectetur adipiscing elit. Ut nec accumsan leo. Pellentesque ornare orci enim, vitae vestibulum nibh rutrum in. Donec pharetra risus nec ipsum fringilla, et mattis tortor auctor. Duis tortor ante, posuere ut odio a, scelerisque interdum purus. Aenean faucibus luctus est, sed bibendum tellus. 

Nulla et magna urna. Morbi a ipsum sollicitudin, rhoncus risus volutpat, ultricies nunc. Quisque mollis finibus ante id imperdiet. Quisque vehicula elit sit amet felis facilisis fermentum.

![Shaded rendering of earlier version]({{ "/assets/images/radio-machine.jpg" | relative_url }}){: .inline-image-r style="width: 200px"}

Nulla et magna urna. Morbi a ipsum sollicitudin, rhoncus risus volutpat, ultricies nunc. Quisque mollis finibus ante id imperdiet. Quisque vehicula elit sit amet felis facilisis fermentum.

Aenean tincidunt aliquam arcu, in euismod dui dapibus eu. In placerat, mi et ultrices consequat, quam ligula cursus mauris, in semper neque nibh at est. Maecenas hendrerit dignissim porta. Phasellus nec fringilla dolor. Etiam efficitur nisi sit amet velit pharetra feugiat. Etiam ultrices turpis at leo semper, eleifend scelerisque neque malesuada. Aliquam molestie congue rhoncus. Donec blandit neque dolor, nec tristique mi pretium ac. Mauris tincidunt ullamcorper magna, nec pellentesque mi sagittis quis.

I was inspired by this old radio when I made this rendering:

![Photo of old radio]({{ "/assets/images/old-radio.jpg" | relative_url }}){: .inline-image-l}

Aenean tincidunt aliquam arcu, in euismod dui dapibus eu. In placerat, mi et ultrices consequat, quam ligula cursus mauris, in semper neque nibh at est. Maecenas hendrerit dignissim porta. Phasellus nec fringilla dolor. Etiam efficitur nisi sit amet velit pharetra feugiat. Etiam ultrices turpis at leo semper, eleifend scelerisque neque malesuada. Aliquam molestie congue rhoncus. Donec blandit neque dolor, nec tristique mi pretium ac. Mauris tincidunt ullamcorper magna, nec pellentesque mi sagittis quis.

Aenean tincidunt aliquam arcu, in euismod dui dapibus eu. In placerat, mi et ultrices consequat, quam ligula cursus mauris, in semper neque nibh at est. Maecenas hendrerit dignissim porta. Phasellus nec fringilla dolor. Etiam efficitur nisi sit amet velit pharetra feugiat. Etiam ultrices turpis at leo semper, eleifend scelerisque neque malesuada. Aliquam molestie congue rhoncus. Donec blandit neque dolor, nec tristique mi pretium ac. Mauris tincidunt ullamcorper magna, nec pellentesque mi sagittis quis.

```python
"""
A calculation script that will run the more complex calculations in the background once I have shown the hand calculation.
"""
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
```

