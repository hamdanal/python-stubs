from collections.abc import Container

from pandapower.auxiliary import pandapowerNet

def convert_format(
    net: pandapowerNet,
    elements_to_deserialize: Container[str] | None = None,
    drop_invalid_geodata: bool = False,
    donot_open_newer: bool = True,
) -> pandapowerNet: ...
def correct_dtypes(net: pandapowerNet, error: bool) -> None: ...
def convert_trafo_pst_logic(net: pandapowerNet) -> None: ...
