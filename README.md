# Engineering-Intelligence-Book


# Engineering Intelligence: Building, Training, and Verifying AI Agents for Physical Simulation and Mechanical Design

**Author:** Rahul Saini  
**Edition:** First Edition (2026)  
**Repository:** [github repo link](https://github.com/RAH333/Engineering-Intelligence-Book)

---
![Cover Page](assets/book-cover.jpg)
## Book Overview
Teaching an artificial intelligence agent to design load-bearing mechanical structures requires far more than conversational fluency—it demands **verifiable physical reasoning**. This book bridges computational mechanical engineering (`CadQuery`, `FreeCAD`, `Gmsh`, `CalculiX`) and frontier AI post-training (`SFT`, `RLHF/DPO`, `RLVR`, `GRPO`, and `Process Reward Models`).

**[Video tutorial](https://www.youtube.com/watch?v=1x3xHfvZR3Y?si=GrDEVI71Zu0Ee0_3)**

## Complete 9-Chapter Curriculum
1. **Chapter 1: Foundations of Engineering AI Agents** — Moving from text chatbots to closed-loop simulation agents and preventing reward hacking.
2. **Chapter 2: The Five-Stage Lifecycle of Training Frontier Engineering Models** — Pre-training, SFT trajectory cloning, RLHF/DPO, RLVR, and test-time compute scaling.
3. **Chapter 3: Designing "Model-Breaking" Engineering Specifications** — Functional contracts, lookup tables, `G1`–`G4` skill pillars, and hand sanity calculations.
4. **Chapter 4: The Open-Source Simulation & Verification Stack** — Parametric CAD (`CadQuery`), `C3D10` meshing (`Gmsh`), FEA decks (`CalculiX`), and the `N–mm–MPa–tonne/mm³` unit contract.
5. **Chapter 5: Building Deterministic Python Graders & Acceptance Rubrics** — Manifold topology checks, `2.0 mm` singularity exclusion zones, force equilibrium, and printability ray-casting.
6. **Chapter 6: Data Generation Pipelines for AI Training & Research** — Latin Hypercube Sampling (DOE), synthetic self-correction trajectories, surrogate models, and Docker sandboxes.
7. **Chapter 7: Reinforcement Learning Algorithms & Process Supervision** — Process Reward Models (PRMs), Group Relative Policy Optimization (GRPO), PPO, and `pass@k` capability evaluation.
8. **Chapter 8: Trajectory Auditing & Failure Mode Taxonomy** — Classifying `E` (Engineering), `I` (Instruction), `C` (Checker), and `S` (Software) failures and auditing solver logs.
9. **Chapter 9: Conclusion & The Future of Autonomous Engineering Systems** — Coupled multi-physics, generative topology, digital twins, and practitioner roadmaps.

## Companion Open-Source Code Repositories
* **Open-Source FEA Pipeline (`CadQuery` + `Gmsh` + `CalculiX`):** [cantilever-bracket-open-fea](https://github.com)
* **Automotive Suspension FEA & Surrogate Modeling:** [automotive-suspension-fea-surrogate](https://github.com)
* **Author Portfolio:** [rahul-portfolio-mu-gray.vercel.app](https://vercel.app)

## Building the `.docx` and `.pdf` Editions Locally
```bash
pip install python-docx fpdf2
python scripts/build_editions.py
```


```
Engineering-Intelligence-Book/
├── README.md                                       # Attached as Engineering_Intelligence_Book_README.md
├── LICENSE                                         # CC-BY-4.0 or MIT License
├── manuscript/
│   └── Engineering_Intelligence_Book_Rahul_Saini.md
├── editions/
│   ├── Engineering_Intelligence_Book_Rahul_Saini.docx
│   └── Engineering_Intelligence_KDP_Edition_Rahul_Saini.pdf
├── assets/
│   └── book-cover.png                              # Save the generated cover image here
└── publishing/
    └── Amazon_KDP_Blurb_and_Metadata.md            # Attached back-cover blurb, author bio & KDP keywords
```
