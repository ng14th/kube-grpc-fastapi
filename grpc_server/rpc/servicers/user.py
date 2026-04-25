import json
import traceback

import grpc
from loguru import logger

from rpc.generated.user import create_user_pb2, update_user_pb2, user_pb2, user_pb2_grpc


class UserServiceServicer(
    user_pb2_grpc.UserServiceServicer
):
    """
    gRPC CorePriceCalculationServicer server-side handler.
    """

    async def CreateUser(
        self,
        request: create_user_pb2.CreateUserRequest,
        context: grpc.aio.ServicerContext,  
    ) -> user_pb2.UserResponse:
        """Create user.""" 
        logger.info(f"Handle CreateUser with request: {request}")
        return user_pb2.UserResponse(
            message_reply=f"Created user {request.username} with email {request.email} from grpc server",
        )

    async def UpdateUser(
        self,
        request: update_user_pb2.UpdateUserRequest,
        context: grpc.aio.ServicerContext,  
    ) -> user_pb2.UserResponse:
        """Update user."""
        logger.info(f"Handle UpdateUser with request: {request}")
        return user_pb2.UserResponse(
            message_reply=f"Updated user {request.username} with email {request.email} from grpc server",
        )
        