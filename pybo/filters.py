import markdown
from markupsafe import Markup

def markdown_filter(text):
    if not text:
        return ""
    html = markdown.markdown(text, extensions=[
        "nl2br",
        "fenced_code",
        "tables"
    ])
    return Markup(html)