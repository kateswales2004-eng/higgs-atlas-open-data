# Z boson reconstruction from ATLAS Open Data (exactly2lep skim)
# %% 1. Imports
import uproot
import awkward as ak
import vector
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# %% 2. Open the file

path = r"C:\Users\kates\Documents\higgs-project\data\data_A.exactly2lep.root"

tree = uproot.open(path)["mini"]
print("Number of events:", tree.num_entries)

# %% 3. Check the variables exist
branches = ["lep_pt", "lep_eta", "lep_phi", "lep_E", "lep_charge", "lep_type"]
for name in branches:
    print(name, name in tree.keys())

# %% 4. Read the data

events = tree.arrays(branches, library="ak", entry_stop=100000)
print(len(events), "events read")

# %% 5. Select Z candidates
# TODO: keep only events where the two leptons
#   (a) have opposite charge  -> lep_charge[:, 0] + lep_charge[:, 1] == 0
#   (b) are the same flavour  -> compare lep_type[:, 0] and lep_type[:, 1]

mask_charge = events.lep_charge[:, 0] + events.lep_charge[:, 1] == 0
mask_flavour = events.lep_type[:, 0] == events.lep_type[:, 1]

mask = mask_charge & mask_flavour
print(len(events), ak.sum(mask))   # events before, and how many pass

events = events[mask]
print(len(events)) 

# %% 6. Calculate the invariant mass
# TODO: build four-vectors with
#   p4 = vector.zip({"pt": ..., "eta": ..., "phi": ..., "E": ...})
# add the two leptons (p4[:, 0] + p4[:, 1]) and take .M

p4 = vector.zip({
    "pt":  events.lep_pt,
    "eta": events.lep_eta,
    "phi": events.lep_phi,
    "E":   events.lep_E,
})

z = p4[:, 0] + p4[:, 1]
mass = z.M*0.001

print(mass[:10])
print(len(mass))
# %% 7. Plot
# TODO: histogram the mass between about 60 and 120 GeV with plt.hist,

plt.hist(mass,bins=60,range=[60,120])
plt.xlabel('Invariant mass (GeV)')
plt.ylabel('Number of events')
plt.savefig("figures/z_peak.png", dpi=200)
plt.show()

counts, edges = np.histogram(ak.to_numpy(mass), bins=10, range=[86, 96])
centres = (edges[:-1] + edges[1:]) / 2
def gauss_plus_line(x, A, mu, sigma, m, c):
    return A * np.exp(-(x - mu)**2 / (2 * sigma**2)) + m * x + c

p0 = [9500, 91, 2.5, 0, 200]
popt, pcov = curve_fit(gauss_plus_line, centres, counts, p0=p0)
errors = np.sqrt(np.diag(pcov))

print(f"mass  = {popt[1]:.3f} ± {errors[1]:.3f} GeV")
print(f"sigma = {popt[2]:.3f} ± {errors[2]:.3f} GeV")

x_smooth = np.linspace(86, 96, 200)
plt.errorbar(centres, counts, yerr=np.sqrt(counts), fmt='ko', label='Data')
plt.plot(x_smooth, gauss_plus_line(x_smooth, *popt), 'r-', label='Fit')
plt.xlabel('Invariant mass (GeV)')
plt.ylabel('Number of events')
plt.legend()
plt.savefig("figures/z_fit.png", dpi=200)
plt.show()