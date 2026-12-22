Scene
=====

A ``Scene`` holds the mobjects on the screen and plays the animations. To make a video,
inherit from ``Scene`` and write what happens in ``construct``:

.. code-block:: python

    from manimlib import *

    class FirstScene(Scene):
        def construct(self):
            text = Text("Hello")
            circle = Circle().surround(text)

            self.add(text)
            self.wait()
            self.play(ShowCreation(circle))
            self.wait(2)

If this code is in ``start.py``, use the following command to preview it, and add ``-w``
to write it to a file. See :doc:`../../getting_started/configuration` for all the flags.

.. code-block:: sh

    manimgl start.py FirstScene

The source code of ``Scene`` is in ``manimlib/scene/scene.py``.


Life of a scene
---------------

When a scene is run, these methods are called in order:

- ``setup()``
    Does nothing by default. Override it for the preparation that several scenes have in
    common, so that they can inherit it and each write their own ``construct``.

- ``construct()``
    Where all the animation happens.

- ``interact()``
    If there is a window, keep it open so that you can move around the scene.

- ``tear_down()``
    Finish writing the file and close the window.

.. code-block:: python

    class SceneWithTitle(Scene):
        title = "Title"

        def setup(self):
            super().setup()
            self.title_mob = Text(self.title)
            self.title_mob.to_edge(UP)
            self.add(self.title_mob)

    class Introduction(SceneWithTitle):
        title = "Introduction"

        def construct(self):
            self.play(ShowCreation(Square()))
            self.play(Indicate(self.title_mob))


Adding and removing mobjects
----------------------------

These methods change the screen at once, without an animation.

- ``add(*mobjects)``
    Show the mobjects. Those added later are drawn on top, and adding a mobject again brings
    it to the front.

- ``remove(*mobjects)``
    Remove the mobjects. If one of them is part of a group in the scene, the other
    members of the group stay.

- ``replace(mobject, *replacements)``
    Put other mobjects in the place of one, at the same depth.

- ``remove_all_except(*mobjects)``
    Remove everything else.

- ``clear()``
    Remove everything.

- ``bring_to_front(*mobjects)``, ``bring_to_back(*mobjects)``
    Change the drawing order.

- ``get_mobjects()``
    A list of the mobjects in the scene. It is a copy of ``self.mobjects``, which also
    contains the camera frame.

.. code-block:: python

    class AddAndRemove(Scene):
        def construct(self):
            square = Square().set_fill(BLUE, opacity=1)
            circle = Circle().set_fill(RED, opacity=1)

            self.add(square, circle)       # circle is on top
            self.wait()
            self.bring_to_front(square)    # now square is on top
            self.wait()
            self.remove(circle)
            self.wait()


Playing animations
------------------

- ``play(*animations, run_time=None, rate_func=None, lag_ratio=None)``
    Play the animations at the same time, and continue when the longest one is finished.
    The keyword arguments override those of every animation in the call.
    See :doc:`../animation/index` for the animations.

- ``wait(duration=None)``
    Let time pass. Updaters keep running. The default duration is ``default_wait_time``
    in the ``scene`` part of the configuration file, which is 1 second.

    - ``stop_condition`` : a function without arguments. The wait ends early once it
      returns ``True``.
    - ``note`` : a text to print in the terminal in presenter mode.
    - ``ignore_presenter_mode`` : if ``True``, don't stop here in presenter mode.

- ``wait_until(stop_condition, max_time=60)``
    Wait until the function returns ``True``, but no longer than ``max_time`` seconds.

- ``add_sound(sound_file, time_offset=0, gain=None)``
    Add a sound to the video at the current time. The file is looked up in the ``sounds``
    directory, see :doc:`../custom_config`.

- ``get_time()``
    The number of seconds since the start of the scene.

.. code-block:: python

    class PlayExample(Scene):
        def construct(self):
            square = Square()
            label = always_redraw(lambda: Text("square").next_to(square, UP))

            self.play(ShowCreation(square), FadeIn(label))
            self.play(square.animate.shift(2 * RIGHT), run_time=2)

            # Updaters also run while waiting
            square.add_updater(lambda m, dt: m.rotate(dt))
            self.wait(3)

With the ``-p`` flag the scene runs in presenter mode. Each ``wait`` then holds until
you press the space bar or the right arrow, like in a slide show.


Skipping
--------

While you work on the end of a long scene, you can skip the animations before it. They
still take effect, but aren't rendered. The ``-n`` flag does this from the command line.
In the code you can use:

- ``temp_skip()``
    Skip everything inside a ``with`` block.

- ``force_skipping()``, ``revert_to_original_skipping_status()``
    Start skipping, and go back to how it was before.

.. code-block:: python

    class SkipExample(Scene):
        def construct(self):
            square = Square()
            with self.temp_skip():
                self.play(ShowCreation(square))
                self.play(square.animate.shift(LEFT))
            # Rendering starts here
            self.play(square.animate.set_color(RED))


Camera frame
------------

``self.frame`` is the part of space that the camera sees. It is a mobject, so it can be moved,
scaled and animated like the others. ``self.camera`` is the camera itself.

.. code-block:: python

    class FrameExample(Scene):
        def construct(self):
            square = Square().shift(3 * RIGHT)
            title = Text("Zooming in").to_edge(UP)
            title.fix_in_frame()  # Stay in place when the frame moves
            self.add(square, title)

            self.play(self.frame.animate.set_height(4).move_to(square))
            self.play(self.frame.animate.to_default_state())

- ``self.frame.reorient(theta, phi, gamma)``
    Set the viewing angles in degrees. It also takes ``center`` and ``height``.

- ``set_background_color(background_color, background_opacity=1)``
    Change the background of this scene.

- ``set_floor_plane(plane)``
    Choose which plane is the floor when rotating the view, ``"xy"`` (the default) or ``"xz"``.


Class attributes
----------------

Set these in your class to change how the scene is prepared.

- ``random_seed``
    Seed for ``random`` and ``numpy.random``. The default is ``0``, so that a scene looks the
    same each time. Use ``None`` for different results.

- ``default_camera_config``
    A dictionary that overrides the ``camera`` part of the configuration file,
    such as ``dict(background_color=BLACK)``.

- ``default_file_writer_config``
    The same for the ``file_writer`` part.

- ``default_frame_orientation``
    The viewing angles at the start, in degrees. The default is ``(0, 0)``.

- ``samples``
    Number of samples for anti-aliasing. The default is ``0``.

- ``drag_to_pan``, ``pan_sensitivity``, ``scroll_sensitivity``
    How the window reacts to the mouse.

.. code-block:: python

    class AttributesExample(Scene):
        random_seed = 3
        default_camera_config = dict(background_color=BLACK)

        def construct(self):
            dots = VGroup(*(
                Dot([random.uniform(-3, 3), random.uniform(-3, 3), 0])
                for _ in range(20)
            ))
            self.play(LaggedStartMap(FadeIn, dots))


ThreeDScene
-----------

``ThreeDScene`` is a ``Scene`` for three-dimensional mobjects. It starts with the frame
turned to ``(-30, 70)``, has ``samples = 4``, and applies a depth test to the mobjects you
add, so that near ones hide those behind them.

.. code-block:: python

    class SphereExample(ThreeDScene):
        def construct(self):
            axes = ThreeDAxes()
            sphere = Sphere(radius=1.5)
            sphere.set_color(BLUE)
            title = Text("Sphere").to_corner(UL)
            title.fix_in_frame()

            self.add(axes, sphere, title)
            self.play(self.frame.animate.reorient(30, 60), run_time=3)

Its ``add`` takes ``set_depth_test=False`` to leave out the depth test, and
``perp_stroke=False`` to leave strokes as they are.


Interactive development
-----------------------

- ``embed()``
    Pause the scene and open an IPython terminal where the local variables are available.
    It needs a window, so it is ignored with the ``-w`` flag. The scene ends when
    you leave the terminal, unless you pass ``close_scene_on_exit=False``.

The ``-e <line number>`` flag does the same at a line of your file, without changing
the code. In the terminal you can type the following without ``self.``:

- ``play``, ``wait``, ``add``, ``remove``, ``remove_all_except``, ``clear``
    The methods above.

- ``save_state``, ``undo``, ``redo``
    Save the state of the scene, and step back or forward through the saved states.

- ``checkpoint_paste(skip=False, record=False, progress_bar=True)``
    Run the code in the clipboard. If it starts with a comment, the scene is first returned to
    the state it had when you first ran a block starting with that comment, so you can
    edit a block and run it again.

- ``clear_checkpoints``
    Forget those states.

- ``reload``
    Run the scene again with the changes in your file, without closing the window.

- ``focus``
    Bring the window to the front.

- ``i2m(id)``, ``i2g(*ids)``
    Get a mobject from its ``id``, or a group from several.

Keys and mouse
^^^^^^^^^^^^^^

These work in the window of every scene. The letters can be changed in the ``key_bindings``
part of the configuration file.

- Drag, or hold ``f`` and move the mouse : move the frame
- Hold ``d`` and move the mouse : rotate the view
- Scroll : zoom
- ``r`` : reset the frame
- ``ctrl`` + ``z`` : go back to the last state saved with ``save_state``
- ``ctrl`` + ``q`` : quit
- Space or right arrow : continue in presenter mode

``command`` can be used in place of ``ctrl``.

To react to other input, override ``on_key_press(self, symbol, modifiers)``,
``on_mouse_motion(self, point, d_point)``, ``on_mouse_press(self, point, button, mods)`` or
another of the ``on_...`` methods, and call ``super()`` in it to keep the keys above.


InteractiveScene
----------------

``InteractiveScene`` is a ``Scene`` where mobjects can also be selected and changed in the
window. The changes aren't written to your code.

.. code-block:: python

    class SelectionExample(InteractiveScene):
        def construct(self):
            shapes = VGroup(Square(), Circle(), Triangle())
            shapes.arrange(RIGHT)
            self.add(*shapes)

If you override ``setup``, call ``super().setup()`` in it. The default keys are:

- ``s`` : tap to select the mobject under the cursor, or hold it and move the mouse to select a region
- ``u`` : clear the selection
- ``g``, ``h``, ``v``, ``z`` : hold to move the selection freely, or only along the x, y or z axis
- ``shift`` + ``t`` : hold to resize the selection from a corner
- Arrow keys : nudge the selection, further with ``shift``
- ``c`` : open the color palette, then click on a color
- ``i`` : hold to show the time and the position of the cursor
- ``k`` : show or hide the crosshair
- ``backspace`` : delete the selection
- ``ctrl`` + ``a`` : select everything
- ``ctrl`` + ``c``, ``ctrl`` + ``x``, ``ctrl`` + ``v`` : copy, cut and paste
- ``ctrl`` + ``g`` : group the selection
- ``ctrl`` + ``t`` : switch between selecting whole mobjects and their pieces
- ``shift`` + ``d`` : copy the code for the current view, such as ``reorient(-30, 70, 0)``
- ``shift`` + ``c`` : copy the position of the cursor
