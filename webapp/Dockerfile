FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Install dependencies first (better caching)
# Copying only the files needed for uv sync
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-dev

# Copy application code
COPY . .

# Set environment variables
# Set defaults that are suitable for containerized environment
ENV HOST=0.0.0.0
ENV PORT=8888
ENV GRPC_SERVER_HOST=grpc-service
ENV GRPC_SERVER_PORT=50000

# Expose the port
EXPOSE 8888

# Run the application
# We use 'uv run' which automatically uses the virtual environment created by 'uv sync'
CMD ["uv", "run", "python", "-m", "api.main"]
