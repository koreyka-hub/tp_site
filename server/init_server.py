import random
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from db.engine import init_db
from db.users_crud import (
    create_user,
    delete_user,
    get_all_users,
    get_user_by_username,
    update_user,
)
from server.deps import SessionDep

BASE_DIR = Path(__file__).parent.parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")


async def lifespan(app):
    # Что должно произойти при запуске приложения
    await init_db()
    yield
    # Что должно произойти при остановке приложения


def init_server() -> FastAPI:
    app = FastAPI(lifespan=lifespan)
    app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

    @app.get("/")
    async def evolution(request: Request, session: SessionDep):
        users = await get_all_users(session)
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"active_page": "evolution", "users": users},
        )

    @app.get("/api/kek")
    async def get_random_phrase():
        phrases = [
            "Кек",
            "Сегодня отличный день",
            "Какабака",
        ]
        return {"phrase": random.choice(phrases)}

    @app.post("/api/cheburek")
    async def create_cheburek(session: SessionDep):
        while True:
            number = random.randint(100_000, 999_999)
            username = f"чебурек{number}"
            if await get_user_by_username(session, username) is None:
                break

        await create_user(session, {
            "username": username,
            "password": "",
            "status": "user",
        })
        return {"name": username}

    @app.get("/api/lol")
    async def get_names():
        return [
            {"name": "Артем"},
            {"name": "Кирилл"},
            {"name": "Аристотель"},
        ]

    @app.post("/users")
    async def add_user(
        session: SessionDep,
        username: str = Form(...),
        password: str = Form(...),
        status: str = Form("user"),
    ):
        await create_user(session, {
            "username": username,
            "password": password,
            "status": status,
        })
        return RedirectResponse("/", status_code=303)

    @app.post("/users/{user_id}/update")
    async def edit_user(
        user_id: int,
        session: SessionDep,
        username: str = Form(...),
        password: str = Form(...),
        status: str = Form("user"),
    ):
        await update_user(session, user_id, {
            "username": username,
            "password": password,
            "status": status,
        })
        return RedirectResponse("/", status_code=303)

    @app.post("/users/{user_id}/delete")
    async def remove_user(user_id: int, session: SessionDep):
        await delete_user(session, user_id)
        return RedirectResponse("/", status_code=303)

    @app.get("/weapons")
    async def weapons(request: Request):
        return templates.TemplateResponse(
            request=request,
            name="weapons.html",
            context={"active_page": "weapons"},
        )

    @app.get("/infrastructure")
    async def infrastructure(request: Request):
        return templates.TemplateResponse(
            request=request,
            name="infrastructure.html",
            context={"active_page": "infrastructure"},
        )

    return app
