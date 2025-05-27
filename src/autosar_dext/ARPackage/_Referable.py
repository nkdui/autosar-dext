from abc import ABC
from types import NotImplementedType
from typing import Self, final, override
from xml.etree.ElementTree import Element

from attr.validators import instance_of
from attrs import define, field
from rich.console import Console

from ._ARObject import ARObject


@define
class Referable(ARObject, ABC):
    shortName: str = field(default=str(), validator=instance_of(str))
    """This specifies an identifying shortName for the object. It needs to be unique within its context and is intended for humans but even more for technical reference."""

    shortNameFragment: NotImplementedType = NotImplemented

    @override
    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        shortName = element.find("{*}SHORT-NAME")
        shortName = (
            shortName.text
            if (shortName is not None) and (shortName.text is not None)
            else ""
        )
        return super().from_element(element, shortName=shortName, **kwargs)

    @final
    def export_html(self, path: str) -> None:
        with Console(
            color_system="truecolor",
            record=True,
            soft_wrap=True,
            tab_size=2,
        ) as console:
            console.print(self)
        with open(path, "w") as file:
            file.write(console.export_html())

    def __hash__(self) -> int:
        return hash(self.shortName)

    def __rich_repr__(self):
        yield "shortName", self.shortName
