from fastapi.templating import Jinja2Templates

from app.config import APP_NAME, TEMPLATES_DIR
from app.tools import tool_categories


templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
templates.env.globals["app_name"] = APP_NAME
templates.env.globals["get_tool_categories"] = tool_categories
