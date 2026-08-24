"""Minimal MCP-like tools server using FastAPI.
Real MCP uses a formal protocol; this lab teaches the boundary: tools/resources exposed to an agent.
Run:
    uvicorn labs.09_mcp_like_server.server:app --reload
Then open /docs.
"""
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timedelta
import math

app = FastAPI(title="Factory Tools Server")

class TagQuery(BaseModel):
    tag: str

@app.get("/tools/list")
def list_tools():
    return {"tools": ["read_tag", "recent_alarms", "historian_window", "lookup_manual"]}

@app.post("/tools/read_tag")
def read_tag(q: TagQuery):
    values = {"WELD_01.CURRENT": 247.2, "WELD_01.FORCE": 3.8, "CONVEYOR_02.SPEED": 1.2}
    return {"tag": q.tag, "value": values.get(q.tag, None), "units": "simulated"}

@app.get("/tools/recent_alarms")
def recent_alarms():
    return {"alarms": [
        {"ts": "2026-08-05T14:02:00", "asset": "WELD_01", "alarm": "current high"},
        {"ts": "2026-08-05T14:05:00", "asset": "WELD_01", "alarm": "tip dress overdue"},
    ]}

@app.get("/tools/historian_window")
def historian_window(tag: str = "WELD_01.CURRENT", minutes: int = 10):
    now = datetime.utcnow()
    data = []
    for i in range(minutes):
        data.append({"ts": (now - timedelta(minutes=minutes-i)).isoformat(), "value": 230 + 20*math.sin(i/2)})
    return {"tag": tag, "points": data}

@app.get("/tools/lookup_manual")
def lookup_manual(asset: str = "WELD_01"):
    return {"asset": asset, "excerpt": "If weld current trends high and tip dress is overdue, inspect electrode wear and cooling flow before increasing force."}
