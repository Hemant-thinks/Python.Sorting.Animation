from manim import *


class BubbleSort(Scene):
    def construct(self):
        # Initial numbers to be sorted
        numbers = [23, 12, 45, 99, 11, 31, 78, 34, 44]
        boxes = VGroup()

        # Create square boxes with text inside
        for i in range(len(numbers)):
            sq = Square(side_length=1)
            sq_txt = Text(str(numbers[i]))
            sq_txt.move_to(sq.get_center())
            sq.add(sq_txt)

            if i == 0:
                boxes.add(sq)
            else:
                sq.next_to(boxes[i - 1], RIGHT, buff=0.1)

            boxes.add(sq)

        # Center the boxes on the screen
        boxes.center()
        self.play(Write(boxes))

        # Create arrows and labels only once
        arrow1 = Arrow(start=DOWN, end=UP, buff=0.1, color=RED)
        text1 = Text("i", font_size=20)

        arrow2 = Arrow(start=DOWN, end=UP, buff=0.1, color=GREEN)
        text2 = Text("i+1", font_size=20)

        # Position arrows initially
        arrow1.next_to(boxes[0], DOWN, buff=0.1)
        text1.next_to(arrow1, DOWN)
        arrow2.next_to(boxes[1], DOWN, buff=0.1)
        text2.next_to(arrow2, DOWN)

        # Display arrows and text labels
        self.play(Write(arrow1), Write(text1), Write(arrow2), Write(text2))

        # Bubble Sort Algorithm Animation
        for j in range(len(numbers) - 1, 0, -1):
            passtext = Text(f"Pass {len(numbers) - j}", font_size=24, color=BLUE)
            passtext.to_edge(UP)
            self.play(Write(passtext))

            for i in range(j):
                # Move arrows to the current indices
                self.play(
                    arrow1.animate.next_to(boxes[i], DOWN, buff=0.1),
                    arrow2.animate.next_to(boxes[i + 1], DOWN, buff=0.1),
                    text1.animate.next_to(boxes[i], DOWN, buff=2),
                    text2.animate.next_to(boxes[i+1], DOWN, buff=2),
                )

                # Highlight current comparison
                self.play(
                    boxes[i].animate.set_fill(YELLOW),
                    boxes[i + 1].animate.set_fill(YELLOW)
                )

                # Perform swap if necessary
                if numbers[i] > numbers[i + 1]:
                    self.play(
                        boxes[i].animate.set_fill(RED),
                        boxes[i + 1].animate.set_fill(RED)
                    )
                    # Swap values in the numbers list
                    numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]

                    # Create curved paths for swapping animation
                    path1 = ArcBetweenPoints(
                        boxes[i].get_center(),
                        boxes[i + 1].get_center(),
                        angle=PI / 2
                    )
                    path2 = ArcBetweenPoints(
                        boxes[i + 1].get_center(),
                        boxes[i].get_center(),
                        angle=-PI / 2
                    )

                    # Animate the swap along curved paths
                    self.play(
                        MoveAlongPath(boxes[i], path1),
                        MoveAlongPath(boxes[i + 1], path2)
                    )

                    # Swap their places visually
                    boxes[i], boxes[i + 1] = boxes[i + 1], boxes[i]

                # Reset fill colors after comparison
                self.play(
                    boxes[i].animate.set_fill(WHITE),
                    boxes[i + 1].animate.set_fill(WHITE)
                )

            # Remove pass text and mark the sorted element
            self.remove(passtext)
            self.play(boxes[j].animate.set_fill(GREEN))

        # Highlight the fully sorted list
        final_text = Text("Sorting Completed!", font_size=36, color=YELLOW)
        final_text.to_edge(UP)
        surr = SurroundingRectangle(boxes, color=BLUE)
        self.play(
            Write(surr),
            boxes[0].animate.set_fill(GREEN),
            Write(final_text)
        )

        # Scale animation for the final view
        all_elements = VGroup(surr, boxes, final_text)
        self.play(all_elements.animate.scale(1.2))
        self.wait(5)