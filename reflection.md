# Reflection

> **Draft by Claude from Jack's notes (Dec 1).** Jack: rewrite it in your own voice. Items in [brackets] still need your answer. Current length: about 250 words.

The next person is a new player joining our server. They own Minecraft, but may never have installed a mod. I wanted the game to work for anyone, whatever their skill level: they should be able to come in and just figure it out. That goal shaped every part of this handoff. The guide starts by explaining what CurseForge is, and every step says what you should see.

We built the game with Claude for nearly all the code and design work, and with Ollama running Qwen3 4B Instruct for Lumina, the in-game companion. We also tested Llama 3.2 and a thinking version of Qwen3, and rejected both. Claude was the most useful tool by far.

Fixing things by hand was minimal. The real work was iteration: tweaking changes until they behaved. Three things took the most effort. Quest exceptions had to be reworked so tasks complete automatically instead of needing checkmarks to click. The Easy NPC skins needed manual setup so the server forces them to download as a texture pack. Lumina's journal screen wasn't intuitive at first and took several passes.

Comparing formats, [which was faster to read, the text summary or the visual overview, and what did each leave out?]

We reused the story map, the git history and gameplay footage across the guide, the video and the overview.

[Still unverified: anything you haven't playtested yet.]

[Which workflow will you keep using, and why?]
