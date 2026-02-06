# Pakistan Exports LLM API

This project provides a FastAPI-based API to query information about Pakistan's exports using a Large Language Model (LLM).

## Architecture

The application follows a **Layered Architecture** pattern. This design separates concerns, making the application more modular, scalable, and easier to maintain and test.

The architecture is divided into three main layers:

1.  **Presentation Layer (Routers)**: This is the entry point of the application. It's responsible for handling HTTP requests, validating incoming data using Pydantic models, and sending back formatted HTTP responses. It does not contain any business logic.
    - _Components_: FastAPI `APIRouter` instances located in the `app/routers/` directory.

2.  **Service Layer (Business Logic)**: This is the core of the application. It contains the actual business logic. Services are called by the presentation layer to perform tasks. For example, a service would process a user's query, interact with the LLM, and format the result.
    - _Components_: Python classes/functions in the `app/services/` directory.

3.  **Data / Integration Layer**: This layer is responsible for communication with external data sources or services. In this project, it includes the client that interacts with the external LLM API.
    - _Components_: The `llm_service.py` will contain the logic to call the third-party LLM API.

### Architectural Diagram

The following diagram illustrates the flow of a request through the system:

```mermaid
graph TD
    subgraph "Client"
        A[User / Client Application]
    end

    subgraph "Pak Export LLM API"
        subgraph "Presentation Layer (FastAPI Routers)"
            B[Router: /exports/query]
        end

        subgraph "Service Layer (Business Logic)"
            C[ExportService]
        end

        subgraph "Data/Integration Layer"
            D[LLM Service Client]
        end
    end

    subgraph "External Services"
        E[External LLM API]
    end

    A -- HTTP Request --> B
    B -- Calls --> C
    C -- Uses --> D
    D -- API Call --> E
    E -- API Response --> D
    D -- Returns Data --> C
    C -- Returns Result --> B
    B -- HTTP Response --> A
```

### Key Principles

- **Separation of Concerns (SoC)**: Each layer has a distinct responsibility.
- **Dependency Injection**: FastAPI's dependency injection is used to provide services to the router layer, promoting loose coupling and testability.
- **Data Transfer Objects (DTOs)**: Pydantic models (`schemas`) are used to define the structure of data that is passed between layers.

## Setup and Installation

1.  **Clone the repository:**

    ```bash
    git clone <your-repo-url>
    cd pak-export-llm-api
    ```

2.  **Create a virtual environment and activate it:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

To run the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`, and the interactive OpenAPI documentation can be accessed at `http://127.0.0.1:8000/docs`.
