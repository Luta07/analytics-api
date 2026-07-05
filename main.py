from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

API_KEY = "ak_9vaoj0pkk2yk0hiw6f04ibu7"
EMAIL = "YOUR_EMAIL_HERE"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analytics")
async def analytics(data: dict, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    events = data.get("events", [])

    total_events = len(events)

    users = set()
    revenue = 0
    user_totals = {}

    for event in events:
        user = event["user"]
        amount = event["amount"]

        users.add(user)

        if amount > 0:
            revenue += amount
            user_totals[user] = user_totals.get(user, 0) + amount

    top_user = max(user_totals, key=user_totals.get) if user_totals else ""

    return {
        "email": '24f3004361@ds.study.iitm.ac.in',
        "total_events": total_events,
        "unique_users": len(users),
        "revenue": revenue,
        "top_user": top_user
    }