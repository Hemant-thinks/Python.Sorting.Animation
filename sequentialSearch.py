from manim import *

class MyScene(Scene):
    def construct(self):
        # Create and position the text at the top
        text = Text("Finding X:88")
        text.to_edge(UP)
        self.play(Write(text, run_time=1))

        # Define the list of numbers and create a VGroup for squares
        numbers = [22, 33, 44, 55, 66, 77, 88, 99, 100]
        squares = VGroup()

        # Create and position the squares
        for i in range(len(numbers)):
            sq = Square(side_length=1)
            sq_text = Text(str(numbers[i]), font_size=24)
            sq.add(sq_text)
            if i == 0:
                squares.add(sq)
            else:
                squares.add(sq.next_to(squares[i - 1], RIGHT, buff=0))

        # Center the squares group
        squares.center()
        self.play(Create(squares))

        # Create an arrow pointing at the first square
        arrow = Arrow(start=DOWN, end=UP, buff=0.1)
        arrow.next_to(squares[0], DOWN)
        self.play(Write(arrow))

        indexX=len(numbers)-2
        for i in range(1,indexX):
            arrow.next_to(squares[i], DOWN)
            self.play(Indicate(squares[i]))
            self.wait(0.5)

        for i in range(0,len(squares)):
            if i != indexX-1:
                self.remove(squares[i])

        self.remove(arrow)
        self.play(Transform(squares[indexX-1].animate.shift(UP,3)))
        self.wait(20)