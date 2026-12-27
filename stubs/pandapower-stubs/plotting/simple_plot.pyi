from collections.abc import Iterable
from typing import Any, Literal

from matplotlib.axes import Axes
from matplotlib.backend_bases import MouseEvent
from matplotlib.text import Text
from matplotlib.typing import ColorType

from pandapower._typing import Bool, Float, Int
from pandapower.auxiliary import pandapowerNet

def bus_info(bus: int) -> tuple[Literal["bus"], int]: ...
def line_info(line: int) -> tuple[Literal["line"], int]: ...
def trafo_info(idx: int) -> tuple[Literal["trafo"], int]: ...
def trafo3w_info(idx: int) -> tuple[Literal["trafo3w"], int]: ...
def hover(event: MouseEvent, ax: Axes, net: pandapowerNet, hover_text: Text) -> None: ...
def simple_plot(
    net: pandapowerNet,
    respect_switches: Bool = False,
    line_width: Float = 3.0,
    bus_size: Float = 1.0,
    ext_grid_size: Float = 1.0,
    trafo_size: Float = 1.0,
    plot_loads: Bool = False,
    plot_gens: Bool = False,
    plot_sgens: Bool = False,
    orientation: Float | None = None,
    load_size: Float = 1.0,
    gen_size: Float = 1.0,
    sgen_size: Float = 1.0,
    switch_size: Float = 2.0,
    switch_distance: Float = 1.0,
    plot_line_switches: Bool = False,
    plot_bus_switches: Bool = False,
    scale_size: Bool = True,
    bus_color: ColorType = "#1c3f52",
    line_color: ColorType = "grey",
    dcline_color: ColorType = "c",
    trafo_color: ColorType = "k",
    ext_grid_color: ColorType = "#1c3f52",
    switch_color: ColorType = "k",
    library: Literal["igraph", "networkx"] = "igraph",
    show_plot: Bool = True,
    ax: Axes | None = None,
    draw_by_type: Bool = True,
    bus_dc_size: Float = 1.0,
    bus_dc_color: ColorType = "m",
    line_dc_color: ColorType = "c",
    vsc_size: Float = 4.0,
    vsc_color: ColorType = "orange",
    highlight_buses: Iterable[Int] | None = None,
    highlight_lines: Iterable[Int] | None = None,
    enable_hover: bool = True,
    highlight_bus_size_factor: Float = 2.0,
    highlight_line_width_factor: Float = 2.5,
    highlight_color: ColorType = "red",
    colormap_type: str = "continuous",
    line_limits: tuple[float, ...] = (0, 25, 50, 75, 100),
    bus_limits: tuple[float, ...] = (0.9, 0.95, 1.0, 1.05, 1.1),
    cmap_lines: list[Any] | None = None,
    cmap_buses: list[Any] | None = None,
    plot_colorbars: Bool = True,
) -> Axes: ...
def calculate_unique_angles(net: pandapowerNet) -> dict[int, dict[str, dict[str, float] | float]]: ...
