# Reflection

> **Draft by Claude from Jack's notes (Dec 1).** Jack: rewrite it in your own voice. Jack's answers added Dec 1. Current length: about 295 words.

The next person is a new player joining our server. They own Minecraft, but may never have installed a mod. I wanted the game to work for anyone, whatever their skill level: they should be able to come in and just figure it out. That goal shaped every part of this handoff. The guide starts by explaining what CurseForge is, and every step says what you should see.

We built the game with Claude for nearly all the code and design work, and with Ollama running Qwen3 4B Instruct for Lumina, the in-game companion. We also tested Llama 3.2 and a thinking version of Qwen3, and rejected both. Claude was the most useful tool by far.

Fixing things by hand was minimal. The real work was iteration: tweaking changes until they behaved. Three things took the most effort. Quest exceptions had to be reworked so tasks complete automatically instead of needing checkmarks to click. The Easy NPC skins needed manual setup so the server forces them to download as a texture pack. Lumina's journal screen wasn't intuitive at first and took several passes.

Comparing formats, I preferred the visual overview because I tend to skim. It shows the whole game at a glance, but it leaves out the reasons behind each part. The text summary keeps that detail, though it takes longer to read.

We reused the story map, the git history and gameplay footage across the guide, the video and the overview.

Some of it is still unverified. A lot of the quest work still needs playtesting, and the AI companion needs more work.

I'll keep using all of these workflows: Claude for the code, a separate thread for each feature, and playtesting with Lauren. The game isn't finished, so this work is ongoing.
