import sys
import json
from my_coloring_book.crew import generate_coloring_pages

# Read input passed from Node backend
input_str = sys.argv[1]
data = json.loads(input_str)

theme = data.get("theme")
pages = data.get("pages", 1)
captions = data.get("captions", [])

# Call your Crew function to generate images
images = generate_coloring_pages(theme, pages, captions)

# Return images as JSON to Node
print(json.dumps({"images": images}))
