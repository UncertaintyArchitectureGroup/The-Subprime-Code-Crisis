---
name: control-loop
description: Control-theory lens for a delivery system - goal, sensor, controller, actuator, disturbance, delay and saturation - to ask whether a feedback loop can keep the system in balance when AI speeds up one node.
source: https://github.com/humanlayer/skills/blob/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/design-control-loop/skills/design-control-loop/SKILL.md
license: MIT (c) 2026 HumanLayer
adapted: true
---

# Control loop

## Adaptation for Subprime
Adapted from two upstream skills. From humanlayer/skills `design-control-loop`, which builds a scheduled agent loop in a codebase: the loop vocabulary, the questions about a sensor, and the idea of bounding work in progress. From K-Dense-AI/scientific-agents [`control-systems-engineer`](https://github.com/K-Dense-AI/scientific-agents/blob/98c7fae46648724e1a43a1f2b207b0c82fcc462e/scientific-agents/control-systems-engineer/skills/control-systems-engineer/SKILL.md) (MIT (c) 2026 K-Dense, Inc.), which designs controllers for machines: the checks for delay, saturation, observability and feedforward. Removed: the interview, code and CI templates, controller tuning, mathematics, hardware, tools and standards. Here the skill only describes loops that a delivery process already has, in words. It is a lens; no control-theory source is registered, so the report cannot cite the theory from here.

## Name the loop
- **Goal**: what level of which variable, and who sets it. If nobody sets one, say so.
- **Sensor**: what is measured. Is it the variable itself or a proxy? Can it be skipped or switched off unnoticed?
- **Controller**: who or what decides on the gap (reviewer, lead, gate, policy).
- **Actuator**: what can change (admission rate, change size, staffing, automation).
- **Disturbance**: what pushes the system from outside the loop (AI adoption, demand, staff changes).

One person or tool may be two of these. Do not invent a part the evidence does not show: a chain without a sensor, a controller or an actuator is not a control loop, and "no loop closes here" is a result.

## Checks
1. **Observability.** Could the people in the loop see the imbalance in what they measure? A rising activity count can hide a growing queue.
2. **Delay.** How long from cause to signal, and from decision to effect? A strong correction on a late signal can overshoot.
3. **Saturation.** Does the actuator have a limit, such as reviewer hours? Past it, more signal brings no more correction.
4. **Accumulation.** What builds up while the loop is saturated, and does it drain afterwards?
5. **Weakened loop.** Did automation remove a sensor or a controller, not only effort?
6. **Admission.** Can the load be limited before work enters, instead of corrected downstream? Set from the incoming load or a disturbance, this is feedforward. Set from the queue, as a limit on work in progress is, it is feedback and part of the loop.
7. **Other causes.** The same pattern can come from a changed measure, a changed sample or a shift in demand. Name the rival (ALT ID) before calling it a failed loop.

## Evidence rule
Each answer cites a brief with its location and a hypothesis ID with its verdict, or is marked `inferred`. Oscillation, overshoot and instability need a time series; without one, write "possible, not observed". No gain, margin or stability number without a measured series from a registered source.

## Output
`loop | goal | sensor | controller | actuator | disturbance | delay | saturation | evidence or inferred | what would refute it`
