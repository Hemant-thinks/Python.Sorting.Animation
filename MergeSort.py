from manim import *

class MergeSort(Scene):
    def swap(self,arr,shadow):
        path1 = ArcBetweenPoints(
            arr[0].get_center(),
            arr[1].get_center(),
            angle=PI / 2
        )
        path2 = ArcBetweenPoints(
            arr[1].get_center(),
            arr[0].get_center(),
            angle=-PI / 2
        )
        self.play(
            MoveAlongPath(arr[0], path1),
            MoveAlongPath(shadow[0], path1),
            MoveAlongPath(arr[1], path2),
            MoveAlongPath(shadow[1], path2),
        )
        self.play(
            arr.animate.set_color(GREEN),
            shadow.animate.set_color(GREEN)
        )

    def construct(self):
        # Define the list of numbers and create a VGroup for squares
        numbers = [23, 12, 45, 99, 11, 78, 31, 34, 44, 22]
        squares = VGroup()

        # Create and position the squares
        for i, num in enumerate(numbers):
            sq = Square(side_length=0.8)
            sq_text = Text(str(num), font_size=24)
            sq.add(sq_text)
            if i == 0:
                squares.add(sq)
            else:
                squares.add(sq.next_to(squares[i - 1], RIGHT, buff=0))

        # Center the squares group
        squares.center()
        self.play(Create(squares))
        self.play(squares.animate.shift(UP * 2))

        # Arrows to indicate division
        arrow1 = Arrow(start=UP, end=DOWN,color=RED).next_to(squares[2], DOWN).rotate(-PI / 4)
        arrow2 = Arrow(start=UP, end=DOWN,color=RED).next_to(squares[7], DOWN).rotate(PI / 4)

        # Splitting squares for first merge sort pass
        pass1left = VGroup()
        pass1right = VGroup()

        # Add first half to pass1left and second half to pass1right
        for i in range(len(numbers)):
            sq = Square(side_length=0.8)
            sq_text = Text(str(numbers[i]), font_size=24)
            sq.add(sq_text)
            if i < len(numbers) // 2:
                if len(pass1left) == 0:
                    pass1left.add(sq)
                else:
                    pass1left.add(sq.next_to(pass1left[-1], RIGHT, buff=0))
            else:
                if len(pass1right) == 0:
                    pass1right.add(sq)
                else:
                    pass1right.add(sq.next_to(pass1right[-1], RIGHT, buff=0))

        # Position the divided groups
        pass1left.center().shift(LEFT*3 + DOWN*1)
        pass1right.center().shift(RIGHT*3 + DOWN*1)

        # Animate arrows and new groups
        self.play(
            Create(arrow1),
            Create(arrow2),
        )
        self.play(
            Create(pass1left),
            Create(pass1right),
        )

        everyThing = VGroup(squares,arrow1,arrow2,pass1left,pass1right)
        self.play(everyThing.animate.shift(UP * 2))

        pass2left1 = VGroup()
        pass2left2 = VGroup()
        pass2right1 = VGroup()
        pass2right2 = VGroup()

        for i in range(len(numbers)):
            j=0
            sq = Square(side_length=0.8)
            sq_text = Text(str(numbers[i]), font_size=24)
            sq.add(sq_text)
            if i==0:
                pass2left1.add(sq)
            elif i==1 or i==2:
                sq.next_to(pass2left1[i-1],RIGHT,buff=0)
                pass2left1.add(sq)
            elif i==3:
                pass2left2.add(sq)
            elif i==4:
                sq.next_to(pass2left2[0],RIGHT,buff=0)
                pass2left2.add(sq)
            elif i==5:
                pass2right1.add(sq)
            elif i==6:
                sq.next_to(pass2right1[0],RIGHT,buff=0)
                pass2right1.add(sq)
            elif i==7:
                sq.next_to(pass2right1[1],RIGHT,buff=0)
                pass2right1.add(sq)
            elif i==8:
                pass2right2.add(sq)
            else:
                sq.next_to(pass2right2[j],RIGHT,buff=0)
                j+=1
                pass2right2.add(sq)

        pass2left1.center().shift(LEFT*5 + DOWN*2)
        pass2left2.center().shift(LEFT*1.5 + DOWN*2)
        pass2right1.center().shift(RIGHT*1.5 + DOWN*2)
        pass2right2.center().shift(RIGHT*5 + DOWN*2)

        # Arrows to indicate division
        arrow3 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass1left[1], DOWN).rotate(-PI / 4)
        arrow4 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass1left[3], DOWN).rotate(PI / 4)
        arrow5 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass1right[1], DOWN).rotate(-PI / 4)
        arrow6 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass1right[3], DOWN).rotate(PI / 4)

        self.play(
            Create(arrow3),
            Create(arrow4),
            Create(pass2left1),
            Create(pass2left2),
            Create(arrow5),
            Create(arrow6),
            Create(pass2right1),
            Create(pass2right2),
        )
        everyThing.add(arrow3,arrow4,arrow5,arrow6,pass2left1,pass2left2,pass2right1,pass2right2)
        self.play(everyThing.animate.shift(UP * 3))

        arrow7 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass2left1[0], DOWN)
        arrow8 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass2left1[2], DOWN)
        arrow9 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass2left2[0], DOWN).shift(RIGHT*0.4)
        arrow10 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass2right1[0], DOWN)
        arrow11 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass2right1[2], DOWN)
        arrow12 = Arrow(start=UP, end=DOWN,color=RED).next_to(pass2right2[0], DOWN).shift(RIGHT*0.4)
        self.play(
            Create(arrow7),
            Create(arrow8),
            Create(arrow9),
            Create(arrow10),
            Create(arrow11),
            Create(arrow12),
        )
        # something is wrong with shadow groups what is it and how to fix it
        pass3left1 = VGroup()
        shadowPass3left1 = VGroup()
        pass3left2 = VGroup()
        shadowPass3left2 = VGroup()
        pass3left3 = VGroup()
        shadowPass3left3 = VGroup()

        pass3right1 = VGroup()
        shadowPass3right1 = VGroup()
        pass3right2 = VGroup()
        shadowPass3right2 = VGroup()
        pass3right3 = VGroup()
        shadowPass3right3 = VGroup()

        for i in range(len(numbers)):
            sq = Square(side_length=0.8)
            sq_text = Text(str(numbers[i]), font_size=24)
            sq.add(sq_text)
            sh_sq = Square(side_length=0.8)
            sh_sq_text = Text(str(numbers[i]), font_size=24)
            sh_sq.add(sh_sq_text)
            if i == 0:
                pass3left1.add(sq)
                shadowPass3left1.add(sh_sq)
            elif i==1:
                sq.next_to(pass3left1[0],RIGHT,buff=0)
                pass3left1.add(sq)
                sh_sq.next_to(shadowPass3left1[0],RIGHT,buff=0)
                shadowPass3left1.add(sh_sq)
            elif i==2:
                pass3left2.add(sq)
                shadowPass3left2.add(sh_sq)
            elif i==3:
                pass3left3.add(sq)
                shadowPass3left3.add(sh_sq)
            elif i==4:
                sq.next_to(pass3left3[0],RIGHT,buff=0)
                pass3left3.add(sq)
                sh_sq.next_to(shadowPass3left3[0],RIGHT,buff=0)
                shadowPass3left3.add(sh_sq)
            elif i==5:
                pass3right1.add(sq)
                shadowPass3right1.add(sh_sq)
            elif i==6:
                sq.next_to(pass3right1[0],RIGHT,buff=0)
                pass3right1.add(sq)
                sh_sq.next_to(shadowPass3right1[0],RIGHT,buff=0)
                shadowPass3right1.add(sh_sq)
            elif i==7:
                pass3right2.add(sq)
                shadowPass3right2.add(sh_sq)
            elif i==8:
                pass3right3.add(sq)
                shadowPass3right3.add(sh_sq)
            elif i==9:
                sq.next_to(pass3right2[0],RIGHT,buff=0)
                pass3right3.add(sq)
                sh_sq.next_to(shadowPass3right3[0],RIGHT,buff=0)
                shadowPass3right3.add(sh_sq)

        pass3left1.next_to(arrow7,DOWN,buff=0)
        shadowPass3left1.next_to(arrow7,DOWN,buff=0)
        pass3left2.next_to(arrow8,DOWN,buff=0)
        shadowPass3left2.next_to(arrow8,DOWN,buff=0)
        pass3left3.next_to(arrow9,DOWN,buff=0)
        shadowPass3left3.next_to(arrow9,DOWN,buff=0)
        pass3right1.next_to(arrow10,DOWN,buff=0)
        shadowPass3right1.next_to(arrow10,DOWN,buff=0)
        pass3right2.next_to(arrow11,DOWN,buff=0)
        shadowPass3right2.next_to(arrow11,DOWN,buff=0)
        pass3right3.next_to(arrow12,DOWN,buff=0)
        shadowPass3right3.next_to(arrow12,DOWN,buff=0)
        self.play(
            Create(pass3left1),
            Create(shadowPass3left1),
            Create(pass3left2),
            Create(shadowPass3left2),
            Create(pass3left3),
            Create(shadowPass3left3),
            Create(pass3right1),
            Create(shadowPass3right1),
            Create(pass3right2),
            Create(shadowPass3right2),
            Create(pass3right3),
            Create(shadowPass3right3),
        )

        # swap the first two boxes
        self.swap(pass3left1,shadowPass3left1)
        pass3left1[0], pass3left1[1] = pass3left1[1], pass3left1[0]
        shadowPass3left1[0],shadowPass3left1[1] = shadowPass3left1[1], shadowPass3left1[0]

        # amimate second set of boxes
        self.play(
            pass3left2.animate.set_color(GREEN),
            shadowPass3left2.animate.set_color(GREEN)
        )

        #animate third set of boxes
        self.swap(pass3left3,shadowPass3left3)
        pass3left3[0], pass3left3[1] = pass3left3[1], pass3left3[0]
        shadowPass3left3[0],shadowPass3left3[1] = shadowPass3left3[1], shadowPass3left3[0]

        # animate fourth set of boxes
        self.swap(pass3right1,shadowPass3right1)
        pass3right1[0], pass3right1[1] = pass3right1[1], pass3right1[0]
        shadowPass3right1[0],shadowPass3right1[1] = shadowPass3right1[1], shadowPass3right1[0]

        # animate fifth set of boxes
        self.play(
            pass3right2.animate.set_color(GREEN),
            shadowPass3right2.animate.set_color(GREEN)
        )

        # animate sixth set of boxes
        self.swap(pass3right3,shadowPass3right3)
        pass3right3[0], pass3right3[1] = pass3right3[1], pass3right3[0]
        shadowPass3right3[0],shadowPass3right3[1] = shadowPass3right3[1], shadowPass3right3[0]

        # swiping everything to top
        everyThing.add(
            pass3left1,pass3left2,pass3left3,
            shadowPass3left1,shadowPass3left2,shadowPass3left3,
            pass3right1,pass3right2,pass3right3,
            shadowPass3right1,shadowPass3right2,shadowPass3right3,
            arrow7,arrow8,arrow9,arrow10,arrow11,arrow12
        )
        self.play(everyThing.animate.shift(UP * 3))

        # drawing the arrows
        arrow13 = Arrow(start=UP, end=DOWN, color=RED,tip_length=0.7).next_to(pass3left1, DOWN,buff=0).rotate(PI / 7).shift(RIGHT*0.3)
        arrow14 = Arrow(start=UP, end=DOWN, color=RED).next_to(pass3left2, DOWN,buff=0).rotate(-PI / 7).shift(LEFT*0.3)
        arrow15 = Arrow(start=UP, end=DOWN ,color=RED).next_to(pass3left3,DOWN,buff=0).rotate(PI / 7).shift(RIGHT*0.3)
        arrow16 = Arrow(start=UP, end=DOWN ,color=RED).next_to(pass3right1,DOWN,buff=0).rotate(-PI / 7).shift(LEFT*0.3)
        arrow17 = Arrow(start=UP, end=DOWN ,color=RED).next_to(pass3right2,DOWN,buff=0).rotate(PI / 7).shift(RIGHT*0.3)
        arrow18 = Arrow(start=UP, end=DOWN ,color=RED).next_to(pass3right3,DOWN,buff=0).rotate(-PI / 7).shift(LEFT*0.3)
        self.play(
            Create(arrow13),
            Create(arrow14),
            Create(arrow15),
            Create(arrow16),
            Create(arrow17),
            Create(arrow18),
        )

        # first set blocks
        self.play(shadowPass3left1[0].animate.set_color(WHITE).shift(DOWN * 2.5+RIGHT*0.8))
        self.play(shadowPass3left1[1].animate.set_color(WHITE).next_to(shadowPass3left1[0],RIGHT,buff=0))
        self.play(shadowPass3left2[0].animate.set_color(WHITE).next_to(shadowPass3left1[1],RIGHT,buff=0))

        # second set of blocks
        self.play(shadowPass3left3[0].animate.set_color(WHITE).shift(DOWN * 2.5))
        self.play(shadowPass3right1[0].animate.set_color(WHITE).next_to(shadowPass3left3[0],RIGHT,buff=0))
        self.play(shadowPass3right1[1].animate.set_color(WHITE).next_to(shadowPass3right1[0],RIGHT,buff=0))
        self.play(shadowPass3left3[1].animate.set_color(WHITE).next_to(shadowPass3right1[1],RIGHT,buff=0))

        # third set of blocks
        self.play(shadowPass3right3[0].animate.set_color(WHITE).shift(DOWN * 2.5+LEFT*1.5))
        self.play(shadowPass3right2[0].animate.set_color(WHITE).next_to(shadowPass3right3[0],RIGHT,buff=0))
        self.play(shadowPass3right3[1].animate.set_color(WHITE).next_to(shadowPass3right2[0],RIGHT,buff=0))

        # move everything to top
        everyThing.add(arrow13,arrow14,arrow15,arrow16,arrow17,arrow18)
        self.play(everyThing.animate.shift(UP * 3))

        left =[12,23,45]
        center =[11,31,78,99]
        right =[22,34,44]
        leftSquares = VGroup()
        shadowLeft = VGroup(shadowPass3left1[0],shadowPass3left1[1],shadowPass3left2[0])
        rightSquares = VGroup()
        rightSquares2 = VGroup()
        shadowCenter = VGroup(shadowPass3left3[0],shadowPass3right1[0],shadowPass3right1[1],shadowPass3left3[1])
        centerSquares = VGroup()
        shadowRight = VGroup(shadowPass3right3[0],shadowPass3right2[0],shadowPass3right3[1])

        for i, num in enumerate(left):
            sq = Square(side_length=0.8)
            sq_text = Text(str(num), font_size=24)
            sq.add(sq_text)
            if i == 0:
                leftSquares.add(sq)
            else:
                sq.next_to(leftSquares[i - 1], RIGHT, buff=0)
                leftSquares.add(sq)

        for i, num in enumerate(right):
            sq = Square(side_length=0.8)
            sq_text = Text(str(num), font_size=24)
            sq.add(sq_text)
            sq_r = Square(side_length=0.8)
            sq_text_r = Text(str(num), font_size=24)
            sq_r.add(sq_text_r)
            if i == 0:
                rightSquares.add(sq)
                rightSquares2.add(sq_r)
            else:
                sq.next_to(rightSquares[i - 1], RIGHT, buff=0)
                sq_r.next_to(rightSquares2[i - 1], RIGHT, buff=0)
                rightSquares.add(sq)
                rightSquares2.add(sq_r)


        for i, num in enumerate(center):
            sq = Square(side_length=0.8)
            sq_text = Text(str(num), font_size=24)
            sq.add(sq_text)
            if i == 0:
                centerSquares.add(sq)
            else:
                sq.next_to(centerSquares[i - 1], RIGHT, buff=0)
                centerSquares.add(sq)

        leftSquares.next_to(shadowLeft[0],RIGHT,buff=0).shift(LEFT*0.8)
        rightSquares.next_to(shadowRight[0],RIGHT,buff=0).shift(LEFT*0.8)
        centerSquares.next_to(shadowCenter[0],RIGHT,buff=0).shift(LEFT*0.8)
        self.play(
            Create(leftSquares),
            Create(rightSquares),
            Create(centerSquares),
        )
        arrow19 = Arrow(start=UP, end=DOWN ,color=RED).next_to(leftSquares,DOWN,buff=0).rotate(PI / 4)
        arrow20 = Arrow(start=UP, end=DOWN ,color=RED).next_to(centerSquares,DOWN,buff=0)
        arrow21 = Arrow(start=UP, end=DOWN ,color=RED).next_to(rightSquares,DOWN,buff=0)
        rightSquares2.next_to(arrow21,DOWN,buff=0)
        self.play(
            Create(arrow19),
            Create(arrow20),
            Create(arrow21),
        )

        self.play(shadowCenter[0].animate.next_to(arrow19,DOWN,buff=0.3))
        self.play(shadowLeft[0].animate.next_to(shadowCenter[0],RIGHT,buff=0))
        self.play(shadowLeft[1].animate.next_to(shadowLeft[0],RIGHT,buff=0))
        self.play(shadowCenter[1].animate.next_to(shadowLeft[1], RIGHT, buff=0))
        self.play(shadowLeft[2].animate.next_to(shadowCenter[1], RIGHT, buff=0))
        self.play(shadowCenter[2].animate.next_to(shadowLeft[2], RIGHT, buff=0))
        self.play(shadowCenter[3].animate.next_to(shadowCenter[2], RIGHT, buff=0))
        self.play(Create(rightSquares2))

        everyThing.add(
            arrow19,arrow20,arrow21,
            leftSquares,rightSquares,centerSquares,
            shadowLeft,shadowCenter,shadowRight,
            rightSquares2,
        )
        self.play(everyThing.animate.shift(UP*3))

        arrow22 = Arrow(start=UP, end=DOWN ,color=RED).next_to(rightSquares2,DOWN,buff=0)
        arrow23 = Arrow(start=UP, end=DOWN ,color=RED).next_to(shadowCenter[1],DOWN,buff=0).rotate(PI / 4)
        self.play(Create(arrow22),Create(arrow23))

        secondlastleft = [11,12,23,31,45,78,99]
        secondlastright = [22,34,44]
        secondlastleftSquares = VGroup()
        shadowlastLeft = VGroup()
        secondlastrightSquares = VGroup()
        shadowlastright = VGroup()

        for i, num in enumerate(secondlastleft):
            sq = Square(side_length=0.8)
            sq_text = Text(str(num), font_size=24)
            sq.add(sq_text)
            sh_sq = Square(side_length=0.8)
            sh_text = Text(str(num), font_size=24)
            sh_sq.add(sh_text)
            if i == 0:
                secondlastleftSquares.add(sq)
                shadowlastLeft.add(sh_sq)
            else:
                sq.next_to(secondlastleftSquares[i - 1], RIGHT, buff=0)
                sh_sq.next_to(shadowlastLeft[i - 1], RIGHT, buff=0)
                secondlastleftSquares.add(sq)
                shadowlastLeft.add(sh_sq)

        for i, num in enumerate(secondlastright):
            sq = Square(side_length=0.8)
            sq_text = Text(str(num), font_size=24)
            sq.add(sq_text)
            sh_sq = Square(side_length=0.8)
            sh_text = Text(str(num), font_size=24)
            sh_sq.add(sh_text)
            if i == 0:
                secondlastrightSquares.add(sq)
                shadowlastright.add(sh_sq)
            else:
                sq.next_to(secondlastrightSquares[i - 1], RIGHT, buff=0)
                sh_sq.next_to(shadowlastright[i - 1], RIGHT, buff=0)
                secondlastrightSquares.add(sq)
                shadowlastright.add(sh_sq)

        secondlastleftSquares.next_to(shadowCenter[0],RIGHT,buff=0).shift(LEFT*0.8)
        shadowlastLeft.next_to(shadowCenter[0],RIGHT,buff=0).shift(LEFT*0.8)
        secondlastrightSquares.next_to(arrow21,DOWN,buff=0)
        shadowlastright.next_to(arrow21,DOWN,buff=0)

        animation_order = [
            shadowlastLeft[1],
            shadowlastright[0],
            shadowlastLeft[2],
            shadowlastLeft[3],
            shadowlastright[1],
            shadowlastright[2],
            shadowlastLeft[4],
            shadowlastLeft[5],
            shadowlastLeft[6],
        ]

        # Initial reference position
        self.play(shadowlastLeft[0].animate.next_to(arrow22,DOWN,buff=0).shift(LEFT*9))
        current_position = shadowlastLeft[0]

        # Loop through the list and animate each square
        for square in animation_order:
            self.play(square.animate.next_to(current_position, RIGHT, buff=0))
            current_position = square
        self.wait(20)