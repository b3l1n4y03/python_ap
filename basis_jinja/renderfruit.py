from jinja2 import Environment, FileSystemLoader, select_autoescape


env = Environment(

  loader=FileSystemLoader("."),

  autoescape=select_autoescape()

) 

my_template = env.get_template("fruit.html")


print(my_template.render(

  mandje={"appel": 5, "peer" : 2, "banaan": 4},
  

)) 