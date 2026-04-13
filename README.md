# 🚀 FastAPI Kubernetes ML Project

## 📌 Overview
This project demonstrates a production-style deployment of a FastAPI-based ML inference service on Kubernetes.

The application is containerized using Docker and deployed on Kubernetes with scalability, configuration management, and secure data handling.

## 🏗️ Architecture

Client → Ingress → Service → Deployment → Pods → FastAPI App  
                                 ↓  
                          ConfigMap (config)  
                          Secret (secure data)  
                          HPA (autoscaling)

## ⚙️ Features

- Kubernetes Deployment with multiple replicas
- Service exposure using NodePort
- ConfigMap for external configuration
- Secret for secure data handling
- Ingress for HTTP routing
- Horizontal Pod Autoscaler (HPA) for automatic scaling

## 🛠️ Tech Stack

- FastAPI
- Docker
- Kubernetes (Minikube)
- GitHub

## 📦 Kubernetes Components

| Component   | Purpose |
|------------|--------|
| Deployment | Manages pods and scaling |
| Service    | Exposes pods |
| ConfigMap  | Stores non-sensitive config |
| Secret     | Stores sensitive data |
| Ingress    | Routes HTTP traffic |
| HPA        | Auto scales pods |


## 🚀 Deployment Steps

```bash
kubectl apply -f configmap.yaml
kubectl apply -f secret.yaml
kubectl apply -f deployment.yaml
kubectl apply -f ingress.yaml
kubectl apply -f hpa.yaml
