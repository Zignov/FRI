# Twin Shift: course-task feature map

Source: the [TINR assignment list](https://ucilnica.fri.uni-lj.si/course/view.php?id=30), its individual task pages, the course scoring image, and the previously submitted Twin Shift concept. These are **feature ideas**, not claims that the tasks are already implemented or guaranteed to receive points. Some assignments are listed now but open later. Check each linked task page before recording/submitting.

## The game these ideas must serve

Twin Shift is a portrait 2D arcade game. The screen has two separate halves, each with two lanes and one ship. A tap on the left or right half switches that ship's lane. Both ships can be switched at once. Obstacles descend in fair patterns; one collision ends the shared run. Survival time is the score, difficulty rises, the best time is saved, and the player can pause or retry quickly. The current MonoGame project draws the two ships, an asteroid, and a background, but `Update` does not yet implement play.

**Design rule:** every credited feature should be visible and useful in the playable game. The course page says a feature shown only as a technology demo can lose its points at the project defense.

Priority: **Core** = needed for the concept or a starred assignment; **Good** = adds clear value; **Stretch** = disproportionate effort or risks distorting this 2D arcade design.

## Drawing

| Task | Twin Shift implementation | Priority |
| --- | --- | --- |
| [Static sprites, 5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5505) | Draw the two ships, lane background, and color-coded obstacles from the atlas. The current project already has a static example; keep it in the finished game. | Core |
| [Animated sprites, 10–15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5506) | Animate the ship's lane-switch lean and a multi-frame collision explosion. For 15 points the task asks for **more than two distinct frames**; merely moving a static sprite is not enough. | Good |
| [Camera, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5507) | Give the playfield a brief camera shake on a collision or near miss, with the HUD fixed in screen space. The assignment explicitly allows shake in a single-screen game. | Good |
| [Cull invisible objects, 15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5508) | In a longer scrolling obstacle field, retain objects above/below the viewport but draw only those intersecting the camera view. Show `drawn/total` counts in a debug overlay. Simply despawning old hazards does not demonstrate this task. | Stretch |
| [Graphics primitives, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5509) | Draw warning beams, lane boundaries, or a changing danger ring with line/triangle geometry and `BasicEffect`, rather than textured sprites. | Good |
| [Static 3D models, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5511) | A small 3D boss obstacle or gate rendered during gameplay could qualify, but it changes the visual pipeline for little benefit. | Stretch |
| [Animated 3D models, 20](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5512) | A 3D gate whose parts open and close relative to one another would meet the animation distinction. Plainly moving a whole 3D model does not. | Stretch |

## Sound and control

| Task | Twin Shift implementation | Priority |
| --- | --- | --- |
| [Sound effects, 5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5514) | Distinct lane-switch, near-miss, and crash sounds, triggered by events in `Update`. | Core |
| [Positional/3D sound, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5515) | Pan and attenuate at least three distinct hazard sounds according to each hazard's position relative to the two ships/listener. The task asks for audible position-dependent changes, not just three sound files. | Stretch |
| [Music, 5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5516) | A short loop that intensifies as obstacle speed rises; include a working music on/off control. | Good |
| [Touch, 5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5519) | Each half of the phone independently detects a new tap and switches only its own ship. Simultaneous touches must work. | Core |
| [Advanced input devices, 3×5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5520) | Optional tilt control can switch a ship or alter a bonus effect, but it conflicts with the deliberately simple two-thumb control. GPS/compass/microphone would feel forced. | Stretch |
| [Basic gesture, 5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5522) | A swipe on one half could switch that ship's lane; a double-tap could pause. Make the recognized gesture's effect visible. | Good |
| [Custom gesture, 15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5523) | Recognize a deliberately drawn two-thumb pattern for a rare synchronized dodge or temporary shield. It must be a gesture detector implemented from touch samples, not a built-in swipe. Add only if it stays readable at arcade speed. | Stretch |

## Movement and interactions

| Task | Twin Shift implementation | Priority |
| --- | --- | --- |
| [Movement, 5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5525) | Move obstacles downward using velocity × elapsed time; interpolate each ship's lane switch. | Core |
| [2D rotation, 5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5526) | Rotate asteroids with angular velocity × elapsed time. This is separate from switching animation. | Good |
| [Collision detection, 5–40](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5528) | Start with ship–asteroid circle/circle or box/box tests. If pursuing more points, use visibly different shapes, such as ship convex polygon vs rotated debris, and show debug outlines. The rubric assigns points by **shape-pair algorithm**, not by number of collisions. | Core for a basic test; higher tiers are stretch |
| [Velocity response/bounce, 5–10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5530) | A ricochet hazard can bounce off side walls and other hazards with mass/restitution. The player ship should still crash on contact; that preserves the core rule. A canned direction flip may not satisfy the physics rubric. | Stretch |
| [Angular response to collision, 5–15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5531) | Debris struck off-center gains angular velocity according to contact point, impulse, and moment of inertia. | Stretch |
| [Constraints, 3×5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5532) | A pair of hazards linked by a spring or rigid tether, moving together across the lanes. Different constraint methods earn separate credit. | Stretch |
| [Particle system, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5533) | Emit short-lived thruster sparks and crash fragments with varied velocity, lifetime, and color. This should be a particle emitter/simulation, not only an explosion sprite sheet. | Good |
| [3D movement, 5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5535) | Would require actual motion along x, y, and z, which does not serve the current 2D lane game. | Stretch |
| [3D rotation, 15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5536) | Would require a true 3D object rotating around different axes, not a 2D sprite spin. | Stretch |

## Gameplay and AI

| Task | Twin Shift implementation | Priority |
| --- | --- | --- |
| [Game rules, up to 5×5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5538) | Core global rules: one collision ends both ships' run, survival time scores, and difficulty rises. Additional distinct object rules could include a splitting obstacle or a telegraphed lane blocker. The rubric excludes routine level spawning/reset from this category; describe each rule in submission notes. | Core |
| [Scripted events, up to 5×5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5539) | Time a sequence of gameplay patterns: calm intro → alternating sides → synchronized pair → brief warning → fast finale. Use explicit sequence states and triggers; keep all patterns fair. | Good |
| [Reactive agents, up to 3×5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5541) | One hazard drone senses its side's ship lane and chooses a telegraphed interception lane. Further *different algorithms* might mirror the opposite ship or avoid occupied lanes. It must react to observed game state, rather than follow a fixed spawn schedule. | Core for one agent |
| [Agent with states, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5542) | Make the blocker cycle through `Observe → Warn → Commit → Retreat`, with behavior and transitions visible. | Good |
| [Agent with world model, 15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5543) | A pursuer remembers only ship lane choices it has actually seen, estimates the player's pattern, and updates that memory over time. Show the changing internal model/debug view. Feeding it the entire scene would miss the point of this task. | Stretch |
| [Pathfinding, 10–20](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5545) | A support drone navigates around debris toward a collectible or repair point with A* on a small grid. The agent must visibly navigate *around obstacles*; lane switching alone is too trivial. | Stretch |
| [Planning, 10–30](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5546) | An enemy director selects a sequence of telegraphed attacks subject to constraints (at least one safe lane per side, cooldown, rising difficulty), and replans when ships change patterns. Show its current action plan in a debug overlay. This is riskier to grade than the straightforward AI tasks. | Stretch |

## Game infrastructure

| Task | Twin Shift implementation | Priority |
| --- | --- | --- |
| [Content/assets, 10*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5548) | Maintain the original ship/obstacle atlas, background, animation frames, UI art, and source/license notes. Much of the asset pack already exists; confirm the submitted pack matches the final game. | Core |
| [Math/algorithm, 5–15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5549) | A procedural pattern generator can search future obstacle sequences and reject any without a reachable safe lane for both ships. Explain the algorithm and show it running; the rubric excludes ordinary collision/physics math. | Stretch |
| [Levels, 5–20*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5550) | One endless run with distinct phases: basic alternating, staggered pairs, and moving blockers. The rubric allows one long level whose content changes over time; visibly different screens/sections support higher points. | Core |
| [Mutable scene, 5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5551) | Queue obstacle spawns, removals, and crash effects, then apply them after object iteration. Show objects entering and leaving during play. | Core |
| [Organized scene, 15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5552) | Partition a dense field of hazards/particles into a grid for collision and culling; compare frame timings against a plain list in a busy real game scene. The rubric explicitly asks for a performance comparison. | Stretch |
| [Best score and settings, 10*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5554) | Persist best survival time, sound/music toggles, and optional sensitivity; close and relaunch to demonstrate persistence. | Core |
| [World-state save, 5](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5555) | On app backgrounding, save both ship lanes, timer, obstacle positions/velocities, pattern seed, and phase; relaunch into a paused resume prompt. This is distinct from merely saving a high score. | Good |
| [Menus, up to 3×5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5556) | Title/Start, Pause, and Results screens with working transitions. Make each menu meaningfully different, not three reskins. | Core |
| [GUI controls, up to 3×5*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5557) | Three different types: buttons (start/retry), toggles (sound/music), and slider (volume or difficulty preview). HUD text alone may be less convincing; show controls responding. | Core |
| [Online leaderboard, 15](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5559) | Publish survival times to a real hosted leaderboard; show it before and after a run, handle offline play, and explain availability and anti-cheat checks. | Stretch |
| [Network multiplayer, 20](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=31271) | Cooperative mode on two phones: each player controls one ship in the same seeded obstacle run. Requires synchronization, matchmaking/session setup, latency handling, and anti-cheat; the task asks for two actual devices/simulators in one game. | Stretch |

## Design, architecture, and release

| Task | Twin Shift implementation | Priority |
| --- | --- | --- |
| [Game design, 10*](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5561) | The submitted concept already describes the two-thumb, four-lane survival loop and was graded 10/10. Preserve its central promise as the game grows. | Done conceptually |
| [Engine separation, 10](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5563) | Keep reusable input mapping, scene, collision, audio, and UI primitives in an engine library that knows nothing about Twin Shift; keep ship rules and obstacle patterns in the game project. Merely having Desktop/Android/iOS launch projects does not prove this separation. | Good if codebase grows |
| [Multithreading, 10–25](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5564) | Precompute future obstacle patterns on a worker, then transfer completed patterns to the main update thread. Only pursue if a real workload gives measurable improvement; the rubric asks to show multiple threads and timing versus one thread. | Stretch |
| [Multiple platforms, 10 / +20%](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5565) | Run the *same playable section* on iOS and desktop/Android with touch and keyboard mappings. The project has platform shells already, but each needs a working build and short demonstration. | Good |
| [App Store publication, +20%](https://ucilnica.fri.uni-lj.si/mod/assign/view.php?id=5567) | Polish and publish the actual iOS game: reliable play, readable menus, original/licensed assets and sounds, screenshots/metadata, and course-staff approval before publication. The task page has a separate source/material submission process. | Stretch, high payoff |

## Sensible build order

1. Complete the promised game: touch input, lane switching, timed obstacle movement, basic collision, fair spawning, shared game over, survival score, retry and pause.
2. Make it complete for the starred tasks: distinct phases, a reactive hazard, mutable scene, sound effects, menus/controls, best-score persistence.
3. Add cohesive polish: multi-frame explosions, particles, subtle camera shake, music, simple scripted patterns, spinning obstacles.
4. Choose only a few advanced tasks after the core is fun. Strong candidates are stateful AI and cross-platform play. The 3D, networking, physics constraints, and multithreading tasks impose much more complexity than their points suggest for this design.

The first implementation milestone should be a **single playable 30-second run** with both ships switchable, fair obstacles, collision/game-over, and restart. That gives a real base for almost every later task.
