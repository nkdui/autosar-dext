from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import field, define
from attr.validators import instance_of, optional

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)


@define
class DiagnosticSessionControlClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-SESSION-CONTROL-CLASS"
    _ID: ClassVar[int] = 0x10
    _NAME: ClassVar[str] = "SessionControl"


@define
class DiagnosticSessionControl(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-SESSION-CONTROL"

    diagnosticSession: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """This represents the applicable DiagnosticSessions"""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        diagnosticSession = element.find("{*}DIAGNOSTIC-SESSION-REF")
        diagnosticSession = (
            diagnosticSession.text if diagnosticSession is not None else None
        )
        return super().from_element(element, diagnosticSession=diagnosticSession)

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "diagnosticSession", self.diagnosticSession
