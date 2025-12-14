import arcade


window = arcade.Window(title="gaming")
window.center_window()


class GamingContentsView(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        
        self.circle_x = 640
        self.circle_y = 360

        self.speed_x = 500
        self.speed_y = 500

        self.radius = 40



    def on_draw(self):
        self.clear((200, 200, 200))
        arcade.draw_circle_filled(self.circle_x, self.circle_y, self.radius, arcade.color.RED)
        arcade.draw_circle_outline(self.circle_x, self.circle_y, self.radius, arcade.color.BLACK, 2)
        arcade.draw_text(f"x: {self.circle_x:.2f} y: {self.circle_y:.2f}", 10, 640, arcade.color.BLACK)


    def on_update(self, delta_time) -> None:
        print(delta_time)
        self.circle_x += self.speed_x * delta_time
        self.circle_y += self.speed_y * delta_time

        if self.circle_x > self.width - self.radius:
            self.circle_x = self.width - self.radius
            self.speed_x *= -1

        if self.circle_x < self.radius:
            self.circle_x = self.radius
            self.speed_x *= -1

        if self.circle_y > self.height - self.radius:
            self.circle_y = self.height - self.radius
            self.speed_y *= -1


        if self.circle_y < self.radius:
            self.circle_y = self.radius
            self.speed_y *= -1


game = GamingContentsView()
window.show_view(game)
arcade.run()