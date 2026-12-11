from jinja2 import Environment, FileSystemLoader, select_autoescape


env = Environment(

  loader=FileSystemLoader("."),

  autoescape=select_autoescape()

) 

my_template = env.get_template("synopsis.html")

print(my_template.render(

  template_variable_1="Nu kan ik template_variable_1 gebruiken",

  template_variable_2=["Deze", "variabele", "is", "een", "lijst", "en", "ik", "kan", "er", "over", "loopen"],

)) 