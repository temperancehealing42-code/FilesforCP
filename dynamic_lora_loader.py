import comfy.sd
import folder_paths


class DynamicLoRALoader:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "model": ("MODEL",),
                "clip": ("CLIP",),
                # Free-form string instead of dropdown
                "lora_name": ("STRING", {
                    "multiline": False,
                    "default": "",
                }),
                "strength_model": ("FLOAT", {
                    "default": 1.0,
                    "min": 0.0,
                    "max": 2.0,
                    "step": 0.01,
                }),
                "strength_clip": ("FLOAT", {
                    "default": 1.0,
                    "min": 0.0,
                    "max": 2.0,
                    "step": 0.01,
                }),
            }
        }

    RETURN_TYPES = ("MODEL", "CLIP")
    FUNCTION = "apply_lora"
    CATEGORY = "LoRA"

    def apply_lora(self, model, clip, lora_name, strength_model, strength_clip):
        """
        Dynamically load a LoRA by name (string), mirroring the built-in LoraLoader
        but allowing the name to come from any upstream node (e.g. logic, emotion switcher).
        """

        # Use ComfyUI's own path resolver so we don't guess directories
        lora_path = folder_paths.get_full_path("loras", lora_name)

        if lora_path is None:
            raise Exception(f"LoRA not found in 'loras' folder: {lora_name}")

        # This call matches how the built-in LoraLoader talks to comfy.sd
        model, clip = comfy.sd.load_lora_for_models(
            model,
            clip,
            lora_path,
            strength_model,
            strength_clip,
        )

        return (model, clip)


NODE_CLASS_MAPPINGS = {
    "DynamicLoRALoader": DynamicLoRALoader,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "DynamicLoRALoader": "Dynamic LoRA Loader",
}