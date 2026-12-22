# Animated assets

Applies to: any 3D asset with animation clips.

- A game-camera or first-person render plays the clip the game plays under that view (an idle,
  say), never the rest pose: the rest pose can put a held item visibly off its place in the frame.
- Render a whole clip per engine launch, because start-up dominates a single frame's cost; estimate
  a run's length from launches times start-up plus frames.
