Manim's structure
=================


Manim's directory structure
---------------------------

The manim directory looks very complicated, with a lot of files, 
but the structure is clear.

Below is the directory structure of manim (empty ``__init__.py`` files are left out):

.. code-block:: text

    manimlib/ # manim library
    ├── __init__.py          # Everything imported by "from manimlib import *"
    ├── __main__.py          # Entry point of the manimgl command
    ├── default_config.yml   # Default configuration file
    ├── tex_templates.yml    # Templates preset for LaTeX (compiler and preamble of each)
    ├── config.py            # Process CLI flags and configuration files
    ├── constants.py         # Defined some constants
    ├── event_keys.py        # Manim's own names for keys and modifiers
    ├── extract_scene.py     # Extract the scenes to run
    ├── logger.py            # The logger used throughout manim
    ├── module_loader.py     # Load (and reload) the file containing the scenes
    ├── typing.py            # Type aliases
    ├── window.py            # Playback window
    ├── camera/
    │   ├── camera.py        # Camera, which draws frames and reads them back
    │   └── camera_frame.py  # CameraFrame, the position and orientation of the camera
    ├── renderer/ # Drawing mobjects with wgpu
    │   ├── __init__.py          # Exports Gpu and Renderer
    │   ├── gpu.py               # The wgpu device, and the caches built on it
    │   ├── renderer.py          # Draws a frame's mobjects, in order
    │   ├── drawing.py           # How one mobject is drawn within a frame
    │   ├── material.py          # What all mobjects of one kind are drawn with
    │   ├── pipeline.py          # Building wgpu render pipelines
    │   ├── shader_source.py     # Reads WGSL files and fills in generated code
    │   ├── shared_buffer.py     # Buffers holding the data of many mobjects
    │   ├── texture.py           # Images and stacks of images for shaders to sample
    │   └── uniform_block.py     # Memory layout of uniforms
    ├── scene/
    │   ├── interactive_scene.py     # Scene with tools for selecting and editing mobjects
    │   ├── scene.py                 # The basic Scene class, and ThreeDScene
    │   ├── scene_embed.py           # The IPython terminal opened by Scene.embed
    │   └── scene_file_writer.py     # Used to write scene to video file
    ├── animation/
    │   ├── animation.py     # The basic class of animation
    │   ├── composition.py   # Animation group
    │   ├── creation.py      # Animation related to Create
    │   ├── fading.py        # Fade related animation
    │   ├── growing.py       # Animation related to Grow
    │   ├── indication.py    # Some animations for emphasis
    │   ├── movement.py      # Animation related to movement
    │   ├── numbers.py       # Realize changes to DecimalNumber
    │   ├── rotation.py      # Animation related to rotation
    │   ├── specialized.py   # Some uncommon animations for special projects
    │   ├── transform_matching_parts.py # Transform which can automatically match parts
    │   ├── transform.py     # Some Transforms
    │   └── update.py        # Realize update from function
    ├── event_handler/ # Passing mouse and key events to mobjects
    │   ├── __init__.py          # Creates the shared EVENT_DISPATCHER
    │   ├── event_dispatcher.py  # EventDispatcher
    │   ├── event_listner.py     # EventListener
    │   └── event_type.py        # The types of event
    ├── mobject/
    │   ├── mobject.py       # The basic class of all math object
    │   ├── types/ # The basic types of mobject
    │   │   ├── dot_cloud.py            # Dot cloud (an subclass of PMobject)
    │   │   ├── image_mobject.py        # Insert pictures
    │   │   ├── point_cloud_mobject.py  # PMobject (mobject composed of points)
    │   │   ├── surface.py              # Surface, ParametricSurface, and textured surfaces
    │   │   ├── vectorized_mobject.py   # VMobject (vectorized mobject)
    │   │   └── video_mobject.py        # Insert videos, and Sprite
    │   ├── svg/ # mobject related to svg
    │   │   ├── brace.py                # Brace
    │   │   ├── drawings.py             # Some special mobject of svg image
    │   │   ├── old_tex_mobject.py      # OldTex and OldTexText, kept for older scenes
    │   │   ├── special_tex.py          # BulletedList and Title
    │   │   ├── string_mobject.py       # Shared base class of Tex and Text
    │   │   ├── svg_mobject.py          # SVGMobject
    │   │   ├── tex_mobject.py          # Tex and TexText implemented by LaTeX
    │   │   └── text_mobject.py         # Text implemented by manimpango
    │   ├── boolean_ops.py          # Union, Difference, Intersection and Exclusion
    │   ├── changing.py             # Dynamically changing mobject
    │   ├── coordinate_systems.py   # coordinate system
    │   ├── fractals.py             # Mandelbrot, Julia and Newton fractals
    │   ├── frame.py                # mobject related to frame
    │   ├── functions.py            # ParametricCurve, FunctionGraph and ImplicitFunction
    │   ├── geometry.py             # geometry mobjects
    │   ├── interactive.py          # Buttons, sliders and other controls
    │   ├── matrix.py               # matrix
    │   ├── mobject_update_utils.py # some defined updater
    │   ├── number_line.py          # Number line
    │   ├── numbers.py              # Numbers that can be changed
    │   ├── probability.py          # mobject related to probability
    │   ├── shape_matchers.py       # mobject adapted to the size of other objects
    │   ├── three_dimensions.py     # Three-dimensional objects
    │   ├── value_tracker.py        # ValueTracker which storage number
    │   └── vector_field.py         # VectorField
    ├── shaders/ # WGSL shaders for rendering
    │   ├── fill.wgsl                # The fill of a VMobject
    │   ├── stroke.wgsl              # The stroke of a VMobject
    │   ├── surface.wgsl             # Surfaces
    │   ├── textured_surface.wgsl    # Surfaces with an image over them
    │   ├── true_dot.wgsl            # Dot clouds
    │   ├── image.wgsl               # Images
    │   ├── video.wgsl               # Videos
    │   ├── mandelbrot_fractal.wgsl  # Mandelbrot and Julia sets
    │   ├── newton_fractal.wgsl      # Newton fractals
    │   ├── present.wgsl             # Puts a finished frame onto the window
    │   └── inserts/ # WGSL code to be inserted in other shaders
    │       ├── NOTE.md   # explain how inserting works
    │       └── ...       # useful scripts
    └── utils/ # Some useful utility functions
        ├── bezier.py             # For bezier curve
        ├── cache.py              # Cache results on disk
        ├── color.py              # For color
        ├── debug.py              # Utilities for debugging in program
        ├── dict_ops.py           # Functions related to dictionary processing
        ├── directories.py        # Read directories from config file
        ├── family_ops.py         # Process family members
        ├── file_ops.py           # Process files and directories
        ├── images.py             # Find image, video and 3d model files
        ├── iterables.py          # Functions related to list/dictionary processing
        ├── paths.py              # Curve path
        ├── rate_functions.py     # Some defined rate_functions
        ├── simple_functions.py   # Some commonly used functions
        ├── sounds.py             # Process sounds
        ├── space_ops.py          # Space coordinate calculation
        ├── structured_array.py   # Arrays laid out to match what a shader reads
        ├── svg_export.py         # Convert a VMobject to svg
        ├── tex.py                # Count the symbols in a LaTeX string
        ├── tex_file_writing.py   # Use LaTeX to write strings as svg
        └── tex_to_symbol_count.py # Number of symbols each LaTeX command draws

Inheritance structure of manim's classes
----------------------------------------

There are three main families of classes: scenes, animations and mobjects. These are
the main branches of each, with many subclasses left out:

.. code-block:: text

    Scene
    ├── InteractiveScene
    └── ThreeDScene

    Animation
    ├── AnimationGroup
    │   ├── LaggedStart
    │   ├── Succession
    │   └── TransformMatchingParts
    ├── DrawBorderThenFill
    │   └── Write
    ├── Homotopy
    ├── Rotating
    │   └── Rotate
    ├── ShowPartial
    │   └── ShowCreation
    ├── Transform
    │   ├── ApplyMethod
    │   ├── Fade
    │   │   ├── FadeIn
    │   │   └── FadeOut
    │   ├── MoveToTarget
    │   └── ReplacementTransform
    └── UpdateFromFunc

    Mobject
    ├── CameraFrame
    ├── Group
    ├── ImageMobject
    │   └── VideoMobject
    │       └── Sprite
    ├── PMobject
    │   └── DotCloud
    ├── Surface
    │   ├── ParametricSurface
    │   ├── Sphere
    │   └── TexturedSurface
    ├── ValueTracker
    └── VMobject
        ├── ParametricCurve
        │   └── FunctionGraph
        ├── Polygon
        │   └── Rectangle
        ├── SVGMobject
        │   └── StringMobject
        │       ├── MarkupText
        │       │   └── Text
        │       └── Tex
        │           └── TexText
        ├── TipableVMobject
        │   ├── Arc
        │   │   └── Circle
        │   └── Line
        │       ├── Arrow
        │       └── NumberLine
        └── VGroup (also a Group)
            └── Axes (also a CoordinateSystem)
                ├── NumberPlane
                └── ThreeDAxes

Manim execution process
-----------------------

Running ``manimgl code.py SceneName`` goes through these steps:

1. ``config.py`` builds the configuration from ``default_config.yml``, then
   ``custom_config.yml`` in the current directory, then any file given with
   ``--config_file``, then the command line flags.
2. ``__main__.py`` creates a ``Window``, unless the scene is being written to a file.
3. ``extract_scene.py`` loads the given file and picks the scenes to run, asking
   if it cannot tell which. With no file, it uses a blank scene. Each scene creates its
   own ``Camera`` and ``SceneFileWriter``.
4. ``Scene.run`` calls ``setup``, then ``construct``, then ``interact``, which keeps the
   window responding until it is closed, and finally ``tear_down``, which finishes any
   file being written.

Calls to ``play`` and ``wait`` within ``construct`` produce one frame after another. For
each frame:

1. Animations and updaters change the mobjects.
2. ``Camera.capture`` passes the scene's mobjects to the ``Renderer``.
3. The ``Renderer`` finds the ``Drawing`` of each mobject, and the ``Material`` it shares
   with others of its kind. It writes their data into shared GPU buffers, then draws them
   all in one render pass. A mobject's class names its shader with ``shader_file``, except
   for a ``VMobject``, which always uses ``fill.wgsl`` and ``stroke.wgsl``.
4. The finished frame is shown in the window, if there is one. If a video is being written,
   ``FrameStream`` reads the frame back from the GPU and pipes it to FFmpeg.
