from fastapi import APIRouter, Request
from utils import get_conn
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import jinja2Templates

router = APIRouter(tags=["Employees"])
templates = jinja2Templates(directory="templates")

@router.get("/employees")
def get_employee(employee_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT * FROM employees;')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return JSONResponse(content=rows)




@router.get("/")
def home(request: Request):
    return templates.TemplateResponse("home.html", {'request': request} )




@router.get("/")
def home():
    html = '''
            <html>
            <body>
                <script src="https://js.puter.com/v2/"></script>
                <script>
                   // Loading ...
                    puter.print(`Loading...`);

                    // Chat with GPT-5.4 nano
                    puter.ai.chat(`What is life?`, {
                        model: 'gpt-5.4-nano',
                    }).then(puter.print);
                </script>
            </body>
            </html>
   '''
    return HTMLResponse(content =html)
