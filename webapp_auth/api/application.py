from loguru import logger
import logging
import traceback


from fastapi import FastAPI, Request, Depends
from fastapi.responses import JSONResponse


from logger.log import configure_logging
from settings import settings
from api.lifespan import lifespan_setup
from rpc.generated import message_pb2_grpc, message_pb2
from api.dependencies import get_core_message_stub
from api.schemas import MessageSendRequestSchema, proto_to_dict


def get_app() -> FastAPI:
    """
    Get FastAPI application.

    This is the main constructor of an application.

    :return: application.
    """
    configure_logging()

    # init app
    app = FastAPI(
        title="webapp",
        lifespan=lifespan_setup,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
    )

    # Add exception handler for generic exceptions.
    @app.exception_handler(Exception)
    async def generic_exception_handler(
        request: Request,
        exception: Exception,
    ):
        request.state.traceback = traceback.format_exc()
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "Internal server error",
                "error": str(exception),
            },
        )

    @app.get("/")
    async def root():
        return {"message": "Webapp Auth is running"}
    
    @app.get("/health")
    async def health():
        return {"status": "ok"}
    
    @app.post("/send-message", response_class=JSONResponse)
    async def send_message(
        body: MessageSendRequestSchema,
        stub: message_pb2_grpc.CoreMessageServiceStub = Depends(
            get_core_message_stub
        ),
    ):
        logger.info(f"Sending message to gRPC server: {body.message}")
        
        body.message = body.message + " from webapp auth"
        request : message_pb2.MessageReply = await stub.CoreMessage(
            message_pb2.MessageSendRequest(message=body.message)
        )
        
        logger.info(f"Received message from gRPC server: {request.message_reply}")
        
        return proto_to_dict(request)

    return app