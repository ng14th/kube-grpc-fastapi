# Authentication Service (FastAPI)

This is the authentication service built with FastAPI. It handles auth-related logic and communicates with the gRPC backend server.

## 🚀 Getting Started

### Prerequisites

- **Python 3.12+**
- **uv** (See root [README.md](../README.md) for installation instructions)
- **gRPC Server** (Ensure the `grpc_server` is running)

### Setup

Install dependencies and create a virtual environment:

```bash
uv sync
```

### Run the Application

You can run the application in development mode:

```bash
uv run python -m api.main
```

Or using Gunicorn for production-like behavior:

```bash
uv run gunicorn -c api/gunicorn_runner.py api.main:app
```

By default, the application runs on port `8000`.

## 🛠️ Development

### gRPC Client

The service uses generated gRPC stubs to communicate with the `grpc_server`. If the proto files change, regenerate them using:

```bash
make proto-gen
```

### Configuration

Configuration is managed via `pydantic-settings` in `settings/`.

- `PORT`: Web application port (default: `8000`)
- `GRPC_SERVER_HOST`: Host of the gRPC server (default: `localhost`)
- `GRPC_SERVER_PORT`: Port of the gRPC server (default: `50000`)
