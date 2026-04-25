# Deploy Kube - Microservices with FastAPI & gRPC

This project is a microservices-based application designed for Kubernetes deployment. It consists of a gRPC backend server and two FastAPI web applications (a main web app and an auth service).

## 📂 Project Structure

```text
deploy_kube/
├── deploy/            # Kubernetes deployment manifests (YAML)
├── grpc_server/       # gRPC Backend Service (Python)
├── webapp/            # Main Web Application (FastAPI + gRPC Client)
├── webapp_auth/       # Authentication Service (FastAPI + gRPC Client)
└── README.md          # Root documentation
```

## 🛠️ Prerequisites

- **Python 3.12+**
- **uv**: An extremely fast Python package and project manager.
- **Docker**: For containerization.
- **Kubernetes**: For orchestration (Local: Minikube/Kind, or Cloud).
- **kubectl** & **helm**: For managing K8s resources.

## 🚀 Getting Started

### 1. Install `uv`

`uv` is used for dependency management and virtual environment handling.

**On macOS and Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**On Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Using pip:**
```bash
pip install uv
```

### 2. Initialize the Project

Clone the repository and initialize the environments for each service.

```bash
# Clone the repository
git clone <repository-url>
cd deploy_kube

# Initialize services
cd grpc_server && uv sync && cd ..
cd webapp && uv sync && cd ..
cd webapp_auth && uv sync && cd ..
```

### 3. Development Setup

Each service uses `uv` to manage its own virtual environment. You can run services locally using:

```bash
# In grpc_server/
uv run python -m rpc.server

# In webapp/
uv run python -m api.main

# In webapp_auth/
uv run python -m api.main
```

## ☸️ Kubernetes Deployment

For detailed instructions on deploying to a Kubernetes cluster, please refer to the [Deployment Guide](deploy/README.md).
