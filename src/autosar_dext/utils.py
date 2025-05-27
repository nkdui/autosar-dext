import os
import re
from functools import cache
from xml.etree.ElementTree import Element

RE_AR_PAT = re.compile(r"(?P<namespace>{.*})(?P<name>.*)")


def get_tag_name(tag: str) -> str:
    return RE_AR_PAT.sub(r"\g<name>", tag)


def validateOptionalPositiveInt(instance, attribute, value) -> None:
    if value is None:
        return
    if not isinstance(value, int):
        raise TypeError(
            f"{attribute.name} expected type integer of None. Got {type(value)}"
        )
    if value < 0:
        raise ValueError(f"{attribute.name} expected positive integer. Got {value}")


@cache
def getElementFromPath(rootElement: Element, elementPath: str) -> Element:
    parrentElementPath, ElementName = os.path.split(elementPath)
    XPATH = f".//{{*}}SHORT-NAME[.='{ElementName}']/.."
    if parrentElementPath == "/":
        element = rootElement.find(XPATH)
        if element is None:
            raise ValueError(f"Can't find element with path: {elementPath}")
        return element
    element = getElementFromPath(rootElement, parrentElementPath).find(XPATH)
    if element is None:
        raise ValueError(f"Can't find element with path: {elementPath}")
    return element

