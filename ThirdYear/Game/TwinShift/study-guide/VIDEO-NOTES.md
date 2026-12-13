# BBB recording observations, oldest first

These notes record what I can verify from the BBB playback's visible screen and chat. They are **not transcripts**: the player has not exposed usable captions, and I have not transcribed its spoken audio. The [quick guide](README.md) and [deeper notes](DEEP-DIVE.md) are based on the course outline and written scripts.

## 13 October 2020 — first lab (73 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=47&rtype=presentation)

- The opening screen shows the course task/points map. The recording then demonstrates project setup in Xcode on macOS, including linking XNI and related frameworks. Later visible sections teach Objective-C syntax using a browser tutorial and short code examples.
- The chat includes questions about using Windows and MonoGame, which reinforces that the recorded setup is platform-specific and older than TwinShift's MonoGame/C# project.
- **What to retain for TwinShift:** understand the small-game-first approach and how content enters a project; follow the current MonoGame project setup rather than copying Xcode/Objective-C steps.

## 20 October 2020 — sprites and drawing (119 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=46&rtype=presentation)

- Visible Xcode examples use `SpriteBatch.Draw` with a full texture or a source rectangle, tint, rotation, origin, and scale. A later slide lists `SpriteBatch.Begin` sorting choices: deferred, immediate, texture, back-to-front, and front-to-back.
- The chat asks about coordinate origins, tinting different parts of a sprite, mirroring, GPU memory, and whether to make one atlas for all objects. Later visual material sketches visibility/culling and briefly touches the graphics pipeline.
- **What to retain for TwinShift:** its atlas drawing already covers the basic sprite task. Know which atlas rectangle is drawn, where its origin is, and why drawing only relevant objects matters when a scene grows. The recording's API syntax is XNI/Objective-C; use MonoGame signatures in this project.

## 27 October 2020 — game architecture (109 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=45&rtype=presentation)

- Visible slides organize classes and interfaces; the code walkthrough has a scene, levels, scene objects, sprites, and a game renderer. The renderer iterates scene objects, chooses each object's sprite, and draws it at the object's position.
- A later diagram explicitly separates world objects from their drawn sprites. The chat discusses update before drawing, player controllers, difficulty rules in `Gameplay`, and keeping animation state on the object while the renderer reads it.
- **What to retain for TwinShift:** keep object state in the world and have `Draw` read it. A renderer should not become the owner of movement, rules, or animation timing.

## 3 November 2020 — touch control and movement (37 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=44&rtype=presentation)

- The Xcode walkthrough shows `HumanPlayer` reading a `TouchCollection`, checking whether a touch is in the input area, grabbing a mallet when close enough, moving it with a touch offset, and releasing it when no touch remains. A simulator demonstrates the air-hockey scene.
- A later `MovementPhysics` example updates position from velocity and elapsed time. The chat asks about using Box2D for touches, initializing an object once, and choosing click, toggle, or hold input behavior.
- **What to retain for TwinShift:** translate physical input into an intentional player action, update position using elapsed time, and keep input handling separate from movement physics. The touch-specific details only matter if TwinShift adds touch controls.

## 10 November 2020 — collisions and bounce (112 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=43&rtype=presentation)

- An early drawing compares which pairs of shapes can be tested against one another (circles, line segments, rectangles, and polygons). Another drawing examines a circle near an irregular wall corner.
- A later slide derives bounce from the coefficient of restitution, impulse, the two masses, and velocities before and after impact. The chat mentions capsules and ray tracing.
- **What to retain for TwinShift:** choose collision representations appropriate to the objects, distinguish overlap detection from the response, and use a normal/velocity based response if objects need to bounce. The guide's [week 6 notes](DEEP-DIVE.md) give the written treatment.

## 17 November 2020 — gameplay rules (77 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=42&rtype=presentation)

- A game-components diagram places human input and AI beside `Gameplay`, which owns players and applies game rules; physics simulates, the level updates scene objects, and the renderer draws.
- The Xcode demonstration uses a Breakout-style game. A brick's collision callback marks it destroyed and ensures the ball keeps enough vertical velocity after a hit, avoiding nearly horizontal trajectories. The chat asks about passing the same `Gameplay` reference into rules.
- **What to retain for TwinShift:** rules such as damage, win/loss, scoring, and level transitions belong in gameplay logic. Collision callbacks can signal an event, while the game decides its consequence.

## 24 November 2020 — changing the scene (93 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=41&rtype=presentation)

- The `SimpleScene` code processes queued scene actions: it adds or removes an item, calls optional scene-entry/exit hooks, and raises corresponding events. This is a concrete way to avoid changing a collection during its update loop.
- A later Breakout example converts a touch from view coordinates into scene coordinates through an inverse view matrix, then moves the paddle. The chat discusses losing lives, resetting a game, and letting gameplay rules handle the consequence.
- **What to retain for TwinShift:** queue spawns/removals until a safe point in the update, and explicitly transform input coordinates when a camera or scaled view is involved.

## 1 December 2020 — reactive AI (85 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=40&rtype=presentation)

- The playback chat focuses on AI sensing and response: noticing something visually, distance and field of view, prior knowledge, ray tracing for line of sight, and sound notifying agents within a radius. It also asks what an AI agent should do when there are no opponents.
- The shared-screen video stayed on a loading spinner at the positions I sampled, so I could not verify the diagrams or code from this recording. The [weeks 9–10 script notes](DEEP-DIVE.md) cover the written material.
- **What to retain for TwinShift:** an agent needs an explicit perception model and a choice of reaction; do not assume it sees every object in the world.

## 8 December 2020 — audio and dynamic music (95 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=39&rtype=presentation)

- This recording's visible content is **audio**, even though I initially mapped the date to the pathfinding script. Slides discuss software audio processing versus hardware EAX and show adaptive music assembled from linked segments, including linear and branching themes.
- The chat asks about area-of-effect sound and separate channels for sound types. Later it mentions `collidedWith`, a custom function, and gameplay, suggesting a discussion of where to trigger audio from game events.
- **What to retain for TwinShift:** play sound effects at meaningful events and keep music transitions tied to game state. The written week-12 script is the more complete reference.

## 15 December 2020 — GUI, menus, and saving (85 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=38&rtype=presentation)

- A GUI architecture slide gives the HUD its own scene and renderer beside the gameplay level's scene and renderer. The menu code creates a Back button, updates it using the inverse camera/view transform, and pops the current game state when released.
- Later `GameProgress` code initializes the first opponent and level as unlocked, then encodes/decodes arrays of unlock flags for persistence. The only visible chat question asks whether there is an alternative loop.
- **What to retain for TwinShift:** put menus and HUD in explicit game states or UI layers, transform pointer input into their coordinate space, and save durable progress separately from the active scene.

## 22 December 2020 — cameras and 3D drawing (118 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=37&rtype=presentation)

- The visible slides show the 3D camera's viewing frustum, field of view, and near/far planes. A later sketch traces a point through model, world, view, projection, viewport, and screen space.
- A late drawing explains triangle strips and vertex indices for a mesh. The chat mentions zooming in and out.
- **What to retain for TwinShift:** for a 2D camera, understand world-to-screen transforms and their inverse for input. If moving into 3D, add view/projection matrices and know which geometry is inside the frustum. The [week 13 script](sources/lab-week-13.pdf) has the written detail.

## 5 January 2021 — pathfinding (60 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=36&rtype=presentation)

- The visible demonstration sketches search over a grid, runs a pathfinding agent among obstacles, and later draws a sparse graph of waypoints across a map. The chat compares A*, breadth-first search, and Dijkstra; it says A* keeps costs and uses a heuristic estimating distance to the goal.
- Discussion in chat also raises updating paths after obstacles change, limiting the search region, and whether to precompute or calculate on a background thread.
- **What to retain for TwinShift:** use graph nodes/edges and a heuristic when an agent truly needs navigation; recalculate only when the route or world changes enough to matter. The [weeks 9–10 script](sources/lab-weeks-09-10.pdf) explains the algorithm.

## 12 January 2021 — advanced physics and scripted sequences (95 minutes)

[Open recording](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=35&rtype=presentation)

- An early sketch considers movement against sloped surfaces. The chat mentions concave shapes and the relationship between lever arm and force, consistent with the advanced physics material.
- The later Xcode walkthrough switches to a `Mad Driver` intro: car objects and music are initialized, and an `IntroMode` switch advances several cars through approach, braking, explosion, and fire states. A performance/debug panel is visible during the demonstration.
- **What to retain for TwinShift:** use an explicit state machine for scripted sequences; each step should have a condition for advancing. For rotating bodies or irregular shapes, consult the [week 14 script](sources/lab-week-14.pdf), and for scripted sequences/profiling the [week 15 script](sources/lab-week-15.pdf).
