from enum import StrEnum

TimeValue = float
"""The AUTOSAR configuration standard is to use SI units, so this parameter is defined as a float value in seconds"""


class ArraySizeSemanticsEnum(StrEnum):
    fixedSize = "FIXED-SIZE"
    variableSize = "VARIABLE-SIZE"
