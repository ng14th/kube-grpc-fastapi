from loguru import logger
import logging
import traceback


from fastapi import FastAPI, Request, APIRouter, Depends
from fastapi.responses import JSONResponse


from logger.log import configure_logging
from settings import settings
from api.lifespan import lifespan_setup
from rpc.generated.user import user_pb2_grpc, user_pb2, create_user_pb2, update_user_pb2
from api.dependencies import get_user_service_stub
from api.schemas import UserCreateRequestSchema, UserUpdateRequestSchema, proto_to_dict


router = APIRouter(prefix="/user")
    
@router.post("/create", response_class=JSONResponse)
async def create_user(
    body: UserCreateRequestSchema,
    stub: user_pb2_grpc.UserServiceStub = Depends(
        get_user_service_stub
    ),
):
    logger.info(f"Sending create user request to gRPC server: {body.username}")
    
    request : user_pb2.UserResponse = await stub.CreateUser(
        create_user_pb2.CreateUserRequest(username=body.username, email=body.email)
    )
    
    logger.info(f"Received message created from gRPC server: {request.message_reply}")
    
    return proto_to_dict(request)

@router.post("/update", response_class=JSONResponse)
async def update_user(
    body: UserUpdateRequestSchema,
    stub: user_pb2_grpc.UserServiceStub = Depends(
        get_user_service_stub
    ),
):
    logger.info(f"Sending update user request to gRPC server: {body.username}")
    
    request : user_pb2.UserResponse = await stub.UpdateUser(
        update_user_pb2.UpdateUserRequest(id=body.id, username=body.username, email=body.email)
    )
    
    logger.info(f"Received message updated from gRPC server: {request.message_reply}")
    
    return proto_to_dict(request)