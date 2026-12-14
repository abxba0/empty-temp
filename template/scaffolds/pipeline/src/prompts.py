#==============================================================================#
#   prompts.py — pipeline prompts module (re-export from config/prompts/prompts.py)
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#==============================================================================#

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'config', 'prompts'))
from prompts import PromptRenderer  # noqa: E402