from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="ServicoBD API",
    description="API for ServicoBD",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Allow CORS so frontend can fetch from another origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production, set your frontend origin instead of "*"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
#   Pydantic Model
# -----------------------------
class Hero(BaseModel):
    id: int | None = None
    message: str

# Fake in-memory "DB"
HERO_DB = [
    {"id": 1, "message": "Find Everything You Need In One Place"}
]

# -----------------------------
#        CRUD ROUTES
# -----------------------------

# Get all hero messages
@app.get("/hero")
async def get_heroes():
    return HERO_DB


# Get single hero by ID
@app.get("/hero/{hero_id}")
async def get_hero(hero_id: int):
    for hero in HERO_DB:
        if hero["id"] == hero_id:
            return hero
    raise HTTPException(status_code=404, detail="Hero not found")


# Create hero message
@app.post("/hero")
async def create_hero(data: Hero):
    new_id = HERO_DB[-1]["id"] + 1 if HERO_DB else 1
    new_hero = {"id": new_id, "message": data.message}
    HERO_DB.append(new_hero)
    return new_hero


# Update hero message
@app.put("/hero/{hero_id}")
async def update_hero(hero_id: int, data: Hero):
    for hero in HERO_DB:
        if hero["id"] == hero_id:
            hero["message"] = data.message
            return hero
    raise HTTPException(status_code=404, detail="Hero not found")


# Delete hero message
@app.delete("/hero/{hero_id}")
async def delete_hero(hero_id: int):
    for i, hero in enumerate(HERO_DB):
        if hero["id"] == hero_id:
            deleted = HERO_DB.pop(i)
            return {"deleted": deleted}
    raise HTTPException(status_code=404, detail="Hero not found")



@app.get("/herro")
async def root():
    return {"message": "Hello World"}

@app.get("/assince")
async def root():
    return {"message": "Top gimfr "}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


