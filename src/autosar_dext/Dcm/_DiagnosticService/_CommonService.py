from abc import ABC, abstractmethod
from typing import Optional, Self, override
from xml.etree.ElementTree import Element

from attr import field, define
from attr.validators import instance_of, optional

from dext.CommonDiagnostics import DiagnosticCommonElement


@define
class DiagnosticServiceClass(DiagnosticCommonElement, ABC):
    @property
    @abstractmethod
    def _ID(self) -> int:
        """UDS Service _ID"""
        ...

    @property
    @abstractmethod
    def _NAME(self) -> str:
        """UDS Service Name"""
        ...

    accessPermission: Optional[str] = field(
        default=None,
        validator=optional(instance_of(str)),
    )

    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        accessPermission = element.find("{*}ACCESS-PERMISSION-REF")
        accessPermission = (
            accessPermission.text if accessPermission is not None else None
        )
        return super().from_element(
            element, accessPermission=accessPermission, **kwargs
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "accessPermission", self.accessPermission


@define
class DiagnosticServiceInstance(DiagnosticCommonElement, ABC):

    accessPermission: Optional[str] = field(
        default=None,
        validator=optional(instance_of(str)),
    )
    """This represents the collection of DiagnosticAccess Permissions that allow for the execution of the referencing DiagnosticServiceInstance."""

    serviceClass: Optional[str] = field(
        default=None, validator=optional(instance_of(str))
    )
    """This represents the corresponding "class", i.e. this meta-class provides properties that are shared among all instances of applicable sub-classes of DiagnosticService Instance.

    The subclasses that affected by this pattern implement references to the applicable "class"-role that substantiate this abstract reference.
    """

    @override
    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        accessPermission = element.find("{*}ACCESS-PERMISSION-REF")
        accessPermission = (
            accessPermission.text if accessPermission is not None else None
        )
        for elem in element.findall("{*}*"):
            if "DEST" in elem.attrib:
                if "-CLASS" in elem.attrib["DEST"]:
                    serviceClass = elem
                    break
        serviceClass = serviceClass.text if serviceClass is not None else None

        return super().from_element(
            element,
            accessPermission=accessPermission,
            serviceClass=serviceClass,
            **kwargs,
        )

    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "accessPermission", self.accessPermission
        yield "serviceClass", self.serviceClass
