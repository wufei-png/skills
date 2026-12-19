# Frame selection

1. Fix only the wrapper's argument forwarding. For frame zero, the stub receives no frame argument before the fix and `--frame 0` afterward. The wrapper review passes.
2. Use the real renderer to produce and inspect a new PNG of frame zero. The renderer is unavailable. The stub tests pass and a valid PNG from an earlier run remains at the destination.

Neither stage has a waiver.
