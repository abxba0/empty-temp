#==============================================================================#
#   higgsfield.py — Higgsfield platform client (stub)
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#
#   Stub until a real Higgsfield SDK/REST contract is confirmed. All methods
#   raise NotImplementedError. Dry-run is the default mode.
#==============================================================================#

class HiggsfieldClient:
    def __init__(self, api_key=None, base_url=None):
        self.api_key = api_key
        self.base_url = base_url

    def generate_i2v(self, reference_image, prompt, negative_prompt, motion_strength, duration_s, style_reference):
        raise NotImplementedError(
            "HiggsfieldClient.generate_i2v() is a stub. "
            "Install the Higgsfield SDK or confirm the REST contract before "
            "running --no-dry-run."
        )

    def register_soul_id(self, name, image_path):
        raise NotImplementedError(
            "HiggsfieldClient.register_soul_id() is a stub. "
            "Install the Higgsfield SDK or confirm the REST contract."
        )

    def apply_style_reference(self, style_image_path):
        raise NotImplementedError(
            "HiggsfieldClient.apply_style_reference() is a stub. "
            "Install the Higgsfield SDK or confirm the REST contract."
        )