from fastapi import Request

from rpc.generated.message_pb2_grpc import CoreMessageServiceStub


def get_core_message_stub(
    request: Request,
) -> CoreMessageServiceStub:
    """Retrieve MessageService stub from application state."""
    return CoreMessageServiceStub(request.app.state.grpc_channel)