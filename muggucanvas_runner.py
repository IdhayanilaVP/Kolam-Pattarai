import sys
from muggucanvas import draw_square_pulliplay, draw_diamond_pulliplay, draw_rectangle_pulliplay, draw_kolam_playground

module = sys.argv[1]

if module == "square":
    draw_square_pulliplay(int(sys.argv[2]))
elif module == "diamond":
    draw_diamond_pulliplay(int(sys.argv[2]))
elif module == "rectangle":
    draw_rectangle_pulliplay(int(sys.argv[2]), int(sys.argv[3]))
elif module == "kolamplayground":
    draw_kolam_playground()
