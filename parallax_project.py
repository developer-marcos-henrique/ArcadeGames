import arcade, random


window = arcade.Window()
window.center_window()





def gen_startfiel(sky_oject, colors):
    for i in range(700):
        x = random.randint(0, 1280)
        y = random.randint(0, 720)

        w = random.randint(0, 3)
        h = random.randint(0, 2)

        sky_oject.append(arcade.shape_list.create_rectangle_filled(x, y, w, h, colors))


class gameView(arcade.View):
    def __init__(self):
        super().__init__()
        bg_bg_stars_color = (255, 200, 255, 80)
        fg_bg_stars_color = (255, 255, 255, 60)

        
        self.fg_speed = 30
        self.bg_speed = 60

        self.stars_1_bg = arcade.shape_list.ShapeElementList()
        self.stars_2_bg = arcade.shape_list.ShapeElementList()


        self.stars_1_fg = arcade.shape_list.ShapeElementList()
        self.stars_2_fg = arcade.shape_list.ShapeElementList()


        self.stars_2_bg.center_y = window.height
        self.stars_2_fg.center_y = window.height

        gen_startfiel(self.stars_1_bg, bg_bg_stars_color)
        gen_startfiel(self.stars_2_bg, bg_bg_stars_color)

        gen_startfiel(self.stars_1_fg, fg_bg_stars_color)
        gen_startfiel(self.stars_2_fg, fg_bg_stars_color)





    def on_draw(self):
        self.clear()
        self.stars_1_bg.draw()
        self.stars_2_bg.draw()

        self.stars_1_fg.draw()
        self.stars_2_fg.draw()

        arcade.draw_triangle_filled(640, 20, 740, 20, 690, 120, arcade.color.BABY_BLUE)
        
    

    def on_update(self, delta_time):
        self.stars_1_bg.center_y -= self.bg_speed * delta_time
        self.stars_2_bg.center_y -= self.bg_speed * delta_time
        
        self.stars_1_fg.center_y -= self.fg_speed * delta_time
        self.stars_2_fg.center_y -= self.fg_speed * delta_time
        

        if self.stars_1_bg.center_y < -int(window.height):
            self.stars_1_bg.center_y = window.height

        if self.stars_2_bg.center_y < -int(window.height):
            self.stars_2_bg.center_y = window.height


        if self.stars_1_fg.center_y < -int(window.height):
            self.stars_1_fg.center_y = window.height

        if self.stars_2_fg.center_y < -int(window.height):
            self.stars_2_fg.center_y = window.height


view = gameView()
window.show_view(view)
window.run()