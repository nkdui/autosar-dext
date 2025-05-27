from typing import ClassVar, Self, override
from xml.etree.ElementTree import Element

from attr.validators import instance_of
from attrs import field, define

from ..CommonDiagnostics import DiagnosticCommonElement


@define
class DiagnosticAccessPermission(DiagnosticCommonElement):
    _TAG: ClassVar[str] = "DIAGNOSTIC-ACCESS-PERMISSION"

    diagnosticSessions: set[str] = field(
        default=set[str](),
        validator=instance_of(set),
    )
    """This represents the associated DiagnosticSessions"""

    securityLevels: set[str] = field(
        default=set[str](),
        validator=instance_of(set),
    )
    """This represents the associated DiagnosticSecurityLevels"""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        diagnosticSessions = {
            diagnosticSessionRef.text
            for diagnosticSessionRef in element.findall("{*}DIAGNOSTIC-SESSION-REFS/*")
            if diagnosticSessionRef.text is not None
        }

        securityLevels = {
            securityLevelRef.text
            for securityLevelRef in element.findall("{*}SECURITY-LEVEL-REFS/*")
            if securityLevelRef.text is not None
        }

        return super().from_element(
            element,
            diagnosticSessions=diagnosticSessions,
            securityLevels=securityLevels,
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "diagnosticSessions", self.diagnosticSessions
        yield "securityLevels", self.securityLevels
