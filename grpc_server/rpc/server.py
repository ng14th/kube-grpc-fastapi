import asyncio
from typing import Any, Callable

import grpc
from loguru import logger


from logger.log import configure_logging

from rpc.generated.message_pb2_grpc import (
    add_CoreMessageServiceServicer_to_server,
)
from rpc.generated.user.user_pb2_grpc import (
    add_UserServiceServicer_to_server,
)
from rpc.servicers.webapp_message import CoreMessageServicer
from rpc.servicers.user import UserServiceServicer
from settings import settings


class CoreGRPCServer:
    def __init__(self) -> None:

        self.server = grpc.aio.server()
        self.listen_addr = f"{settings.grpc_server_host}:{settings.grpc_server_port}"
        self.server.add_insecure_port(self.listen_addr)

        configure_logging()

        logger.info(f"gRPC server configured on {self.listen_addr}")

    def init_services(
        self,
        func_add_servicer: Callable,
        servicer: Any,
    ) -> None:
        """
        Register servicers here. Each service maps to a generated
        add_<Name>Servicer_to_server() helper from the *_pb2_grpc module.
        """
        func_add_servicer(servicer, self.server)

    async def serve(self) -> None:
        await self.server.start()
        logger.info("gRPC server started. Waiting for requests...")
        await self.server.wait_for_termination()


async def main() -> None:

    grpc_server = CoreGRPCServer()

    grpc_server.init_services(
        add_CoreMessageServiceServicer_to_server,
        CoreMessageServicer(),
    )

    grpc_server.init_services(
        add_UserServiceServicer_to_server,
        UserServiceServicer(),
    )

    await grpc_server.serve()


if __name__ == "__main__":
    asyncio.run(main())