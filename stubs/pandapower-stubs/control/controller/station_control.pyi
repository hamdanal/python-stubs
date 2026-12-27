from enum import Enum

import numpy as np

from pandapower.auxiliary import pandapowerNet
from pandapower.control.basic_controller import Controller

class BinarySearchControl(Controller):
    def __init__(
        self,
        net: pandapowerNet,
        ctrl_in_service,
        output_element,
        output_variable,
        output_element_index,
        output_element_in_service,
        output_values_distribution,
        input_element,
        input_variable,
        input_element_index,
        set_point,
        control_modus: str | None = None,
        name="",
        input_inverted=None,
        tol=0.001,
        in_service=True,
        order=0,
        level=0,
        drop_same_existing_ctrl=False,
        matching_params=None,
        **kwargs,
    ) -> None: ...
    def initialize_control(self, net: pandapowerNet) -> None: ...
    def is_converged(self, net: pandapowerNet) -> bool | np.bool: ...
    def control_step(self, net: pandapowerNet) -> None: ...

class DroopControl(Controller):
    def __init__(
        self,
        net: pandapowerNet,
        q_droop_mvar,
        controller_idx,
        control_modus: str | None = None,
        bus_idx=None,
        tol=1e-6,
        q_set_mvar_bsc=None,
        in_service=True,
        order=-1,
        level=0,
        name="",
        drop_same_existing_ctrl=False,
        matching_params=None,
        vm_set_pu_bsc=None,
        vm_set_lb=None,
        vm_set_ub=None,
        **kwargs,
    ) -> None: ...
    def check_control_modus_and_values(self, net: pandapowerNet) -> None: ...
    def is_converged(self, net: pandapowerNet) -> bool | np.bool: ...
    def control_step(self, net: pandapowerNet) -> None: ...

class VDroopControl_local(Controller):
    def __init__(
        self,
        net: pandapowerNet,
        q_droop_mvar,
        controller_idx,
        bus_idx,
        control_modus: str | None = None,
        tol=1e-6,
        in_service=True,
        order=-1,
        level=0,
        name="",
        drop_same_existing_ctrl=False,
        matching_params=None,
        q_set_mvar=None,
        vm_set_pu_bsc=None,
        vm_set_lb=None,
        vm_set_ub=None,
        **kwargs,
    ): ...
    def is_converged(self, net: pandapowerNet) -> bool | np.bool: ...
    def control_step(self, net: pandapowerNet) -> None: ...

class ControlModusEnum(Enum):
    v_ctrl = "V_ctrl"
    v_ctrl_q_droop = "V_ctrl_Q_droop"
    v_ctrl_q_droop_local = "V_ctrl_Q_droop_local"
    q_ctrl = "Q_ctrl"
    q_ctrl_v_droop = "Q_ctrl_V_droop"
    PF_ctrl = "PF_ctrl"
    PF_ctrl_ind = "PF_ctrl_ind"
    PF_ctrl_cap = "PF_ctrl_cap"
    tan_phi_ctrl = "tan_phi_ctrl"
    @classmethod
    def pf_modes(cls) -> set[ControlModusEnum]: ...
    @classmethod
    def v_modes(cls) -> set[ControlModusEnum]: ...
    @classmethod
    def q_modes(cls) -> set[ControlModusEnum]: ...
    @classmethod
    def droop_modes(cls) -> set[ControlModusEnum]: ...
