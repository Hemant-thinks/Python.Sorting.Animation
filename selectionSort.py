from manim import *

class SelectionSort(Scene):
    def construct(self):
        numbers = [23, 12, 45, 99, 11, 31, 78, 34, 44]
        squares = VGroup()
        for i in range(9):
            sq = Square(side_length=1)
            tx = Text(str(numbers[i]))
            sq.add(tx)
            if i == 0:
                squares.add(sq)
            else:
                sq.next_to(squares[i - 1], RIGHT, buff=0)
                squares.add(sq)

        squares.center()
        self.play(Create(squares))


        # animating the arrow
        for j in range(len(squares)):
            # Position arrows initially
            arrow = Arrow(start=DOWN, end=UP, buff=0.1, color=RED)
            text1 = Text(text="i", font_size=20)
            arrow.next_to(squares[j], DOWN, buff=0.1)
            text1.next_to(arrow, DOWN)
            self.play(Write(arrow))

            min = numbers[j]
            min_index = j
            for i in range(j,len(numbers)):
                if i==j:
                    self.play(
                        squares[i].animate.set_fill(YELLOW),
                        arrow.animate.next_to(squares[i],DOWN, buff=0)
                    )
                else:
                    if i-1==min_index:
                        self.play(
                            squares[i].animate.set_fill(YELLOW),
                            arrow.animate.next_to(squares[i], DOWN, buff=0)
                        )
                    else:
                        self.play(
                            squares[i].animate.set_fill(YELLOW),
                            squares[i-1].animate.set_fill(WHITE),
                            arrow.animate.next_to(squares[i], DOWN, buff=0)
                        )

                if min > numbers[i]:
                    self.play(
                        squares[min_index].animate.set_fill(WHITE),
                        squares[i].animate.set_fill(RED)
                    )
                    min = numbers[i]
                    min_index = i

            self.play(squares[len(squares) - 1].animate.set_fill(WHITE))
            temp = numbers[min_index]
            numbers[min_index] = numbers[j]
            numbers[j] = temp

            self.remove(arrow)

            # Create curved paths for swapping animation
            path1 = ArcBetweenPoints(
                squares[j].get_center(),
                squares[min_index].get_center(),
                angle=PI / 2
            )
            path2 = ArcBetweenPoints(
                squares[min_index].get_center(),
                squares[j].get_center(),
                angle=-PI / 2
            )
            squares[min_index].set_fill(GREEN)

            # Animate the swap along curved paths
            self.play(
                MoveAlongPath(squares[j], path1),
                MoveAlongPath(squares[min_index], path2)
            )

            # Swap their places visually
            squares[j], squares[min_index] = squares[min_index], squares[j]

        self.wait(10)