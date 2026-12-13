using System;
using TwinShift.Core.Localization;
using System.Collections.Generic;
using System.Globalization;
using Microsoft.Xna.Framework;
using Microsoft.Xna.Framework.Graphics;
using Microsoft.Xna.Framework.Input;
using static System.Net.Mime.MediaTypeNames;
using Microsoft.Xna.Framework.Input.Touch;
using System.Runtime.Intrinsics;
using System.Reflection.Metadata;

namespace TwinShift.Core
{
    /// <summary>
    /// The main class for the game, responsible for managing game components, settings, 
    /// and platform-specific configurations.
    /// </summary>
    public class TwinShiftGame : Game
    {
        // Resources for drawing.
        private GraphicsDeviceManager graphicsDeviceManager;
        private SpriteBatch spriteBatch;
        private Texture2D backgroundTexture;
        private Texture2D spritesTexture;
        private SpriteFont hudFont;
        private Texture2D overlayTexture;


        //Locations of the ships
        private bool blueShipOuterLane = false;
        private bool pinkShipOuterLane = false;

        //Asteroid info
        private Vector2[] asteroidPositions = 
        {
            new Vector2(290f, -80f),
            new Vector2(500f, -300f)
        };
        private Vector2 asteroidVelocity = new Vector2(0f, 150f);

        private bool gameOver;

        //Mouse
        private bool mouseWasDown;

        /// <summary>
        /// Indicates if the game is running on a mobile platform.
        /// </summary>
        public readonly static bool IsMobile = OperatingSystem.IsAndroid() || OperatingSystem.IsIOS();

        /// <summary>
        /// Indicates if the game is running on a desktop platform.
        /// </summary>
        public readonly static bool IsDesktop = OperatingSystem.IsMacOS() || OperatingSystem.IsLinux() || OperatingSystem.IsWindows();

        /// <summary>
        /// Initializes a new instance of the game. Configures platform-specific settings, 
        /// initializes services like settings and leaderboard managers, and sets up the 
        /// screen manager for screen transitions.
        /// </summary>
        public TwinShiftGame()
        {
            graphicsDeviceManager = new GraphicsDeviceManager(this);
            IsMouseVisible = true;

            // Share GraphicsDeviceManager as a service.
            Services.AddService(typeof(GraphicsDeviceManager), graphicsDeviceManager);

            Content.RootDirectory = "Content";

            // Configure screen orientations.
            graphicsDeviceManager.SupportedOrientations = DisplayOrientation.LandscapeLeft | DisplayOrientation.LandscapeRight;


        }

        /// <summary>
        /// Initializes the game, including setting up localization and adding the 
        /// initial screens to the ScreenManager.
        /// </summary>
        protected override void Initialize()
        {
            base.Initialize();

            // Load supported languages and set the default language.
            List<CultureInfo> cultures = LocalizationManager.GetSupportedCultures();
            var languages = new List<CultureInfo>();
            for (int i = 0; i < cultures.Count; i++)
            {
                languages.Add(cultures[i]);
            }

            // TODO You should load this from a settings file or similar,
            // based on what the user or operating system selected.
            var selectedLanguage = LocalizationManager.DEFAULT_CULTURE_CODE;
            LocalizationManager.SetCulture(selectedLanguage);
        }

        /// <summary>
        /// Loads game content, such as textures and particle systems.
        /// </summary>
        protected override void LoadContent()
        {
            base.LoadContent();

            spriteBatch = new SpriteBatch(GraphicsDevice);

            backgroundTexture = Content.Load<Texture2D>("Sprites/background");
            spritesTexture = Content.Load<Texture2D>("Sprites/sprites");
            
            hudFont = Content.Load<SpriteFont>("Fonts/Hud");
            overlayTexture = new Texture2D(GraphicsDevice, 1, 1);
            overlayTexture.SetData(new[] {Color.White});
        }

        /// <summary>
        /// Updates the game's logic, called once per frame.
        /// </summary>
        /// <param name="gameTime">
        /// Provides a snapshot of timing values used for game updates.
        /// </param>
        protected override void Update(GameTime gameTime)
        {
            // Exit the game if the Back button (GamePad) or Escape key (Keyboard) is pressed.
            if (GamePad.GetState(PlayerIndex.One).Buttons.Back == ButtonState.Pressed
                || Keyboard.GetState().IsKeyDown(Keys.Escape))
                Exit();

            if (IsDesktop)
            {
                MouseState mouse = Mouse.GetState();
                bool mouseIsDown = mouse.LeftButton == ButtonState.Pressed;

                if (IsActive && mouseIsDown && !mouseWasDown)
                    ToggleShipAt(new Vector2(mouse.X, mouse.Y));

                mouseWasDown = mouseIsDown;
            }

            if (IsMobile)
                foreach (TouchLocation touch in TouchPanel.GetState())
                {
                    if (touch.State == TouchLocationState.Pressed)
                        ToggleShipAt(touch.Position);
                }



            if (!gameOver)
            {
                
            
                float deltaTime = (float)gameTime.ElapsedGameTime.TotalSeconds;

                for (int i = 0; i < asteroidPositions.Length; i++)
                {
                    asteroidPositions[i] += asteroidVelocity * deltaTime;

                    if (asteroidPositions[i].Y > GraphicsDevice.Viewport.Height + 100f)
                        asteroidPositions[i].Y = -100f;
                }

                if(ShipHitAsteroid())
                    gameOver = true;
            }
           
            
            base.Update(gameTime);
        }

        private bool ShipHitAsteroid()
        {
            Vector2 bluePosition = new Vector2(blueShipOuterLane ? 110f : 290f, 350f);
            Vector2 pinkPosition = new Vector2(pinkShipOuterLane ? 690f : 500f, 350f);
            const float combinedRadius = 115f;
            float maxDistanceSquared = combinedRadius * combinedRadius;

            foreach(Vector2 asteroidPosition in asteroidPositions)
            {
                if (Vector2.DistanceSquared(bluePosition, asteroidPosition) <= maxDistanceSquared ||
                Vector2.DistanceSquared(pinkPosition, asteroidPosition) <= maxDistanceSquared)
                return true;
            }

            return false;
        }



        /// <summary>
        /// Moves the ship from one lane to another
        /// </summary>
        /// <param name="position"></param>
        private void ToggleShipAt(Vector2 position)
        {
            Viewport viewport = GraphicsDevice.Viewport;

            if (position.X < 0 || position.X >= viewport.Width ||
                position.Y < 0 || position.Y >= viewport.Height)
                return;

            if (position.X < viewport.Width / 2f)
                blueShipOuterLane = !blueShipOuterLane;
            else
                pinkShipOuterLane = !pinkShipOuterLane;
        }

        /// <summary>
        /// Draws the game's graphics, called once per frame.
        /// </summary>
        /// <param name="gameTime">
        /// Provides a snapshot of timing values used for rendering.
        /// </param>
        protected override void Draw(GameTime gameTime)
        {
            // Clears the screen with the MonoGame orange color before drawing.
            GraphicsDevice.Clear(Color.MonoGameOrange);

            spriteBatch.Begin();


            //Background
            spriteBatch.Draw(
                backgroundTexture,
                new Rectangle(0,0, GraphicsDevice.Viewport.Width, GraphicsDevice.Viewport.Height),
                Color.White
            );

            Rectangle blueShip = new Rectangle(0, 0, 313, 313);
            Rectangle pinkShip = new Rectangle(0, 313, 313, 313);
            Rectangle asteroid = new Rectangle(939, 0, 315, 313);


            //Objects
            spriteBatch.Draw(
                spritesTexture,
                new Vector2(blueShipOuterLane ? 110 : 290, 350),
                blueShip,
                Color.White,
                0f,
                new Vector2(blueShip.Width/2f, blueShip.Height/2f),
                0.7f,
                SpriteEffects.None,
                0f
            );

            spriteBatch.Draw(
                spritesTexture,
                new Vector2(pinkShipOuterLane ? 690 : 500, 350),
                pinkShip,
                Color.White,
                0f,
                new Vector2(pinkShip.Width/2f, pinkShip.Height/2f),
                0.7f,
                SpriteEffects.None,
                0f
            );

            for (int i = 0; i < asteroidPositions.Length; i++)
            {
                spriteBatch.Draw(
                    spritesTexture,
                    asteroidPositions[i],
                    asteroid,
                    Color.White,
                    0f,
                    new Vector2(asteroid.Width/2f, asteroid.Height/2f),
                    0.6f,
                    SpriteEffects.None,
                    0f
                );
            }



            if(gameOver)
            {
                Viewport viewport = GraphicsDevice.Viewport;
                spriteBatch.Draw(overlayTexture, viewport.Bounds, Color.Black * 0.65f);

                const string message = "GAME OVER";
                Vector2 textSize = hudFont.MeasureString(message);
                spriteBatch.DrawString(
                    hudFont,
                    message,
                    new Vector2(viewport.Width / 2f, viewport.Height / 2f),
                    Color.White,
                    0f,
                    textSize / 2f,
                    2f,
                    SpriteEffects.None,
                    0f
                );
            }

            
            spriteBatch.End();

            base.Draw(gameTime);
        }
    }
}
