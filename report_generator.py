from jinja2 import Template
import os

HTML_LAYOUT = """
<html>
<head>
    <title>DDR Report</title>
</head>
<body>
    <h1>Detailed Diagnostic Report (DDR)</h1>

    <pre>{{ content }}</pre>

    <h2>Images</h2>
    {% for img in images %}
        <div>
            <p>Page {{ img.page }}</p>
            <img src="{{ img.path }}" width="400"/>
        </div>
    {% endfor %}
</body>
</html>
"""

def generate_html_report(content, images, output_path="outputs/report.html"):
    os.makedirs("outputs", exist_ok=True)

    template = Template(HTML_LAYOUT)
    rendered_html = template.render(content=content, images=images)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(rendered_html)

    return output_path