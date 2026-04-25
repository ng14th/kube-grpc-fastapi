from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class MessageSendRequest(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class MessageReply(_message.Message):
    __slots__ = ("message_reply",)
    MESSAGE_REPLY_FIELD_NUMBER: _ClassVar[int]
    message_reply: str
    def __init__(self, message_reply: _Optional[str] = ...) -> None: ...
