from pydantic import BaseModel
from google.protobuf.json_format import MessageToDict, ParseDict

def proto_to_dict(proto_msg) -> dict:
    """
    Convert protobuf message → REST JSON dict
    """
    raw_dict = MessageToDict(
        proto_msg,
        preserving_proto_field_name=True,
        use_integers_for_enums=True,
        always_print_fields_with_no_presence=True,
    )

    # check missing field
    for field in proto_msg.DESCRIPTOR.fields:
        if field.name not in raw_dict:
            raw_dict[field.name] = None
            
    return raw_dict


class MessageSendRequestSchema(BaseModel):
    message: str

class UserCreateRequestSchema(BaseModel):
    username: str
    email: str

class UserUpdateRequestSchema(BaseModel):
    id: str
    username: str
    email: str