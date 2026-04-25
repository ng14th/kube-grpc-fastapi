# 🚀 Kubernetes Deployment Guide (API + gRPC + Traefik)

This guide provides instructions for building, pushing, and deploying the microservices to a Kubernetes cluster using Traefik as the Ingress Controller.

---

## 🧠 Architecture

```text
Client (localhost)
   ↓
Traefik (Ingress Controller)
   ↓
Ingress (/app, /auth)
   ↓
Service
   ↓
Pod (API / gRPC)
```

---

## 📦 1. Build & Push Docker Images

Before deploying to Kubernetes, you need to build and push the images for each service.

### 🔧 Build images

```bash
# Build webapp
docker build -t <username>/webapp-image:<tag> ./webapp

# Build webauth
docker build -t <username>/webauth-image:<tag> ./webapp_auth

# Build grpc-server
docker build -t <username>/grpc-server-image:<tag> ./grpc_server
```

### ☁️ Push to Docker Hub

```bash
docker push <username>/webapp-image:<tag>
docker push <username>/webauth-image:<tag>
docker push <username>/grpc-server-image:<tag>
```

---

## ☸️ 2. Kubernetes Cluster Setup

Ensure your cluster is running and `kubectl` is configured.

### 🔍 Check nodes

```bash
kubectl get nodes
```

---

## 🚦 3. Install Traefik Ingress Controller

We use Helm to install Traefik.

```bash
helm repo add traefik https://traefik.github.io/charts
helm repo update

helm install traefik traefik/traefik \
  --set installCRDs=true \
  --set service.type=LoadBalancer
```

### 🔍 Verify Installation

```bash
kubectl get pods
kubectl get svc
```

---

## 📦 4. Deployment Configuration

The deployment manifests are located in this directory. Make sure to update the `image` field in the deployment YAML files with your actual image tags.

### 🧾 Examples

**webauth-deployment.yaml**
- Replicas: 2
- Port: 8001

**webapp-deployment.yaml**
- Replicas: 2
- Port: 8888 (or as configured in your app)

---

## 🌐 5. Services

Services expose the pods internally within the cluster.

- `webauth-service`: ClusterIP, port 8001
- `webapp-service`: ClusterIP, port 8888

---

## 🔧 6. Middleware

The `strip-prefix` middleware is used to remove the `/app` and `/auth` prefixes before the request reaches the backend services.

```bash
kubectl apply -f middleware.yaml
```

---

## 🌍 7. Ingress

Ingress routes external traffic (localhost) to the appropriate services based on the path.

- `/app` -> `webapp-service`
- `/auth` -> `webauth-service`

```bash
kubectl apply -f ingress.yaml
```

---

## 🚀 8. Apply All Manifests

```bash
kubectl apply -f .
```

---

## 🔍 9. Monitoring & Verification

### Check Resources

```bash
kubectl get pods
kubectl get svc
kubectl get ingress
kubectl get middleware
```

### Check Logs

```bash
# Traefik logs
kubectl logs -l app.kubernetes.io/name=traefik

# Application logs
kubectl logs <pod-name>
```

---

## 🧪 10. Testing the Deployment

Once everything is running, you can access the services via:

- Main App: `http://localhost/app`
- Auth App: `http://localhost/auth`

---

## ⚠️ Troubleshooting

### Middleware issues
```bash
kubectl get middleware -A
```

### Pod Failures
```bash
kubectl describe pod <pod-name>
kubectl logs <pod-name>
```

### Service/Endpoint Issues
```bash
kubectl get endpoints
```

### Restarting Deployments
```bash
kubectl rollout restart deployment webapp
kubectl rollout restart deployment webauth
```
