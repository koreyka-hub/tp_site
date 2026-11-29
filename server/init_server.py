from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pathlib import Path
from db.engine import init_db
from server.deps import SessionDep
from db.users_crud import get_user_by_id, create_user, get_all_users

templates = Jinja2Templates(
    directory=Path(__file__).parent.parent / "templates"
)


async def lifespan(app):
    # Что должно произойти при запуске приложения
    await init_db()
    yield
    # Что должно произойти при остановке приложения


def init_server() -> FastAPI:
    app = FastAPI(lifespan=lifespan)

    @app.get("/")
    async def index(
        request: Request,
        session: SessionDep,
        number1: int = None,
        number2: int = None,
    ):
        user = await get_user_by_id(session, 2)
        if not user:
            user = await create_user(
                session, {"username": "avova", "password": "aboba"}
            )

        result = None
        if number1 is not None and number2 is not None:
            result = number1 + number2
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "title": "Главная страница",
                "is_goods": True,
                "goods": ["apple", "orange", "cherry"],
                "result": result,
                "users": await get_all_users(session),
            },
        )

    @app.get("/piska")
    async def piska(request: Request, age: int):
        return templates.TemplateResponse(
            request=request, name="piska.html", context={"age": age}
        )

    @app.get("/form")
    async def form(request: Request, session: SessionDep, name: str):
        user = await create_user(session, {"username": name, "password": "123"})
        st = f"Hello, {name}!"
        return templates.TemplateResponse(
            request=request, name="form.html", context={"st": st}
        )

    @app.get("/about-me")
    async def about_me(request: Request):
        return templates.TemplateResponse(
            request=request,
            name="about_me.html",
        )

    return app
