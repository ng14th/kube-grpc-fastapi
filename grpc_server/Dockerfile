FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Install dependencies first (better caching)
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-dev

# Copy application code
COPY . .

# Set environment variables
ENV GRPC_SERVER_HOST=0.0.0.0
ENV GRPC_SERVER_PORT=50000

# Expose the port
EXPOSE 50000

# Run the application
CMD ["uv", "run", "python", "-m", "rpc.server"]
