Animation
=========

An ``Animation`` changes one mobject over a stretch of time. You create it with the
mobject it acts on, and pass it to ``Scene.play()``, which runs it
(see :doc:`../scene/index`).

All of the animations on this page are available after ``from manimlib import *``,
and their source code is in the ``manimlib/animation/`` folder, except for
``ClockPassesTime``, which is in ``manimlib/mobject/svg/drawings.py``.

.. code-block:: python

    from manimlib import *

    class FirstAnimations(Scene):
        def construct(self):
            square = Square()
            circle = Circle()

            self.play(ShowCreation(square))
            self.play(ReplacementTransform(square, circle), run_time=2)
            self.play(circle.animate.set_fill(BLUE, opacity=0.5))
            self.play(FadeOut(circle, shift=DOWN))

A mobject that isn't in the scene yet is added when its animation begins, so
there is no need to call ``self.add()`` first.


Common parameters
-----------------

These are the parameters of the base class ``Animation``. Most of the animations
below pass extra keyword arguments on to it, so they accept these too.

- ``run_time``
    Duration in seconds. The default is ``1.0``, but some animations choose their
    own, such as ``Rotating`` (``5.0``) or ``DrawBorderThenFill`` (``2.0``).

- ``time_span``
    A tuple ``(start, end)`` in seconds. The animation only happens between those
    two times, and ``run_time`` is extended to ``end`` if it is shorter.
    ``MoveAlongPath``, ``PhaseFlow``, ``ShowIncreasingSubsets`` and the classes based on
    it don't follow ``time_span``, and run for the whole ``run_time``.

- ``lag_ratio``
    How the animation is spread over the mobject and its submobjects. With ``0``
    (the default) they all move together, with ``1`` each one starts when the
    previous one is finished, and values in between make them overlap.

- ``rate_func``
    A function from ``[0, 1]`` to a progress value, which controls the pacing.
    The default is ``smooth``. See `Rate functions`_.

- ``remover``
    (``True`` or ``False``) Whether to remove the mobject from the scene when the
    animation is finished.

- ``final_alpha_value``
    The progress value that the mobject is left at when the animation is finished.
    The default is ``1.0``.

- ``suspend_mobject_updating``
    (``True`` or ``False``) Whether to pause the updaters of the mobject during
    the animation. The default is ``False``.

- ``name``
    The name shown in the progress bar.

``run_time``, ``rate_func`` and ``lag_ratio`` can also be passed to
``Scene.play()``, which applies them to every animation in that call.
A value of ``0`` is ignored there, so pass ``lag_ratio=0`` to the animation instead.
``time_span`` can't, it has to be given to the animation itself:

.. code-block:: python

    class TimingExample(Scene):
        def construct(self):
            squares = VGroup(*(Square() for _ in range(3)))
            squares.arrange(RIGHT)
            title = Text("Three squares")
            title.to_edge(UP)

            self.play(
                ShowCreation(squares, lag_ratio=0.5, run_time=3),
                FadeIn(title, time_span=(2, 3)),
            )
            self.play(
                squares.animate.scale(0.5),
                title.animate.set_color(YELLOW),
                run_time=2,
                rate_func=there_and_back,
            )


Animating methods
-----------------

Put ``.animate`` before a method of a mobject to animate the change that the method
makes. Calls can be chained, and they become a single animation.

.. code-block:: python

    class AnimateExample(Scene):
        def construct(self):
            square = Square()
            self.add(square)

            self.play(square.animate.shift(2 * RIGHT).set_color(BLUE))
            # Arguments for the animation go right after animate
            self.play(square.animate(run_time=2, path_arc=PI).shift(4 * LEFT))

``.animate`` interpolates between the first and the last state of the mobject. It
doesn't know how the method got there, so rotating by 180 degrees this way moves each
point in a straight line through the center. Use ``Rotate`` when you want to see the
turn.

.. note::

    Use only one ``.animate`` for each mobject in a ``play`` call. When there are two,
    such as ``self.play(m.animate.shift(UP), m.animate.scale(2))``, the last one
    overrides the other. Chain the methods instead.


Creation
--------

- ``ShowCreation(mobject)``
    Draw the mobject along its path. The default ``lag_ratio`` is ``1``, so
    submobjects are drawn one after another.

- ``Uncreate(mobject)``
    The reverse of ``ShowCreation``. It removes the mobject at the end.

- ``DrawBorderThenFill(vmobject)``
    Draw the outline first and then fill it in. ``stroke_width`` and
    ``stroke_color`` set the look of the outline.

- ``Write(vmobject)``
    ``DrawBorderThenFill`` for text and formulas. ``run_time`` and ``lag_ratio``
    are chosen from the number of characters if you don't pass them.

- ``ShowIncreasingSubsets(group)``
    Show the first submobject of the group, then the first two, and so on.

- ``ShowSubmobjectsOneByOne(group)``
    Show one submobject at a time, each one replacing the previous one. It currently stops
    at the second to last submobject, so the last one is never shown.

- ``AddTextWordByWord(string_mobject)``
    Add the pieces that a ``Text`` or ``Tex`` is grouped into one after another.
    ``time_per_word`` is the time for each piece.


Fading
------

- ``FadeIn(mobject, shift=ORIGIN, scale=1)``
    Fade in, while moving along the vector ``shift`` and growing by the factor ``scale``.

- ``FadeOut(mobject, shift=ORIGIN, scale=1)``
    Fade out in the same way and remove the mobject. The mobject itself is put back in
    its original state, so it can be shown again later.

- ``FadeInFromPoint(mobject, point)``, ``FadeOutToPoint(mobject, point)``
    Fade in while growing out of a point, or fade out while shrinking into it.

- ``FadeTransform(mobject, target_mobject)``
    Cross-fade from one mobject to another, while moving and stretching the first to
    the place of the second. Pass ``stretch=False`` to keep the proportions.

- ``FadeTransformPieces(mobject, target_mobject)``
    ``FadeTransform`` applied to each pair of submobjects.

- ``VFadeIn(vmobject)``, ``VFadeOut(vmobject)``, ``VFadeInThenOut(vmobject)``
    Only change the opacity, so the mobject can be moved by something else (such as an
    updater) at the same time. These only work for ``VMobject``.


Growing
-------

- ``GrowFromPoint(mobject, point)``
    Grow the mobject out of a point. ``point_color`` sets the color it starts with.

- ``GrowFromCenter(mobject)``
    Grow the mobject from its center.

- ``GrowFromEdge(mobject, edge)``
    Grow the mobject from an edge or a corner, such as ``LEFT`` or ``UR``.

- ``GrowArrow(arrow)``
    Grow an arrow from its start.


Transform
---------

- ``Transform(mobject, target_mobject)``
    Change the mobject until it looks like the target.

- ``ReplacementTransform(mobject, target_mobject)``
    The same animation, but the mobject in the scene is replaced by the target.

- ``TransformFromCopy(mobject, target_mobject)``
    Transform a copy of the mobject to the target. The original stays where it is.

- ``MoveToTarget(mobject)``
    Transform to ``mobject.target``, which is created by ``mobject.generate_target()``.

- ``Restore(mobject)``
    Transform back to the state saved by ``mobject.save_state()``.

- ``CyclicReplace(*mobjects)``
    Move each mobject to the place of the next one, and the last to the place of the first.
    ``Swap`` is another name for it.

``Transform`` takes ``path_arc``, the angle of the arc that points move along. The
default ``0`` is a straight line.

The difference between the first two is which mobject you use afterwards:

.. code-block:: python

    class TransformExample(Scene):
        def construct(self):
            square = Square()
            circle = Circle()
            triangle = Triangle()

            # square is still the mobject in the scene,
            # it just looks like a circle now
            self.play(Transform(square, circle))
            self.play(square.animate.shift(LEFT))

            # square is replaced by triangle, so go on with triangle
            self.play(ReplacementTransform(square, triangle))
            self.play(triangle.animate.shift(RIGHT))

``generate_target`` is useful when the change takes several steps to describe:

.. code-block:: python

    class MoveToTargetExample(Scene):
        def construct(self):
            dots = VGroup(*(Dot() for _ in range(5)))
            dots.arrange(RIGHT)
            self.add(dots)

            dots.generate_target()
            dots.target.arrange(DOWN, buff=0.5)
            dots.target.set_color(TEAL)
            self.play(MoveToTarget(dots, lag_ratio=0.1))

The following animations build the target by applying something to the mobject:

- ``ApplyMethod(method, *args)``
    The older form of ``.animate``, such as ``ApplyMethod(square.shift, UP)``.

- ``ApplyFunction(function, mobject)``
    ``function`` takes a copy of the mobject and must return a mobject.

- ``ApplyPointwiseFunction(function, mobject)``
    Apply a function from point to point to all points of the mobject.

- ``ApplyPointwiseFunctionToCenter(function, mobject)``
    Move the mobject to the image of its center under the function.

- ``ApplyMatrix(matrix, mobject)``
    Apply a 2x2 or 3x3 matrix.

- ``ApplyComplexFunction(function, mobject)``
    Apply a complex function, with the xy plane as the complex plane.

- ``FadeToColor(mobject, color)``, ``ScaleInPlace(mobject, scale_factor)``, ``ShrinkToCenter(mobject)``
    Change the color or the size.

- ``TurnInsideOut(mobject)``
    Transform the mobject to itself with its points in reverse order.


Transforming matching parts
---------------------------

- ``TransformMatchingShapes(source, target)``
    Pieces that have the same shape in both mobjects move to their new places, and the
    rest fades. ``TransformMatchingParts`` is another name for it.

- ``TransformMatchingStrings(source, target)``
    Works with ``Text`` and ``Tex``, and matches the longest substrings they have in
    common. ``TransformMatchingTex`` is another name for it.

Both take ``matched_pairs``, a list of pairs of submobjects that should be matched.
``TransformMatchingStrings`` also takes ``matched_keys``, a list of substrings that
should be matched, and ``key_map``, a dictionary from substrings of the source to
substrings of the target.

.. code-block:: python

    class MatchingExample(Scene):
        def construct(self):
            source = Text("the morse code")
            target = Text("here come dots")
            self.play(Write(source))
            self.play(TransformMatchingShapes(source, target, path_arc=PI / 2))

            left = Text("a + b = c")
            right = Text("a = c - b")
            self.play(FadeOut(target), FadeIn(left))
            self.play(TransformMatchingStrings(left, right, key_map={"+": "-"}))


Indication
----------

- ``Indicate(mobject)``
    Enlarge and recolor the mobject, then return it to normal. It takes ``scale_factor``
    and ``color``.

- ``FocusOn(focus_point)``
    Shrink a large spot down to a point or mobject.

- ``Flash(point)``
    Short lines burst out of a point or mobject. It takes ``color``, ``line_length``,
    ``num_lines`` and ``flash_radius``.

- ``CircleIndicate(mobject)``
    Show a circle around the mobject for a moment.

- ``FlashAround(mobject)``, ``FlashUnder(mobject)``
    A flash of light travels around the mobject, or under it.

- ``ShowPassingFlash(mobject)``, ``VShowPassingFlash(vmobject)``
    Only show a sliver of the path, which travels from its start to its end.
    ``time_width`` is the length of the sliver as a part of the path. The second one
    has soft ends.

- ``ShowCreationThenDestruction(vmobject)``, ``ShowCreationThenFadeOut(mobject)``
    Draw the mobject and then make it disappear.

- ``ShowPassingFlashAround(mobject)``, ``ShowCreationThenDestructionAround(mobject)``, ``ShowCreationThenFadeAround(mobject)``
    The animations above, applied to a rectangle surrounding the mobject.

- ``ApplyWave(mobject)``
    Send a wave through the mobject. It takes ``direction`` and ``amplitude``.

- ``WiggleOutThenIn(mobject)``
    Enlarge and wiggle the mobject. It takes ``scale_value``, ``rotation_angle`` and
    ``n_wiggles``.

- ``FlashyFadeIn(vmobject)``
    Fade in while a flash travels along the outline.

- ``Broadcast(focal_point)``
    Circles spread out from a point. It takes ``big_radius``, ``n_circles`` and ``color``.

.. code-block:: python

    class IndicationExample(Scene):
        def construct(self):
            text = Text("Look here")
            self.add(text)
            self.play(Indicate(text))
            self.play(FlashAround(text))
            self.play(Flash(text.get_corner(UR), color=RED))


Movement and rotation
---------------------

- ``MoveAlongPath(mobject, path)``
    Move the center of the mobject along a ``VMobject``.

- ``Rotate(mobject, angle=PI, axis=OUT)``
    Rotate about the center in one second, with ``smooth`` pacing.

- ``Rotating(mobject, angle=TAU, axis=OUT)``
    Rotate at a constant speed, by default a full turn in five seconds.

- ``Homotopy(homotopy, mobject)``
    ``homotopy`` is a function from ``(x, y, z, t)`` to ``(x', y', z')``, where ``t`` goes
    from 0 to 1. ``SmoothedVectorizedHomotopy`` also smooths the resulting curves.

- ``ComplexHomotopy(complex_homotopy, mobject)``
    The same for a function from ``(z, t)`` to a complex number.

- ``PhaseFlow(function, mobject)``
    Let the points of the mobject flow along the vector field ``function``.

- ``ClockPassesTime(clock)``
    Turn the hands of a ``Clock``. It takes ``hours_passed``.

``Rotate`` and ``Rotating`` also take ``about_point`` and ``about_edge``.

.. code-block:: python

    class MovementExample(Scene):
        def construct(self):
            circle = Circle(radius=2)
            dot = Dot(circle.get_start(), fill_color=YELLOW)
            square = Square(side_length=1)
            self.add(circle, dot, square)
            self.play(
                MoveAlongPath(dot, circle, rate_func=linear),
                Rotate(square, 90 * DEG),
                run_time=3,
            )


Numbers and updates
-------------------

- ``ChangeDecimalToValue(decimal_mob, target_number)``
    Count from the current value of a ``DecimalNumber`` to another one.

- ``CountInFrom(decimal_mob, source_number=0)``
    Count from ``source_number`` to the current value.

- ``ChangingDecimal(decimal_mob, number_update_func)``
    ``number_update_func`` gives the value for each progress value between 0 and 1.

- ``UpdateFromFunc(mobject, update_function)``
    Call ``update_function(mobject)`` on every frame.

- ``UpdateFromAlphaFunc(mobject, update_function)``
    Call ``update_function(mobject, alpha)`` on every frame, where ``alpha`` is the
    progress value.

- ``MaintainPositionRelativeTo(mobject, tracked_mobject)``
    Keep the mobject at the same distance from another one that is moving.

.. code-block:: python

    class NumberExample(Scene):
        def construct(self):
            number = DecimalNumber(0)
            square = Square()
            square.next_to(number, DOWN)
            self.add(number, square)
            self.play(
                ChangeDecimalToValue(number, 100),
                UpdateFromAlphaFunc(square, lambda m, a: m.set_fill(BLUE, opacity=a)),
                run_time=2,
            )

.. note::

    The three animations for ``DecimalNumber`` count at a constant speed and ignore
    ``rate_func``.


Combining animations
--------------------

Animations passed to the same ``play`` call start together. The following classes group
several animations into one, with other timings.

- ``AnimationGroup(*animations, lag_ratio=0)``
    Play the animations together. With a larger ``lag_ratio``, each one starts after that
    fraction of the previous one.

- ``LaggedStart(*animations, lag_ratio=0.05)``
    ``AnimationGroup`` with a small lag.

- ``LaggedStartMap(anim_func, group, run_time=2, lag_ratio=0.05)``
    Apply an animation to each submobject of ``group`` with a small lag. Other keyword
    arguments are passed on to ``anim_func``.

- ``Succession(*animations)``
    Play the animations one after another.

.. code-block:: python

    class CompositionExample(Scene):
        def construct(self):
            dots = VGroup(*(Dot() for _ in range(10)))
            dots.arrange(RIGHT)

            self.play(LaggedStartMap(FadeIn, dots, shift=UP, lag_ratio=0.2))
            self.play(LaggedStart(
                *(dot.animate.shift(UP) for dot in dots),
                lag_ratio=0.1,
                run_time=2,
            ))
            self.play(Succession(
                Indicate(dots[0]),
                Indicate(dots[-1]),
            ))

``run_time`` of a group is the total time, and the animations inside are scaled to fit
into it. If it isn't given, it follows from their own run times.

.. note::

    - ``rate_func`` has no effect on a group, and neither does passing ``lag_ratio`` to
      ``play``. Set ``rate_func`` on the animations inside, and ``lag_ratio`` on the group.
    - ``Succession`` gives each animation an equal share of the total time, even if
      their run times are different. Use separate ``play`` calls when that matters.


Rate functions
--------------

These functions can be used as ``rate_func``. They are defined in
``manimlib/utils/rate_functions.py``.

- ``linear``
    Constant speed.

- ``smooth``, ``double_smooth``
    Slow at both ends. The second one also slows down in the middle.

- ``rush_into``, ``rush_from``, ``slow_into``
    ``rush_into`` starts slowly and ends at full speed. The other two start fast and slow
    down.

- ``there_and_back``, ``there_and_back_with_pause``
    Go to the end and return to the start.

- ``running_start``, ``overshoot``
    Pull back before going forward, or go too far before settling.

- ``wiggle``
    Go back and forth around the start, and end there.

- ``lingering``
    Constant speed, but finished after 80% of the time.

- ``exponential_decay``
    Start fast and approach the end more and more slowly.

- ``not_quite_there(func, proportion)``, ``squish_rate_func(func, a, b)``
    These return a new rate function. The first one stops at ``proportion`` of the way,
    and the second one squeezes ``func`` into the part of the time between ``a`` and ``b``.

You can also write your own, such as ``rate_func=lambda t: t**2``.


Writing your own animation
--------------------------

Inherit from ``Animation`` and override one of these methods:

- ``interpolate_mobject(self, alpha)``
    Set ``self.mobject`` to its state at ``alpha``, which goes from 0 to 1.
    ``self.starting_mobject`` is a copy of the mobject made at the beginning. Here you need
    to apply ``self.rate_func`` and ``self.time_spanned_alpha`` yourself.

- ``interpolate_submobject(self, submobject, starting_submobject, alpha)``
    The same for each member of the mobject's family. Here ``alpha`` already includes
    ``time_span``, ``rate_func`` and ``lag_ratio``.

.. code-block:: python

    class SpiralIn(Animation):
        def interpolate_mobject(self, alpha):
            alpha = self.rate_func(self.time_spanned_alpha(alpha))
            self.mobject.become(self.starting_mobject)
            self.mobject.scale(max(alpha, 1e-3), about_point=ORIGIN)
            self.mobject.rotate((1 - alpha) * TAU, about_point=ORIGIN)

    class SpiralInExample(Scene):
        def construct(self):
            square = Square().shift(2 * RIGHT)
            self.play(SpiralIn(square, run_time=2))

If the end state is easy to describe, inherit from ``Transform`` and override
``create_target(self)`` instead, which returns the mobject to transform to.
