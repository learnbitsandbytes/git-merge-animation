from manim import *


def git_commit(radius=0.5):
    commit = Circle(radius)
    commit.set_stroke(color=BLACK, width=8)
    commit.set_fill(RED, opacity=0.8)
    return commit


def get_branch_connection(commit1, commit7):
    p1 = commit1.get_top()
    p1b = p1 + [0, 1, 0]

    p2 = commit7.get_bottom() + [0, -2, 0]
    p2b = p2 + [0, 2, 0]

    bezier = CubicBezier(p1, p1b, p2, p2b).set_stroke(width=8, color=BLACK)

    return bezier


def get_commit_connection(commit1, commit2):
    commit_connection = Line(commit1.get_top(), commit2.get_bottom()).set_stroke(
        width=8, color=BLACK
    )
    return commit_connection


class Merge(Scene):
    def construct(self):
        commit1 = git_commit().set_x(-2).set_y(-8)
        commit2 = git_commit().set_x(-2).set_y(-6)
        commit3 = git_commit().set_x(-2).set_y(-4)
        commit4 = git_commit().set_x(-2).set_y(-2)
        commit5 = git_commit().set_x(-2).set_y(0)

        commit7 = git_commit().set_x(2).set_y(-5)
        commit8 = git_commit().set_x(2).set_y(-3)
        commit9 = git_commit().set_x(2).set_y(-1)
        # commit10 = git_commit().set_x(0).set_y(1)

        line1 = get_commit_connection(commit1, commit2)
        line2 = get_commit_connection(commit2, commit3)
        line3 = get_commit_connection(commit3, commit4)
        line4 = get_commit_connection(commit4, commit5)

        line6 = get_commit_connection(commit7, commit8)
        line7 = get_commit_connection(commit8, commit9)

        bezier = get_branch_connection(commit1, commit7)

        self.add(
            commit1,
            commit2,
            commit3,
            commit4,
            commit5,
            commit7,
            commit8,
            commit9,
            line1,
            line2,
            line3,
            line4,
            line6,
            line7,
            bezier,
        )

        merge = (
            Text("Merge")
            .scale(3)
            .set_stroke(color=BLACK, width=8)
            .set_fill(BLACK)
            .set_y(6)
        )
        self.play(Create(merge))

        self.wait(1)

        commit11 = git_commit().set_x(-2).set_y(4).set_fill(BLUE, opacity=0.8)
        line9 = get_commit_connection(commit5, commit11)
        bezier2 = get_branch_connection(commit9, commit11)

        self.play(
            AnimationGroup(
                Create(bezier2),
                Create(line9),
                Succession(
                    Wait(0.5), FadeIn(commit11)
                ),  # Waits 1.5 seconds, then starts
                lag_ratio=0,  # Forces simultaneous group start
            )
        )

        self.wait(1)

        self.play(
            line1.animate.set_stroke(color=YELLOW, width=10),
            line2.animate.set_stroke(color=YELLOW, width=10),
            line3.animate.set_stroke(color=YELLOW, width=10),
            line4.animate.set_stroke(color=YELLOW, width=10),
            line6.animate.set_stroke(color=YELLOW, width=10),
            line7.animate.set_stroke(color=YELLOW, width=10),
            line9.animate.set_stroke(color=YELLOW, width=10),
            bezier.animate.set_stroke(color=YELLOW, width=10),
            bezier2.animate.set_stroke(color=YELLOW, width=10),
        )

        self.wait(1)
        self.wait(1)

        self.play(
            line1.animate.set_stroke(color=RED, width=14),
            line2.animate.set_stroke(color=BLACK, width=10),
            line3.animate.set_stroke(color=BLACK, width=10),
            line4.animate.set_stroke(color=BLACK, width=10),
            line6.animate.set_stroke(color=BLACK, width=10),
            line7.animate.set_stroke(color=BLACK, width=10),
            line9.animate.set_stroke(color=BLACK, width=10),
            bezier.animate.set_stroke(color=RED, width=14),
            bezier2.animate.set_stroke(color=BLACK, width=10),
        )

        self.wait(1)

        self.play(
            line1.animate.set_stroke(color=BLACK, width=14),
            line9.animate.set_stroke(color=RED, width=10),
            bezier.animate.set_stroke(color=BLACK, width=14),
            bezier2.animate.set_stroke(color=RED, width=10),
        )

        self.wait(1)


class Rebase(Scene):
    def construct(self):
        commit1 = git_commit().set_x(-2).set_y(-8)
        commit2 = git_commit().set_x(-2).set_y(-6)
        commit3 = git_commit().set_x(-2).set_y(-4)
        commit4 = git_commit().set_x(-2).set_y(-2)
        commit5 = git_commit().set_x(-2).set_y(0)

        commit7 = git_commit().set_x(2).set_y(-5)
        commit8 = git_commit().set_x(2).set_y(-3)
        commit9 = git_commit().set_x(2).set_y(-1)

        line1 = get_commit_connection(commit1, commit2)
        line2 = get_commit_connection(commit2, commit3)
        line3 = get_commit_connection(commit3, commit4)
        line4 = get_commit_connection(commit4, commit5)

        line6 = get_commit_connection(commit7, commit8)
        line7 = get_commit_connection(commit8, commit9)

        bezier = get_branch_connection(commit1, commit7)

        self.add(
            commit1,
            commit2,
            commit3,
            commit4,
            commit5,
            commit7,
            commit8,
            commit9,
            line1,
            line2,
            line3,
            line4,
            line6,
            line7,
            bezier,
        )

        rebase = (
            Text("Rebase")
            .scale(3)
            .set_stroke(color=BLACK, width=8)
            .set_fill(BLACK)
            .set_y(10)
        )
        self.play(Create(rebase))
        self.wait(1)
        commit7_copy = commit7.copy()
        commit8_copy = commit8.copy()
        commit9_copy = commit9.copy()

        self.play(
            AnimationGroup(
                commit7_copy.animate.set_x(-2).set_y(2).set_fill(BLUE),
                commit8_copy.animate.set_x(-2).set_y(4).set_fill(BLUE),
                commit9_copy.animate.set_x(-2).set_y(6).set_fill(BLUE),
                run_time=3,
            )
        )
        line8 = get_commit_connection(commit7_copy, commit8_copy)
        line9 = get_commit_connection(commit8_copy, commit9_copy)
        line10 = get_commit_connection(commit5, commit7_copy)
        self.play(Create(line8), Create(line9), Create(line10))
        self.wait(1)

        rect2 = (
            Rectangle(width=2, height=6)
            .set_stroke(color=RED, width=8)
            .set_x(-2)
            .set_y(4)
        )

        self.play(Create(rect2), run_time=3)

        self.play(
            line1.animate.set_stroke(color=YELLOW, width=10),
            line2.animate.set_stroke(color=YELLOW, width=10),
            line3.animate.set_stroke(color=YELLOW, width=10),
            line4.animate.set_stroke(color=YELLOW, width=10),
            line8.animate.set_stroke(color=YELLOW, width=10),
            line9.animate.set_stroke(color=YELLOW, width=10),
            line10.animate.set_stroke(color=YELLOW, width=10),
        )
        self.play(Uncreate(rect2), run_time=1)
        self.remove(rect2)
        self.wait(2)


class Title(Scene):
    def construct(self):
        text = (
            Text("Git Basics").scale(3).set_stroke(color=BLACK, width=8).set_fill(BLACK)
        )
        self.play(Create(text))

        self.play(text.animate.set_y(6))

        merge = (
            Text("Merge")
            .scale(2)
            .set_stroke(color=BLACK, width=8)
            .set_fill(BLACK)
            .set_y(2)
        )
        rebase = (
            Text("Rebase")
            .scale(2)
            .set_stroke(color=BLACK, width=8)
            .set_fill(BLACK)
            .set_y(-2)
        )
        vs = Text("VS").scale(2).set_stroke(color=BLACK, width=8).set_fill(BLACK)

        self.play(Create(merge))

        self.play(Create(vs))

        self.play(Create(rebase))
