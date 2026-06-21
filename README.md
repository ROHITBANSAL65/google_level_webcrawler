# Distributed Async Web Crawler

A scalable distributed web crawler built using FastAPI, PostgreSQL, Redis, Docker and asynchronous Python workflows. The system is designed to efficiently crawl and process large volumes of URLs using concurrent task queues and non-blocking I/O operations.

---

## Overview

This project demonstrates distributed systems concepts including:

- Asynchronous crawling
- Concurrent task execution
- Queue-based workload distribution
- Parallel URL processing
- Duplicate URL filtering
- Scalable backend architecture

The crawler extracts structured web content, processes links asynchronously and exposes REST APIs for crawl management and monitoring.

---

## Features

- Distributed asynchronous crawling
- Concurrent URL processing
- Async worker-based architecture
- Duplicate URL detection and filtering
- AI-ready content summarization pipeline
- FastAPI REST API backend
- PostgreSQL persistence layer
- Redis queue management
- Dockerized deployment
- Retry handling and fault tolerance
- Modular scalable architecture

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core backend development |
| FastAPI | REST API framework |
| AsyncIO | Concurrent asynchronous workflows |
| HTTPX | Async HTTP requests |
| BeautifulSoup | HTML parsing |
| PostgreSQL | Persistent storage |
| Redis | Task queue management |
| Docker | Containerized deployment |

---

## System Architecture

```text
Client Request
      ↓
 FastAPI API Layer
      ↓
 Redis Task Queue
      ↓
 Async Worker Pool
      ↓
 Concurrent URL Crawling
      ↓
 Content Extraction & Summarization
      ↓
 PostgreSQL Storage
```

---

## Project Structure

```text
distributed-webcrawler/
│
├── app/
│   ├── main.py
│   ├── crawler.py
│   ├── queue_manager.py
│   ├── database.py
│   ├── summarizer.py
│   └── models.py
│
├── screenshots/
│
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd distributed-webcrawler
```

---

### Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

### Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

Server runs at:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Start Crawl

```http
POST /crawl
```

#### Request Body

```json
{
  "url": "https://example.com"
}
```

---

### Example Response

```json
{
  "status": "success",
  "pages_processed": 1,
  "data": [
    {
      "url": "https://example.com",
      "summary": "Example Domain...",
      "links": [
        "https://iana.org/domains/example"
      ]
    }
  ]
}
```

---

## Screenshots

### Swagger API Interface

![Swagger API](screenshots/swagger_api.png)

---

### Crawl API Response

![API Response](screenshots/crawl_request.png)

---

## Scalability Features

- Queue-driven distributed crawling
- Non-blocking asynchronous requests
- Concurrent worker execution
- Modular microservice-friendly architecture
- Efficient duplicate URL filtering
- Fault-tolerant retry workflows

---

## Distributed Systems Concepts Implemented

- Concurrent task queues
- Async worker orchestration
- Parallel processing
- Distributed crawling pipelines
- Rate limiting strategies
- Backend scalability patterns

---

## Future Improvements

- Kafka-based distributed queues
- Kubernetes deployment
- Real-time monitoring dashboard
- NLP semantic clustering
- Multi-node distributed crawling
- Advanced scheduling algorithms

---

## Resume Highlights

- Built distributed web crawler using asynchronous workers and concurrent task queues
- Implemented scalable async crawling pipeline processing large URL batches efficiently
- Developed modular backend architecture using FastAPI, PostgreSQL and Redis
- Applied distributed systems and concurrency concepts for scalable web processing

---

## Author

Rohit Bansal

GitHub:
https://github.com/ROHITBANSAL65

LinkedIn:
https://www.linkedin.com/in/rohit-bansal-1b2457286

```