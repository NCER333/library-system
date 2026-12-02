from fastapi import FastAPI

app = FastAPI(
    title="Library Management System",
    description="API for managing books and library loans",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Library Management System API"}