# GitHub Copilot Instructions for Pak Exports LLM API

## Project Goal
This project is a FastAPI application that provides an API to query information about Pakistan's exports using a Large Language Model (LLM).

## Core Architecture: Layered Design

This project strictly follows the **Layered Architecture** pattern as detailed in the `README.md` file. Please adhere to this pattern when generating or modifying code.

The `README.md` is the source of truth for the architecture. While this architecture should be followed, it can be evolved if future requirements necessitate a change. If you propose a change that affects the architecture, you must also update the `README.md` file, including the Mermaid diagram if necessary.

### 1. Presentation Layer (`app/routers/`)
-   **Responsibility**: Handle incoming HTTP requests and outgoing responses. This is the only layer that should interact directly with FastAPI's request/response objects.
-   **Implementation**: All API endpoints must be defined in files within the `app/routers/` directory.
-   **Rules**:
    -   Routers **must not** contain business logic.
    -   They should receive data, validate it using schemas from `app/schemas/`, and then call the appropriate service from the Service Layer.
    -   Use FastAPI's **Dependency Injection** to get instances of services.

### 2. Service Layer (`app/services/`)
-   **Responsibility**: Contain all business logic and orchestrate the application's use cases.
-   **Implementation**: Business logic should be encapsulated in functions or classes within the `app/services/` directory.
-   **Rules**:
    -   Services are called by the Presentation Layer.
    -   They process data, perform calculations, and coordinate tasks by calling methods from the Data/Integration Layer (like the LLM client).
    -   They should be stateless if possible.

### 3. Data / Integration Layer (e.g., `app/services/llm_service.py`)
-   **Responsibility**: Communicate with external data sources, which in this case is the external LLM API.
-   **Implementation**: This logic should be isolated. For this project, it will likely be within `app/services/llm_service.py` or a dedicated `app/clients/` directory if it grows more complex.
-   **Rules**:
    -   This layer is responsible for making API calls, handling authentication with the external service, and parsing the direct response.

## Data Modeling (`app/schemas/`)
-   All data structures used for API requests and responses must be defined as Pydantic models in the `app/schemas/` directory.
-   These schemas act as **Data Transfer Objects (DTOs)** and are the primary way data is validated and structured between layers.

## Configuration (`app/core/config.py`)
-   All configuration, especially secrets like API keys or environment-specific settings, should be managed in `app/core/config.py` using Pydantic's `BaseSettings`. Do not hardcode configuration values in other files.

By following these instructions, we will maintain a clean, testable, and maintainable codebase.
