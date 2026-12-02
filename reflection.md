# Reflection

> Drafted with Claude from Jack's notes and answers, Dec 1, 2026.

The next person for this is a new player joining our server. They already own Minecraft, but they might never have installed a mod before. My goal was for anyone, at any skill level, to be able to jump in and just figure it out. That's why the guide starts with what CurseForge even is, and every step shows what you should be seeing.

Claude did essentially all of the code and design work. For Lumina, the in-game companion, we run Qwen3 4B Instruct through Ollama. We tried Llama 3.2 and a thinking version of Qwen3 too, but neither worked as well. Claude was by far the most useful tool.

I didn't have to fix much by hand. Most of the work was iteration, tweaking things until they actually behaved. Three things took the most work. Quest exceptions got reworked so tasks complete on their own instead of needing checkmarks clicked. The Easy NPC skins needed manual setup so the server forces them down as a texture pack. Lumina's journal screen wasn't intuitive at first and took a few passes.

Between the two formats, I liked the visual overview better because I tend to skim. It gives you the whole game at a glance, but it leaves out the why behind each part. The text summary has that detail, it just takes longer to get through.

We reused a lot across the handoff. The story map, the git history and the gameplay footage all show up in the guide, the video and the overview.

There's still plenty that isn't verified. A lot of the quest work needs playtesting, and Lumina needs more work.

As for workflows, I'm keeping all of them: Claude for the code, a thread for each feature, and playtesting with Lauren. The game isn't done, so all of that is ongoing.
