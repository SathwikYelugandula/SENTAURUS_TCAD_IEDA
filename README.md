# SENTAURUS_TCAD_IEDA

A collection of Sentaurus TCAD files relating to my work on the **EC2L104 – Introduction to EDA Tools** course at IIT Bhubaneswar.

The experiments involve studying the structure and electrical characteristics of a 65 nm STI nMOSFET, investigating the effect of different physical models and device parameters, and analysing the simulation outputs using Python.

## Experiments

### E1: Structure

Opened the SDE of the 65 nm STI nMOSFET and ran the first node. The structure, doping concentration and region boundaries were observed. The vertex count was also noted from the log.

### E2: Verify the Specification

Created horizontal and vertical cutlines through the device and exported the data. Channel length and peak channel doping were determined and compared with the given specifications.

### E3: Deeper Equilibrium Analysis

Observed the variation of electron density, hole density, potential, space charge, electric field and electron and hole mobility along a horizontal cutline.

### E4: Mesh Study

Ran the IdVg simulation with different interface refinement settings and compared the transfer characteristics. The change in drain current at `VGS = 3 V` was calculated as a percentage, and the converged mesh was identified.

### E5: Transfer Characteristics

Simulated `I_D` against `V_G` at different drain voltages. The exported data was plotted using Python in both linear and logarithmic form.

Threshold voltage (`V_TH`) was extracted using linear extrapolation, and the subthreshold slope was also determined.

### E6: Output Characteristics

Simulated `I_D` against `V_D` for different gate voltages. The exported data was plotted using Python, and `np.gradient` was used to determine output conductance. Output resistance in saturation was also found out.

### E7: Physics Check

The transfer characteristics were simulated after removing Enormal and HighFieldSaturation separately. The three curves were overlaid and the influence of each model was analysed.

### E8: Breakdown

Ran the breakdown simulation and determined the drain voltage at which the current reached `10⁻⁶ A/µm`. Impact ionization was also plotted on the structure at the last converged bias to observe the breakdown region.

### E9: Bulk Terminal Impact on Breakdown

Added a bulk contact along the bottom face of the substrate and set the corresponding electrode to `0 V`. The breakdown simulation was repeated and the change in breakdown voltage was observed.

### E10: Parameter Variation

Studied the effect of gate oxide thickness and fixed oxide charge at the SiO₂/Si interface on the electrical characteristics of the device.

The parameters were varied according to the given formulas, and the following were determined:

- ON current (`I_D,on`)
- OFF current (`I_D,off`)
- Threshold voltage (`V_TH`)
- Breakdown voltage (`V_breakdown`)

The transfer and output characteristics for the different parameter values were plotted using Python. The observed variations in device behaviour were also analysed.

## Software

- Synopsys Sentaurus TCAD
- Python
- NumPy
- Matplotlib
- Pandas

Python code for the above experiments can also be found in this repository.
