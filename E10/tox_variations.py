import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the four CSV files
df_idvg_5nm = pd.read_csv("5nm_idvg.csv")
df_idvg_tox = pd.read_csv("idvg_tox.csv")
df_idvd_5nm = pd.read_csv("5nm_idvd_bv.csv")
df_idvd_tox = pd.read_csv("idvd_tox_bv.csv")

# Select columns by header name; .to_numpy() converts a pandas column into a NumPy array
vg_5nm = df_idvg_5nm["gate InnerVoltage"].to_numpy()
id_5nm = df_idvg_5nm["drain TotalCurrent"].to_numpy()

vg_tox = df_idvg_tox["gate InnerVoltage"].to_numpy()
id_tox = df_idvg_tox["drain TotalCurrent"].to_numpy()

vd_5nm = df_idvd_5nm["drain InnerVoltage"].to_numpy()
id_bv_5nm = df_idvd_5nm["drain TotalCurrent"].to_numpy()

vd_tox = df_idvd_tox["drain InnerVoltage"].to_numpy()
id_bv_tox = df_idvd_tox["drain TotalCurrent"].to_numpy()

# 2. Extract ID_off (at VGS ~ 0 V), ID_on (at VGS = 1.5 V), and VTH (linear extrapolation)
id_off_5nm = id_5nm[0]              # [0] picks the first point (VGS = 0.015 V)
id_on_5nm = id_5nm[-1]              # [-1] picks the last point (VGS = 1.5 V)
gm_5nm = np.gradient(id_5nm, vg_5nm)
k1 = gm_5nm.argmax()                # .argmax() finds the index of peak gm
m1, b1 = np.polyfit(vg_5nm[k1 - 2: k1 + 3], id_5nm[k1 - 2: k1 + 3], 1)
vth_5nm = -b1 / m1

id_off_tox = id_tox[0]
id_on_tox = id_tox[-1]
gm_tox = np.gradient(id_tox, vg_tox)
k2 = gm_tox.argmax()
m2, b2 = np.polyfit(vg_tox[k2 - 2: k2 + 3], id_tox[k2 - 2: k2 + 3], 1)
vth_tox = -b2 / m2

# 3. Extract Breakdown Voltage V_breakdown
# [id >= 1e-6][0] picks the first VDS where drain current reaches 1e-6 A/um
vbr_5nm = vd_5nm[id_bv_5nm >= 1e-6][0]
vbr_tox = vd_tox[id_bv_tox >= 1e-6][0]

print(
    f"tox = 5.00 nm -> ID_off = {id_off_5nm*1e6:.3f} uA/um, ID_on = {id_on_5nm*1e6:.2f} uA/um, VTH = {vth_5nm:.3f} V, Vbr = {vbr_5nm:.3f} V")
print(
    f"tox = 4.38 nm -> ID_off = {id_off_tox*1e6:.3f} uA/um, ID_on = {id_on_tox*1e6:.2f} uA/um, VTH = {vth_tox:.3f} V, Vbr = {vbr_tox:.3f} V")

# 4. Superimpose ID-VGS and ID-VDS curves
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# ID-VGS overlay
ax1.plot(vg_5nm, id_5nm * 1e6, label="tox = 5.00 nm (default)")
ax1.plot(vg_tox, id_tox * 1e6, "--", label="tox = 4.38 nm (n = 14)")
ax1.set_xlabel("VGS (V)")
ax1.set_ylabel("ID (uA/um)")
ax1.set_title("ID-VGS: tox Variation (n = 14)")
ax1.legend()
ax1.grid(True)

# ID-VDS breakdown overlay
ax2.plot(vd_5nm, id_bv_5nm * 1e3, label="tox = 5.00 nm (default)")
ax2.plot(vd_tox, id_bv_tox * 1e3, "--", label="tox = 4.38 nm (n = 14)")
# stops the y-axis at 20 mA/um so the breakdown knee is clearly visible
ax2.set_ylim(0, 20)
ax2.set_xlabel("VDS (V)")
ax2.set_ylabel("ID (mA/um)")
ax2.set_title("ID-VDS (Breakdown): tox Variation (n = 14)")
ax2.legend()
ax2.grid(True)

# adjusts spacing so subplot labels do not overlap
plt.tight_layout()
plt.savefig("E10_tox_4.38nm.png", dpi=300)
plt.show()
