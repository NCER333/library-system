
# Library Management System - UML Diagrams

## 1. System Architecture

```mermaid
flowchart TD
    Client["Client / Swagger UI"]
    API["FastAPI Application"]

    subgraph Routers
        Auth["Authentication Router"]
        Books["Books Router"]
    end

    subgraph Services
        AuthService["Authentication Service"]
    end

    subgraph Repositories
        UserRepo["User Repository"]
        BookRepo["Book Repository"]
    end

    subgraph DataLayer
        Models["SQLAlchemy Models"]
        DB[("Database")]
    end

    Client --> API
    API --> Auth
    API --> Books

    Auth --> AuthService
    Auth --> UserRepo
    Books --> AuthService
    Books --> BookRepo

    UserRepo --> Models
    BookRepo --> Models
    Models --> DB
```

## 2. Class Diagram

```mermaid
classDiagram
    class User {
        +int id
        +str name
        +str email
        +str password_hash
        +str role
    }

    class Book {
        +int id
        +str title
        +str author
        +str isbn
        +int publication_year
    }

    class Loan {
        +int id
        +int user_id
        +int book_id
        +date borrow_date
        +date due_date
        +date return_date
    }

    class UserCreate {
        +str name
        +EmailStr email
        +str password
        +str role
    }

    class UserLogin {
        +EmailStr email
        +str password
    }

    class UserResponse {
        +int id
        +str name
        +EmailStr email
        +str role
    }

    class Token {
        +str access_token
        +str token_type
    }

    class BookCreate {
        +str title
        +str author
        +str isbn
        +int publication_year
    }

    class BookResponse {
        +int id
        +str title
        +str author
        +str isbn
        +int publication_year
    }

    User "1" --> "0..*" Loan : has
    Book "1" --> "0..*" Loan : appears in

    UserCreate ..> User : creates
    UserLogin ..> User : authenticates
    UserResponse ..> User : represents
    Token ..> User : authentication result

    BookCreate ..> Book : creates
    BookResponse ..> Book : represents
```

## 3. Main Components

| Component | Responsibility |
|---|---|
| Routers | Handle HTTP requests |
| Services | Authentication and business logic |
| Repositories | Database queries and persistence |
| Models | Define database entities |
| Schemas | Validate request and response data |
| Alembic | Manage database migrations |
| Tests | Verify application behavior |
| GitHub Actions | Run automated quality checks |
