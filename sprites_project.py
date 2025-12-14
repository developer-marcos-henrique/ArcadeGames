import arcade, pathlib
import random
window = arcade.Window()
window.center_window()


hitman = pathlib.Path(__file__).parent / "kenney_top-down-shooter" / "PNG"
survival = pathlib.Path(__file__).parent / "kenney_top-down-shooter" / "PNG"

arcade.resources.add_resource_handle("hitman_sprites", hitman)
arcade.resources.add_resource_handle("survival", survival)


class Obj_Player(arcade.Sprite):
    def __init__(self, texture, scale):
        super().__init__(texture, scale)
        self.BOT = False

        self.center_x = window.center_x
        self.center_y = window.center_y
        
        self.remain_clicks = 12
            


class Obj_Enemy(arcade.Sprite):
    def __init__(self, texture, scale):
        super().__init__(texture, scale)
        self.BOT = True
        self.ALIVE = True
    
        self.center_x = window.center_x - 200
        self.center_y = window.center_y - 200   

        self.life = 100



class gameview(arcade.View):
    def __init__(self):
        super().__init__()

        img1 = ":hitman_sprites:Hitman 1/hitman1_gun.png"
        img2 = ":survival:Survivor 1/survivor1_stand.png"
        
        self.sprite_list = arcade.SpriteList()
        

        self.player = Obj_Player(img1, 1.2)

        self.enemy = Obj_Enemy(img2, 1)
        self.enemy.angle = 140
        

        self.sprite_list.append(self.player)
        self.sprite_list.append(self.enemy)
        


    def on_draw(self):
        self.clear()
        self.sprite_list.draw()    

    def on_update(self, delta_time):
        pass


    def on_mouse_motion(self, x, y, dx, dy):

        self.player.angle = arcade.math.get_angle_degrees(self.player.center_x, self.player.center_y, x, y)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT and self.player.remain_clicks > 0:

            enemy_clicked = arcade.get_sprites_at_point((x, y), self.sprite_list)
            
            if enemy_clicked:
                if getattr(enemy_clicked[0], "BOT", False) and getattr(enemy_clicked[0], "ALIVE", False):
                    enemy_life_remain = enemy_clicked[0].life-10
                    print(enemy_life_remain)

                    if enemy_life_remain > 0:
                        enemy_clicked[0].life -= 10
                        enemy_clicked[0].center_x = random.randint(100, int(window.center_x-100))
                        enemy_clicked[0].center_y = random.randint(100, int(window.center_y-100))
                        enemy_clicked[0].angle = arcade.math.get_angle_degrees(enemy_clicked[0].center_x, enemy_clicked[0].center_y, self.player.center_x, self.player.center_y)
                    else:
                        enemy_clicked[0].alpha = 70
                        enemy_clicked[0].ALIVE = False

            self.player.remain_clicks -= 1







game = gameview()
window.show_view(game)
arcade.run()


