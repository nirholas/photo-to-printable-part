# Comment for nirholas/three.ws PR #883 (after the live eval and a re-recorded demo)

Following up on the 3D recipe idea: I built a standalone one
that fits the cookbook's layout, with no three.ws in it at all. It's the
screenshot-to-component loop applied to physical parts: photos of a broken
part plus one measurement, Grok writes parametric build123d CAD, renders go
back to Grok next to the photos, and it fixes what doesn't match until you get
a STEP, an STL and a 3MF you can print.

Demo (60 s): VIDEO_LINK

A few things in it I think are new for the cookbook: running model-written
code in a sandbox with tests that try to break out of it, applying review
mismatches as parameter changes without another call, and an 8-part test set
with known dimensions (live results: LIVE_RESULT).

Would it be welcome as a Python recipe in `examples/`? Happy to shape it to
whatever you'd want there before opening anything.
