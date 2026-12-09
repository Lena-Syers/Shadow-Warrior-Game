<img width="574" height="382" alt="front page" src="https://github.com/user-attachments/assets/604a2caa-7354-411b-a284-33f51847c37d" />

# Shadow-Warrior-Game
Lena Syers
This is my final project for EW200
My game involves a sliding background screen with a shadow warrior who jumps over spikes on an up keypress.

Total: 42 points

# Keyboard King: Incorporate key press events in the game play (2)
Jump on up-key

# Level Up: Multiple game levels or increasing difficulty (4) 
My screen scroll keeps speeding up as you continue playing to dodging spikes is harder

# Physical: Incorporate some type of physics (gravity, elastic collisions, etc.) (4)
Gravity in jumping. This was really complicated for my game.

# Shifting Screens: Multiple screens (game play instructions, game over, etc) (2)
Game Over screen

# Muzak: Play continuous background music during the game (2)
I got my favorite anime music from Chainsaw Man. It just loops over and over again.

# Points-R-Us: Track player score (2)
You can see the current score in that life on the top right of the screen

# Over Achiever: Track high score between game plays (4)
Tracks high score in yellow on top right under your score

# Offset camera (4):
When Shadow Warrior jumps, the camera shifts up and down with your character to make the game look less static. This got really complicated when it came to collisions and gravity because the rects keeps changing location based on the camera’s offset. 

# Screen Scroll (5):
My screen slides in a loop in the background. Blitting it took some creativity and a lot of patience with Google Gemini. This definitely took a lot of guess and check work because of seeing if I could complete the jump over the spikes such that it was difficult but possible.

# Gem images (3):
I used gemini to create my Shadow Warrior and spikes which turned into way more work then I expected because I had to produce lots of images for the animation and resize them because gemini kept changing the sizes and file types.

# Hitboxes (4):
Instead of using simple collisions with precut sprites. I created custom hitboxes for each spike by first editing the mask with Paint on file explorer to get rid of unnecessary background and then editing the mask again with pygame in order to get rid of the transparent padding around the spikes and create the new rect based on transparency of pixels. But that still wasn’t good enough because Shadow would barely snag the edge of a spike and die, so I shrank the rects to create custom hitboxes that are 50% of the size of the original rect. 

# 2nd Try (2):
Get multiple lives and reset the level (scroll speed, spike respawn, and Shadow start location) each time

# Shadow Animation (4):
I never would have thought that creating such a simple running and jumping animation would have taken so long. I genuinely think I spent 5 or more hours just creating the images, editing the files, and writing to code with lists to cycle through the various frames at a speed that was realistic and visually satisfying.
