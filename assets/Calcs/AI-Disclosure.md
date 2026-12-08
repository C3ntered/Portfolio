# AI Usage and Supporting Documentation

**Student:** Kai Holland  
**Project:** Warren and Pratt pedestrian truss bridge design  
**AI tool:** OpenAI ChatGPT  
**Period:** December 2026

## Scope and evidence

The assignment strongly discourages AI use and requires supporting documentation of prompts, outputs, iterations, and verification. This record indexes all four transcript exports supplied by the student. The separate submission package contains appendices that reproduce those files without edits, including unsuccessful attempts, AI responses, pasted code, and terminal output. Line references below use the original files' 1-based physical line numbers. Some exchanges reference images, documents or selected text whose original contents are not included in the exports. The record should therefore be supplemented with any missing attachments or exchanges before submission. It does not establish that AI use was permitted.

AI assistance extended beyond tutoring and proofreading: it included numerical calculations, suggestions on design decisions, implementation examples, direct code rewrites, interpretation of results, and drafting substantial portions of the technical report. The initial request was “I dont want you to build anything, I just want you to help me make it” (Appendix 1, line 1). Later requests expanded the scope of assistance.

## Evidence index

Each entry points to the original prompts, responses and follow-ups in the accompanying appendices. Descriptions below are summaries unless enclosed in quotation marks. AI confirmation is not independent student verification.

| Activity | Original record (appendix: lines) | AI output and iteration | Verification evidence and limits |
|---|---|---|---|
| Requirements, concept selection and geometry | 1: 1–688, 690–879, 1541–1600 | AI supplied roadmap, equations, truss comparison and height calculation. Student sketched the Warren truss and proposed four equilateral triangles. AI corrected the member count from 10 to 15. | Student counted nine joints and calculated 45 m total length; AI corrected the chord count. Sketch itself is referenced, not reproduced in the transcript. |
| Geometry and pedestrian loading | 1: 2231–2914 | AI reviewed geometry and tributary loading, including 15 kN per side truss. | Student reported 63.186 m for Pratt and corrected Warren end/interior loads to 1.875/3.75 kN. |
| Actual member forces | 1: 3448–3553, 5103–5820 | AI supplied equilibrium guidance and corrected a force sign. Student provided individual force results. | Student calculated AB magnitude 6.495 kN, AC tension 3.2475 kN, and Pratt member results. AI corrected AB to compression under the assumed tension convention. |
| Material and cross-section | 1: 7586–7605, 8727–8745, 9345–9415, 9760–9815, 11162–11189 | Student asked AI to crunch specific strength/stiffness numbers; AI provided numerical assistance, checked minimum areas and Euler buckling, and challenged an inertia result. | Student reported minimum area 72.17 mm², Pratt minimum inertia 1.9744×10⁵ mm⁴, and Euler load 21659 N. AI checked these; original material source and final arithmetic still need student review. |
| Preliminary deflection and virtual work | 1: end of transcript; 2: 1–37, 134–181, 246–460 | AI corrected case-sensitive Python variable names, supplied equations, reviewed virtual joint forces, and explained rounding of −1.154 versus −1.155. | Student ran Warren code and pasted eight contributions totaling 3.606 mm. Student challenged rounding in member DF. This documents iteration rather than independent confirmation of every coefficient. |
| Mass calculation | 2: 1490–1565 | AI corrected the mm³-to-m³ conversion to divide by 10⁹ and provided a corrected function. | Student pasted execution results of 76.097 and 106.851 kg per truss. AI cross-checked using total member length. |
| Self-weight and connectivity | 2: 1565–3127 | AI assisted with self-weight, joint load distribution, member dictionaries, and geometry. Student supplied successive code and outputs. | See original transcript for the individual checks; the final report still requires comparison against the actual script output. |
| Direction coefficients and debugging | 3: 1–292 | AI suggested tolerance and zero-length checks; student wrote function, encountered UnboundLocalError, and AI advised moving the check after coefficient assignment. | Student reran code and posted all 44 direction coefficients (3: 213–262). This confirms execution and provides a record of numerical results. |
| Equilibrium matrices and member solver | 3: 293–2397 | AI helped construct and explain the equilibrium system and NumPy solution; student iterated on code and output. | Student posted equilibrium residuals 3.638×10⁻¹² N and 1.862×10⁻¹² N (3: 2079, 2116). Full rank and symmetric reactions are model consistency checks. At 3: 2389–2397, student asked to skip a separate pedestrian-only comparison against hand results; that independent comparison was not documented as performed. |
| Updated stress, buckling and deflection | 3: 2398–2922 | AI advised on stress and buckling, diagnosed incorrect member indexing and missing virtual-work factors, then provided a replacement UpdatedDeflectionCalc function after “Can you just rewrite it for me?” (3: 2830–2852, approximate exchange). | Student pasted updated deflections 3.795 and 4.218 mm (3: 2854–2889). These are execution outputs from AI-assisted code, not independent validation. |
| Report organization and direct drafting | 3: 3110–3808; 4: 11–154, 154–249 and following sections | AI assisted in structuring the report, formatted equations and tables, drafted Structural Mass and then the remaining computational sections after “Okay wait can you just fill in the rest” (4: 245). | Student supplied a draft and requested review; AI-generated prose and tables should be checked against source calculations and rewritten where required by course rules. |
| Report review and corrections | 4: 880–1074 | AI identified a reported Pratt maximum joint self-weight discrepancy (96.201 vs 83.759 N), proposed sign convention clarification, limitations and a revised conclusion; supplied an AI disclosure paragraph. | This is an AI review finding, not a verified correction. Check the current Python output and report before changing or accepting the value. AI explicitly stated it did not rerun the entire solver. |

## Subsequent portfolio and disclosure work

These interactions occurred after the supplied exports and are recorded separately here.

- **Prompt:** “This is the site, can you go thrpough and fix it, and reformat it” (with the project URL). **Output/iteration:** AI rewrote the page, reorganized the results, corrected links and created an illustrative schematic. [Commit](https://github.com/C3ntered/Portfolio/commit/0211c15f6151401462f0e295c13341e8cadd5710). **Verification:** commit succeeded; live rendering and original calculations were not independently verified.
- **Prompt:** “Okay Latex is still not rendering well. Also how should I include my assembaly of my truss (very simple drawing)”. **Output/iteration:** AI added MathJax and converted inline delimiters. [Layout commit](https://github.com/C3ntered/Portfolio/commit/9cce1d19e3bdeace95a1a6fbcfc531823a7f11de), [notation commit](https://github.com/C3ntered/Portfolio/commit/7c3c53a608a9531a020265ea7a70953e27dd7c5a). **Verification:** source commits succeeded; live rendering was not checked.
- **Prompt:** “Okay here is the Truss CAD, also dont forget to add the python file connection”. **Output/iteration:** AI added a conceptual assembly description and links to source code and calculations. [Commit](https://github.com/C3ntered/Portfolio/commit/dd2895dd1848ef89299bbf55a8eb55db93a24c7f). **Verification:** commit succeeded; AI could not upload the supplied CAD image.
- **Prompt:** “Oh also add an AI disclosure document. AI usage is strongly discouraged for this assignment. For any instances of AI usage, supporting documentation with information such as the prompt you used, the output, how you iterated on the answers given by AI and how you verified them must be provided.” **Output:** AI created an initial partial disclosure. [Commit](https://github.com/C3ntered/Portfolio/commit/ada2b2e366f7661d344dfdbedbdddb2f4212e583). **Iteration:** Student supplied four transcript exports and AI created this indexed disclosure and supporting archive. **Verification:** student review pending.

## Original transcript appendices (separate submission package)

1. Appendix-1.txt — initial design, hand calculations, preliminary deflection coding (13,270 lines).
2. Appendix-2.txt — deflection debugging, virtual work, mass/self-weight and geometry dictionaries (3,127 lines).
3. Appendix-3.txt — direction coefficients, equilibrium solver, updated calculations, report planning (3,808 lines).
4. Appendix-4.md — technical report drafting, review and AI disclosure (1,074 lines).

## Supporting engineering artifacts

- [Handwritten calculations](https://github.com/C3ntered/Portfolio/blob/main/assets/Calcs/HandCalculations.pdf)
- [Python source](https://github.com/C3ntered/Portfolio/blob/main/assets/Calcs/calcs.py)

## Student review before submission

Confirm which AI suggestions and generated code were incorporated; attach missing source images and any later exchanges not in the exports; document the actual independent verification performed, including comparison of member forces against handwritten values and reconciliation of the Pratt joint-load discrepancy. Do not mark a proposed check as completed unless it was actually done. Review the disclosure itself for accuracy and follow the instructor's submission requirements. The supplied transcripts contain local environment information and are not published in this public repository; they are supplied separately to the student for submission.