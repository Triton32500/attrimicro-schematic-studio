// Simulator bar: single bar listing supported simulators.
// Inspired by upstream analog-canvas. Not all upstream files are used.

export type SimulatorId = "spice" | "scs" | "spice-rnl" | "spectre-rnl";

export interface SimulatorOption {
  id: SimulatorId;
  label: string;
  description: string;
}

export const simulatorBarOptions: readonly SimulatorOption[] = [
  { id: "spice", label: "SPICE", description: "ngspice in-browser simulation" },
  { id: "scs", label: "SCS", description: "Cadence Spectre-compatible netlist" },
  { id: "spice-rnl", label: "SPICE+RNL", description: "SPICE with RNL (Verilog-AMS) mixed-signal" },
  { id: "spectre-rnl", label: "Spectre+RNL", description: "Spectre with RNL mixed-signal" },
];

export const defaultSimulator: SimulatorId = "spice";
