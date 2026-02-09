from __future__ import annotations
from jinja2     import Environment, FileSystemLoader, StrictUndefined


env = Environment(
    loader     = FileSystemLoader(str("")),
    undefined  = StrictUndefined,   # fail fast if you forget a variable
    autoescape = False,             # these are plain-text prompts, not HTML
)


def render_prompt( prompt: str, **vars: object) -> str:
    
    template = env.get_template( prompt )
    
    print(f"[{__name__}] Prompt `{ prompt }` built! ")
    return template.render( **vars )