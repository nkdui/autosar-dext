from enum import StrEnum
from types import NotImplementedType
from typing import ClassVar, Optional, Self, override
from xml.etree.ElementTree import Element

from attr import define, field
from attr.validators import instance_of, optional

from ...CommonDiagnostics import DiagnosticCommonElement
from ...utils import validateOptionalPositiveInt


class DiagnosticClearEventAllowedBehaviorEnum(StrEnum):
    """This enumeration defines the possible behavior for clear event allowed"""

    noStatusByteChange = "NO-STATUS-BYTE-CHANGE"
    """The event status byte keeps unchanged."""

    onlyThisCycleAndReadiness = "ONLY-THIS-CYCLE-AND-READINESS"
    """The OperationCycle and readiness bits of the event status byte are reset."""


class DiagnosticEventClearAllowedEnum(StrEnum):
    """Denotes whether clearing of events is allowed."""

    always = "ALWAYS"
    """The clearing is allowed unconditionally."""

    requiresCallbackExecution = "REQUIRES-CALLBACK-EXECUTION"
    """In case the clearing of a Diagnostic Event has to be allowed or prohibited through the SWC interface CallbackClearEventAllowed,
    the SWC has to indicate this by defining appropriate ServiceNeeds (i.e. DiagnosticEventNeeds)."""


class DiagnosticEventKindEnum(StrEnum):
    """Applicability of the diagnostic event."""

    bsw = "BSW"
    """The event is assigned to a BSW module."""

    swc = "SWC"
    """The event is assigned to a SWC."""


@define
class DiagnosticEvent(DiagnosticCommonElement):
    """This element is used to configure DiagnosticEvents."""

    _TAG: ClassVar[str] = "DIAGNOSTIC-EVENT"

    assiciatedEventIdentification: Optional[int] = NotImplemented
    """This attribute represents the identification number that is associated with the enclosing DiagnosticEvent and allows to identify it when placed into a snapshot record or extended data record storage.\n
    This value can be reported as internal data element in snapshot records or extended data records."""

    clearEventAllowedBehavior: Optional[DiagnosticClearEventAllowedBehaviorEnum] = (
        field(
            default=None,
            validator=optional(instance_of(DiagnosticClearEventAllowedBehaviorEnum)),
        )
    )
    """This attribute defines the resulting UDS status byte for the related event, which shall not be cleared according to the ClearEventAllowed callback"""

    confirmationThreshold: Optional[int] = field(
        default=None, validator=validateOptionalPositiveInt
    )
    """This attribute defines the number of operation cycles with a failed result before a confirmed DTC is set to 1. 
    The semantic of this attribute is a by "1" increased value compared to the confirmation threshold of the "trip counter" mentioned in ISO 14229-1 in figure D.4. 
    A value of "1" defines the immediate confirmation of the DTC along with the first reported failed. This is also sometimes called "zero trip DTC". 
    A value of "2" defines a DTC confirmation in the operation cycle after the first occurred failed. A value of "2" is typically used in the US for OBD DTC confirmation."""

    connectedIndicator: dict[str, NotImplementedType] = NotImplemented
    """Event specific description of Indicators."""

    eventClearAllowed: Optional[DiagnosticEventClearAllowedEnum] = field(
        default=None, validator=optional(instance_of(DiagnosticEventClearAllowedEnum))
    )
    """This attribute defines whether the Dem has access to a "ClearEventAllowed" callback."""

    eventKind: Optional[DiagnosticEventKindEnum] = field(
        default=None, validator=optional(instance_of(DiagnosticEventKindEnum))
    )
    """This attribute is used to distinguish between SWC and BSW events."""

    prestorageFreezeFrame: Optional[bool] = field(
        default=None, validator=optional(instance_of(bool))
    )
    """This attribute describes whether the Prestorage of Freeze Frames is supported by the assigned event or not.\n
    True: Prestorage of FreezeFrames is supported\n
    False: Prestorage of FreezeFrames is not supported"""

    prestoredFreezeframeStoredInNvm: Optional[bool] = field(
        default=None, validator=optional(instance_of(bool))
    )
    """If the Event uses a prestored freeze-frame (using the operations PrestoreFreezeFrame and ClearPrestored FreezeFrame of the service interface DiagnosticMonitor) 
    this attribute indicates if the Event requires the data to be stored in non-volatile memory.
    TRUE = Dem shall store the prestored data in non-volatile memory, 
    FALSE = Data can be lost at shutdown (not stored in Nvm)"""

    recoverableInSameOperationCycle: Optional[bool] = field(
        default=None, validator=optional(instance_of(bool))
    )
    """If the attribute is set to true then reporting PASSED will reset the indication of a failed test in the current operation cycle. 
    If the attribute is set to false then reporting PASSED will be ignored and not lead to a reset of the indication of a failed test."""

    @override
    @classmethod
    def from_element(cls, element: Element) -> Self:
        clearEventAllowedBehavior = element.find("{*}CLEAR-EVENT-BEHAVIOR")
        if clearEventAllowedBehavior is not None:
            clearEventAllowedBehavior = DiagnosticClearEventAllowedBehaviorEnum(
                clearEventAllowedBehavior.text
            )
        confirmationThreshold = element.find("{*}EVENT-FAILURE-CYCLE-COUNTER-THRESHOLD")
        if confirmationThreshold is not None:
            confirmationThreshold = (
                int(confirmationThreshold.text)
                if confirmationThreshold.text is not None
                else None
            )
        eventClearAllowed = element.find("{*}EVENT-CLEAR-ALLOWED")
        if eventClearAllowed is not None:
            eventClearAllowed = DiagnosticEventClearAllowedEnum(eventClearAllowed.text)
        eventKind = element.find("{*}EVENT-KIND")
        if eventKind is not None:
            eventKind = DiagnosticEventKindEnum(eventKind.text)
        prestorageFreezeFrame = element.find("{*}PRESTORAGE-FREEZE-FRAME")
        if prestorageFreezeFrame is not None:
            prestorageFreezeFrame = (
                True if prestorageFreezeFrame.text == "true" else False
            )
        prestoredFreezeframeStoredInNvm = element.find(
            "{*}PRESTORED-FREEZE-FRAME-STORED-IN-NVM"
        )
        if prestoredFreezeframeStoredInNvm is not None:
            prestoredFreezeframeStoredInNvm = (
                True if prestoredFreezeframeStoredInNvm.text == "true" else False
            )
        recoverableInSameOperationCycle = element.find(
            "{*}RECOVERABLE-IN-SAME-OPERATION-CYCLE"
        )
        if recoverableInSameOperationCycle is not None:
            recoverableInSameOperationCycle = (
                True if recoverableInSameOperationCycle.text == "true" else False
            )
        return super().from_element(
            element,
            clearEventAllowedBehavior=clearEventAllowedBehavior,
            confirmationThreshold=confirmationThreshold,
            eventClearAllowed=eventClearAllowed,
            eventKind=eventKind,
            prestorageFreezeFrame=prestorageFreezeFrame,
            prestoredFreezeframeStoredInNvm=prestoredFreezeframeStoredInNvm,
            recoverableInSameOperationCycle=recoverableInSameOperationCycle,
        )

    @override
    def __rich_repr__(self):
        for item in super().__rich_repr__():
            yield item
        yield "clearEventAllowedBehavior", self.clearEventAllowedBehavior
        yield "confirmationThreshold", self.confirmationThreshold
        yield "eventClearAllowed", self.eventClearAllowed
        yield "eventKind", self.eventKind
        yield "prestorageFreezeFrame", self.prestorageFreezeFrame
        yield "prestoredFreezeframeStoredInNvm", self.prestoredFreezeframeStoredInNvm
        yield "recoverableInSameOperationCycle", self.recoverableInSameOperationCycle
