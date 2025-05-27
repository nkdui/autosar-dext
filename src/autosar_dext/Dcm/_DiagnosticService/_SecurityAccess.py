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
class DiagnosticSecurityAccessClass(DiagnosticServiceClass):
    _TAG: ClassVar[str] = "DIAGNOSTIC-SECURITY-ACCESS-CLASS"
    _ID: ClassVar[int] = 0x27
    _NAME: ClassVar[str] = "SecurityAccess"


@define
class DiagnosticSecurityAccess(DiagnosticServiceInstance):
    _TAG: ClassVar[str] = "DIAGNOSTIC-SECURITY-ACCESS"

    requestSeedId: Optional[int] = field(default=None, validator=validateOptionalPositiveInt)
    """This would be 0x01, 0x03, 0x05, ...

    The sendKey id can be computed by adding 1 to the requestSeedId"""

    securityLevel: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """This reference identifies the applicable security level for the security access."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        requestSeedId = element.find("{*}REQUEST-SEED-ID")
        requestSeedId = (
            int(requestSeedId.text)
            if (requestSeedId is not None) and (requestSeedId.text is not None)
            else None
        )
        securityLevel = element.find("{*}SECURITY-LEVEL-REF")
        securityLevel = securityLevel.text if securityLevel is not None else None
        return super().from_element(
            element, requestSeedId=requestSeedId, securityLevel=securityLevel
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "requestSeedId", self.requestSeedId
        yield "securityLevel", self.securityLevel
