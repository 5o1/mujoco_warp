# MuJoCo Warp 4.1.0+concon.pl1

Draft for review. This build is based on upstream MuJoCo Warp commit
`9164fd0b26564deab72c3c4e943a947cf4d571d2`. Pair it with maintained
MuJoCo Core `4.2.0.dev1045057452+concon.pl1` to use predictive joint limits.

## Predictive joint limits

Enable `predictivelimit="true"` in MJCF on a limited slide or hinge.
The CPU specification member is `mjsJoint.predictive_limits`, exposed as
`MjSpec.joint(name).predictive_limits` in Python. The compiled CPU flag is
`MjModel.jnt_predictivelimit` and is copied to the Warp model. The default
is false.

Enabled joints reserve both limit rows, and separated rows keep the
joint's configured impedance. Joint-limit sensors read the nearer side,
including the lower side at a tie. Explicit capacity budgets should
reserve up to two rows for each enabled joint.

The separated-side landing reference matches discrete integration and
Euler when implicit damping is disabled, subject to regularization and
solver tolerance. Implicitfast gives approximate landing with implicit
velocity terms. Float32 readback can round a small residual to zero.
Around a coordinate of 1 m, spacing is about 60–120 nm on the two sides.

## Validation

The preceding wheel matched unpatched Warp bit for bit on the ten
attribute-off W7 closed-loop cases. All 288 variant (a) A-key summary
rows matched the recorded Warp results. The current wheel corrects the
position of the added field in the model schema.

The full suite on a driver without conditional CUDA graph support
recorded 5,179 passes, 396 failures, and 53 skips. The unpatched control
recorded 5,247 passes, 325 failures, and 53 skips. There were 73 fork-only
CUDA allocation, module-load, or launch failures. Verification stopped
at that gate before repeating the identity and enabled replays on the
field-order-corrected wheel.
