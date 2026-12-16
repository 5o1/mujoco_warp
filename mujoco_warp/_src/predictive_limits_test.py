# Copyright 2026 The Newton Developers
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Validate the predictive joint limit rows against the CPU implementation."""

import mujoco
import numpy as np
from absl.testing import absltest
from absl.testing import parameterized

import mujoco_warp as mjw


class PredictiveLimitsTest(parameterized.TestCase):
  @parameterized.parameters("Euler", "discrete")
  def test_accelerated_crossing_and_sensors(self, integrator):
    model = mujoco.MjModel.from_xml_string(f"""
      <mujoco>
        <option timestep=".001" integrator="{integrator}" gravity="0 0 0"/>
        <worldbody>
          <body>
            <inertial pos="0 0 0" mass=".001" diaginertia="1e-8 1e-8 1e-8"/>
            <joint name="key" type="slide" axis="1 0 0" range="0 .001"
                   margin=".00001" predictivelimit="true"
                   solimplimit=".9999 .9999 .001 .5 2"/>
          </body>
        </worldbody>
        <sensor><jointlimitpos joint="key"/><jointlimitvel joint="key"/></sensor>
      </mujoco>
    """)
    cpu = mujoco.MjData(model)
    cpu.qpos[0] = .0009
    cpu.qfrc_applied[0] = .2
    model_gpu = mjw.put_model(model)
    data_gpu = mjw.put_data(model, cpu)
    mujoco.mj_step(model, cpu)
    mjw.step(model_gpu, data_gpu)
    self.assertEqual(int(data_gpu.nefc.numpy()[0]), 2)
    self.assertLessEqual(float(data_gpu.qpos.numpy()[0, 0]), .0009901)
    np.testing.assert_allclose(data_gpu.qpos.numpy()[0], cpu.qpos, atol=2e-8, rtol=0)
    np.testing.assert_allclose(data_gpu.efc.D.numpy()[0, :2], cpu.efc_D, rtol=2e-3)
    np.testing.assert_allclose(data_gpu.sensordata.numpy()[0], [.00009, 0.0], atol=1e-8, rtol=0)


if __name__ == "__main__":
  absltest.main()
