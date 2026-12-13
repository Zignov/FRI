# Lab details for questions and implementation

This expands the [quick guide](README.md) with details from the course's written lab scripts. The code in those scripts uses historical XNI/Objective-C. The examples here explain the concepts in MonoGame/C# terms. These notes are based on the scripts, not a transcription of the BBB audio.

## Weeks 3–4: architecture, sprites, and animation

Source: [weeks 3–4 script](sources/lab-weeks-03-04.pdf), 23 pages.

The script separates startup into non-graphics initialization and loading content that needs a working graphics device. During the loop, it suggests this update sequence: input, AI, physics, scene objects, game rules, then drawing. Components can have an enabled/visible flag and an explicit update/draw order, but adding components alone does not remove the need to decide what data each one owns.

Its example architecture gives **Scene** the collection of world objects, **Level** responsibility for building and resetting that scene, **Renderer** responsibility for drawing it, and **Gameplay** responsibility for the players, physics coordination, and rules. The purpose is to prevent a single growing `Game` class from mixing simulation state with rendering details. In MonoGame, you can use `GameComponent`/`DrawableGameComponent`, or plain classes called from `TwinShiftGame.Update` and `Draw` in a deliberate order.

For sprites, the **atlas texture** is the whole image file; a **source rectangle** chooses the sprite inside it; **origin** chooses which point in that sprite is aligned with the object's world position. This lets different world objects reuse one texture. An animation replaces the source rectangle over time. Each instance needs its own timer or start time when animations can begin at different moments, such as two explosions.

## Week 5: input and movement

Source: [week 5 script](sources/lab-week-05.pdf), 5 pages.

### Input is sampled at the start of each update

Read the current state of each device, then turn it into changes in the game world. The script names `KeyboardState`, `MouseState`, `GamePadState`, and `TouchCollection`. It demonstrates two ways to handle multi-touch: accept exactly one contact, or iterate every contact and select those in a relevant screen region.

A touch has a **position**, a **state**, and an **ID** that remains the same for that contact. The script describes a new contact as `Pressed`, following updates as `Moved` (even if its position has not changed), and the final update as `Released`. Use the ID to associate a continuing touch with the same player or object. A tap action should happen on the press transition, while dragging should follow the continuing contact. Do not interpret `Moved` alone as proof that the finger actually changed position.

For TwinShift, translate touch or keyboard input into an action such as “player 1 moves left” rather than putting game rules into the input-reading code. The simple lab task is satisfied when touch changes an on-screen object in a way that fits the game. Initially it may set position directly; after movement exists, it can set velocity instead.

### Velocity has direction and magnitude

Adding 10 pixels every `Update` means 600 pixels per second at 60 updates per second and 300 at 30. The script derives the movement rule from speed: **change in position = velocity × elapsed time**. Velocity is a 2D vector; its direction is the direction of travel, and its length is speed.

```csharp
float dt = (float)gameTime.ElapsedGameTime.TotalSeconds;
position += velocity * dt;
```

Choose a speed in pixels per second and give the object an initial velocity. The script's interface idea is that only movable objects expose both position and velocity, so the movement system processes only those objects. In C#, this can be an interface or a simpler object type; the important behavior is the same.

The script also recommends matching physics work to the game. A Breakout-style game need not test every brick against every other brick; it mainly needs ball–brick, ball–paddle, and ball–wall tests. A completely general all-pairs engine would spend time on irrelevant pairs.

## Week 6: collisions and bounce

Source: [week 6 script](sources/lab-week-06.pdf), 6 pages.

The physics demo checks pairs of objects after movement. A naive nested loop visits every pair twice and may test an object against itself; filter relevant pairs and avoid duplicate work. A collider's simple geometric shape is separate from its sprite. The script starts with circles, half-planes, and axis-aligned rectangles, then mentions rotated rectangles and convex polygons. Simpler shapes have simpler, cheaper overlap tests.

There are **three distinct steps**:

1. **Detect:** do the two collision shapes overlap? This is a geometry question.
2. **Separate:** move overlapping objects apart so they no longer penetrate. A static object stays put; between two movable objects, the lighter one generally moves more.
3. **Respond:** optionally change velocities to produce a bounce. A wall that merely blocks a character may need only separation; a ball hitting a brick needs a velocity change.

For bounce, only the velocity component along the collision **normal** matters for the impact calculation. The script uses mass, relative velocity, and a **restitution coefficient** `e`: `0` is fully inelastic, `1` fully elastic. It calculates an impulse and applies equal and opposite velocity changes, scaled by inverse mass. Static objects have inverse mass `0`. This physical response is still separate from game effects such as removing a brick or reducing health.

## Weeks 7–8: from moving objects to a complete game

Source: [weeks 7–8 script](sources/lab-weeks-07-08.pdf), 8 pages.

### Reset the right amount of state

The Wall/Breakout example has a paddle, a ball, bricks, and walls. `Level` builds their starting arrangement and can reset **just the ball** after a lost life. `Gameplay` owns lives, difficulty, and the whole-game reset. This separation matters: losing one ball should not recreate all the bricks, while starting a new game should.

The script checks whether the ball fell below the play area. It then reduces lives and resets the ball. If the life limit has been exhausted, it resets the game. In your own design, decide explicitly whether zero lives is still playable; the example uses a condition equivalent to `lives < 0`, which depends on how it counts the initial life.

Rules can live at three levels:

1. **Object:** local reactions, such as a brick marking itself destroyed or a paddle changing the ball's direction.
2. **Level:** placement, level-specific events, and adding or removing objects.
3. **Gameplay:** player outcomes such as lives, score, win, and loss.

### Collision detection, physical response, and game response are distinct

The script's custom collision interface has a method called *before* resolution that can veto the physical collision, and a method called *after* resolution that can apply a game-specific effect. For example, a power-up might let the ball pass through bricks, while the paddle's post-collision callback steers the ball based on where it landed. Detecting overlap alone does not decide any of those rules.

For a paddle, the example maps the hit location across the paddle to an angle: a center hit sends the ball mostly upward; an edge hit sends it diagonally. It preserves the ball's overall speed after changing direction, and enforces a minimum vertical speed so the ball does not travel almost horizontally forever.

### Scene changes are delayed until enumeration is safe

A brick can request removal when hit, but the physics system may currently be iterating the scene to test collisions. Removing it immediately can invalidate that iteration. The script first shows collecting bricks in a temporary removal list. It then moves the queue into `Scene`: `AddItem` and `RemoveItem` record actions, and the scene applies them at a safe point in the update cycle. The scene can notify observers when items enter or leave.

For a small MonoGame game, two pending lists are often enough:

```csharp
foreach (var item in items)
    item.Update(gameTime); // items may request additions/removals

foreach (var item in pendingRemovals)
    items.Remove(item);
foreach (var item in pendingAdditions)
    items.Add(item);
pendingRemovals.Clear();
pendingAdditions.Clear();
```

Apply the queues at a consistent point before drawing or at the start of the next update. Decide whether a removed object can still collide later in the current update, and guard against duplicate removals. Those are implementation choices; the script's central rule is to keep scene enumeration safe.

### Levels can be code or data

The script suggests starting with a hard-coded level layout, then making more levels by subclasses or by loading layouts from text, XML, or JSON. Data files are more flexible when you need to tune many levels. A level-selection menu can come later, once the basic game loop works.

## Weeks 9–10: agents and pathfinding

Source: [weeks 9–10 script](sources/lab-weeks-09-10.pdf), 7 pages.

The script offers two places for AI. An **AI player** replaces a human player outside the world and controls an in-world object, as in air hockey. An autonomous **non-player character** lives in the scene and runs its own update logic. Both need enough information about the level to make decisions; useful strategic facts, such as goal locations, may be easier to provide directly than to infer from geometry.

A simple **reactive agent** recomputes an action from the current observation each update. A **stateful agent** keeps a mode such as chase or retreat, runs that mode's behavior, and changes mode when a condition is met. An agent with a **world model** remembers what it has observed instead of reading the entire true scene; this supports limited visibility and decisions based on incomplete information. That distinction matters when you want a fair, human-like opponent.

For pathfinding, first represent traversable space as a graph or grid. A* chooses a sequence of waypoints around obstacles; movement code then follows those points one by one. The script discusses using a 2D level array for walkability or a spatial scene index that maps grid cells to the objects inside them. The spatial index makes obstacle queries easier, but moving objects must keep it up to date. The written script assumes you know A* itself and focuses on connecting the resulting path to an agent.

## Week 11: controls, menus, and saving

Source: [week 11 script](sources/lab-week-11.pdf), 14 pages.

The script treats a user interface as a separate scene of controls above the game scene. A renderer draws labels and images; controls such as buttons combine those simple pieces with input logic. A button tracks `isDown`, `wasPressed`, and `wasReleased`. On a touch screen, it records the touch ID that began the press so another finger cannot accidentally complete it. You can begin with an in-game score label or reset button before building full menus.

Gameplay, main menu, and options are **game states**. If navigation is mostly “enter a submenu, then go back,” a stack works: deactivate the old top state, push and activate the new one; pop to return. More complex transitions call for an explicit state graph. The example's menu task is complete when the player can enter gameplay from a menu and return correctly.

The script saves scores and settings as serializable values under keys. Saving the whole world is possible only if every object in that graph supports serialization. Do not accidentally include the live `Game`, graphics resources, or components. Its examples use Cocoa archiving; in MonoGame/C#, use a data model and a suitable file format for the same principle.

## Week 12: sound and music

Source: [week 12 script](sources/lab-week-12.pdf), 3 pages.

Use a short **sound effect** for events that may happen many times, such as hits or pickups. One effect can have multiple simultaneous playback instances. A simple play call is enough for fire-and-forget sounds; keep an instance when you need to change volume, pitch, pan, pause, or stop during playback. Music is a longer-running track controlled separately, often by game state. The script also emphasizes rights to use the audio assets.

## Week 13: cameras and 3D drawing

Source: [week 13 script](sources/lab-week-13.pdf), 17 pages.

A **2D camera** changes world coordinates into screen coordinates. With only translation and zoom, `screen = (world - cameraPosition) * zoom`. Pass a camera transform matrix to `SpriteBatch.Begin` rather than repeating that arithmetic for every sprite. For input that points at the world, apply the inverse transform to screen coordinates. This is relevant to TwinShift if its world becomes larger than the window.

In 3D, the **world matrix** places a model, **view** represents the camera, and **projection** maps the camera's visible volume onto a 2D image. Near and far planes limit that volume. **Culling** skips whole objects outside the visible region by testing a simple bounding shape: a rectangle in 2D or a sphere/box against the view frustum in 3D. The bounds must contain the entire object or visible parts could disappear. Hierarchical bounds can avoid checking every individual object in a large scene.

The script then moves below `SpriteBatch`: graphics hardware draws primitives from vertices, commonly triangles. A vertex can carry position, color, normal, and texture coordinates. An index buffer reuses shared vertices instead of sending duplicates. Static vertex/index data can be retained in GPU buffers; imported models usually handle those details for you. The example uses `BasicEffect` and imported models to connect geometry, texture, lighting, and the three matrices.

## Week 14: rotation and advanced physics

Source: [week 14 script](sources/lab-week-14.pdf), 4 pages.

For **visual rotation**, give `SpriteBatch.Draw` an angle in radians and choose the sprite origin as the pivot; a center origin spins around the center, while the default top-left origin spins around a corner. For **physical rotation**, store orientation and angular velocity separately and update `angle += angularVelocity * dt`. This parallels linear `position += velocity * dt`.

Real collision-driven rotation adds moment of inertia, contact point, lever arm, and torque. A collision away from an object's center can change both linear and angular velocity. The script advises mastering 2D first; 3D movement extends vectors with a `Z` component, but 3D orientation and rotational inertia are substantially more involved.

## Week 15: scripted sequences

Source: [week 15 script](sources/lab-week-15.pdf), 3 pages. The [course page](https://ucilnica.fri.uni-lj.si/course/view.php?id=30) also mentions debugging and profiling for this lab, but this script does not explain those tools.

A sequence is a small state machine *inside* gameplay. A racing-game intro, for example, can have “car approaches,” “car brakes,” then “next car approaches” states. Entering a state sets initial values; ordinary movement runs during the state; a condition advances to the next state. Timed events, enemy waves, doors that open after a delay, and cutscenes use the same pattern. The script explicitly allows player interaction during a scripted sequence.

## What to explain if you ask me later

These PDFs now cover all 15 written lab weeks. I can check a specific concept against the relevant script, explain the idea, and translate the older XNI/Objective-C example to MonoGame/C#. The BBB recordings still need a separate review for details present only in the video or audio.
