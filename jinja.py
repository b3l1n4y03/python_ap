from jinja2 import Environment, DictLoader

template_str = """
<h1>{{ voornaam }} {{ achternaam }}</h1>
<ul>
  {% for interesse in interesses %}
    <li>{{ interesse }}</li>
  {% endfor %}
</ul>
"""

data = {
    'voornaam': 'Belinay',
    'achternaam': 'Student',
    'interesses': ['IoT', 'Gaming', '3D printen', 'tekenen']
}

env = Environment(loader=DictLoader({'persoon': template_str}))
template = env.get_template('persoon')
print(template.render(**data))