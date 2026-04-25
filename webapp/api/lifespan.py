from contextlib import asynccontextmanager
from typing import AsyncGenerator

import grpc
from fastapi import FastAPI
from loguru import logger

from settings import settings


def setup_grpc_client(app: FastAPI) -> None:  # pragma: no cover
    """
    Enables grpc client integration.

    :param app: current application.
    """
    # init grpc client
    grpc_server_target = f"{settings.grpc_server_host}:{settings.grpc_server_port}"
    channel = grpc.aio.insecure_channel(
        grpc_server_target,
        options=[
            ("grpc.lb_policy_name", "round_robin"),
            # keepalive
            ("grpc.keepalive_time_ms", 60000),  # 60s
            ("grpc.keepalive_timeout_ms", 20000),  # 20s
            ("grpc.keepalive_permit_without_calls", 0),  # not ping when idle
            # http2 tuning
            ("grpc.http2.max_pings_without_data", 2),
            ("grpc.http2.min_ping_interval_without_data_ms", 10000),
        ],
        # interceptors=aio_client_interceptors(),
    )
    app.state.grpc_channel = channel
    logger.info(f"gRPC Core client initialized: {grpc_server_target}")


async def stop_grpc_client(app: FastAPI) -> None:  # pragma: no cover
    """
    Disables grpc client integration.

    :param app: current application.
    """
    await app.state.grpc_channel.close()


@asynccontextmanager
async def lifespan_setup(
    app: FastAPI,
) -> AsyncGenerator[None, None]:  # pragma: no cover
    """
    Actions to run on application startup.

    This function uses fastAPI app to store data
    in the state, such as db_engine.

    :param app: the fastAPI application.
    :return: function that actually performs actions.
    """

    app.middleware_stack = None
    setup_grpc_client(app)
    app.middleware_stack = app.build_middleware_stack()

    yield
    await stop_grpc_client(app)