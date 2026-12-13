# TINR labs: the fast path

**Read this in about 20 minutes.** It condenses the weekly lab descriptions on the [TINR course page](https://ucilnica.fri.uni-lj.si/course/view.php?id=30) and links each topic to its [BBB recording list](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/view.php?id=37130). The 13 recordings run from 13 October 2020 to 12 January 2021 and total about 19 hours 14 minutes. The course reuses them in 2026/27. I reviewed selected visible frames and chat from every recording, oldest first; see [video notes](VIDEO-NOTES.md). This is **not a verbatim transcript** or a full viewing of the spoken material; audio-only details have not been verified.

I reviewed and saved the course's **11 written lab scripts covering weeks 1–15** in [sources](sources). They explain the course's progression from a small playable game through graphics, input, physics, rules, AI, menus, sound, cameras, 3D, and scripted sequences. Their XNI/iOS syntax is historical; your project uses MonoGame/C#. See the [deeper notes](DEEP-DIVE.md) when you need to implement or discuss these ideas.

**If you have five minutes:** read the next paragraph, the six bold ideas below, and the TwinShift priority list. If you have 20 minutes, read the full guide. Use the recording and script links only when you need a specific implementation detail.

For active recall, use the [13 short flashcards](FLASHCARDS.md). For implementation questions, use the [deeper notes](DEEP-DIVE.md). For observations specific to each playback, use the [video notes](VIDEO-NOTES.md).

For a feature idea mapped to every course assignment, see the [Twin Shift task map](TWINSHIFT-TASK-MAP.md).

## The entire course in one minute

Your game is a loop: **read input → update the world → detect and resolve interactions → draw → repeat**. Start with one playable mechanic. Keep the game's *rules* separate from reusable systems such as rendering, input, physics, audio, and menus. Add each system only when the game needs it. The labs grow one example game through those steps, then branch into AI, 3D, and advanced physics.

For **TwinShift**, the current `TwinShiftGame.cs` already loads textures and draws sprites from an atlas. `Update()` still has no game logic. The most valuable next concepts are game state, input, movement, and collision; later topics can build on those.

## Watch-free route through the labs

| Lab recording | What to understand | What to produce in your own game |
| --- | --- | --- |
| [13 Oct: setup](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=47&rtype=presentation) | Start from a tiny game concept, then set up the framework and assets. | One-page concept and a running project. |
| [20 Oct: sprites](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=46&rtype=presentation) | A sprite atlas stores many images in one texture. `SpriteBatch.Draw` selects a source rectangle and places it on screen. Animation changes the source rectangle over time. | Static sprites on screen; animation if useful. |
| [27 Oct: architecture](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=45&rtype=presentation) | Separate reusable engine services from game-specific rules. A scene owns objects; states such as menu and gameplay decide what runs. | A manageable project structure instead of one giant `Game` class. |
| [3 Nov: touch and movement](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=44&rtype=presentation) | Convert input into player intent; update positions using elapsed time. | Players can control objects and see them move. |
| [10 Nov: collision](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=43&rtype=presentation) | Detect overlap using simple shapes first. Separate *detecting* a collision from *responding* to it. | Objects interact when they meet. |
| [17 Nov: game rules](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=42&rtype=presentation) | Turn collisions into rules: scoring, lives, win/lose, and resets. The Wall demo becomes a full round of play. | One complete playable loop from start to finish. |
| [24 Nov: changing scenes](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=41&rtype=presentation) | Breakout adds power-ups. Adding/removing objects while iterating a collection requires a safe change queue. Observer and factory patterns organize reactions and object creation. | Objects spawn and disappear during play. |
| [1 Dec: reactive AI](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=40&rtype=presentation) | Replace a human opponent with an agent that observes the world and picks an action; a state machine can give it several behaviors. | At least one in-game reactive agent. |
| [8 Dec: audio and dynamic music](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=39&rtype=presentation) | Trigger effects on game events; adapt music to game state using segments or transitions. | Sounds that reinforce gameplay actions. |
| [15 Dec: UI and saving](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=38&rtype=presentation) | Controls are buttons/sliders/etc.; menus are screens with transitions. Save durable data, such as settings or a high score, outside transient game state. | Menu, controls, and simple persistent settings/score. |
| [22 Dec: cameras and 3D](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=37&rtype=presentation) | A 2D camera transforms world positions; a 3D camera uses view and projection matrices. Primitives and models provide 3D drawing. | Optional: a moving 2D camera, or a 3D scene. |
| [5 Jan: A* pathfinding](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=36&rtype=presentation) | Represent space as nodes and edges. A* searches toward a goal using cost so far plus an estimated cost remaining. | Optional: an agent can navigate around obstacles. |
| [12 Jan: advanced physics and scripted sequences](https://ucilnica.fri.uni-lj.si/mod/bigbluebuttonbn/bbb_view.php?action=play&bn=351&rid=35&rtype=presentation) | Rotation adds angular velocity and torque; an explicit sequence state drives staged game events. | Optional: rotating bodies or a scripted intro. |

The [course page](https://ucilnica.fri.uni-lj.si/course/view.php?id=30) also provides a week-15 written script on scripted sequences, debugging, and performance profiling. The 12 January recording includes a scripted intro and a visible performance panel.

## The six ideas to actually learn

**Memory version:** (1) update world state with elapsed time; (2) translate controls into actions; (3) detect collisions, then decide their effects; (4) give the game goals, rules, and states; (5) queue additions/removals while updating a scene; (6) let AI observe and choose actions, using A* only when it needs a route.

### 1. Game loop and time

`Update(gameTime)` changes the world; `Draw(gameTime)` displays the current world. Keep gameplay decisions in `Update`, so rendering does not secretly change the simulation. Movement should use elapsed seconds: `position += velocity * dt`. If you instead add a fixed number of pixels each frame, faster machines make the game run faster. In MonoGame, `dt` is usually `gameTime.ElapsedGameTime.TotalSeconds`.

**TwinShift example:** move a ship in `Update`; draw it at its stored position in `Draw`. The atlas source rectangle belongs to the visual definition, while position belongs to the object's changing state.

The architecture script's suggested update order is a useful mental model: **player input → AI decisions → physics and collisions → scene changes → win/loss rules → render**. Each stage reads the world left by the previous stage. MonoGame may call `Update` and `Draw` at a fixed target rate, but `ElapsedGameTime` still tells you how much simulation time passed.

For atlas animation, store a sequence of source rectangles and a duration for each frame. Advance an animation timer in `Update`, then let `Draw` use the current rectangle. An explosion needs its **own start time**; using the game's total time would make every explosion jump to the same global frame.

### 2. Input is intent, not game rules

Read keyboard, touch, or controller input and turn it into a small command such as *move left*, *fire*, or *pause*. Then let gameplay decide whether the action is allowed. This keeps the same rules usable across desktop and mobile controls. For touch, distinguish a new press from a held contact and convert screen coordinates to your game's coordinate system.

### 3. Collisions have two steps

First ask whether shapes intersect. For rectangles, test whether their horizontal and vertical intervals overlap. Circles use distance between centers compared with the sum of radii. Then decide what the collision *means*: bounce, damage, score, pickup, or game over. Start with approximate shapes around sprites; pixel-perfect collision is rarely needed for a first playable version.

### 4. A playable game needs states and rules

A world full of moving sprites is a demo. A game has a goal, constraints, and an outcome. Define states such as `Menu`, `Playing`, `Paused`, and `GameOver`, and explicit transitions between them. Put scoring, lives, spawning, and restart behavior in gameplay code. A tiny complete loop is more useful than many disconnected features.

The script divides the world into a **Scene** (the collection of game objects), a **Level** (creates and resets a scene), a **Renderer** (draws it), and **Gameplay** (coordinates players, physics, level updates, and rules). You do not have to copy that class structure exactly. The point is that changing how a ship looks should not alter how it moves or scores points.

### 5. Scenes change during play

When a collision destroys an enemy or creates a power-up, avoid editing the same collection inside a `foreach` that is traversing it. Record pending additions/removals and apply them after the update pass. A factory can create new objects; events or observer-style callbacks can announce that an object was hit or removed. Use patterns where they simplify real interactions, not merely because they appear in the lab.

### 6. AI is a decision loop

A reactive agent reads the current world and chooses an action, for example moving toward a puck. A state machine adds modes such as *chase*, *defend*, and *recover*. Pathfinding is a separate problem: A* finds a route through a graph when the direct route is blocked. Its priority estimate is `f(n) = g(n) + h(n)`: cost traveled plus estimated cost to the goal. You only need this if your game has navigable obstacles.

## The later topics in two minutes

- **UI, menus, saving:** Treat a menu as another game state. A button responds to a click or tap and causes a transition or changes a value. Persist settings and high scores when they change or when the game exits; load them at startup. Save *data*, not live references to textures or framework objects.
- **Sound:** Load sound effects through the content pipeline and play them at meaningful events such as a hit, pickup, or victory. Keep audio triggers with game events so drawing the same frame twice cannot accidentally play a sound twice. Music is usually longer-running and controlled by state transitions.
- **Cameras and 3D:** In 2D, `screen = (world - cameraPosition) * zoom`; a camera matrix applies this to all sprites. In 3D, a **world matrix** places a model, a **view matrix** represents the camera, and a **projection matrix** maps depth to the screen. TwinShift can use the 2D camera idea without adopting 3D.
- **Advanced physics:** Position and velocity describe translation; angle and angular velocity describe rotation. A force can change velocity, while torque changes rotation. Convex collision shapes are easier to test than arbitrary concave outlines; complex shapes can be split into convex pieces.
- **Scripted sequences and profiling:** A level can schedule events in a deliberate order, such as an opening animation followed by player control. When performance drops, measure where time is spent before optimizing. The course lists this as a later lab with a written script, but the 13-recording list does not show its own video.

## What to prioritize for TwinShift

1. **Now:** store sprite positions and velocities; move them in `Update` using `dt`.
2. **Next:** add keyboard/touch commands and simple hitboxes.
3. **Then:** specify the goal, scoring, failure, and restart so a complete round is possible.
4. **After that:** create gameplay/menu states and safe object spawn/removal.
5. **Only if the game needs them:** enemy AI, A*, 3D, convex-body physics, networking.

The course's current assessment page says the final project must demonstrate the features for which you claim task points inside an actual game, rather than isolated technology demos. Treat the [current course page](https://ucilnica.fri.uni-lj.si/course/view.php?id=30) and each assignment page as authoritative for 2026/27 requirements and deadlines; the linked recordings are from 2020/21.

## Quick self-check

If you can answer these without looking, you have the main ideas:

1. Why does movement use `velocity * dt`?
2. What is the difference between detecting a collision and responding to one?
3. What turns a sprite demo into a complete game?
4. Why can adding an object during a scene's `foreach` cause trouble?
5. When would a reactive agent be enough, and when would A* help?
6. Which features does TwinShift actually need to become playable?

**Answers:**

1. `dt` makes motion depend on elapsed time instead of frame count, so speed stays consistent when frame rate varies.
2. Detection asks *did shapes meet?* Response applies a game rule: bounce, damage, score, pickup, or something else.
3. A goal, player actions, constraints, a result, and a way to start/restart make a complete loop.
4. Changing a collection during enumeration can invalidate the iterator or cause objects to be skipped; apply queued changes after the pass.
5. Reactive AI works when it can decide from the current situation. A* helps when it must find a path through obstacles.
6. The present project needs input and changing positions in `Update`, interactions or collision, and a clear win/lose or score loop. Add other systems according to the actual game design.

Ask me any of these, or show me a line of your game code. I can explain the concept, trace the behavior, or help apply it to TwinShift.

## Written sources for deeper questions

The course provides scripts for [weeks 1–2](sources/lab-weeks-01-02.pdf), [3–4](sources/lab-weeks-03-04.pdf), [5](sources/lab-week-05.pdf), [6](sources/lab-week-06.pdf), [7–8](sources/lab-weeks-07-08.pdf), [9–10](sources/lab-weeks-09-10.pdf), [11](sources/lab-week-11.pdf), [12](sources/lab-week-12.pdf), [13](sources/lab-week-13.pdf), [14](sources/lab-week-14.pdf), and [15](sources/lab-week-15.pdf). These and the example projects on the [course page](https://ucilnica.fri.uni-lj.si/course/view.php?id=30) are where to check implementation details when a question goes beyond this guide.
