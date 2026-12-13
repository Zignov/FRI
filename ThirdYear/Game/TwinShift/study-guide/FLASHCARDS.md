# TINR labs: one question per recording

Try the question before reading its answer. These cards follow the [13 recordings](README.md#watch-free-route-through-the-labs). They reflect the written scripts and [visible recording observations](VIDEO-NOTES.md); they are not quotes from the audio.

1. **13 Oct — What should exist before building systems?** A small game concept: what the player does, the goal, and the simplest playable version. Build a complete loop before expanding it.
2. **20 Oct — Why use a sprite atlas?** It packs several images into one texture. A source rectangle selects one image; an animation changes that rectangle with time.
3. **27 Oct — What belongs in Scene, Level, Renderer, and Gameplay?** Scene holds objects; Level creates/resets their arrangement; Renderer draws; Gameplay coordinates players and rules.
4. **3 Nov — Why multiply velocity by elapsed time?** It converts speed in pixels per second into the correct distance for the current update, even when frame time varies.
5. **10 Nov — Is overlap detection the same as a game reaction?** No. A collision test reports that shapes meet. The game decides whether to bounce, damage, score, collect, or ignore.
6. **17 Nov — What makes Wall more than a physics demo?** Lives, loss conditions, reset behavior, and other rules create a round the player can finish.
7. **24 Nov — Why queue scene changes?** The game may be enumerating objects when a collision requests a spawn or removal. Applying the change after enumeration keeps the iteration valid.
8. **1 Dec — What does a reactive agent do?** It observes the current state and selects an action. A state machine adds modes such as chase and defend.
9. **8 Dec — When should sound or music change?** Trigger effects on game events; switch or branch music segments when the game state changes.
10. **15 Dec — What should be saved?** Durable data such as settings and high scores. The current scene and framework resources are usually recreated when the game starts.
11. **22 Dec — What do world, view, and projection each do?** World places a 3D object; view describes the camera; projection maps the camera's 3D view onto the screen.
12. **5 Jan — When is A* useful?** When an agent needs a route through a graph with obstacles. It compares traveled cost plus an estimate of remaining cost.
13. **12 Jan — How should a scripted intro advance?** Give it explicit states and a clear condition for each transition; the same lab also discusses rotating bodies and torque.

**Apply it to TwinShift:** Open `TwinShift.Core/TwinShiftGame.cs`. Which of the first seven answers describes the next missing step? The current `Update()` has a placeholder, so start by storing world state and changing it from input and elapsed time. Then define an interaction and a win/loss loop.
