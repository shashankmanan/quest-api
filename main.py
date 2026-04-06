from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow your React Native app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

morning_tasks = [
    { "id": "m1", "title": "Gym", "subtitle": "Boost circulation, reduce inflammation, sharpen discipline", "xp": 40 },
    { "id": "m2", "title": "Itratuff", "subtitle": "Systemic antifungal — eliminate root infection internally", "xp": 15 },
    { "id": "m3", "title": "Sunscreen", "subtitle": "Protect scalp & skin barrier from UV-triggered irritation", "xp": 10 },
    { "id": "m4", "title": "Onabet", "subtitle": "Topical antifungal — suppress surface fungal growth", "xp": 25 },
    { "id": "m5", "title": "Rice Shampoo", "subtitle": "Cleanse scalp gently without stripping natural barrier", "xp": 20 },
    { "id": "m6", "title": "Antioxidants", "subtitle": "Support skin repair and reduce oxidative stress", "xp": 20 },
]

evening_tasks = [
    { "id": "e1", "title": "No Relapses", "subtitle": "Control urges — inflammation & stress worsen dandruff", "xp": 20 },
    { "id": "e2", "title": "Moisturise", "subtitle": "Restore skin barrier and prevent dryness-triggered flaking", "xp": 20 },
    { "id": "e3", "title": "Penoduo", "subtitle": "Night treatment — repair skin and reduce microbial activity", "xp": 25 },
    { "id": "e4", "title": "Ultitar CS", "subtitle": "Medicated scalp treatment — reduce scaling and itching", "xp": 25 },
    { "id": "e5", "title": "Sleep by Midnight", "subtitle": "Deep recovery — hormones regulate skin healing overnight", "xp": 30 },
]

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/tasks")
def get_tasks():
    return {
        "morning": morning_tasks,
        "evening": evening_tasks
    }