# MuJoCo Warp 4.1.0+concon.pl1

This build is based on upstream MuJoCo Warp commit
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

With the attribute off, this wheel matched unpatched MuJoCo Warp bit for bit
on ten closed-loop replay cases (45,514 steps in total). With the attribute
on, all 288 recorded summary rows of the predictive-limit variant matched
MuJoCo Core exactly.

The full upstream suite ran on NVIDIA driver 535 (CUDA 12.2, no conditional
CUDA graph nodes) with two workers. That run showed 73 fork-only failures,
all CUDA allocation, module-load or launch errors. Each of the 75 cases whose
outcome differed between fork and unpatched control was then rerun alone in
fresh paired processes: 65 passed on both, 10 failed on both, and none
failed only on the fork.
