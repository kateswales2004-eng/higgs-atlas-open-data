Higgs boson reconstruction from ATLAS Open Data

Final year B.Sc. physics project, University of Salford (2026/27). Supervisor: Prof. Ian Morrison (pending confirmation).

Aim

To reconstruct the Higgs boson in the H -> ZZ* -> 4 lepton channel from real ATLAS Open Data, building practical data analysis and programming skills relevant to postgraduate study in particle and nuclear physics.

Data
ATLAS 13 TeV Open Data (2016 proton-proton collisions, 10 fb^-1), 4-lepton skim, ROOT format.
Documentation: https://opendata.atlas.cern
Reference document: ATL-OREACH-PUB-2020-001
Data are read over the web with uproot and are not stored in this repository.
Citation (add the DOI from the CERN Open Data Portal record): TODO
Plan
Weeks	Focus
1-2	Background reading (2012 ATLAS discovery paper); run the ATLAS tutorial notebook; review previous J/psi work
3-4	Set up environment, read dataset documentation; validate method by reconstructing the Z boson peak
5-7	Full H -> ZZ* -> 4l reconstruction; compare at least two lepton-pairing strategies
8-10	Fit signal plus background; extract mass and signal significance
11-12	Write methods/results section of dissertation
13+	Chosen extension, systematic uncertainty discussion, dissertation writing and revision
Repository structure
README.md          this file
notes/log.md       dated working log (what I did, what I learned, problems)
notebooks/         my own analysis notebooks/scripts
figures/           plots produced by the analysis
data/              local data files (not tracked by git)
Setup

Python 3 with: uproot, awkward, vector, numpy, matplotlib, scipy (and pandas if needed).

pip install uproot awkward vector numpy matplotlib scipy
Acknowledgements

The analysis is based on the ATLAS Open Data educational tutorial notebooks (https://github.com/atlas-outreach-data-tools/notebooks-collection-opendata). Any code adapted from them is credited in the relevant file. ATLAS Open Data are released under CC0 for educational use and are not suitable for scientific publication.

Status

Not started. See notes/log.md for progress.# higgs-atlas-open-data
