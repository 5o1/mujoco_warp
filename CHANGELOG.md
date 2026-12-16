# Changelog

## 4.1.0+concon.pl1

- Added opt-in predictive joint limits on limited slide and hinge joints when
  the CPU model supplies `jnt_predictivelimit`. Both sides participate in
  constraint assembly, with the joint's original impedance on separated rows.
- Joint-limit sensors report the closer side when the attribute is enabled.
  Ordinary joints keep the existing behavior.
