def layout_to_html(layout, image_width=1200, image_height=800):
    """
    Converts layout boxes into HTML with absolute positioning.
    """
    html_elements = []
    for i, item in enumerate(layout):
        x1, y1, x2, y2 = item["box"]
        w, h = x2 - x1, y2 - y1
        html_elements.append(f"""
        <div class="element {item['type']}" 
             style="position:absolute; 
                    left:{x1}px; top:{y1}px; 
                    width:{w}px; height:{h}px;
                    border:1px dashed rgba(0,0,0,0.1);
                    display:flex; align-items:center; justify-content:center;">
            <span>{item['type']}</span>
        </div>""")

    html_code = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
body {{
  background-color: #fff;
  font-family: Arial, sans-serif;
  margin: 0;
}}
.container {{
  position: relative;
  width: {image_width}px;
  height: {image_height}px;
  border: 1px solid #ccc;
  margin: auto;
}}
.element:hover {{
  background-color: rgba(0,0,0,0.05);
}}
</style>
</head>
<body>
<div class="container">
{''.join(html_elements)}
</div>
</body>
</html>
"""
    return html_code
