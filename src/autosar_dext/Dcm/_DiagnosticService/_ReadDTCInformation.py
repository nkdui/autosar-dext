from typing import ClassVar

from attr import define

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)


@define
class DiagnosticReadDTCInformationClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-READ-DTC-INFORMATION-CLASS"
    _ID: ClassVar[int] = 0x19
    _NAME: ClassVar[str] = "ReadDTCInformation"


@define
class DiagnosticReadDTCInformation(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-READ-DTC-INFORMATION"
