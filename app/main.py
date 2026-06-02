from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.routes import client

app = FastAPI(
    title="Technolog solutions API",
    description="API for techlog Solutions services CRM",
    version="1.0.0"
)

app.include_router(client.router)

@app.get("/")
def check_health():
    return {"status": "ok"}

@app.get("/front", response_class=HTMLResponse)
async def front_page():
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Document</title>
    </head>
    <body>
        <h1>TechLog Solutions</h1>
        <p>Sistema de Gestão de Ordens de Serviço</p>
        <p>Status: <strong>Operacional</strong></p>
    </body>
    </html>
    """

    return html_content

