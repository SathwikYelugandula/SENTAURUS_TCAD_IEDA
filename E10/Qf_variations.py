import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the four CSV files (common Qf = 0 and n = 14 files)
df_idvg_0 = pd.read_csv("idvg_charge0.csv")
df_idvg_n14 = pd.read_csv("idvg_rags_charge.csv")
df_bv_0 = pd.read_csv("bv_charge0.csv")
df_bv_n14 = pd.read_csv("bv_rags.csv")

# Select columns by exact header name so swapped columns are read properly
# .to_numpy() converts a pandas column into a NumPy array for np.gradient and np.polyfit
vg_0 = df_idvg_0["gate InnerVoltage"].to_numpy()
id_0 = df_idvg_0["drain TotalCurrent"].to_numpy()

vg_n14 = df_idvg_n14["gate InnerVoltage"].to_numpy()
id_n14 = df_idvg_n14["drain TotalCurrent"].to_numpy()

vd_0 = df_bv_0["drain InnerVoltage"].to_numpy()
id_bv_0 = df_bv_0["drain TotalCurrent"].to_numpy()

vd_n14 = df_bv_n14["drain InnerVoltage"].to_numpy()
id_bv_n14 = df_bv_n14["drain TotalCurrent"].to_numpy()

# 2. Extract ID_off (at VGS ~ 0 V), ID_on (at VGS = 1.5 V), and VTH (linear extrapolation)
# Default Qf = 0
id_off_0 = id_0[0]                  # [0] picks the first point (VGS = 0.015 V)
id_on_0 = id_0[-1]                  # [-1] picks the last point (VGS = 1.5 V)
gm_0 = np.gradient(id_0, vg_0)
# .argmax() finds the index of peak transconductance gm
k1 = gm_0.argmax()
m1, b1 = np.polyfit(vg_0[k1 - 2: k1 + 3], id_0[k1 - 2: k1 + 3], 1)
# x-intercept (-b/m) where extrapolated Id = 0
vth_0 = -b1 / m1

# Qf (n = 14)
id_off_n14 = id_n14[0]
id_on_n14 = id_n14[-1]
gm_n14 = np.gradient(id_n14, vg_n14)
k2 = gm_n14.argmax()
m2, b2 = np.polyfit(vg_n14[k2 - 2: k2 + 3], id_n14[k2 - 2: k2 + 3], 1)
vth_n14 = -b2 / m2

# 3. Extract Breakdown Voltage V_breakdown
# [id >= 1e-6][0] picks the first VDS where drain current reaches 1e-6 A/um
vbr_0 = vd_0[id_bv_0 >= 1e-6][0]
vbr_n14 = vd_n14[id_bv_n14 >= 1e-6][0]

print(
    f"Qf = 0 (default) -> ID_off = {id_off_0*1e6:.3f} uA/um, ID_on = {id_on_0*1e6:.2f} uA/um, VTH = {vth_0:.3f} V, Vbr = {vbr_0:.3f} V")
print(
    f"Qf (n = 14)      -> ID_off = {id_off_n14*1e6:.3f} uA/um, ID_on = {id_on_n14*1e6:.2f} uA/um, VTH = {vth_n14:.3f} V, Vbr = {vbr_n14:.3f} V")

# 4. Superimpose ID-VGS (normal) and ID-VDS (breakdown) curves
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Normal ID-VGS overlay
ax1.plot(vg_0, id_0 * 1e6, label="Qf = 0 (default)")
ax1.plot(vg_n14, id_n14 * 1e6, "--", label="Qf (n = 14)")
ax1.set_xlabel("VGS (V)")
ax1.set_ylabel("ID (uA/um)")
ax1.set_title("ID-VGS: Fixed Oxide Charge (n = 14)")
ax1.legend()
ax1.grid(True)

# Breakdown ID-VDS overlay
ax2.plot(vd_0, id_bv_0 * 1e3, label="Qf = 0 (default)")
ax2.plot(vd_n14, id_bv_n14 * 1e3, "--", label="Qf (n = 14)")
# scales y-axis to 12 mA/um so the full breakdown curve fills the plot
ax2.set_ylim(0, 12)
ax2.set_xlabel("VDS (V)")
ax2.set_ylabel("ID (mA/um)")
ax2.set_title("ID-VDS (Breakdown): Fixed Oxide Charge (n = 14)")
ax2.legend()
ax2.grid(True)

# adjusts spacing so subplot labels do not overlap
plt.tight_layout()
plt.savefig("E10_Qf_n14.png", dpi=300)
plt.show()
