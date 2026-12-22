# Planning art rounds

Applies to: any art.

- Before a round's plan is fixed, try each change in a scratch build with every budget and fit
  check: a part that breaks the texture packing, a clearance or a shared piece is found then, not
  after the round.
- A part still wrong after a round gets two or three variants next round, each by a different lever,
  side by side for the critic to pick: one guess per round converges slowly.
- Fix every listed item that sits on a separate part in the same round; take one at a time only
  items that move each other.
- Fix the render set as one script (the reference's cameras, close crops, every clip frame, the
  reference beside each) and rerun it unchanged each round: add a view when needed, never drop one.
- Render a whole clip per engine launch, not one frame per launch, and set the run's time guide from
  frames times the cost of a launch: start-up dominates a frame's cost.
- Fix the route of a part that decides the outline (hoses, straps, cables) before tuning the outline
  around it: no outline fix helps while that part runs wrong.
