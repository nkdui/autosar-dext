from abc import ABC
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import define, field
from attr.validators import instance_of, optional

from dext.CommonDiagnostics import DiagnosticCommonElement


@define
class DiagnosticMapping(DiagnosticCommonElement, ABC):
    """Abstract element for different kinds of diagnostic mappings."""

    ...


@define
class DiagnosticEventToTroubleCodeUdsMapping(DiagnosticMapping):
    """Defines which UDS Diagnostic Trouble Code is applicable for a DiagnosticEvent."""

    _TAG: ClassVar[str] = "DIAGNOSTIC-EVENT-TO-TROUBLE-CODE-UDS-MAPPING"

    diagnosticEvent: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """Reference to a DiagnosticEvent to which a UDS Diagnostic Trouble Code is assigned."""

    troubleCodeUds: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """Reference to an UDS Diagnostic Trouble Code assigned to a DiagnosticEvent."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        diagnosticEvent = element.find("{*}DIAGNOSTIC-EVENT-REF")
        diagnosticEvent = diagnosticEvent.text if diagnosticEvent is not None else None
        troubleCodeUds = element.find("{*}TROUBLE-CODE-UDS-REF")
        troubleCodeUds = troubleCodeUds.text if troubleCodeUds is not None else None
        return super().from_element(
            element, diagnosticEvent=diagnosticEvent, troubleCodeUds=troubleCodeUds
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "diagnosticEvent", self.diagnosticEvent
        yield "troubleCodeUds", self.troubleCodeUds
