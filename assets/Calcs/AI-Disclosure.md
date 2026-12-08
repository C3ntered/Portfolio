# AI Usage and Supporting Documentation
**Project:** Warren and Pratt Truss Bridge Design  
**Student:** Kai Holland  
**Course:** Statics and Mechanics of Materials  
**Tool:** OpenAI ChatGPT  
**Period:** December 2026

## Scope and status

AI was used during the structural analysis, Python implementation, interpretation of results, report preparation, and portfolio presentation. This record distinguishes verbatim prompts available in the conversation from reconstructed summaries of earlier interactions. It is a partial disclosure, not a complete transcript. Before submission, the student must append missing original prompts, outputs, follow-up exchanges, and evidence of their own verification. No undocumented verification is asserted.

## 1. Preliminary calculations and numerical checks

- **Original prompt:** Not recovered; attach the original exchange. 
- **AI output (summary, not verbatim):** Assistance with truss equilibrium, member forces, virtual work, and comparison of deflection with the allowable limit. Reported preliminary deflections were 3.606 mm (Warren) and 3.915 mm (Pratt).
- **Iteration:** The analysis was extended to include structural self-weight and updated member forces. AI subsequently reported updated deflections of 3.795 mm and 4.218 mm, respectively.
- **Use:** Numerical checks and interpretation of the design requirements.
- **Verification evidence available:** The handwritten calculations and Python source linked below contain the analysis and reported results. Their existence does not demonstrate independent verification.
- **Student verification to document:** Compare actual and virtual member forces with hand calculations; recompute the virtual-work sum; record units, differences, and any corrections.

## 2. Python development and debugging

- **Original prompt:** Not recovered; attach the original exchange.
- **AI output (summary, not verbatim):** Identified a case-sensitive variable naming error (`Values` versus `values`) that caused a NameError and suggested correcting dictionary unpacking. AI also assisted with interpretation of the virtual-work implementation.
- **Iteration:** The analysis expanded to mass, self-weight, joint load distribution, equilibrium matrices, updated stress, buckling, and deflection.
- **Use:** Assistance with computational implementation and troubleshooting.
- **Verification evidence available:** The published Python source includes a NumPy linear system solver and reports equilibrium residuals. The report states residuals of 3.638 × 10⁻¹² N (Warren) and 1.862 × 10⁻¹² N (Pratt).
- **Student verification to document:** Attach the original error, corrected code, execution output, and an independently calculated example. Check matrix rank, force balance, symmetry, and the consistency of the member data. Residuals establish consistency of the equations as implemented, not correctness of the physical model.

## 3. Report writing and review

- **Original prompts (verbatim):** “Okay, and do you mind helping to write this, I am so close to being done”; “Okay wait can you just fill in the rest”; “Okay just double check to make sure this is good”; “Oh I also need an AI usage part”.
- **AI output:** Earlier full responses were not recovered. AI assisted with writing and reviewing sections of the technical report, including computational methodology and discussion of results. Attach complete responses.
- **Iteration:** The report was expanded and subsequently reviewed and reformatted for the portfolio.
- **Use:** Drafting, organization, wording, and technical interpretation; assistance was not limited to grammar.
- **Student verification to document:** Identify which sections were AI-drafted, what was retained or revised, and how each technical claim was checked against the calculations and code.

## 4. Portfolio formatting

- **Original prompt (verbatim):** “This is the site, can you go thrpough and fix it, and reformat it”.
- **AI output (verbatim excerpt):** “I retained all 14 detailed computational analysis sections, including your equations, variable definitions, and numerical results.”
- **Iteration:** AI edited the project Markdown directly in GitHub, moved the results to the beginning, restructured headings, improved prose, added limitations, and generated an illustrative cover schematic.
- **Verification:** GitHub recorded the changes. The assistant explicitly stated that it had not independently recalculated the original numerical results or verified the deployed rendering.
- **Supporting output:** [Portfolio editing commit](https://github.com/C3ntered/Portfolio/commit/0211c15f6151401462f0e295c13341e8cadd5710).

## 5. Mathematical notation and rendering

- **Original prompt (verbatim):** “Okay Latex is still not rendering well. Also how should I include my assembaly of my truss (very simple drawing)”
- **AI output (verbatim excerpt):** “Added MathJax support.” and “Corrected 73 inline mathematical expressions.”
- **Iteration:** AI added an opt-in MathJax configuration and normalized inline delimiters.
- **Verification:** Source commits succeeded; live rendering was not independently verified. The student should inspect rendered equations against the original equations.
- **Supporting outputs:** [MathJax layout change](https://github.com/C3ntered/Portfolio/commit/9cce1d19e3bdeace95a1a6fbcfc531823a7f11de), [notation change](https://github.com/C3ntered/Portfolio/commit/7c3c53a608a9531a020265ea7a70953e27dd7c5a).

## 6. CAD documentation and source links

- **Original prompt (verbatim):** “Okay here is the Truss CAD, also dont forget to add the python file connection”.
- **AI output (verbatim excerpt):** “I found your original Python analysis file in the repository at `assets/Calcs/calcs.py`”.
- **Iteration:** AI added the conceptual CAD description and links to the original Python script and handwritten calculations.
- **Verification:** GitHub recorded the source changes. AI could not upload the supplied CAD image; it did not create the student's actual CAD assembly.
- **Supporting output:** [CAD description and source-link commit](https://github.com/C3ntered/Portfolio/commit/dd2895dd1848ef89299bbf55a8eb55db93a24c7f).

## 7. Preparation of this disclosure

- **Original prompt (verbatim):** “Oh also add an AI disclosure document. AI usage is strongly discouraged for this assignment. For any instances of AI usage, supporting documentation with information such as the prompt you used, the output, how you iterated on the answers given by AI and how you verified them must be provided.”
- **AI output:** This disclosure draft and the associated portfolio link.
- **Iteration and verification:** Student review pending. The draft itself is AI-assisted and must be checked against the full original conversation history.

## Supporting engineering artifacts

- [Handwritten calculations (PDF)](https://c3ntered.github.io/Portfolio/assets/Calcs/HandCalculations.pdf)
- [Original Python source](https://github.com/C3ntered/Portfolio/blob/main/assets/Calcs/calcs.py)
- [Bridge design report and results](https://c3ntered.github.io/Portfolio/projects/BridgeDesign/)
- [Report source and revision history](https://github.com/C3ntered/Portfolio/commits/main/_projects/BridgeDesign.md)

## Required completion before submission

For every missing interaction, append the original prompt, complete AI output (or clearly labeled relevant excerpt with full transcript attached), follow-up prompts and corrections, the portion used in the submission, and actual verification evidence. Record unsuccessful or incorrect AI outputs as well as accepted outputs. Do not substitute reconstructed wording for original transcripts or describe planned checks as completed checks.

This document does not establish that AI use was permitted or that the assignment's documentation requirement has been fully satisfied. The student must review the course policy and submit the required supporting records.
