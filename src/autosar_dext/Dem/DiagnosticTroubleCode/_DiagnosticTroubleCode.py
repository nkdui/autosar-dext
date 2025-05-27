from abc import ABC
from enum import StrEnum
from types import NotImplementedType
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import define, field
from attr.validators import instance_of, optional

from dext.CommonDiagnostics import DiagnosticCommonElement


class DiagnosticUdsSeverityEnum(StrEnum):
    """Severity types for a DTC according to ISO 14229-1."""

    checkAtNextHalt = "CHECK-AT-NEXT-HALT"
    """Check at next halt."""

    immediately = "IMMEDIATELY"
    """Check immediately."""

    maintenanceOnly = "MAINTENANCE-ONLY"
    """Maintenance required."""

    noSeverity = "NO-SEVERITY"
    """No severity information available."""


@define
class DiagnosticTroubleCode(DiagnosticCommonElement, ABC):
    """A diagnostic trouble code defines a unique identifier that is shown to the diagnostic tester."""

    ...


@define
class DiagnosticTroubleCodeUds(DiagnosticTroubleCode):
    """This element is used to describe non OBD-relevant DTCs."""

    _TAG: ClassVar[str] = "DIAGNOSTIC-TROUBLE-CODE-UDS"

    considerPtoStatus: Optional[bool] = field(
        default=None, validator=optional(instance_of(bool))
    )
    """This attribute describes the affection of the event by the Dem PTO handling.\n
    True: the event is affected by the Dem PTO handling.\n
    False: the event is not affected by the Dem PTO handling."""

    dtcProps: Optional[str] = field(default=None, validator=optional(instance_of(str)))
    """Defined properties associated with the DemDTC."""

    eventObdReadinessGroup: Optional[str] = NotImplemented
    """This attribute specifies the Event OBD Readiness group for PID $01 and PID $41 computation. 
    This attribute is only applicable for emission-related ECUs."""

    functionalUnit: Optional[int] = NotImplemented
    """This attribute specifies a 1-byte value which identifies the corresponding basic vehicle / system function which reports the DTC. 
    This parameter is necessary for the report of severity information."""

    severity: Optional[DiagnosticUdsSeverityEnum] = field(
        default=None, validator=optional(instance_of(DiagnosticUdsSeverityEnum))
    )
    """DTC severity according to ISO 14229-1."""

    udsDtcValue: Optional[int] = field(
        default=None, validator=optional(instance_of(int))
    )
    """Unique Diagnostic Trouble Code value for UDS."""

    wwhObdDtcClass: Optional[NotImplementedType] = NotImplemented
    """This attribute is used to identify (if applicable) the corresponding severity class of an WWH-OBD DTC."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        dtcProps = element.find("{*}DTC-PROPS-REF")
        if dtcProps is not None:
            dtcProps = dtcProps.text
        severity = element.find("{*}SEVERITY")
        if severity is not None:
            severity = DiagnosticUdsSeverityEnum(severity.text)
        udsDtcValue = element.find("{*}UDS-DTC-VALUE")
        if udsDtcValue is not None:
            udsDtcValue = int(udsDtcValue.text) if udsDtcValue.text else None
        return super().from_element(
            element, dtcProps=dtcProps, severity=severity, udsDtcValue=udsDtcValue
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "dtcProps", self.dtcProps
        yield "severity", self.severity
        yield "udsDtcValue", self.udsDtcValue
