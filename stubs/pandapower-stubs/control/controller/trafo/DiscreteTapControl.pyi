from typing import Self

from pandapower._typing import Int
from pandapower.auxiliary import pandapowerNet
from pandapower.control.controller.trafo_control import TrafoController

class DiscreteTapControl(TrafoController):
    vm_lower_pu: float
    vm_upper_pu: float
    vm_delta_pu: float
    def __init__(
        self,
        net: pandapowerNet,
        element_index: Int,
        vm_lower_pu: float,
        vm_upper_pu: float,
        side: str = "lv",
        element: str = "trafo",
        tol: float = 1e-3,
        in_service: bool = True,
        hunting_limit=None,
        level: int = 0,
        order: int = 0,
        drop_same_existing_ctrl: bool = False,
        matching_params=None,
        *,
        vm_set_pu: float | None = None,  # Extracted from **kwargs
        **kwargs,
    ) -> None: ...
    @classmethod
    def from_tap_step_percent(
        cls,
        net: pandapowerNet,
        element_index: Int,
        vm_set_pu: float,
        side: str = "lv",
        element: str = "trafo",
        tol: float = 1e-3,
        in_service: bool = True,
        hunting_limit=None,
        level: int = 0,
        order: int = 0,
        drop_same_existing_ctrl: bool = False,
        matching_params=None,
        **kwargs,
    ) -> Self: ...
    @property
    def vm_set_pu(self) -> float | None: ...
    @vm_set_pu.setter
    def vm_set_pu(self, value: float | None) -> None: ...
    def initialize_control(self, net: pandapowerNet) -> None: ...
    tap_pos: int
    def control_step(self, net: pandapowerNet) -> None: ...
    def is_converged(self, net: pandapowerNet) -> bool: ...
