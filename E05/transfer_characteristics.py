import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the CSV file
df = pd.read_csv("E5.csv")

# .iloc[:, col] selects columns by index; .to_numpy() converts them to NumPy arrays
vg1 = df.iloc[:, 2].to_numpy()   # Vg for Vds = 0.05 V (IdVg_n22_des)
id1 = df.iloc[:, 3].to_numpy()   # Id for Vds = 0.05 V

vg2 = df.iloc[:, 0].to_numpy()   # Vg for Vds = 0.40 V (IdVg_n23_des)
id2 = df.iloc[:, 1].to_numpy()   # Id for Vds = 0.40 V

# 2. Extract VTH by linear extrapolation using np.polyfit at peak gm
gm1 = np.gradient(id1, vg1)
k1 = gm1.argmax()                # .argmax() finds the index of the maximum value
m1, b1 = np.polyfit(vg1[k1 - 3: k1 + 4], id1[k1 - 3: k1 + 4], 1)
vth1 = -b1 / m1                  # x-intercept where Id = 0

gm2 = np.gradient(id2, vg2)
k2 = gm2.argmax()
m2, b2 = np.polyfit(vg2[k2 - 3: k2 + 4], id2[k2 - 3: k2 + 4], 1)
vth2 = -b2 / m2

# 3. Extract Subthreshold Slope SS = dVg / d(log10(Id)) in mV/dec
# np.log10() takes base-10 log; [vg > 0.05] skips tiny startup steps near 0 V
slope1 = np.gradient(np.log10(id1[vg1 > 0.05]), vg1[vg1 > 0.05])
ss1 = (1.0 / slope1.max()) * 1e3

slope2 = np.gradient(np.log10(id2[vg2 > 0.05]), vg2[vg2 > 0.05])
ss2 = (1.0 / slope2.max()) * 1e3

print(f"VDS = 0.05 V -> VTH = {vth1:.3f} V, SS = {ss1:.1f} mV/dec")
print(f"VDS = 0.40 V -> VTH = {vth2:.3f} V, SS = {ss2:.1f} mV/dec")

# 4. Plot linear and logarithmic transfer curves side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Linear plot
ax1.plot(vg1, id1 * 1e6, label="VDS = 0.05 V")
ax1.plot(vg2, id2 * 1e6, label="VDS = 0.40 V")
ax1.set_xlabel("VGS (V)")
ax1.set_ylabel("ID (uA/um)")
ax1.set_title("Id-Vg (Linear)")
ax1.legend()
ax1.grid(True)

# Logarithmic plot
ax2.semilogy(vg1, id1 * 1e6, label="VDS = 0.05 V")
ax2.semilogy(vg2, id2 * 1e6, label="VDS = 0.40 V")
ax2.set_xlabel("VGS (V)")
ax2.set_ylabel("ID (uA/um)")
ax2.set_title("Id-Vg (Log)")
ax2.legend()
ax2.grid(True)

plt.tight_layout()               # adjusts spacing so subplot labels do not overlap
plt.savefig("E5_transfer.png", dpi=300)
plt.show()
