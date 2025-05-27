from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import define, field
from attr.validators import instance_of, optional

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)


@define
class DiagnosticControlDTCSettingClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-CONTROL-DTC-SETTING-CLASS"
    _ID: ClassVar[int] = 0x85
    _NAME: ClassVar[str] = "ControlDTCSetting"

    controlOptionRecordPresent: Optional[bool] = field(
        default=None, validator=optional(instance_of(bool))
    )
    """This represents the decision whether the DTCSetting ControlOptionRecord (see ISO 14229-1) is in general supported in the request message."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        controlOptionRecordPresent = element.find("{*}CONTROL-OPTION-RECORD-PRESENT")
        controlOptionRecordPresent = (
            bool(controlOptionRecordPresent.text)
            if (controlOptionRecordPresent is not None)
            and (controlOptionRecordPresent.text) is not None
            else None
        )
        return super().from_element(
            element, controlOptionRecordPresent=controlOptionRecordPresent
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "controlOptionRecordPresent", self.controlOptionRecordPresent


@define
class DiagnosticControlDTCSetting(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-CONTROL-DTC-SETTING"
