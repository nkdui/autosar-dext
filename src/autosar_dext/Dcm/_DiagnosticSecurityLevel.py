from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attrs import field, define

from ..CommonDiagnostics import DiagnosticCommonElement, validateOptionalPositiveInt
from ..types import TimeValue


@define
class DiagnosticSecurityLevel(DiagnosticCommonElement):
    _TAG: ClassVar[str] = "DIAGNOSTIC-SECURITY-LEVEL"

    accessDataRecordSize: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """This represents the size of the AccessDataRecord used in GetSeed. Unit:byte."""

    keySize: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This represents the size of the security key. Unit: byte."""

    numFailedSecurityAccess: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """This represents the number of failed security accesses after which the delay time is activated."""

    securityDelayTime: Optional[TimeValue] = field(default=None)
    """This represents the delay time after a failed security access. Unit: second."""

    seedSize: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This represents the size of the security seed. Unit: byte."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        accessDataRecordSize = element.find("{*}ACCESS-DATA-RECORD-SIZE")
        accessDataRecordSize = (
            int(accessDataRecordSize.text)
            if (accessDataRecordSize is not None)
            and (accessDataRecordSize.text is not None)
            else None
        )
        keySize = element.find("{*}KEY-SIZE")
        keySize = (
            int(keySize.text)
            if (keySize is not None) and (keySize.text is not None)
            else None
        )
        numFailedSecurityAccess = element.find("{*}NUM-FAILED-SECURITY-ACCESS")
        numFailedSecurityAccess = (
            int(numFailedSecurityAccess.text)
            if (numFailedSecurityAccess is not None)
            and (numFailedSecurityAccess.text is not None)
            else None
        )
        securityDelayTime = element.find("{*}SECURITY-DELAY-TIME")
        securityDelayTime = (
            TimeValue(securityDelayTime.text)
            if (securityDelayTime is not None) and (securityDelayTime.text is not None)
            else None
        )
        seedSize = element.find("{*}SEED-SIZE")
        seedSize = (
            int(seedSize.text)
            if (seedSize is not None) and (seedSize.text is not None)
            else None
        )
        return super().from_element(
            element,
            accessDataRecordSize=accessDataRecordSize,
            keySize=keySize,
            numFailedSecurityAccess=numFailedSecurityAccess,
            securityDelayTime=securityDelayTime,
            seedSize=seedSize,
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "accessDataRecordSize", self.accessDataRecordSize
        yield "keySize", self.keySize
        yield "numFailedSecurityAccess", self.numFailedSecurityAccess
        yield "securityDelayTime", self.securityDelayTime
        yield "seedSize", self.seedSize
