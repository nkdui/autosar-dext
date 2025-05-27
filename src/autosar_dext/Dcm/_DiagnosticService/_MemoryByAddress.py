from abc import ABC
from typing import ClassVar
from attr import define
from ._CommonService import DiagnosticServiceClass, DiagnosticServiceInstance


@define
class DiagnosticMemoryByAddress(DiagnosticServiceInstance, ABC):
    """This represents an abstract base class for diagnostic services that deal with accessing memory by address."""

    ...


@define
class DiagnosticMemoryAddressableRangeAccess(DiagnosticMemoryByAddress, ABC):

    memoryRange: set[str] = NotImplemented
    """This represents the formal description of the memory segment to which the DiagnosticMemoryByAddress applies."""


@define
class DiagnosticRequestDownloadClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-REQUEST-DOWNLOAD-CLASS"
    _ID: ClassVar[int] = 0x34
    _NAME: ClassVar[str] = "RequestDownload"
    ...


@define
class DiagnosticDataTransferClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-DATA-TRANSFER"
    _ID: ClassVar[int] = 0x36
    _NAME: ClassVar[str] = "DataTransfer"
    ...


@define
class DiagnosticTransferExitClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-TRANSFER-EXIT"
    _ID: ClassVar[int] = 0x37
    _NAME: ClassVar[str] = "TransferExit"
    ...


@define
class DiagnosticRequestDownload(DiagnosticMemoryAddressableRangeAccess):
    _TAG: ClassVar[str] = "DIAGNOSTIC-REQUEST-DOWNLOAD"
    ...


@define
class DiagnosticDataTransfer(DiagnosticMemoryAddressableRangeAccess):
    _TAG: ClassVar[str] = "DIAGNOSTIC-DATA-TRANSFER"
    ...


@define
class DiagnosticTransferExit(DiagnosticMemoryByAddress):
    _TAG: ClassVar[str] = "DIAGNOSTIC-TRANSFER-EXIT"
    ...
