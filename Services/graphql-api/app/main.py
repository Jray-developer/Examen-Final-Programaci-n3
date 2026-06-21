from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from app.routers.libro_schema import schema

app = FastAPI(
    title="Microservicio de Catálogo de Libros (GraphQL)",
    description="API GraphQL usando Strawberry para consultas personalizadas",
    version="1.0.0"
)

graphql_router = GraphQLRouter(schema)

app.include_router(graphql_router, prefix="/graphql")