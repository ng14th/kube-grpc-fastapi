# gRPC Backend Server

This is the backend gRPC server that handles core logic and user-related services.

## 🚀 Getting Started

### Prerequisites

- **Python 3.12+**
- **uv** (See root [README.md](../README.md) for installation instructions)

### Setup

Install dependencies and create a virtual environment:

```bash
uv sync
```

### Run the Server

Start the gRPC server locally:

```bash
uv run python -m rpc.server
```

By default, the server listens on port `50000`.

## 🛠️ Development

### Proto Generation

If you modify the `.proto` files in `rpc/proto/`, you need to regenerate the Python gRPC code:

```bash
make proto-gen
```

This command uses `grpc_tools.protoc` to generate files in `rpc/generated/` and automatically fixes relative imports.

### Configuration

Configuration is managed via `pydantic-settings` in `settings/`. You can override defaults using environment variables.

- `GRPC_SERVER_HOST`: Host to bind (default: `[::]`)
- `GRPC_SERVER_PORT`: Port to bind (default: `50000`)
