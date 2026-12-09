# %% 1. Imports
import uproot
import awkward as ak
import vector
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import infofile

# %% 2. Load real data
branches = ["lep_pt", "lep_eta", "lep_phi", "lep_E", "lep_charge", "lep_type"]
parts = []
for name in ["data_A", "data_B", "data_C", "data_D"]:
    path = f"data/4lep/Data/{name}.4lep.root"
    tree = uproot.open(path)["mini"]
    parts.append(tree.arrays(branches, library="ak"))
events = ak.concatenate(parts)
print(len(events), "events")

# %% Select candidates

n_lep = ak.num(events.lep_pt)
mask_four = n_lep == 4
events = events[mask_four]
print("exactly 4 leptons:", len(events))

q = events.lep_charge
mask_charge = q[:,0] + q[:,1] + q[:,2] + q[:,3] == 0

t = events.lep_type
type_sum = t[:,0] +t[:,1] + t[:,2] + t[:,3]
mask_flavour = (type_sum == 44) | (type_sum == 48) | (type_sum == 52)

mask = mask_charge & mask_flavour
print("before:", len(events), " passing:", ak.sum(mask))
events = events[mask]
print("after:", len(events))

# %% Calculate the invariant mass

p4 = vector.zip({
    "pt":  events.lep_pt,
    "eta": events.lep_eta,
    "phi": events.lep_phi,
    "E":   events.lep_E,
})

z = p4[:, 0] + p4[:, 1] + p4[:,2] +p4[:,3]
mass_data = z.M*0.001

print(mass_data[:10])
print(len(mass_data))

# %% Plot histogram

plt.hist(mass_data,bins=34,range=[75, 250])
plt.xlabel('Invariant mass (GeV)')
plt.ylabel('Number of events')
plt.savefig("figures/m4l_data_only.png", dpi=200)
plt.show()

# %% Load ggH125 sample, apply cuts, weights

def select_events(events):
    events = events[ak.num(events.lep_pt) == 4]
    q = events.lep_charge
    t = events.lep_type
    mask_charge = q[:, 0] + q[:, 1] + q[:, 2] + q[:, 3] == 0
    type_sum = t[:, 0] + t[:, 1] + t[:, 2] + t[:, 3]
    mask_flavour = (type_sum == 44) | (type_sum == 48) | (type_sum == 52)
    return events[mask_charge & mask_flavour]

#print(len(events))

sample = "ggH125_ZZ4lep"
dsid = infofile.infos[sample]["DSID"]
path = f"data/4lep/MC/mc_{dsid}.{sample}.4lep.root"
print(path)

branches_mc = ["lep_pt", "lep_eta", "lep_phi", "lep_E", "lep_charge", "lep_type",
               "mcWeight", "scaleFactor_PILEUP", "scaleFactor_ELE",
               "scaleFactor_MUON", "scaleFactor_LepTRIGGER"]

tree = uproot.open(path)["mini"]
mc = tree.arrays(branches_mc, library="ak")
print("Simulated events:", len(mc))

mc = select_events(mc)
print("After cuts:", len(mc))

info = infofile.infos[sample]
lumi = 10  # fb^-1, the amount of real data
xsec_weight = lumi * 1000 * info["xsec"] / (info["sumw"] * info["red_eff"])

weights = (xsec_weight * mc.mcWeight * mc.scaleFactor_PILEUP
           * mc.scaleFactor_ELE * mc.scaleFactor_MUON
           * mc.scaleFactor_LepTRIGGER)

print("Expected Higgs events:", ak.sum(weights))

# %% Calculate the invariant mass

p4_mc = vector.zip({
    "pt":  mc.lep_pt,
    "eta": mc.lep_eta,
    "phi": mc.lep_phi,
    "E":   mc.lep_E,
})

z_mc = p4_mc[:, 0] + p4_mc[:, 1] + p4_mc[:, 2] + p4_mc[:, 3]
mass_mc = z_mc.M * 0.001

print(mass_mc[:10])
print(len(mass_mc))

#print(len(mass_mc), len(weights))

# %% Plot histogram

plt.hist(ak.to_numpy(mass_mc), bins=34, range=[80, 250],
         weights=ak.to_numpy(weights))
plt.xlabel("Invariant mass (GeV)")
plt.ylabel("Expected events")
plt.savefig("figures/ggH125_mc.png", dpi=200)

plt.show()