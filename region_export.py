import json


class RegionExport:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"regions": ("PD_REGION",),
                             "format": (["MOSS Layout", "Natural language", "Region JSON"],)}}

    CATEGORY = "PoseDirector"
    FUNCTION = "export"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text",)

    def export(self, regions, format):
        if format == "MOSS Layout":
            return (regions["moss"],)
        if format == "Natural language":
            return (regions["prompt"],)
        return (json.dumps({k:v for k,v in regions.items() if k not in ("moss","prompt")},
                           ensure_ascii=False, indent=2),)
