#==============================================================================#
#   prompts.py — Jinja2 prompt renderer
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#
#   Loads Jinja2 templates from config/prompts/, resolves {{ constants.KEY }}
#   placeholders from prompts.yaml, supports render(template_name, **variables),
#   render_asset(template_name, asset_id), render_shot(shot_id).
#==============================================================================#

import os
import yaml
from jinja2 import Template

class PromptRenderer:
    def __init__(self, prompts_path="config/prompts"):
        self.prompts_path = prompts_path
        self.constants = {}
        self.defaults = {}
        self.templates = {}
        self._load()

    def _load(self):
        # Load prompts.yaml
        prompts_file = os.path.join(self.prompts_path, "prompts.yaml")
        with open(prompts_file) as f:
            data = yaml.safe_load(f)
        self.constants = data.get("constants", {})
        self.templates = data.get("templates", {})
        self.defaults = data.get("assets", {})

    def _resolve(self, text):
        """Resolve {{ constants.KEY }} references in a string."""
        if not isinstance(text, str):
            return text
        for key, value in self.constants.items():
            text = text.replace(f"{{{{ constants.{key} }}}}", str(value))
        return text

    def render(self, template_name, **variables):
        """Render a Jinja2 template with the given variables."""
        tmpl_info = self.templates.get(template_name)
        if not tmpl_info:
            raise ValueError(f"Template '{template_name}' not found in prompts.yaml")
        template_file = os.path.join(self.prompts_path, tmpl_info["file"])
        with open(template_file) as f:
            template_str = f.read()
        template = Template(template_str)
        # Merge constants into variables
        all_vars = {**self.constants, **variables}
        return template.render(**all_vars)

    def render_asset(self, template_name, asset_id):
        """Render a template for a specific asset (uses defaults from prompts.yaml)."""
        asset = self.defaults.get(asset_id)
        if not asset:
            raise ValueError(f"Asset '{asset_id}' not found in prompts.yaml")
        tmpl_name = asset.get("template", template_name)
        vars_dict = {k: v for k, v in asset.items() if k not in ("template", "credit_tier", "status", "soul_id")}
        return self.render(tmpl_name, **vars_dict)

    def render_shot(self, shot_id):
        """Render the i2v_shot template for a specific shot."""
        return self.render_asset("i2v_shot", shot_id)
