from _typeshed import Unused
from collections.abc import Callable
from ipaddress import IPv4Interface, IPv4Network, IPv6Interface, IPv6Network
from typing_extensions import TypeVar

from django.db.models.fields import Field
from netaddr import EUI

from netfields.forms import CidrAddressFormField, InetAddressFormField, NoPrefixInetAddressFormField

NET_OPERATORS: dict[str, str]
NET_TEXT_OPERATORS: list[str]
_InetAddress_ST_contra = TypeVar("_InetAddress_ST_contra", contravariant=True, default=IPv4Interface | IPv6Interface | str)
_InetAddress_GT_co = TypeVar("_InetAddress_GT_co", covariant=True, default=IPv4Interface | IPv6Interface)

class InetAddressField(Field[_InetAddress_ST_contra, _InetAddress_GT_co]):
    def python_type(self) -> Callable[..., IPv4Interface | IPv6Interface]: ...
    def form_class(self) -> type[InetAddressFormField | NoPrefixInetAddressFormField]: ...

_CidrAddress_ST_contra = TypeVar("_CidrAddress_ST_contra", contravariant=True, default=IPv4Network | IPv6Network | str)
_CidrAddress_GT_co = TypeVar("_CidrAddress_GT_co", covariant=True, default=IPv4Network | IPv6Network)

class CidrAddressField(Field[_CidrAddress_ST_contra, _CidrAddress_GT_co]):
    def python_type(self) -> Callable[..., IPv4Network | IPv6Network]: ...
    def form_class(self) -> type[CidrAddressFormField]: ...

_EUI_ST_contra = TypeVar("_EUI_ST_contra", contravariant=True, default=EUI | str)
_EUI_GT_co = TypeVar("_EUI_GT_co", covariant=True, default=EUI)

class MACAddressField(Field[_EUI_ST_contra, _EUI_GT_co]):
    def from_db_value(self, value: str, expression: Unused, connection: Unused, *args: Unused) -> EUI | None: ...
    def get_db_prep_value(self, value: object, connection: Unused, prepared: bool = False) -> str: ...

class MACAddress8Field(Field[_EUI_ST_contra, _EUI_GT_co]):
    def from_db_value(self, value: str, expression: Unused, connection: Unused, *args: Unused) -> EUI | None: ...
    def get_db_prep_value(self, value: object, connection: Unused, prepared: bool = False) -> str: ...
