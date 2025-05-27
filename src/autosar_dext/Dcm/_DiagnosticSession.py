from enum import StrEnum
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attrs import field, define, validators

from ..CommonDiagnostics import DiagnosticCommonElement
from ..types import TimeValue
from ..utils import validateOptionalPositiveInt


class DiagnosticJumpToBootLoaderEnum(StrEnum):
    noBoot = "NO-BOOT"
    oemBoot = "OEM-BOOT"
    systemSupplierBoot = "SYSTEM-SUPPLIER-BOOT"
    oemBootRespApp = "OEM-BOOT-RESP-APP"
    systemSupplierBootRespApp = "SYSTEM-SUPPLIER-BOOT-RESP-APP"


@define
class DiagnosticSession(DiagnosticCommonElement):
    _TAG: ClassVar[str] = "DIAGNOSTIC-SESSION"

    id: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This is the numerical identifier used to identify the DiagnosticSession in the scope of diagnostic workflow"""

    jumpToBootLoader: Optional[DiagnosticJumpToBootLoaderEnum] = field(
        default=None,
        validator=validators.instance_of(Optional[DiagnosticJumpToBootLoaderEnum]),
    )
    """This attribute represents the ability to define whether this diagnostic session allows to jump to Bootloader (OEM Bootloader or System Supplier Bootloader).

    If this diagnostic session doesn't allow to jump to Bootloader the value JumpToBootLoaderEnum.noBoot shall be chosen."""

    p2ServerMax: Optional[TimeValue] = field(default=None)
    """P2 Server Max"""

    p2StarServerMax: Optional[TimeValue] = field(default=None)
    """P2 Star Server Max"""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        id = element.find("{*}ID")
        id = int(id.text) if (id is not None) and (id.text is not None) else None
        jumpToBootLoader = element.find("{*}JUMP-TO-BOOT-LOADER")
        jumpToBootLoader = (
            DiagnosticJumpToBootLoaderEnum(jumpToBootLoader.text)
            if (jumpToBootLoader is not None) and (jumpToBootLoader.text is not None)
            else None
        )
        p2ServerMax = element.find("{*}P-2-SERVER-MAX")
        p2ServerMax = (
            TimeValue(p2ServerMax.text)
            if (p2ServerMax is not None) and (p2ServerMax.text is not None)
            else None
        )
        p2StarServerMax = element.find("{*}P-2-STAR-SERVER-MAX")
        p2StarServerMax = (
            TimeValue(p2StarServerMax.text)
            if (p2StarServerMax is not None) and (p2StarServerMax.text is not None)
            else None
        )
        return super().from_element(
            element,
            id=id,
            jumpToBootLoader=jumpToBootLoader,
            p2ServerMax=p2ServerMax,
            p2StarServerMax=p2StarServerMax,
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "id", self.id
        yield "jumpToBootLoader", self.jumpToBootLoader
        yield "p2ServerMax", self.p2ServerMax
        yield "p2StarServerMax", self.p2StarServerMax
