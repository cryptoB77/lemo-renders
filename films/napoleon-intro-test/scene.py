# Three test stills of napoleon-intro: first, middle and last frame.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'napoleon-intro'))
import scene
scene.run(lambda i: [1, 60, 120][i])
