from pathlib import Path
import arcade, math


window = arcade.Window()
window.center_window()

panzer_hull = Path(__file__).parent / "Panzer4_export" / "Separated" / "Hull"
panzer_turret = Path(__file__).parent / "Panzer4_export" / "Separated" / "Turret"


arcade.resources.add_resource_handle("panzer_hull", panzer_hull)
arcade.resources.add_resource_handle("panzer_turret", panzer_turret)


class PanzerFourOBJ(arcade.Sprite):
    def __init__(self):
        super().__init__(":panzer_hull:german_panzer4_hull1_A.png", 1.2)

        self.position = window.center ## hull position
        self.hull_angle = 0
        self.turret_angle = 0
        self.tank_speed = 0.1
        

        ## cannon sprites
        self.panzerTURRET_AS_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret2_AS.png")
        self.panzerTURRET_SD_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret4_SD.png")
        self.panzerTURRET_WD_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret6_WD.png")
        self.panzerTURRET_WA_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret8_WA.png")

        self.panzerTURRET_A_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret1_A.png")
        self.panzerTURRET_S_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret3_S.png")
        self.panzerTURRET_W_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret7_W.png")
        self.panzerTURRET_D_texture = arcade.load_texture(":panzer_turret:german_panzer4_turret5_D.png")
        
        ## tank hull sprites
        self.panzerHULL_AS_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull2_AS.png")
        self.panzerHULL_SD_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull4_SD.png")
        self.panzerHULL_WD_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull6_WD.png")
        self.panzerHULL_WA_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull8_WA.png")

        self.panzerHULL_A_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull1_A.png")
        self.panzerHULL_S_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull3_S.png")
        self.panzerHULL_W_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull7_W.png")
        self.panzerHULL_D_texture = arcade.load_texture(":panzer_hull:german_panzer4_hull5_D.png")

        self.turret = arcade.Sprite(self.panzerTURRET_A_texture, 1.2)
        self.turret.position = self.position





        self.KEY_w = False
        self.KEY_a = False
        self.KEY_s = False
        self.KEY_d = False



    def TURRET_update(self, x, y):
        self.turret_angle = int(arcade.math.get_angle_degrees(self.turret.center_x, self.turret.center_y, x, y)) % 360

        print(self.turret_angle)        
        
        if self.turret_angle >= 0 and self.turret_angle <= 20:
            self.turret.texture = self.panzerTURRET_D_texture

        elif self.turret_angle > 20 and self.turret_angle <= 70:
            self.turret.texture = self.panzerTURRET_SD_texture
            
        elif self.turret_angle > 70 and self.turret_angle <= 120:
            self.turret.texture = self.panzerTURRET_S_texture

        elif self.turret_angle > 120 and self.turret_angle <= 170:
            self.turret.texture = self.panzerTURRET_AS_texture

        elif self.turret_angle > 170 and self.turret_angle <= 195:
            self.turret.texture = self.panzerTURRET_A_texture
        
        elif self.turret_angle > 195 and self.turret_angle <= 240:
            self.turret.texture = self.panzerTURRET_WA_texture

        elif self.turret_angle > 240 and self.turret_angle <= 310:
            self.turret.texture = self.panzerTURRET_W_texture

        elif self.turret_angle > 310 and self.turret_angle <= 350:
            self.turret.texture = self.panzerTURRET_WD_texture

        elif self.turret_angle > 350:
            self.turret.texture = self.panzerTURRET_D_texture
        

        print(self.turret_angle)

    def HULL_update(self):

        ## HULL ACELERATION POSITION


        if self.hull_angle >= 0 and self.hull_angle <= 12:
            self.texture = self.panzerHULL_A_texture

        elif self.hull_angle > 12 and self.hull_angle <= 32:
            self.texture = self.panzerHULL_WA_texture
            
        elif self.hull_angle > 32 and self.hull_angle <= 52:
            self.texture = self.panzerHULL_W_texture

        elif self.hull_angle > 52 and self.hull_angle <= 72:
            self.texture = self.panzerHULL_WD_texture

        elif self.hull_angle > 72 and self.hull_angle <= 92:
            self.texture = self.panzerHULL_D_texture
        
        elif self.hull_angle > 92 and self.hull_angle <= 112:
            self.texture = self.panzerHULL_SD_texture

        elif self.hull_angle > 112 and self.hull_angle <= 132:
            self.texture = self.panzerHULL_S_texture

        elif self.hull_angle > 132 and self.hull_angle <= 152:
            self.texture = self.panzerHULL_AS_texture

        elif self.hull_angle > 152 and self.hull_angle <= 160:
            self.texture = self.panzerHULL_A_texture
        




        ## HULL ROTATION

        if self.KEY_a and self.KEY_s:
            self.hull_angle += 1   

        elif self.KEY_s and self.KEY_d:
            self.hull_angle -= 1


        elif self.KEY_w and self.KEY_d:
            self.hull_angle += 1


        elif self.KEY_w and self.KEY_a:
            self.hull_angle -= 1

        elif self.KEY_a:
            self.hull_angle -= 1

        elif self.KEY_d:
            self.hull_angle += 1



        self.hull_angle = self.hull_angle % 160



        if self.KEY_w:


            x = math.sin(math.radians(self.hull_angle)) * self.tank_speed
            y = math.cos(math.radians(self.hull_angle)) * self.tank_speed

            self.center_x += x
            self.center_y += y

            self.turret.center_x = self.center_x
            self.turret.center_y = self.center_y

            

        elif self.KEY_s:
            pass




        print(self.hull_angle)




class GameView(arcade.View):
    def __init__(self):
        super().__init__()

        self.sprite_list = arcade.SpriteList()

        self.panzer_4_tank = PanzerFourOBJ()

        self.sprite_list.append(self.panzer_4_tank)
        self.sprite_list.append(self.panzer_4_tank.turret)


    def on_draw(self):
        self.clear()
        self.sprite_list.draw()

    def on_update(self, delta_time):
        self.panzer_4_tank.HULL_update()


    def on_key_press(self, symbol, modifiers):
        if symbol is arcade.key.S:
            self.panzer_4_tank.KEY_s = True

        if symbol is arcade.key.W:
            self.panzer_4_tank.KEY_w = True
            
        if symbol is arcade.key.A:
            self.panzer_4_tank.KEY_a = True
            
        if symbol is arcade.key.D:
            self.panzer_4_tank.KEY_d = True
            


    def on_key_release(self, symbol, modifiers):
        
        if symbol is arcade.key.S:
            self.panzer_4_tank.KEY_s = False

        if symbol is arcade.key.W:
            self.panzer_4_tank.KEY_w = False
            
        if symbol is arcade.key.A:
            self.panzer_4_tank.KEY_a = False
            
        if symbol is arcade.key.D:
            self.panzer_4_tank.KEY_d = False

    def on_mouse_motion(self, x, y, dx, dy):
        self.panzer_4_tank.TURRET_update(x, y)
            




game = GameView()
window.show_view(game)
arcade.run()