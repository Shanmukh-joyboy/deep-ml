def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    l= []
    for i in all_colors:
        if(i == color):
            l.append(1)
        elif(i != color):
            l.append(0)
    return l            
