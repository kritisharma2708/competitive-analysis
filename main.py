import asyncio
import json
import traceback

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import EventSourceResponse

from app.search import search_product_initial, search_product_deep
from app.analyzer import analyze_product

app = FastAPI(title="CompeteIQ")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def index():
    return FileResponse("static/index.html")


@app.get("/api/analyze")
async def analyze(product_name: str = Query(...)):
    async def event_generator():
        try:
            yield {"event": "status", "data": json.dumps({"phase": "searching"})}
            initial_text, seen_urls = await search_product_initial(product_name)

            yield {"event": "status", "data": json.dumps({"phase": "search_complete"})}

            yield {"event": "status", "data": json.dumps({"phase": "deep_searching"})}
            deep_text = await search_product_deep(product_name, seen_urls)

            yield {"event": "status", "data": json.dumps({"phase": "deep_search_complete"})}

            search_data = initial_text
            if deep_text:
                search_data = search_data + "\n---\n" + deep_text

            yield {"event": "status", "data": json.dumps({"phase": "analyzing"})}
            analysis = await asyncio.to_thread(
                analyze_product, product_name, search_data
            )

            yield {"event": "result", "data": analysis.model_dump_json()}
        except Exception as e:
            traceback.print_exc()
            yield {"event": "error", "data": json.dumps({"message": str(e)})}

    return EventSourceResponse(event_generator())
