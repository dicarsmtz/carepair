# 🚗 Car Repair Management App

A full-stack web application to manage vehicle repair estimates.

Built with:
- FastAPI + SQLAlchemy + Alembic + PostgreSQL
- React + Vite
- Docker Compose

---

## ⚡ How to Run Everything From Zero

```bash
# 1. Clone the repository
git clone https://github.com/dicarsmtz/carepair.git
cd carepair

# 2. Copy environment variables file
cp carepairapi/.env.example carepairapi/.env

# 3. Build and start the whole stack (backend, frontend, postgres)
docker compose up --build

# Wait for logs showing "Application startup complete"

# 5. Apply database migrations
docker compose exec backend uv run alembic upgrade head

# 6. Open your browser:
# Frontend: http://localhost:5173
# Backend:  http://localhost:8000
# Docs:     http://localhost:8000/docs

## AWS Deployment Architecture

### Infrastructure Overview
- **Backend (FastAPI)**: Deploy as containerized service on **ECS Fargate** with Application Load Balancer for auto-scaling and high availability
- **Database**: **RDS PostgreSQL** (Multi-AZ for production) with automated backups and read replicas for performance
- **Frontend (React)**: Build static assets and host on **S3**, served globally via **CloudFront CDN** with HTTPS
- **Secrets Management**: Store database credentials and API keys in **AWS Secrets Manager**, accessed by ECS tasks via IAM roles
- **IAM Roles**: Configure least-privilege policies - ECS task role for Secrets Manager/RDS access, CloudFront OAI for S3 bucket access
- **CI/CD Pipeline**:
  - **GitHub Actions** or **AWS CodePipeline** triggers on push to main
  - Backend: Build Docker image → Push to **ECR** → Update ECS service
  - Frontend: Build React app → Sync to S3 → Invalidate CloudFront cache
- **Networking**: VPC with private subnets for RDS/ECS, public subnets for ALB, security groups restricting database access to backend only
- **Monitoring**: CloudWatch for logs/metrics, ALB health checks, RDS performance insights

### Alternative Serverless Option
Replace ECS with **AWS Lambda + API Gateway** for lower cost at smaller scale (cold starts may impact performance for frequent requests)