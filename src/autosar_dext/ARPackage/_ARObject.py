from abc import ABC, abstractmethod
from typing import Self, cast
from xml.etree.ElementTree import Element

from attrs import define

from ..utils import get_tag_name


@define
class ARObject(ABC):

    @property
    @abstractmethod
    def _TAG(self) -> str: ...

    @classmethod
    def from_element(cls, element: Element, **kwargs) -> Self:
        if get_tag_name(cast(str, cls._TAG)) != get_tag_name(element.tag):
            raise ValueError(
                f"class '{cls.__name__}' must be created from tag '{cls._TAG}'. Got '{element.tag}'"
            )
        return cls(**kwargs)
