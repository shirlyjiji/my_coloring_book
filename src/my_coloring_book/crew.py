import replicate  # if you use Replicate inside Python

def generate_coloring_pages(theme, pages, captions):
    result = []
    for i in range(pages):
        caption = captions[i] if i < len(captions) else f"{theme} #{i+1}"
        prompt = f"Line art of {theme}, coloring book style, black-and-white"
        
        # Call Replicate API (example)
        output = replicate.run(
            "paappraiser/retro-coloring-book:cbaf592788a0513ff5ca3beecdc0d9280fb44908771656f2adef630a263d9ebe",
            input={"prompt": prompt}
        )
        result.append({"img": output[0], "caption": caption})
    return result
