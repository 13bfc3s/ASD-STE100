# examples - three worked rewrites

Each example gives the source, the STE result and the rules that changed it. The STE results pass `_tools/ste_lint.py`.

## 1. Procedure

### Source

> Prior to commencing removal of the hydraulic pump, ensure that the system has been depressurized. Disconnect the pressure and return lines, cap all open ports to prevent contamination, and remove the four mounting bolts while supporting the pump. Note: Do not reuse the O-ring.

### STE

WARNING: Make sure that the pressure in the hydraulic system is 0 kPa before you start this procedure. Fluid under pressure can cause injury.

1. Disconnect the pressure line from the hydraulic pump.
2. Disconnect the return line from the hydraulic pump.
3. Put a cap on each open port.
4. Hold the hydraulic pump when you remove the four mounting bolts.
5. Remove the hydraulic pump.
6. Discard the O-ring.

NOTE: The caps prevent contamination of the hydraulic system.

### What changed

| Source | Rule | Change |
|---|---|---|
| Prior to commencing removal | `STE-W-01`, `STE-V-05` | "Prior to" → BEFORE; "commencing" → START; the action "removal" became the verb in the steps. |
| ensure that … has been depressurized | `STE-W-01`, `STE-V-02`, `STE-SI-02`, `STE-SI-03` | A safety condition became a WARNING: a command, then the risk. A specific value replaced "depressurized". |
| Disconnect the pressure and return lines, cap … and remove … | `STE-P-02`, `STE-W-06` | One instruction a step. "Cap" (a TN) as a verb → "Put a cap on". |
| while supporting the pump | `STE-V-03`, `STE-P-02` | -ing form → "Hold … when you remove …" (two actions at the same time). |
| Note: Do not reuse the O-ring. | `STE-P-05` | The instruction became step 6. The purpose of the caps became the note. |

Project dictionary entries: hydraulic pump, pressure line, return line, mounting bolt, O-ring, cap, port (TN 2); hydraulic system (TN 6); fluid, contamination (TN 4); pressure (TN 10).

## 2. Description

### Source

> The fuel control unit, which is mounted on the accessory gearbox, is responsible for metering the quantity of fuel being delivered to the combustion chamber, and it does this in accordance with throttle position, engine speed and inlet air temperature.

### STE

The fuel control unit is installed on the accessory gearbox. It controls the quantity of fuel that flows to the combustion chamber. This quantity changes with:

- The position of the throttle.
- The engine speed.
- The temperature of the inlet air.

### What changed

| Source | Rule | Change |
|---|---|---|
| one sentence of 40 words | `STE-D-01`, `STE-S-01` | Three sentences and a list. One topic in each sentence. |
| which is mounted | `STE-S-01` | The relative clause became a sentence. |
| is responsible for metering | `STE-V-03`, `STE-W-01` | -ing form and wordy phrase → CONTROLS. |
| being delivered | `STE-V-01`, `STE-V-03` | Progressive passive → THAT FLOWS. |
| in accordance with throttle position, engine speed and inlet air temperature | `STE-S-03`, `STE-NC-01` | A vertical list. "inlet air temperature" → "the temperature of the inlet air". |

Project dictionary entries: fuel control unit, accessory gearbox, combustion chamber, throttle (TN 2); fuel, inlet air (TN 4); engine speed, temperature (TN 10).

## 3. Safety instruction

### Source

> CAUTION: Excessive torque may result in damage to the threads.

### STE

CAUTION: Do not tighten the plug to more than 25 N·m. A torque of more than 25 N·m can cause damage to the threads.

### What changed

| Source | Rule | Change |
|---|---|---|
| no command | `STE-SI-02` | The CAUTION starts with a command. |
| Excessive | `STE-WP-02` | A specific limit with a unit. |
| may result in | `STE-V-07`, `STE-W-01` | CAN CAUSE. |

Project dictionary entries: plug (TN 2); torque (TN 7); thread (TN 2).
