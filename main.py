from manim import *
from manim_slides import Slide

class CruelAngelThesis(Scene):
    def construct(self):
        # ------- Cruel Angel Thesis, Comando C version, primeira cena -------

        #Primeiro pontinho da cena
        priDot = Dot(point=ORIGIN, radius=0.035, color=(160,175,229))
        self.wait()
        self.play(FadeIn(priDot),run_time=1)

        #Ponto aumenta um pouco
        segDot = Circle(radius=0.02, color=(160,175,229), fill_opacity=1)
        self.play(FadeIn(segDot),segDot.animate.scale(4.0),run_time=0.2)

        #Ponto aumentado é substituído por circulo vazio grosso
        priCir = Circle(radius = 2, color=(160,175,229), fill_opacity=0, stroke_width=120)
        self.play(FadeIn(priCir),FadeOut(segDot),run_time=0.1)

        #Circulo Vazio grosso é substituído por circulo vazio fino
        segCir = Circle(radius = 5.0, color=(160,175,229), fill_opacity=0, stroke_width=22)
        self.play(FadeIn(segCir),FadeOut(priCir),run_time=0.1)

        #Circulo Vazio Fino é aumentado e afinurado
        self.remove(segCir)
        terCir = Circle(radius = 5.5, color=(160,175,229), fill_opacity=0, stroke_width=10)    
        self.play(terCir.animate.scale(1.2),
                  FadeOut(priDot),
                  run_time=0.2)
        self.play(terCir.animate.scale(1.18),rate_func=rate_functions.ease_out_sine, run_time=0.3)

        self.play(FadeOut(terCir),run_time=0.3)

        # ------- Cruel Angel Thesis, Comando C version, segunda cena -------
        # Fundo vermelho
        fundo = ImageMobject("/home/autumn/Imagens/redspace.png")
        fundo.scale(1.3)
        self.play(FadeIn(fundo),run_time=0.4)
        self.wait(1.4)
        # "Tenshi" e aparece a logo do manim
        banner = ManimBanner()
        self.play(banner.create(),run_time=0.8)
        self.play(banner.expand(),run_time=0.8)
        self.wait()
        self.play(Unwrite(banner),run_time=0.5)
        self.play(FadeOut(fundo),run_time=0.4)

