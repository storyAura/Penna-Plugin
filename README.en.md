# Penna Plugin Market

The plugin directory for [Penna](https://github.com/storyAura/Penna). **Settings → Plugins → Plugin market** in Penna reads `index.json` from this repository, lists each plugin with its description and source repository, and **Install** downloads the latest Release from that repository.

[简体中文](README.md)

## Plugins

| Plugin | Author | Description | Program |
|---|---|---|---|
| [NovelAI](https://github.com/storyAura/Penna-NovelAI) | storyAura | Generate images with NovelAI, with Anlas estimates, character prompts and precise reference | Yes |
| [Nibbles](https://github.com/storyAura/Penna-Nibbles) | storyAura | Generate images with Nibbles: text to image, image editing, style reference and the Nibbles gallery | Yes |
| [Tag Complete](https://github.com/storyAura/Penna-TagComplete) | storyAura | Autocomplete Danbooru tags, characters and artists in the draft, by Chinese, English or alias | Yes |
| [SnapRef Character Reference](https://github.com/storyAura/Penna-SnapRef) | storyAura | Draw a character from reference images with the SnapRef Moss workflow, with strength and fidelity controls | No |
| [ComfyUI Link](https://github.com/storyAura/Penna-ComfyLink) | storyAura | Generate images on your phone with the ComfyUI on a computer in the same network; install on both and pair with a code | Yes |

Plugins with a program run that program on your computer; Penna lists the permissions they request before installing.

## Listing your plugin

Plugins live in their authors' own GitHub repositories; this repository records only the address and description.

1. Write the plugin following the [plugin specification](https://github.com/storyAura/Penna/blob/main/docs/plugin-spec.md) and put it in a public GitHub repository.
2. Attach the plugin's `.zip` (with `plugin.json` at the top level) to a Release. Without a Release, Penna downloads the default branch. For a plugin in a subfolder, write `repo` as `https://github.com/owner/repo/tree/branch/path`.
3. Fork this repository, add an entry at the end of `plugins` in `index.json`, and add a row to the plugin tables in both `README.md` and `README.en.md`:

   ```json
   {
     "id": "my-plugin",
     "name": { "zh": "中文名", "en": "English name" },
     "author": "your GitHub username",
     "repo": "https://github.com/you/repo",
     "description": {
       "zh": "一句话介绍",
       "en": "One-line description"
     },
     "program": false
   }
   ```

   - `id` matches the `id` in the plugin's `plugin.json`: lowercase letters, digits and `-`.
   - `program`: `true` when the plugin includes a program (`server` in `plugin.json`).
4. Run `python tools/check_index.py` to check the format, then open a pull request. Describe what the plugin does; for plugins with a program, describe what the program does and which network services it connects to.

To update a plugin, publish a new Release in its own repository; this repository does not change.

## License

This repository is MIT licensed. Each plugin's license is in its own repository.
