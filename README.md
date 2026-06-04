# 🚀 AI-Powered ATS Resume Analyzer

An end-to-end AI-powered Resume Analyzer built using Python, FastAPI, React, Celery, Redis, Docker, and OpenRouter.

The application allows users to upload a resume in PDF format and receive an AI-generated ATS (Applicant Tracking System) evaluation including compatibility score, strengths, weaknesses, missing skills, and improvement recommendations.

The project was designed with a strong focus on:

* Cloud-native architecture
* DevOps best practices
* Asynchronous processing
* Cost optimization
* Containerization
* CI/CD automation
* Kubernetes readiness

---

# 📌 Project Objective

The goal of this project is to simulate a production-grade AI application while minimizing infrastructure costs.

Instead of relying on paid cloud services, the project uses:

* Floci (AWS Local Emulator) instead of AWS S3
* OpenRouter free-tier models instead of paid OpenAI models
* Docker Compose for local orchestration
* Minikube (planned) for local Kubernetes deployment

This enables developers to learn and demonstrate modern cloud and DevOps concepts without incurring cloud expenses.

---

# 🏗️ Architecture Overview

```text
┌─────────────────────┐
│        USER         │
└──────────┬──────────┘
           │ Upload PDF
           ▼
┌─────────────────────┐
│   React Frontend    │
│    React + Vite     │
└──────────┬──────────┘
           │ POST /upload-resume
           ▼
┌─────────────────────┐
│   FastAPI Backend   │
└──────────┬──────────┘
           │
           │ Upload PDF
           ▼
┌─────────────────────┐
│      Floci S3       │
│ Resume Storage      │
└──────────┬──────────┘
           ▲
           │ Store file path/key
           │
┌──────────┴──────────┐
│   FastAPI Backend   │
└──────────┬──────────┘
           │
           │ Create Celery Task
           │
           │ {
           │   task_id,
           │   s3_key
           │ }
           ▼
┌─────────────────────┐
│        Redis        │
│   Message Queue     │
└──────────┬──────────┘
           │
           │ Task Available
           ▼
┌─────────────────────┐
│    Celery Worker    │
└──────────┬──────────┘
           │
           │ Download PDF
           ▼
┌─────────────────────┐
│      Floci S3       │
│ Resume Storage      │
└──────────┬──────────┘
           │
           │ Resume Content
           ▼
┌─────────────────────┐
│   PDF Extraction    │
│   & Prompt Builder  │
└──────────┬──────────┘
           │
           │ AI Request
           ▼
┌─────────────────────┐
│    OpenRouter AI    │
│   Free LLM Model    │
└──────────┬──────────┘
           │
           │ ATS Analysis
           ▼
┌─────────────────────┐
│        Redis        │
│ Task Result Store   │
└──────────┬──────────┘
           ▲
           │ GET /analysis/{task_id}
           │
┌──────────┴──────────┐
│   FastAPI Backend   │
└──────────┬──────────┘
           ▲
           │ Poll Every Few Seconds
           │
┌──────────┴──────────┐
│   React Frontend    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ ATS Score & Report  │
│ Displayed to User   │
└─────────────────────┘
```

---

# ⚙️ Technology Stack

## Frontend

* React
* Vite
* Axios

## Backend

* Python 3.12
* FastAPI
* Uvicorn

## Asynchronous Processing

* Celery
* Redis

## AI Integration

* OpenRouter
* OpenAI SDK

## Storage

* Floci AWS Emulator
* S3-Compatible Bucket Storage

## Containerization

* Docker
* Docker Compose

## CI/CD

* GitHub Actions
* Black
* Flake8
* Pytest
* ESLint

## Kubernetes (In Progress)

* Minikube
* Kubernetes Deployments
* Kubernetes Services

---

# 🔄 Application Workflow

## 1. Resume Upload

A user uploads a PDF resume through the React frontend.

The frontend sends the file to the FastAPI backend.

---

## 2. Resume Storage

The backend stores the uploaded PDF in an S3-compatible bucket.

Instead of using AWS S3 directly, Floci is used as a local AWS emulator.

Benefits:

* No AWS account required
* No storage cost
* Same S3 APIs

---

## 3. Task Submission

Resume analysis requires:

* PDF parsing
* AI prompt generation
* Network calls to LLM

These operations can take several seconds.

To keep the API responsive, FastAPI creates a background task and pushes it to Redis.

---

## 4. Redis Message Queue

Redis acts as the message broker between FastAPI and Celery.

Responsibilities:

* Receive tasks
* Queue tasks
* Deliver tasks to workers

This decouples API requests from long-running processing.

---

## 5. Celery Worker Processing

Celery workers continuously monitor Redis.

When a task arrives:

1. Download PDF from storage
2. Extract text
3. Generate ATS evaluation prompt
4. Send prompt to OpenRouter
5. Receive AI response
6. Return structured analysis

---

## 6. AI Analysis

The AI model evaluates:

* ATS Compatibility
* Technical Skills
* Experience Level
* Missing Keywords
* Improvement Opportunities

The model returns structured JSON that is rendered directly in the UI.

---

## 7. Result Display

The frontend polls the backend until the task is completed.

The user receives:

* ATS Score
* Experience Level
* Summary
* Strengths
* Missing Skills
* Recommendations

---

## 8. To Brief

When a user uploads a resume, FastAPI first stores the PDF in an S3-compatible storage called Floci. Instead of sending the entire PDF through Redis, FastAPI creates a Celery task and only passes metadata such as the file name or storage location. Redis acts as the message broker and stores these tasks in a queue. Celery workers continuously monitor the queue and pick up tasks independently. The worker downloads the resume from storage, extracts the text, sends it to OpenRouter for AI analysis, and stores the result against the task ID. The frontend receives the task ID immediately and periodically polls the backend for completion. This asynchronous architecture ensures that multiple users can upload resumes simultaneously without waiting for each other's processing to complete, and additional Celery workers can be added later to scale the system horizontally.

# 🚀 Why Celery and Redis?

Without Celery:

```text
User Uploads Resume
        ↓
FastAPI waits
        ↓
PDF Extraction
        ↓
AI Analysis
        ↓
Return Result
```

Problems:

* Slow responses
* Request timeouts
* Poor scalability

---

With Redis and Celery:

```text
User Uploads Resume
        ↓
FastAPI Creates Task
        ↓
Redis Queue
        ↓
Immediate Response

Celery Processes In Background
        ↓
AI Analysis
        ↓
Result Available
```

Benefits:

* Faster API responses
* Background processing
* Horizontal scaling
* Better user experience

Example:

If User A uploads a resume and User B uploads another resume at the same time, User B does not have to wait for User A's analysis to finish.

Both requests are placed in Redis and processed independently by Celery workers.

Additional workers can be added later to increase throughput.

---

# 💰 Cost Optimization Strategy

The project intentionally avoids paid infrastructure.

| Paid Service         | Replacement              |
| -------------------- | ------------------------ |
| AWS S3               | Floci                    |
| OpenAI API           | OpenRouter Free Models   |
| EKS                  | Minikube                 |
| Cloud Infrastructure | Local Docker Environment |

Result:

Near-zero infrastructure cost.

---

# 📂 Project Structure

```text
devops-resume-analyzer/

├── app/
│   ├── services/
│   ├── workers/
│   ├── routes/
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── tests/
│
├── k8s/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openrouter_api_key
```

Example:

```env
OPENAI_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxx
```

You can obtain a free API key from OpenRouter.

---

# 🐳 Running with Docker Compose

## Step 1

Clone repository

```bash
git clone <repository-url>

cd devops-resume-analyzer
```

---

## Step 2

Create `.env`

```env
OPENAI_API_KEY=your_openrouter_api_key
```

---

## Step 3

Build containers

```bash
docker compose build
```

---

## Step 4

Start application

```bash
docker compose up -d
```

---

## Step 5

Verify containers

```bash
docker ps
```

Expected services:

* resume-api
* resume-worker
* resume-frontend
* redis
* floci

---

## Step 6

Open application

```text
http://localhost:5173
```

Upload a PDF resume and wait for the analysis.

---

# 🧪 Running Tests

## Backend Tests

```bash
pytest
```

---

## Code Formatting Check

```bash
black --check .
```

---

## Python Linting

```bash
flake8 app tests
```

---

## Frontend Linting

```bash
cd frontend

npm install

npm run lint
```

---

# 🔄 CI/CD Pipeline

GitHub Actions automatically runs on every push.

Pipeline stages:

## Backend

* Install dependencies
* Black validation
* Flake8 validation
* Pytest execution

## Frontend

* Install dependencies
* ESLint validation
* Production build validation

## Docker

* Backend image build
* Frontend image build

This ensures only validated code reaches deployment environments.

---

# ☸️ Kubernetes Roadmap

Current Status:

🚧 In Progress

Planned deployment includes:

* Namespace
* Deployments
* Services
* ConfigMaps
* Secrets
* Ingress

Local cluster:

```bash
minikube start
```

Goal: 

Deploy the complete application stack into Kubernetes while continuing to use free local infrastructure.

---

# 🎯 Key Learning Outcomes

This project demonstrates hands-on experience with:

* Python Development
* FastAPI
* React
* Redis
* Celery
* Docker
* Docker Compose
* GitHub Actions
* OpenRouter AI Integration
* AWS S3 Concepts
* Local Cloud Emulation
* Kubernetes Fundamentals
* DevOps Automation
* Cloud Cost Optimization

---

# References
- https://docs.celeryq.dev/en/main/getting-started/introduction.html
- https://floci.io/aws/
- https://redis.io/glossary/redis-queue/
- https://docs.docker.com/compose/
- https://minikube.sigs.k8s.io/docs/

# 📜 License

This project is intended for learning, experimentation, and demonstration purposes.
