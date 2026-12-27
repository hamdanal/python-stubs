from typing import Literal

import plotly.graph_objs as go  # type: ignore[import-not-found] # pyright: ignore[reportMissingImports]  # ty:ignore[import-not-found] # pyrefly:ignore[missing-import]

from pandapower._typing import ConvertibleToCRS
from pandapower.auxiliary import pandapowerNet
from pandapower.plotting.plotly.mapbox_plot import *
from pandapower.plotting.plotly.traces import _MapStyle

def pf_res_plotly(
    net: pandapowerNet,
    cmap: str = "Jet",
    use_line_geo: bool | None = None,
    on_map: bool = False,
    projection: ConvertibleToCRS | None = None,
    map_style: _MapStyle = "basic",
    figsize: float = 1,
    aspectratio: tuple[float, float] | Literal["auto"] = "auto",
    line_width: float = 2,
    bus_size: float = 10,
    climits_volt: tuple[float, float] = (0.9, 1.1),
    climits_load: tuple[float, float] = (0, 100),
    cpos_volt: float = 1.0,
    cpos_load: float = 1.1,
    filename: str = "temp-plot.html",
    auto_open: bool = True,
    power_unit: Literal["", "k", "M"] = "M",
    current_unit: Literal["", "k"] = "k",
    voltage_unit: Literal["", "k"] = "k",
    zoomlevel: int = 11,
) -> go.Figure: ...
