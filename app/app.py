from collections import defaultdict
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import RedirectResponse
from starlette import status
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse
from starlette.staticfiles import StaticFiles

from app.handler.http_handler import CustomHttpException, custom_exception
from app.routes import (
    auth_route,
    chat_route,
    group_category_route,
    user_route,
)

load_dotenv()

@asynccontextmanager
async def lifespan(_):
    print("Application startup")
    yield
    print("Application shutdown")

app = FastAPI(
    swagger_ui_parameters={"persistAuthorization": True},
    lifespan=lifespan
)

app.add_exception_handler(CustomHttpException, custom_exception)


app.mount('/uploads', StaticFiles(directory='uploads'), 'uploads')

@app.exception_handler(RequestValidationError)
async def custom_form_validation_error(_, exc):
    reformatted_message = defaultdict(list)
    for pydantic_error in exc.errors():
        loc, msg = pydantic_error["loc"], pydantic_error["msg"]
        filtered_loc = loc[1:] if loc[0] in ("body", "query", "path") else loc
        field_string = ".".join(filtered_loc)
        reformatted_message[field_string].append(msg)

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=jsonable_encoder(
            {"meta": {
                "code": status.HTTP_422_UNPROCESSABLE_ENTITY,
                "message": "Validation error",
                "error": True
            }, "data": reformatted_message}
        ),
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["*"]
)

@app.get('/', response_class=RedirectResponse, include_in_schema=False)
async def docs():
    return RedirectResponse(url='/docs')

app.include_router(auth_route.router, prefix="", tags=["Authentication"])
app.include_router(user_route.router, prefix="", tags=["User"])
app.include_router(group_category_route.router, prefix="", tags=["Group Category"])
app.include_router(chat_route.router, prefix="", tags=["Chat"])
