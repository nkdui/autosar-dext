from abc import ABC
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import field, define
from attr.validators import instance_of, optional

from dext.Dcm._DiagnosticService._CommonService import (
    DiagnosticServiceClass,
    DiagnosticServiceInstance,
)
from dext.utils import validateOptionalPositiveInt


@define
class DiagnosticReadDataByIdentifierClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-READ-DATA-BY-IDENTIFIER-CLASS"
    _ID: ClassVar[int] = 0x22
    _NAME: ClassVar[str] = "ReadDataByIdentifier"

    maxDidToRead: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This attribute represents the maximum number of allowed DIDs in a single instance of DiagnosticReadDataBy Identifier."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        maxDidToRead = element.find("{*}MAX-DID-TO-READ")
        maxDidToRead = (
            int(maxDidToRead.text)
            if (maxDidToRead is not None) and (maxDidToRead.text is not None)
            else None
        )
        return super().from_element(element, maxDidToRead=maxDidToRead)

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "maxDidToRead", self.maxDidToRead


@define
class DiagnosticWriteDataByIdentifierClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-WRITE-DATA-BY-IDENTIFIER-CLASS"
    _ID: ClassVar[int] = 0x2E
    _NAME: ClassVar[str] = "WriteDataByIdentifier"


@define
class DiagnosticDataByIdentifier(DiagnosticServiceInstance, ABC):
    dataIdentifier: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """This represents the linked DiagnosticDataIdentifier."""

    @override
    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        dataIdentifier = element.find("{*}DATA-IDENTIFIER-REF")
        dataIdentifier = dataIdentifier.text if dataIdentifier is not None else None
        return super().from_element(element, dataIdentifier=dataIdentifier, **kwargs)

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "dataIdentifier", self.dataIdentifier


@define
class DiagnosticReadDataByIdentifier(DiagnosticDataByIdentifier):
    _TAG: ClassVar[str] = "DIAGNOSTIC-READ-DATA-BY-IDENTIFIER"


@define
class DiagnosticWriteDataByIdentifier(DiagnosticDataByIdentifier):
    _TAG: ClassVar[str] = "DIAGNOSTIC-WRITE-DATA-BY-IDENTIFIER"
