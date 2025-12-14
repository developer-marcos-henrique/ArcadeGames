import arcade

game_window = arcade.Window()
game_window.center_window()
game_window.set_mouse_visible(True)


class game_view(arcade.View):
    def __init__(self):
        super().__init__()

        self.circle_1_x = self.center_x - 100
        self.circle_1_y = self.center_y - 100

        self.circle_2_x = self.center_x - 200
        self.circle_2_y = self.center_y - 200

        self.circle_3_x = self.center_x 
        self.circle_3_y = self.center_y


    def on_draw(self):



        self.clear()

        arcade.draw_ellipse_filled(self.circle_1_x, self.circle_1_y, 40, 40, arcade.color.RADICAL_RED)
        arcade.draw_ellipse_filled(self.circle_2_x, self.circle_2_y, 40, 40, arcade.color.BLUE_GREEN)
        arcade.draw_ellipse_outline(self.circle_3_x, self.circle_3_y, 40, 40, arcade.color.WHITE)


    def on_update(self, delta_time):
        return super().on_update(delta_time)
    
    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.circle_1_x = x
            self.circle_1_y = y

    
    def on_mouse_drag(self, x, y, dx, dy, _buttons, _modifiers):
        print(dx, dy)



interface = game_view()
game_window.show_view(interface)
arcade.run()
