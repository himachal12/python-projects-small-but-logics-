import colorgram

color = colorgram.extract('images.jpg',6)
rgb_color= []
for i in color :
    r = i.rgb.r
    g = i.rgb.g
    b = i.rgb.b
    new = (r,g,b)
    rgb_color.append(new)

print(rgb_color)

    