import json
import traceback

import grpc
from loguru import logger

from rpc.generated import message_pb2, message_pb2_grpc


class CoreMessageServicer(
    message_pb2_grpc.CoreMessageServiceServicer
):
    """
    gRPC CorePriceCalculationServicer server-side handler.
    """

    async def CoreMessage(
        self,
        request: message_pb2.MessageSendRequest,
        context: grpc.aio.ServicerContext,  
    ) -> message_pb2.MessageReply:
        """Get price fee from VNP service."""
        logger.info(f"Handle CoreMessage with request: {request}")
        return message_pb2.MessageReply(
            message_reply=f"Replied to {request.message} from grpc server",
        )