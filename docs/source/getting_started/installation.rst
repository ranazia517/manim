Installation
============

Manim runs on Python 3.10 or higher.

System requirements are:

- `FFmpeg <https://ffmpeg.org/>`__
- A graphics driver supporting Vulkan, Metal or DirectX 12. Manim renders with
  `wgpu <https://wgpu-py.readthedocs.io/>`__, which runs on top of one of these.
  See `Graphics drivers`_ below.
- `LaTeX <https://www.latex-project.org>`__ (optional, if you want to use LaTeX).
  Both ``latex`` and ``dvisvgm`` need to be on your PATH, along with ``xelatex``
  for the templates which use it, such as ``ctex``.
- `Pango <https://pango.org>`__ and its development headers (only for Linux)

The Python packages used for rendering (``wgpu``, ``rendercanvas`` and ``glfw``)
are installed along with manim's other Python requirements.


Graphics drivers
----------------

A GPU device is needed even when writing to a file without opening a window.
The backend is picked automatically: Metal on macOS, and usually Vulkan or
DirectX 12 on Windows and Vulkan on Linux.

On macOS and Windows 10 or later there is normally nothing to install, beyond
keeping your graphics driver up to date. On Linux, install the driver for your
GPU. On Ubuntu/Debian the Mesa Vulkan drivers, which also include a software
renderer for machines without a GPU, come from:

.. code-block:: sh

   sudo apt install mesa-vulkan-drivers

To list the adapters wgpu can find, once manim's Python requirements are installed:

.. code-block:: sh

   python -c "import wgpu; print([a.info for a in wgpu.gpu.enumerate_adapters_sync()])"

See wgpu's `platform requirements
<https://wgpu-py.readthedocs.io/en/latest/start.html#platform-requirements>`__
for more detail.


Install FFmpeg
--------------

Follow the instructions for your platform, then run ``ffmpeg -version`` to check
that the installation succeeded.

Windows
^^^^^^^

.. code-block:: bat

   choco install ffmpeg

Linux
^^^^^

.. code-block:: sh

   sudo apt update
   sudo apt install ffmpeg

macOS
^^^^^

.. code-block:: sh

   brew install ffmpeg


Install Pango (Linux only)
--------------------------

.. code-block:: sh

   sudo apt install libpango1.0-dev


From source
-----------

These pages describe the current source, so this is the recommended way to install.

.. code-block:: sh

   git clone https://github.com/3b1b/manim.git
   cd manim

   # Install python requirements
   pip install -r requirements.txt

   # Install manimgl
   pip install -e .

   # Try it out
   manimgl example_scenes.py OpeningManimExample
   # or
   manim-render example_scenes.py OpeningManimExample

.. note::

   Do not skip ``requirements.txt``. It includes ``av``, which manimlib imports
   on startup but which ``pip install -e .`` does not currently install by itself.

If the example scene plays in a window and no error message appears,
then you have successfully installed everything manim requires. That scene uses
LaTeX; to try manim without it, run ``manimgl`` on its own, which opens a blank
scene and an interactive terminal.

From source (Windows)
---------------------

1. `Install
   FFmpeg <https://www.wikihow.com/Install-FFmpeg-on-Windows>`__, and make sure that its path is in the PATH environment variable.
2. Install a LaTeX distribution.
   `TeXLive-full <http://tug.org/texlive/>`__ is recommended.
3. Install the remaining Python packages.

.. code-block:: sh

   git clone https://github.com/3b1b/manim.git
   cd manim
   pip install -r requirements.txt
   pip install -e .
   manimgl example_scenes.py OpeningManimExample

For Anaconda
------------

-  Install FFmpeg and LaTeX as above.
-  Clone the repository and set up the environment using

.. code-block:: sh

   git clone https://github.com/3b1b/manim.git
   cd manim
   conda create -n manim python=3.10
   conda activate manim
   pip install -r requirements.txt
   pip install -e .

From PyPI
---------

.. code-block:: sh

   # Install manimgl
   pip install manimgl

   # Try it out
   manimgl

.. warning::

   The latest release on PyPI, 1.7.2 from December 2024, predates the move to
   wgpu. It still renders with OpenGL, and does not match the requirements above
   or the layout described in :doc:`structure`. Install from source to get the
   version documented here.
