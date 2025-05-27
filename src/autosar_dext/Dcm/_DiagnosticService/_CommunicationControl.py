from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import field, define

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)
from dext.utils import validateOptionalPositiveInt


@define
class DiagnosticComControlClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-COM-CONTROL-CLASS"
    _ID: ClassVar[int] = 0x28
    _NAME: ClassVar[str] = "ComControl"


@define
class DiagnosticComControl(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-COM-CONTROL"

    customSubFunctionNumber: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """This attribute shall be used to define a custom sub-function number if none of the standardized values of category shall be used."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        customSubFunctionNumber = element.find("{*}CUSTOM-SUB-FUNCTION-NUMBER")
        customSubFunctionNumber = (
            int(customSubFunctionNumber.text)
            if (customSubFunctionNumber is not None)
            and (customSubFunctionNumber.text is not None)
            else None
        )
        return super().from_element(
            element, customSubFunctionNumber=customSubFunctionNumber
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "customSubFunctionNumber", self.customSubFunctionNumber
