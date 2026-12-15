# FastAPI REST API

A REST API built with **FastAPI** that supports GET, POST, PUT and DELETE methods. It manages employee data and uses **Pydantic** for request and response validation. The project also includes a file that test how async operations works.

## Features

- Create, read, update and delete records (POST, GET, PUT, DELETE)
- Data validation with Pydantic models
- Async operation example
- Proper HTTP status codes and error handling
- Automatic interactive API documentation (Swagger UI and ReDoc)

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Asyncio

## Project Structure

```
├── main.py         # FastAPI app and API endpoints
├── model.py        # Pydantic model
├── async_operation.py   # Async operation example
└── README.md
```
