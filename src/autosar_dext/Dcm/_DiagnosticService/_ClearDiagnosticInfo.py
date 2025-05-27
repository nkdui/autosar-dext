from typing import ClassVar

from attr import define

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)


@define
class DiagnosticClearDiagnosticInformationClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-CLEAR-DIAGNOSTIC-INFORMATION-CLASS"
    _ID: ClassVar[int] = 0x14
    _NAME: ClassVar[str] = "ClearDiagnosticInformation"


@define
class DiagnosticClearDiagnosticInformation(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-CLEAR-DIAGNOSTIC-INFORMATION"
