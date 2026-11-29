import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the exported TCAD CSV file
df = pd.read_csv("data.csv")

# .iloc[:, col] selects a column by index; .to_numpy() converts it to a NumPy array
vd1, id1 = df.iloc[:, 0].to_numpy(), df.iloc[:, 1].to_numpy()   # VGS = 0.3 V
vd2, id2 = df.iloc[:, 2].to_numpy(), df.iloc[:, 3].to_numpy()   # VGS = 0.6 V
vd3, id3 = df.iloc[:, 4].to_numpy(), df.iloc[:, 5].to_numpy()   # VGS = 0.9 V
vd4, id4 = df.iloc[:, 6].to_numpy(), df.iloc[:, 7].to_numpy()   # VGS = 1.5 V

# 2. Compute output conductance gd = dID / dVDS with np.gradient
gd1 = np.gradient(id1, vd1)
gd2 = np.gradient(id2, vd2)
gd3 = np.gradient(id3, vd3)
gd4 = np.gradient(id4, vd4)

# 3. Plot ID-VDS and gd-VDS side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(vd1, id1 * 1e6, label="VGS = 0.3 V")
ax1.plot(vd2, id2 * 1e6, label="VGS = 0.6 V")
ax1.plot(vd3, id3 * 1e6, label="VGS = 0.9 V")
ax1.plot(vd4, id4 * 1e6, label="VGS = 1.5 V")
ax1.set_xlabel("VDS (V)")
ax1.set_ylabel("ID (uA/um)")
ax1.set_title("Output Characteristics (ID vs VDS)")
ax1.legend()
ax1.grid(True)

ax2.plot(vd1, gd1 * 1e6, label="VGS = 0.3 V")
ax2.plot(vd2, gd2 * 1e6, label="VGS = 0.6 V")
ax2.plot(vd3, gd3 * 1e6, label="VGS = 0.9 V")
ax2.plot(vd4, gd4 * 1e6, label="VGS = 1.5 V")
ax2.set_xlabel("VDS (V)")
ax2.set_ylabel("gd (uS/um)")
ax2.set_title("Output Conductance (gd vs VDS)")
ax2.legend()
ax2.grid(True)

# adjusts spacing so subplot labels do not overlap
plt.tight_layout()
plt.savefig("E6_output_char.png", dpi=300)

# 4. Report ro = 1 / gd in saturation at highest VGS (1.5 V) in kOhm*um
# Sentaurus TCAD current is already normalized per um (A/um), so 1/gd is in Ohm*um
# [-1] picks the last saturation point (VDS = 3.0 V)
ro_kohm_um = (1.0 / gd4[-1]) / 1e3
print(f"ro in saturation at VGS = 1.5 V = {ro_kohm_um:.2f} kOhm*um")

plt.show()
