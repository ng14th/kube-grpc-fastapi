from fastapi import Request

from rpc.generated.message_pb2_grpc import CoreMessageServiceStub
from rpc.generated.user.user_pb2_grpc import UserServiceStub


def get_core_message_stub(
    request: Request,
) -> CoreMessageServiceStub:
    """Retrieve MessageService stub from application state."""
    return CoreMessageServiceStub(request.app.state.grpc_channel)

def get_user_service_stub(
    request: Request,
) -> UserServiceStub:
    """Retrieve UserService stub from application state."""
    return UserServiceStub(request.app.state.grpc_channel)