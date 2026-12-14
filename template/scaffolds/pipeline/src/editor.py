#==============================================================================#
#   editor.py — video editor (stub)
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#
#   Stub until a real FFmpeg/moviepy integration is confirmed. assemble_edit.py
#   contains the CLI wrapper; this module holds the actual editing logic.
#==============================================================================#

class Editor:
    def __init__(self, fps=24, aspect_ratio="16:9"):
        self.fps = fps
        self.aspect_ratio = aspect_ratio

    def assemble(self, shots, output_path="data/exports/final_master.mp4"):
        raise NotImplementedError(
            "Editor.assemble() is a stub. "
            "Implement FFmpeg/moviepy assembly: cross-dissolves, color grade, "
            "film grain, gate weave, chromatic aberration, sound mix."
        )

    def apply_color_grade(self, clip, lut_path):
        raise NotImplementedError(
            "Editor.apply_color_grade() is a stub."
        )

    def apply_film_texture(self, clip, grain_sigma=6.0):
        raise NotImplementedError(
            "Editor.apply_film_texture() is a stub."
        )