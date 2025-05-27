from abc import ABC
from types import NotImplementedType
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr.validators import instance_of, optional
from attrs import define, field

from .ARPackage._ARElement import ARElement
from .ARPackage._ARObject import ARObject
from .ARPackage._Referable import Referable
from .types import ArraySizeSemanticsEnum
from .utils import validateOptionalPositiveInt


@define
class DiagnosticDataElement(Referable):
    """This meta-class represents the ability to describe a concrete piece of data to be taken into account for diagnostic purposes."""

    _TAG: ClassVar[str] = "DIAGNOSTIC-DATA-ELEMENT"

    arraySizeSemantics: Optional[ArraySizeSemanticsEnum] = field(
        default=None, validator=optional(instance_of(ArraySizeSemanticsEnum))
    )
    """This attribute controls the meaning of the value of the array size."""

    maxNumberOfElements: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take."""

    scalingInfoSize: Optional[int] = NotImplemented

    swDataDefProps: NotImplementedType = NotImplemented

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        arraySizeSemantics = element.find("{*}ARRAY-SIZE-SEMANTICS")
        arraySizeSemantics = (
            ArraySizeSemanticsEnum(arraySizeSemantics.text)
            if arraySizeSemantics is not None
            else None
        )
        maxNumberOfElements = element.find("{*}MAX-NUMBER-OF-ELEMENTS")
        maxNumberOfElements = (
            int(maxNumberOfElements.text)
            if (maxNumberOfElements is not None)
            and (maxNumberOfElements.text is not None)
            else None
        )
        return super().from_element(
            element,
            arraySizeSemantics=arraySizeSemantics,
            maxNumberOfElements=maxNumberOfElements,
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "arraySizeSemantics", self.arraySizeSemantics
        yield "maxNumberOfElements", self.maxNumberOfElements


@define
class DiagnosticParameterSupportInfo(ARObject):
    """This represents a way to define which bit of the supportInfo is representing this part of the PID"""

    _TAG: ClassVar[str] = NotImplemented

    supportInfoBit: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """defines the bit in the SupportInfo byte, which represents the PID DataElement pidSize / position / size. Unit: byte."""


@define
class DiagnosticParameter(ARObject):
    _TAG: ClassVar[str] = "DIAGNOSTIC-PARAMETER"

    bitOffset: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """This represents the bitOffset of the DiagnosticParameter"""

    dataElement: Optional[DiagnosticDataElement] = field(default=None)
    """This represents the related dataElement of the Diagnostic Parameter"""

    supportInfo: Optional[DiagnosticParameterSupportInfo] = NotImplemented
    """This attribute represents the ability to define which bit of the support info byte is representing this part of the PID."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        bitOffset = element.find("{*}BIT-OFFSET")
        bitOffset = (
            int(bitOffset.text)
            if (bitOffset is not None) and (bitOffset.text is not None)
            else None
        )
        dataElement = element.find(".//{*}DIAGNOSTIC-DATA-ELEMENT")
        dataElement = (
            DiagnosticDataElement.from_element(dataElement)
            if dataElement is not None
            else None
        )
        return super().from_element(
            element,
            bitOffset=bitOffset,
            dataElement=dataElement,
        )

    def __rich_repr__(self):
        yield "bitOffset", self.bitOffset
        yield "dataElement", self.dataElement


class DiagnosticCommonElement(ARElement): ...


@define
class DiagnosticAbstractDataIdentifier(DiagnosticCommonElement, ABC):
    id: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This is the numerical identifier used to identify the DiagnosticAbstractDataIdentifier in the scope of diagnostic workflow"""

    @override
    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        id = element.find("{*}ID")
        id = int(id.text) if (id is not None) and (id.text is not None) else None
        return super().from_element(element, id=id, **kwargs)

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "id", self.id


@define
class DiagnosticDataIdentifier(DiagnosticAbstractDataIdentifier):
    """This meta-class represents the ability to model a diagnostic data identifier (DID) that is fully specified regarding the payload at configuration-time."""

    _TAG: ClassVar[str] = "DIAGNOSTIC-DATA-IDENTIFIER"

    dataElement: list[DiagnosticParameter] = field(
        default=list[DiagnosticParameter](), validator=instance_of(list)
    )
    """This is the dataElement associated with the Diagnostic DataIdentifier."""

    didSize: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This attribute indicates the size in bytes of the DiagnosticDataIdentifier."""

    representsVin: Optional[bool] = NotImplemented
    """This attributes indicates whether the specific Diagnostic DataIdentifier represents the vehicle identification."""

    supportInfoByte: NotImplementedType = NotImplemented
    """This attribute represents the supported information associated with the DiagnosticDataIdentifier."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        dataElement = element.findall("{*}DATA-ELEMENTS/{*}DIAGNOSTIC-PARAMETER")
        dataElement = [DiagnosticParameter.from_element(param) for param in dataElement]
        didSize = element.find("{*}DID-SIZE")
        didSize = (
            int(didSize.text)
            if (didSize is not None) and (didSize.text is not None)
            else None
        )
        return super().from_element(element, dataElement=dataElement, didSize=didSize)

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "dataElement", self.dataElement
        yield "didSize", self.didSize


@define
class DiagnosticRoutineSubfunction(Referable, ABC):
    """This meta-class acts as an abstract base class to routine subfunctions."""

    accessPermission: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """This reference represents the access permission of the owning routine subfunction."""

    request: list[DiagnosticParameter] = field(
        default=list[DiagnosticParameter](), validator=instance_of(list)
    )
    """This represents the request parameters."""

    response: list[DiagnosticParameter] = field(
        default=list[DiagnosticParameter](), validator=instance_of(list)
    )
    """This represents the response parameters."""

    @override
    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        accessPermission = element.find("{*}ACCESS-PERMISSION-REF")
        accessPermission = (
            accessPermission.text if accessPermission is not None else None
        )
        request = element.findall("{*}REQUESTS/{*}DIAGNOSTIC-PARAMETER")
        request = [DiagnosticParameter.from_element(param) for param in request]
        response = element.findall("{*}RESPONSES/{*}DIAGNOSTIC-PARAMETER")
        response = [DiagnosticParameter.from_element(param) for param in response]
        return super().from_element(
            element,
            accessPermission=accessPermission,
            request=request,
            response=response,
            **kwargs,
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "accessPermission", self.accessPermission
        yield "request", self.request
        yield "response", self.response


@define
class DiagnosticRequestRoutineResults(DiagnosticRoutineSubfunction):
    """This meta-class represents the ability to define the result of a diagnostic routine execution."""

    _TAG: ClassVar[str] = "RESULT"


@define
class DiagnosticStartRoutine(DiagnosticRoutineSubfunction):
    """This represents the ability to start a diagnostic routine."""

    _TAG: ClassVar[str] = "START"


@define
class DiagnosticStopRoutine(DiagnosticRoutineSubfunction):
    """This represents the ability to stop a diagnostic routine."""

    _TAG: ClassVar[str] = "STOP"


@define
class DiagnosticRoutine(DiagnosticCommonElement):
    """This meta-class represents the ability to define a diagnostic routine."""

    _TAG: ClassVar[str] = "DIAGNOSTIC-ROUTINE"

    id: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This is the numerical identifier used to identify the DiagnosticRoutine in the scope of diagnostic workflow"""

    requestResult: Optional[DiagnosticRequestRoutineResults] = field(
        default=None, validator=optional(instance_of(DiagnosticRequestRoutineResults))
    )
    """This represents the ability to request the result of a running routine."""

    routineInfo: Optional[int] = NotImplemented
    """This represents the routine info byte. The info byte contains a manufacturer-specific value (for the identification of record identifiers) that is reported to the tester. \n
    Other use cases for this attribute are mentioned in ISO 27145 and ISO 26021."""

    start: Optional[DiagnosticStartRoutine] = field(
        default=None, validator=optional(instance_of(DiagnosticStartRoutine))
    )
    """This represents the ability to start a routine"""

    stop: Optional[DiagnosticStopRoutine] = field(
        default=None, validator=optional(instance_of(DiagnosticStopRoutine))
    )
    """This represents the ability to stop a running routine."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        id = element.find("{*}ID")
        id = int(id.text) if (id is not None) and (id.text is not None) else None
        requestResult = element.find("{*}RESULT")
        requestResult = (
            DiagnosticRequestRoutineResults.from_element(requestResult)
            if requestResult is not None
            else None
        )
        start = element.find("{*}START")
        start = (
            DiagnosticStartRoutine.from_element(start) if start is not None else None
        )
        stop = element.find("{*}STOP")
        stop = DiagnosticStopRoutine.from_element(stop) if stop is not None else None
        return super().from_element(
            element, id=id, requestResult=requestResult, start=start, stop=stop
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "id", self.id
        yield "requestResult", self.requestResult
        yield "start", self.start
        yield "stop", self.stop
