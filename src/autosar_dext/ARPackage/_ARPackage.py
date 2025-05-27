from __future__ import annotations

from functools import cache
from types import NotImplementedType
from typing import Any, ClassVar, Sequence, overload, override
from xml.etree.ElementTree import Element

from attr.validators import instance_of
from attrs import define, field

from dext.ARPackage._Referable import Referable
from dext.Dem.DiagnosticTroubleCode._DiagnosticTroubleCode import (
    DiagnosticTroubleCodeUds,
)

from ..ARPackage._ARElement import ARElement
from ..CommonDiagnostics import DiagnosticDataIdentifier, DiagnosticRoutine
from ..Dcm._DiagnosticAccessPermission import DiagnosticAccessPermission
from ..Dcm._DiagnosticSecurityLevel import DiagnosticSecurityLevel
from ..Dcm._DiagnosticService._ClearDiagnosticInfo import (
    DiagnosticClearDiagnosticInformation,
    DiagnosticClearDiagnosticInformationClass,
)
from ..Dcm._DiagnosticService._CommunicationControl import (
    DiagnosticComControl,
    DiagnosticComControlClass,
)
from ..Dcm._DiagnosticService._ControlDTCSetting import (
    DiagnosticControlDTCSetting,
    DiagnosticControlDTCSettingClass,
)
from ..Dcm._DiagnosticService._DataByIdentifier import (
    DiagnosticReadDataByIdentifier,
    DiagnosticReadDataByIdentifierClass,
    DiagnosticWriteDataByIdentifier,
    DiagnosticWriteDataByIdentifierClass,
)
from ..Dcm._DiagnosticService._EcuReset import (
    DiagnosticEcuReset,
    DiagnosticEcuResetClass,
)
from ..Dcm._DiagnosticService._MemoryByAddress import (
    DiagnosticDataTransfer,
    DiagnosticDataTransferClass,
    DiagnosticRequestDownload,
    DiagnosticRequestDownloadClass,
    DiagnosticTransferExit,
    DiagnosticTransferExitClass,
)
from ..Dcm._DiagnosticService._ReadDTCInformation import (
    DiagnosticReadDTCInformation,
    DiagnosticReadDTCInformationClass,
)
from ..Dcm._DiagnosticService._RoutineControl import (
    DiagnosticRoutineControl,
    DiagnosticRoutineControlClass,
)
from ..Dcm._DiagnosticService._SecurityAccess import (
    DiagnosticSecurityAccess,
    DiagnosticSecurityAccessClass,
)
from ..Dcm._DiagnosticService._SessionControl import (
    DiagnosticSessionControl,
    DiagnosticSessionControlClass,
)
from ..Dcm._DiagnosticSession import DiagnosticSession
from ..Dem.DiagnosticEvent._DiagnosticEvent import DiagnosticEvent
from ..Dem.DiagnosticMapping._DiagnosticMapping import (
    DiagnosticEventToTroubleCodeUdsMapping,
)
from ..utils import get_tag_name


@define
class ARPackage(Referable):
    """AUTOSAR package, allowing to create top level packages to structure the contained ARElements. \n
    ARPackages are open sets. This means that in a file based description system multiple files can be used to partially describe the contents of a package. \n
    This is an extended version of MSR's SW-SYSTEM."""

    _TAG: ClassVar[str] = "AR-PACKAGE"

    arPackages: dict[str, ARPackage] = field(
        default=dict[str, "ARPackage"](), validator=instance_of(dict)
    )
    """This represents a sub package within an ARPackage, thus allowing for an unlimited package hierarchy."""

    elements: dict[str, ARElement] = field(
        default=dict[str, ARElement](), validator=instance_of(dict)
    )
    """Elements that are part of this package"""

    referenceBase: dict[str, NotImplementedType] = NotImplemented
    """This denotes the reference bases for the package. 
    This is the basis for all relative references within the package. 
    The base needs to be selected according to the base attribute within the references."""

    @override
    @classmethod
    def from_element(cls, root: Element, arPackge: Element) -> ARPackage:
        arPackages = {}
        arElements = {}
        for pkg in arPackge.findall("{*}AR-PACKAGES/*"):
            arPackages[pkg.find("{*}SHORT-NAME").text] = ARPackage.from_element(  # type: ignore
                root, pkg
            )
        for elem in arPackge.findall("{*}ELEMENTS/*"):
            arElements[elem.find("{*}SHORT-NAME").text] = ARPackage._create_element(elem)  # type: ignore
        return super().from_element(
            arPackge, arPackages=arPackages, elements=arElements
        )

    @cache
    @staticmethod
    def getARElementRef(root: ARPackage, elementPath: str) -> ARElement:
        *pkgs_name, elem_name = elementPath.split("/")[2:]
        current: ARPackage = root
        for pkg_name in pkgs_name:
            current = current.arPackages[pkg_name]
        return current.elements[elem_name]

    @staticmethod
    def _create_element(element: Element) -> ARElement:
        match get_tag_name(element.tag):
            # Common Diagnostic
            case DiagnosticSession._TAG:
                return DiagnosticSession.from_element(element)
            case DiagnosticSecurityLevel._TAG:
                return DiagnosticSecurityLevel.from_element(element)
            case DiagnosticAccessPermission._TAG:
                return DiagnosticAccessPermission.from_element(element)
            case DiagnosticDataIdentifier._TAG:
                return DiagnosticDataIdentifier.from_element(element)
            case DiagnosticRoutine._TAG:
                return DiagnosticRoutine.from_element(element)
            # Dem
            case DiagnosticEvent._TAG:
                return DiagnosticEvent.from_element(element)
            case DiagnosticTroubleCodeUds._TAG:
                return DiagnosticTroubleCodeUds.from_element(element)
            case DiagnosticEventToTroubleCodeUdsMapping._TAG:
                return DiagnosticEventToTroubleCodeUdsMapping.from_element(element)
            # Services
            case DiagnosticRequestDownload._TAG:
                return DiagnosticRequestDownload.from_element(element)
            case DiagnosticRequestDownloadClass._TAG:
                return DiagnosticRequestDownloadClass.from_element(element)
            case DiagnosticDataTransfer._TAG:
                return DiagnosticDataTransfer.from_element(element)
            case DiagnosticDataTransferClass._TAG:
                return DiagnosticDataTransferClass.from_element(element)
            case DiagnosticTransferExit._TAG:
                return DiagnosticTransferExit.from_element(element)
            case DiagnosticTransferExitClass._TAG:
                return DiagnosticTransferExitClass.from_element(element)
            case DiagnosticSessionControl._TAG:
                return DiagnosticSessionControl.from_element(element)
            case DiagnosticSessionControlClass._TAG:
                return DiagnosticSessionControlClass.from_element(element)
            case DiagnosticEcuReset._TAG:
                return DiagnosticEcuReset.from_element(element)
            case DiagnosticEcuResetClass._TAG:
                return DiagnosticEcuResetClass.from_element(element)
            case DiagnosticClearDiagnosticInformation._TAG:
                return DiagnosticClearDiagnosticInformation.from_element(element)
            case DiagnosticClearDiagnosticInformationClass._TAG:
                return DiagnosticClearDiagnosticInformationClass.from_element(element)
            case DiagnosticReadDataByIdentifier._TAG:
                return DiagnosticReadDataByIdentifier.from_element(element)
            case DiagnosticReadDataByIdentifierClass._TAG:
                return DiagnosticReadDataByIdentifierClass.from_element(element)
            case DiagnosticWriteDataByIdentifier._TAG:
                return DiagnosticWriteDataByIdentifier.from_element(element)
            case DiagnosticWriteDataByIdentifierClass._TAG:
                return DiagnosticWriteDataByIdentifierClass.from_element(element)
            case DiagnosticSecurityAccess._TAG:
                return DiagnosticSecurityAccess.from_element(element)
            case DiagnosticSecurityAccessClass._TAG:
                return DiagnosticSecurityAccessClass.from_element(element)
            case DiagnosticRoutineControl._TAG:
                return DiagnosticRoutineControl.from_element(element)
            case DiagnosticRoutineControlClass._TAG:
                return DiagnosticRoutineControlClass.from_element(element)
            case DiagnosticComControl._TAG:
                return DiagnosticComControl.from_element(element)
            case DiagnosticComControlClass._TAG:
                return DiagnosticComControlClass.from_element(element)
            case DiagnosticControlDTCSetting._TAG:
                return DiagnosticControlDTCSetting.from_element(element)
            case DiagnosticControlDTCSettingClass._TAG:
                return DiagnosticControlDTCSettingClass.from_element(element)
            case DiagnosticReadDTCInformation._TAG:
                return DiagnosticReadDTCInformation.from_element(element)
            case DiagnosticReadDTCInformationClass._TAG:
                return DiagnosticReadDTCInformationClass.from_element(element)
            case _:
                return NotImplemented

    @overload
    def get_elements(self, key: str) -> Sequence[ARElement]: ...
    @overload
    def get_elements(self, key: type[ARElement]) -> Sequence[ARElement]: ...
    def get_elements(self, key: Any) -> Sequence[ARElement]:
        if isinstance(key, str):
            return [elem for elem in self.elements.values() if key in elem.shortName]
        elif isinstance(key, type):
            return [elem for elem in self.elements.values() if isinstance(elem, key)]
        else:
            raise TypeError(f"key must be str or type[ARElement], got {type(key)}")

    def __getattr__(self, name: str) -> ARPackage:
        if name in self.arPackages:
            return self.arPackages[name]
        return super().__getattr__(name)  # type: ignore

    def __getitem__(self, name: str) -> ARElement:
        return self.elements[name]

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "arPackages", self.arPackages
        yield "elements", self.elements
