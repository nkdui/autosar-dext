from enum import StrEnum
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import field, define
from attr.validators import instance_of, optional

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)


class DiagnosticResponseToEcuResetEnum(StrEnum):
    respondAfterReset = "RESPOND-AFTER-RESET"
    respondBeforeReset = "RESPOND-BEFORE-RESET"


@define
class DiagnosticEcuResetClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-ECU-RESET-CLASS"
    _ID: ClassVar[int] = 0x11
    _NAME: ClassVar[str] = "EcuReset"

    respondToReset: Optional[DiagnosticResponseToEcuResetEnum] = field(
        default=None,
        validator=optional(instance_of(DiagnosticResponseToEcuResetEnum)),
    )
    """This attribute defines whether the response to the Ecu Reset service shall be transmitted before or after the actual reset."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        respondToReset = element.find("{*}RESPOND-TO-RESET")
        respondToReset = (
            DiagnosticResponseToEcuResetEnum(respondToReset.text)
            if (respondToReset is not None) and (respondToReset.text is not None)
            else None
        )
        return super().from_element(element, respondToReset=respondToReset)

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "respondToReset", self.respondToReset


@define
class DiagnosticEcuReset(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-ECU-RESET"

    customSubFunctionNumber: Optional[int] = NotImplemented
    """This attribute shall be used to define a custom sub-function number if none of the standardized values of category shall be used."""

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
