import arcade

window = arcade.Window()
window.center_window()


class gameview(arcade.View):
    def __init__(self):
        super().__init__()
        self.player_speed = 300

        self.circle_x = self.center_x
        self.circle_y = self.center_y

        self.player_move = {
            "W": False,
            "A": False,
            "S": False,
            "D": False
        }


    def on_draw(self):
        self.clear()
        arcade.draw_ellipse_filled(self.circle_x, self.circle_y, 80, 80, arcade.color.RED)
        arcade.draw_ellipse_outline(self.circle_x, self.circle_y, 80, 80, arcade.color.WHITE, 2)
        arcade.draw_text(f"x: {self.circle_x:.2f} y: {self.circle_x:.2f}", 10, 700, arcade.color.RED)
    
    
    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.A:
            self.player_move["A"] = True

        elif symbol == arcade.key.W:
            self.player_move["W"] = True


        elif symbol == arcade.key.S:
            self.player_move["S"] = True


        elif symbol == arcade.key.D:
            self.player_move["D"] = True



    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.A:
            self.player_move["A"] = False

        elif symbol == arcade.key.W:
            self.player_move["W"] = False

        elif symbol == arcade.key.S:
            self.player_move["S"] = False


        elif symbol == arcade.key.D:
            self.player_move["D"] = False




    def on_update(self, delta_time):
        if self.player_move.get("A") == True:
            self.circle_x -= self.player_speed * delta_time
        
        if self.player_move.get("D") == True:
            self.circle_x += self.player_speed * delta_time
        
        if self.player_move.get("W") == True:
            self.circle_y += self.player_speed * delta_time
        
        if self.player_move.get("S") == True:
            self.circle_y -= self.player_speed * delta_time
            




game = gameview()
window.show_view(game)
arcade.run()