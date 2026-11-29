import pandas as pd
import matplotlib.pyplot as plt

# na_values="-" treats Sentaurus "-" placeholders in shorter sweeps as empty (NaN)
df = pd.read_csv("E7.csv", na_values="-")

# .iloc[:, col] picks columns; .dropna() removes empty placeholder rows
vg_base = df.iloc[:, 0].dropna()
id_base = df.iloc[:, 1].dropna()

vg_no_enorm = df.iloc[:, 4].dropna()
id_no_enorm = df.iloc[:, 5].dropna()

vg_no_hfsat = df.iloc[:, 2].dropna()
id_no_hfsat = df.iloc[:, 3].dropna()

# Overlay all three curves
plt.figure()
plt.plot(vg_base, id_base * 1e6, label="Baseline (All models)")
plt.plot(vg_no_enorm, id_no_enorm * 1e6, "--", label="Enormal removed")
plt.plot(vg_no_hfsat, id_no_hfsat * 1e6, "-.",
         label="HighFieldSaturation removed")

plt.xlabel("VGS (V)")
plt.ylabel("ID (uA/um)")
plt.title("Physics Check: Mobility Models")
plt.legend()
plt.grid(True)
plt.savefig("E7_physics_check.png", dpi=300)
plt.show()
