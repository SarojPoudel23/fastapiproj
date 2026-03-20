from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


@app.get("/ishwor", response_class=HTMLResponse)
async def ishwor_page():
    return """
    <html>
        <head>
            <title>Ishwor's Page</title>
            <style>
                body { font-family: sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 100vh; margin: 0; background-color: #f0f2f5; }
                h1 { font-size: 5rem; color: #1a73e8; margin-bottom: 2rem; }
                .content { max-width: 600px; line-height: 1.6; color: #3c4043; text-align: center; }
                li { list-style: none; margin-bottom: 10px; font-style: italic; }
            </style>
        </head>
        <body>
            <h1>HI Ishwor</h1>
            <div class="content">
                <ul>
                    <li>Ishwor is often used as a synonym for the Supreme Being or God in many South Asian languages.</li>
                    <li>The word reflects a sense of 'Lordship' or 'Ruler' of the universe.</li>
                    <li>In many philosophies, Ishwor is the efficient cause of the world.</li>
                    <li>God is often described as omnipresent, omniscient, and omnipotent.</li>
                    <li>Ishwor represents the ultimate reality and the source of all consciousness.</li>
                    <li>The concept of Ishwor transcends personal and impersonal forms in various traditions.</li>
                </ul>
            </div>
        </body>
    </html>
    """
