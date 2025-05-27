from typing import ClassVar, Self, override
from xml.etree.ElementTree import Element

from attr import field, define
from attr.validators import instance_of

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)


@define
class DiagnosticRoutineControlClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-ROUTINE-CONTROL-CLASS"
    _ID: ClassVar[int] = 0x31
    _NAME: ClassVar[str] = "RoutineControl"


@define
class DiagnosticRoutineControl(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-ROUTINE-CONTROL"

    routine: str = field(default="None", validator=instance_of(str))

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        routine = element.find("{*}ROUTINE-REF")
        if routine is None or routine.text is None:
            raise ValueError("RoutineControl must have a routine reference")
        routine = routine.text
        return super().from_element(element, routine=routine)

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "routine", self.routine
