# Drop and Create: menu taxonomy, first draft (2026-12-14)

Built from a read-only survey of the Guyanonymous' Wildcards 2027 **v3.0** release (all 18 modules, 211,783 list files) and the Wildcards 2027 team's answers. Nothing in the release is changed; the app only reads `wildcards\`.

## 1. What the files tell us

| Finding | What it means for the app |
|---|---|
| Weighting is done only by repeating lines (15,481 lists). No `{a\|b}` and no `N::` weights anywhere. | Dropdowns show each line once (from our own index). **Random** picks from the original file, so the repeats keep working. |
| 7,608 subjects have `_short`, `_medium` and `_long` versions; the bare name picks one of the three. | A **Length: Short / Medium / Long / Random** choice, shown only when the subject has them. |
| 3,577 subjects also have `_vis_medium` / `_vis_long`: the longest look-only description. | An optional "Look-only description" setting (our reading of the files, not a written rule). |
| ~20,000 `_prompt` lists are whole-picture templates that call the subject (often the `_medium` or `_long`) plus a person maker, camera and light. | "**Full scene**" mode: pick one of the template's lines, then fill in its slots. |
| ~8,500 `_scene` lists (mostly places) are pieces of a place description (view, signature feature, items, light...). | Place builders use these as their slots. |
| Every call is a bare name, and 163 real names contain `__` (e.g. `rveh_look_the_h__l__hunley`). | Resolver matches calls against the known names, longest match first. |
| 790 names exist in 2+ files on purpose. | Use the first in sorted path order (same as Prompt Studio). |
| 320 style lists use `${content=...}` (helpers\look\styles). | The style picker fills `${content}` with the user's subject, or uses the `_lines` list. |
| Person templates are chains: identity + face + hair + skin + body (build) + details, by sex and age band. | The person builder exposes these as linked dropdowns (section 3). |

## 2. Top menu: "What do you want to create?"

The menu is grouped by what users think of, not by module. Each item maps to folders and name prefixes in a small hand-edited map file; everything else comes from the generated index.

| Menu item | Main sources (module\folder) |
|---|---|
| **Person** (one, or a group) | people (women, men, gender_diverse, anyone, heritage, ages, features, groups, life_events), clothing\dressed_people / dressed_looks |
| **Outfit & clothing** (on a person, or as an item) | clothing (garments, accessories, costumes, uniforms, period, occasions, onesies) |
| **Job, role & activity** | jobs (work, sport_and_adventure, performance, crime, societies) |
| **Animal & plant** | animals (animals, plants), genres\anthro_animals |
| **Creature & fantasy being** | genres (fantasy_species, aliens, cryptids, superheroes, peoples, tropes_comics), faiths (fantasy_folk_and_classes, holy_figures, legends_myths_cults) |
| **Vehicle** | vehicles (all), toys\hobby_vehicles |
| **Object & product** | objects (everyday by material, devices, brands, art_and_craft, tools_and_gear, collections_and_curios, print_and_paper, food_drink_and_smokes, luck_and_charms, bones_and_traces, african_art), weapons |
| **Furniture & fixtures** | everyday_places\homes\rooms_and_furniture, objects\everyday (by material, building_fixtures) |
| **Toy, game & amusement** | toys (all but hobby_vehicles) |
| **Interior** (room or venue) | everyday_places (homes, work, food_drink_night, venues, public_life, rich_and_poor), odd_places\curious_rooms_and_crafts, lairs, medical\places, vice |
| **Exterior & landscape** | everyday_places (outdoors_and_worlds, travel, homes\outside_the_home), odd_places (abandoned_ruined, hidden_underground, wild_nature_extremes), faiths\faith places |
| **Event & occasion** | faiths (holidays, festivals_and_days), people\life_events, clothing\occasions, jobs\life_happenings |
| **Medical** | medical (places, exams) |
| **19+** (hidden until "I'm 19+" is clicked; off by default) | adult, medical_graphic, and the 18+ files in faiths (festival and temple scenes) |

Two modifiers sit beside every subject rather than in the top menu:
- **Look & style:** helpers\look\styles (323 art styles) and helpers\look\camera_light_style (camera, lens, light).
- **Setting & action:** helpers\scene\weather_and_setting and helpers\scene\actions_poses_conditions.

The 19+ switch also filters any template line that calls an 18+ list, so 18+ text can't reach a prompt through a call from a non-adult list.

## 3. Inside a subject: the builder

Same pattern for every subject:

1. **Pick the subject.** A searchable dropdown grouped by subfolder, e.g. Vehicle ▸ Famous cycles ▸ "Moto Guzzi V7 Sport, 1970s".
2. **Output:** *Description only* (the noun phrase) or *Full scene* (a `_prompt` template).
3. **Length:** Short / Medium / Long / Random, only if the subject has them. Optional "look only" where `_vis_` exists.
4. **Template** (Full scene only): its distinct lines as choices ("vintage press photograph", "technical illustration"...), or Random.
5. **Slots:** each `__name__` in the chosen line becomes a dropdown of that list's options (shown once each, sorted), default **Random (weighted)**. A slot that is itself a template can be opened (▸) to set its own slots, as deep as the user wants. Anything left alone stays Random.
6. **Add a person** (where the template has a person slot): opens the person builder below.
7. **Style / camera / light:** optional, from Helpers.
8. **Preview & copy:** the joined prompt, plus a "re-roll the Random parts" button. In the extension it goes straight into the txt2img prompt box.

### Person builder (core)
- **Sex:** Woman / Man / Gender diverse (trans, intersex, nonbinary) / Anyone. Template lines whose pronoun or maker doesn't fit are hidden.
- **Age band:** the bands in people\<sex>\by_age (18-19 ... 95-120, plus 10-year bands). The age and the face line stay in the same five-year half (written rule).
- **Build:** athletic, average, curvy, frail, heavy, muscular, slim, thin, very heavy (and the body-shape sets).
- **Hair texture:** C / K / S / W. These look like Curly / Coily (Afro-textured) / Straight / Wavy; **to confirm with Guy.**
- **Heritage & look:** identity (heritage), face, skin, hair style and colour, details. Each is a dropdown or Random. Face, hair texture and skin are always described (Guy's rule, so the model doesn't default to Caucasian).
- **Length:** Short / Full.
- **Name:** off, or a name (used automatically when there are two or more people, as the release does).
- **Clothing:** from Clothing, or "as the template has it".

### Sorting in every dropdown
A–Z (default) · Most common first (from the repeat counts) · Original order · Grouped (by called list or subfolder) · optional "×12 / 8%" badge · type-to-search.

## 3b. Saving prompts
After building something, the result bar offers:
- **Save this prompt**: a new .txt file holding the one prompt.
- **Add to a prompt list**: appends it as one line to a chosen .txt file (pick or create the file once; the app remembers it). One prompt per line, so the file works as a wildcard list or a batch file.
- **Send to UberPrompt**: adds it as a new box on the UberPrompt page (3c).
- Saved prompts are the final text. Optionally (setting) the app also saves the "recipe" (subject and dropdown choices) in a sidecar file, so a prompt can be reopened and edited later.

Where files go: the HTML app uses the browser's folder access (Chrome/Edge), so it writes straight into a folder the user picks once, e.g. `saved_prompts\`, and falls back to a download in other browsers. The Forge extension writes on the server side into its own `saved_prompts\` folder.

## 3c. The UberPrompt page
A page of its own for putting a long prompt together from pieces and testing their order.
- **Boxes:** each box holds one piece of prompt text: something sent from a builder, or a line loaded from a .txt file. The text in a box can be edited.
- **Loading from files:** open a .txt file. If it has one line, it becomes a box. If it has more than one, a dropdown shows its lines (searchable, each once) to choose which ones become boxes; "add all" is also offered.
- **Order:** boxes are dragged to reorder (also keyboard: move up/down). The combined prompt below updates live in the box order.
- **Per box:** on/off switch (to test the prompt without that piece without losing it), duplicate, remove, and a label showing where it came from (builder subject or file and line).
- **Joining:** pieces are joined with a single space, since list lines are full sentences. Joining is shown in the preview; the app adds no words of its own.
- **Saving:** *Save this UberPrompt* (one .txt file) and/or *Add to an UberPrompt list* (appends to a .txt file, one whole UberPrompt per line). The box layout itself (order, on/off, sources) can be saved as a project file to reopen later.
- **In the extension:** "Send to txt2img / img2img" puts the combined prompt into Forge's prompt box.

## 3d. Forge extension: sending prompts
From any builder result, a saved prompt list or the UberPrompt:
- **Send to prompt:** into the txt2img or img2img prompt box (replace, or add at the start or end).
- **Prompts from file or textbox script:** add the prompt (or a whole prompt list, one prompt per line) to the **beginning or end** of that script's "List of prompt inputs" box. If the script isn't selected yet, the extension selects it first. Existing lines in the box are kept.

## 3e. The "I'm 19+" switch
- One switch, always in the same place: the right end of the top bar, on every page.
- It stays as set until it is changed (on stays on, off stays off). It is never stored, so it is **always off when the app starts**.
- Off hides: the Adult and Medical Graphic modules, Faiths' 18+ lists, and plain nudity (nude, topless, bottomless) in People and Clothing. Random never picks a hidden line, and history made with it on is hidden while it is off.

## 4. Rules the builder must keep (from the project's written rules)
- Prompts are natural sentences from the lists plus their own joining words. **The app adds no sentences of its own.**
- Never assume a person's age from their role.
- With two or more people: name each person first, describe each, then set place and action.
- The lists themselves are never changed.

## 5. Open questions (for the app's owner and Guy)
1. Are these top-menu groupings right? Should any be merged or split (e.g. Furniture inside Object)?
2. Hair codes C / K / S / W: is the reading above right?
3. Use the modules' `pickers\` lists (410) as "Surprise me" buttons for each menu item?
4. What should `_vis_` be called in the app ("look only"?), and is `_named` worth a setting?
5. ~~Should "Browse everything" also be available for power users?~~ Done: "Browse all lists" in the sidebar.

## 5b. V1 status (2026-12-14)
Built and tested in a browser: menus and subjects, global search, favourites and recent, browse every list, Quick and Detailed modes, the choices tree with deduplicated dropdowns (four sort orders, ×N / % counts, search), lock and re-roll, seeds, wildcard form, short/medium/long, look-only, named, full scene, art style wrapping the subject through `${content}`, camera/setting/action add-ons, make N variations, presets, undo/redo, history, token meter, saving (new file or add to a list, one prompt per line, optional recipes), the UberPrompt page, themes, shortcuts, the release check (on click only), index rebuild.
Extension: tested inside real Forge Neo 2.30 on 2026-12-15: the tab loads; sending to txt2img/img2img start/end/replace and to "Prompts from file or textbox" start/end works, including picking that script from None. Sends are done by the app itself (`web/js/forge.js`), because Forge won't serve an extension's `javascript/` file through a folder link.
Panels: columns on Create and Saved can be resized by dragging (equal widths to start); the UberPrompt preview height too.
Added 2026-12-16: the group builder (2 or 3 people, using the release's grp_* scenes, each person named first; any person can be built with kind, age band and clothing); pronoun checks for add-ons (lines whose she/he doesn't fit are skipped, with a ⚠ line if a locked one still clashes); "?" tips on each control.

## 6. How the data is built
A build script reads `wildcards\` once and writes `wildcards_index\`: for each list its path, options (each once) with counts, calls, family (base, lengths, `_vis_`, `_prompt`) and an 18+ flag. A small hand-written `taxonomy.json` maps menu items to folders and prefixes. Re-run it after a new release. The app and the extension both use `wildcards\` in their own folder as the default source.
