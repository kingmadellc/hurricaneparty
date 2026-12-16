# Hurricane Party · Sea of Thieves Water Study

**What those designers did, what it means for a flooded Florida town, and what we should build, in what order.**

Status: research draft, prepared Dec 16, 2026, for Matt to review. Local only, not pushed to GitHub. Companion to HYDRO-THUNDER-DNA.md: that doc covers how the board should feel on the water; this one covers how the water itself should be built and lit.

## Step 1: is there a prior study?

No. I checked the Hurricane Party memory topic file, the repo root documents (README, Design, Factory, Records, Review listings and the root design docs), the push staging folder, and the creative review goal folders. The words "Sea of Thieves" appear nowhere in the workspace or memory. What does exist nearby:

- HYDRO-THUNDER-DNA.md covers Hydro Thunder's boat feel and the two-state board. It says nothing about how Rare built an ocean.
- Build 1 feedback (Dec 14) point 5 asked for weather and waves that feel alive and real, pulling from Matt's Highline work on realistic wave, flooding, and weather mechanics, plus rain during a hurricane.
- Build 2 feedback (Dec 14) point 1 flagged palm tree shadows at the map edges not looking realistic in the water, and point 2 asked for more rain puddle dynamics and variation.
- Build 7 feedback (Dec 16) is about town detail and characters, not water systems, but its core ask (a town that feels really submerged) is partly a water problem: the waterline is where submersion is proved.

So this study is new, not a redo. It builds on the Hydro Thunder doc instead of duplicating it.

## Part 1: what Rare actually did, per the public record

The primary source is Rare's own SIGGRAPH 2018 talk abstract, "The Technical Art of Sea of Thieves" (Ang, Catling, Ciardi, Kozin, Rare Ltd.). Secondary sources are flagged where they are used. Anything I could not source is labeled as inference.

### 1. The ocean is an FFT simulation, not a stack of hand-placed waves

Per the SIGGRAPH abstract: "The underlying ocean water simulation is an implementation of the FFT technique described in [Tessendorf 2001]." Tessendorf's method builds the surface from a statistical spectrum of wave energy (how much energy lives at each wavelength and direction, driven by wind), evolves hundreds of wave components at once on the GPU, and converts the result into a height field with an inverse Fast Fourier Transform each frame. Two consequences matter for us:

- **The surface never visibly repeats.** Because the spectrum contains energy across a continuous range of wavelengths, long swell, medium waves, and short chop coexist and interfere. Peaks stack where components align and cancel where they do not. A handful of summed sine or Gerstner waves cannot do this; their repetition is exactly what makes game water look like a corrugated roof.
- **Horizontal displacement is part of the model.** The FFT field includes choppiness offsets that push vertices sideways toward crests. That is what sharpens crests and flattens troughs, the single biggest difference between "sea" and "pond" in stills and in motion.

### 2. The sea is deterministic: same seed, same clock, same waves, everywhere

Microsoft's Azure case study on Sea of Thieves states that all servers are instantiated with the same seed value, so every simulated world is in an identical state, "including time of day, location and size of waves." Their example is pointed: if a boat sits at the top of a wave on Server 1, after a seamless server migration it sits at the top of the same wave at the same coordinates on Server 2. Rare's own developer diary coverage (reported by MCV) adds that water behaviour had to be synchronised so every player sees the same level of waves, particularly during naval battles. So the ocean is a function of a seed and a shared clock, computed locally on each client, never streamed. Ship and water interaction stays consistent because there is only one wave field and everything samples it.

Inference, labeled: the public record does not publish Rare's exact buoyancy solver. But the Azure statement only works if ships ride the same deterministic field the GPU draws, sampled on the CPU at the ship's position. That is the standard architecture for this kind of ocean and the only one consistent with the migration example.

### 3. The colour is a scattering approximation driven by a wave peak mask

Per the SIGGRAPH abstract: water colour blends between a deep water colour and a sub-surface colour based on view angle, sun direction, and a wave peak mask. The peak mask is generated from the FFT choppiness offsets: where horizontal displacement is large, you are at a crest, and crests show more sub-surface colour because light travels a shorter distance through the water there. This is the famous green light inside a backlit Sea of Thieves crest, and it is not a texture. It is the wave simulation reporting its own shape to the shading model. Digital Foundry's tech analysis adds that light visibly pierces cresting waves and that specular highlights at sunset are a standout of the implementation, helped by HDR.

### 4. Foam has memory, and it knows what made it

Per the SIGGRAPH abstract, foam comes from three mechanisms working together:

- **Crest foam**, generated at wave peaks using the method in the Tessendorf reference (foam appears where the surface compresses and folds, the mathematical signature of a breaking crest).
- **Intersection foam**, generated around objects that cross the surface, computed with depth buffer comparisons inside a camera centred window. Hulls, rocks, and shorelines get foam because they intersect the water, not because an artist painted it there.
- **Persistence.** The foam buffer is progressively blurred with feedback, so foam disperses and softens over time instead of vanishing the frame the wave drops. The result is blended with artist-authored foam textures for the game's painterly style.

Foam generation, dispersion, and texture blending all change with sea state: calm, normal, or stormy. Stormy water generates much more crest foam, for the churn of violent waves; calm water only shows foam around intersecting objects. One system, three behaviours, switched by the state of the sea.

### 5. Lighting and reflection choices

Per the SIGGRAPH abstract, Rare applies an area specular highlight using the closest point on sphere approximation (Karis, Epic, 2013) so a low sun throws one large, broad reflection across the water instead of a field of pinpricks. Looking up from below the surface, they apply a Snell's Window effect, the bright disc where the above-water world is visible through the surface. Digital Foundry observed that reflections appear to be geometric rather than screen-space, which avoids the classic screen-space failure where reflections smear and vanish at screen edges on large water bodies. Digital Foundry also noted spray against the ship in storms and caustics below the surface. (The reflection method is Digital Foundry's observation of the shipped game, not a Rare-published spec, so treat the exact technique as reported, not confirmed.)

### 6. Shallow and incidental water is a separate, smaller simulation

Per the SIGGRAPH abstract, deck splashes and shallow features use a GPU water surface simulation based on Mei et al. 2007. For waterfalls and streams, they project the camera's depth buffer onto the shallow sim's mesh in its texture space, so a character standing in a stream occludes the flow and gets foam interacting around their feet. The ocean is the wrong tool for water at ankle scale, so they did not use it there.

### 7. The philosophy: photorealistic base, stylisation on top

Rare senior software engineer Mark Lucas, in the developer diary coverage reported by MCV: "With the way we're generating the water, we're starting from a photorealistic base and that allows the artists to work on top of that and add stylisation wherever they want. Because they're working on top of something that works correctly, it's easy for them to get something that looks stylised but still behaves like water." The same coverage notes they researched other studios and Hollywood film before choosing, and built different behaviours for different water: calm ripples by a beach versus rolling high seas.

### 8. Performance: it shipped on base Xbox One and integrated laptop GPUs

The SIGGRAPH abstract states the game had to run on hardware "ranging from integrated GPUs on a laptop, to the most powerful modern gaming PCs," in Unreal Engine 4, and Digital Foundry's analysis covers the Xbox One S and One X versions. So the full FFT ocean, persistent foam, and the rest ran inside a base-console budget in 2018. No reliable public frame-time breakdown exists; claims circulating online about the ocean eating a specific percentage of frame time are unsourced, and I am not repeating them as fact. The honest takeaway is narrower: this class of system is proven shippable on console-class hardware when the team treats it as a budget to manage, not a luxury.

## Part 2: a flooded town is a different problem than a pirate ocean

Before the recommendations, the differences, because they decide what transfers:

- **Scale of view.** Sea of Thieves sells the horizon: huge swell, distant glitter, sky reflection. Hurricane Party's camera sits low over flooded streets. The waterline against a stilt house, foam around a submerged convertible, and chop at board scale fill the screen. Near-field behaviour matters more than horizon behaviour.
- **The water is shallow and it shows.** Flood water over asphalt, lawns, and a mostly underwater park (build 7) should read its depth: street markings and sidewalks ghosting through green-brown water in the shallows, dark channels where the canals run deep. Open-ocean water is effectively bottomless and never has to do this.
- **The vehicle is a board, not a ship.** A ship averages the wave field across a long hull, which forgives sampling error. A board is a short contact patch with a rail. It feels individual wave faces, which is the entire dig and skip model in the Hydro Thunder doc. The field has to be right at one-metre scale, not just pretty at fifty.
- **The storm is a clock, not a place.** In Sea of Thieves the storm is a region that moves around the map. In Hurricane Party the whole town passes through phases (Outer bands, Surge, the Eye, Back wall) on a 15 minute clock, and the water level itself rises and falls. Sea state is a timeline.
- **Determinism is already our plan.** The Hurricane Party Plan already runs a deterministic, seeded simulation with authored waves as seed choreography (per HYDRO-THUNDER-DNA.md). Rare's seed-plus-clock ocean validates that architecture rather than asking us to change it, and it is what will let multiplayer riders share one sea later (MULTIPLAYER-VISION-2026-12-15.md) without streaming wave data.

## Part 3: recommendations, ranked

Written for UE 5.8 and for Codex to act on. Each item says what to build, what it buys, what it costs, and how we will know it worked. Engine facts about Unreal's stock Water plugin are from Epic's documentation as summarised in the sources below: the plugin's only shipped wave model is a Gerstner wave generator (sixteen waves by default, seeded, with wavelength and amplitude ranges and steepness controls), its waves are GPU-driven data sampled by water bodies, and its Buoyancy Component approximates floaters with sphere pontoons.

### Recommendation 1: One wave field, two readers (do this first, it is the foundation)

**Build:** Make a single analytic wave sum the one source of truth for water shape, and have everything read from it. Practically: author the wave set as a Water Waves asset (or a custom generator derived from the stock Gerstner generator) with a fixed, seeded parameter set, and implement the identical sum as a CPU function the gameplay code samples for height, slope, and surface velocity at any point. The GPU displaces the mesh with it; the board, Kip's airboat, floating debris, tow cargo, and rescue targets all sample the CPU twin. No second, cheaper "physics water" that disagrees with the picture.

**Buys:** The Hydro Thunder doc's core promise, that the water is honest. Dig and skip become properties of a real field instead of a scripted feel layered over a picture. It also kills a whole class of bugs where things float on water that is not where the screen says it is.

**Cost and risk:** Medium. The known wrinkle: Gerstner waves displace points horizontally, so "height at this exact x, z" has no closed-form answer. The standard fix is to sample at the undisplaced position, optionally with one correction iteration; for a board-sized contact patch the error is small and, more importantly, consistent. The bigger risk is discipline, not maths: every new water feature has to read from the one field or the honesty leaks.

**Done looks like:** A debug view that draws the CPU-sampled height as a marker on the rendered surface, ridden around town for a full storm, and the marker never visibly sinks or floats. In playtest terms: Matt stops seeing the board ride through wave faces or hover over troughs, the complaint behind build 1's "waves do not feel alive or real."

### Recommendation 2: Steal the peak mask (the crest glow is the look)

**Build:** Compute a crest factor from the wave sum itself. Gerstner steepness already measures how compressed the surface is at each point; accumulate it alongside height and slope, pass it to the water material, and use it the way Rare does: blend from the deep floodwater colour toward a lighter, greener sub-surface colour where the crest factor is high, weighted by sun direction and view angle so crests glow when backlit and stay quiet when front-lit. Feed the same crest factor into foam (Recommendation 3) so colour and foam agree about where a crest is breaking.

**Buys:** This is the highest visual payoff per unit of work in the whole study. The green light inside a backlit crest is the most recognised single feature of Sea of Thieves water, and it comes free from data the wave sum already produces. It also directly attacks build 3's point 13 problem in spirit: water that behaves optically like water reads as real, where a flat shaded surface reads as fake, or AI.

**Cost and risk:** Low to medium. It is material work plus one extra varying from the wave evaluation. The risk is taste: too strong and every crest glows like a jellyfish and the water loses mass (a failure mode recreation projects warn about explicitly). It must be tested front-lit, backlit, overcast, and at the low sun angles the Eye phase will use.

**Done looks like:** The five second screenshot test. Park the camera at street level with the sun low behind a wave train during Surge. If the crests light up green from behind and the troughs stay dark and heavy, it works. If Matt's first word is about a face on the start screen instead of the water, we have bigger problems, and we already knew that.

### Recommendation 3: Foam with memory, from three sources

**Build:** A camera centred foam buffer (a render target, updated with feedback each frame, progressively blurred and decayed, exactly the structure Rare describes), fed by three sources:

1. **Crest foam** from the Recommendation 2 crest factor where it passes a breaking threshold.
2. **Intersection foam** from depth comparison where geometry crosses the surface: stilt legs, seawalls, the submerged convertible, staircases coming out of the water (build 7), the board, the tow sled, debris. This is the foam that proves the town is submerged, and it is the foam a flooded street game needs more than a pirate game does.
3. **The wake.** Inject the board's trail into the same buffer, with injection strength and spray scaled by speed, so the wake persists, spreads, and fades behind the rider instead of being a decal glued to the board. Kip's airboat, with the biggest rideable wake in town, injects more.

Blend the buffer with authored foam textures in Hurricane Party's own art language (more realistic than Rare's painterly clusters, per the game's direction), and scale generation by storm phase: Eye almost none except intersections, Back wall the most.

**Buys:** Answers three separate pieces of Matt's feedback with one system: build 1 point 5 (waves not alive), build 1 point 9 (not enough wake, and it should be dynamic with speed, spray off the tail like the surf and wakeboard videos he referenced), and build 2 point 2 (rain puddle dynamics and variation, because rain rings can inject into the same buffer as a fourth, cheap source during hurricane rain).

**Cost and risk:** Medium to high. This is the most engineering-heavy item here: a persistent render target with reprojection as the camera window moves, time-based decay (frame-rate independent, or foam behaves differently at 30 and 60 fps), and care that foam lives in stable world coordinates and does not crawl. Rare proved the shape of the solution; the work is implementing it cleanly in our material and render pipeline. Risk if rushed: foam that smears, doubles, or sticks to the camera. Mitigation: build it after Recommendations 1 and 2, on top of the crest factor, and gate it behind the existing test fixtures.

**Done looks like:** Kip crosses in front of the player and his wake is still visibly dispersing ten seconds later. The rider carves a hard turn and the foam trail curves with the turn, widest where the rail dug in. Rain starts and the surface freckles. Matt's build 1 note was that the wake should be dynamic with speed: at full skip speed the trail should be long and thin, at carve speed short and churned.

### Recommendation 4: Split the wave spectrum by job

**Build:** Structure the wave sum in three bands with separate jobs, instead of one undifferentiated stack:

- **Swell band (gameplay):** two to four long waves. These carry the authored phase waves from the Hydro Thunder doc (the beach road set, the motel stairs wave, the Back wall foam takeoff) and define the faces the board carves. This band alone is what the CPU twin (Recommendation 1) needs for most gameplay queries, which keeps sampling cheap.
- **Chop band (feel):** mid-length waves, cross-angled against the swell. This band sets the skip rhythm: its wavelength and the board's speed define where the dig-to-skip threshold sits.
- **Micro band (looks only):** normal-map detail in the material, no geometry, no gameplay sampling, faded into roughness with distance so far water does not sparkle. This is also where the fix for build 2 point 1 lives: palm shadows and reflections looking wrong in the water at map edges is a normals and reflection problem, not a geometry problem.

**Buys:** Each band can be tuned against the thing it is for, and the storm phases become simple, legible recipes: the Eye flattens the chop band and keeps a whisper of swell; the Back wall raises both and steepens the chop. It is also the performance story: geometry and CPU cost scale with the two gameplay bands only.

**Cost and risk:** Low. It is organisation of work Recommendation 1 already requires. The risk is bands fighting each other visually (chop so strong it erases the swell's readability), which is a tuning pass, not an architecture problem.

**Done looks like:** In the Eye, a first-time rider can still find the one authored line Frankie forecast. In the Back wall, the same street is unrecognisable. If the phases feel like a volume knob on one sea instead of different water, the bands are wrong.

### Recommendation 5: Depth-aware flood colour and a wet line on the town

**Build:** Use the water depth the engine already computes for the Single Layer Water pass to drive absorption: shallow water over streets stays translucent enough that sidewalks, road markings, and the mostly underwater park (build 7) ghost through, tinted green-brown; canals and the bait shop cut go dark and opaque. Add a wet band: a darkened, glossier strip on walls, stilt legs, and statues in the half metre above the waterline, moving with the flood level as phases change.

**Buys:** Submersion is read at the waterline, not in the middle of the water. Build 7's whole ask is a town that feels really underwater, and this is the water system's half of that job. It is also cheap: depth-based absorption is a stock capability of the engine's water shading model, so the work is tuning and the wet band material, not new plumbing.

**Cost and risk:** Low. Risk: over-tinted shallows hiding gameplay items (the tow cargo and find-objects must stay readable), which argues for keeping collectables' foam and glint treatment independent of water tint.

**Done looks like:** Riding down a street, you can see the centre line under the water ahead of you and lose it as the street dips into the canal. Nobody has to be told the town is flooded.

### Recommendation 6 (later, only if earned): an FFT cascade for the big water

**Build, eventually:** If, after Recommendations 1 to 5, the Surge vistas still visibly repeat, evaluate a GPU FFT cascade for the far field and horizon water only, blended over the analytic near field. Unreal does not ship an FFT ocean in the stock Water plugin, so this is a custom compute shader project.

**Buys:** The non-repeating, film-grade surface, where the camera can actually see far enough to want it: the pier run and the open bay in the Back wall.

**Cost and risk:** High, and the risk is specific: an FFT field is a texture, and sampling it on the CPU for gameplay means either a second analytic approximation (breaking Recommendation 1's honesty) or GPU readback patterns that stall. Rare accepted this cost because the ocean is their whole game and their ships average the field over long hulls. Our board does not average anything. Default answer is no; revisit only on evidence from a playtest, not on spec.

**Done looks like:** Not applicable until a playtest names the problem it solves.

## What not to steal

- **Open-ocean swell scale.** Sea of Thieves waves are sized for a ship. Scaled into a flooded street they would swamp the town's geography and make the board a passenger. Steal the spectrum idea, not the spectrum.
- **The stock buoyancy feel.** Unreal's Buoyancy Component with sphere pontoons is built for boats and crates. The board needs a contact patch with rail behaviour (dig, release, skip), which is custom work on top of Recommendation 1's sampling, not a component to enable. Use pontoons for debris and tow cargo, where averaging is correct.
- **Snell's Window and a full underwater rendering path.** Rare needs it because players swim and fight underwater. Our camera goes under mainly during wipeouts. A cheap underwater tint and blur for the second or two of a crash (build 3 point 11 already prices recovery time) covers the case. Revisit only if swimming becomes a verb.
- **Painterly foam textures as-is.** Keep Rare's foam architecture (persistence, sources, sea-state scaling) and change the texture language to Hurricane Party's more realistic direction. The system is the steal; the style is theirs.
- **A second water system for streets and puddles.** Rare's separate shallow sim exists for decks, streams, and waterfalls at ankle scale. Our streets are the main surface, already covered by the one field. Rain rings inject into the foam buffer (Recommendation 3) instead of getting their own simulation.

## How this interacts with the two-state board

The Hydro Thunder doc's model, briefly: at working speed the board digs into a wave face and carving trades slope for speed; past a relative-speed threshold it skips across the tops, gaining pace and losing authority, with landing quality deciding whether the speed survives. Every recommendation above either feeds that model or is fed by it:

- The **dig state** is a slope query: board position and heading against the swell band's face. Recommendation 4's band split is what makes that query cheap and stable: carve against the swell, ignore the micro band entirely.
- The **skip threshold** should be defined against the chop band: relative speed across chop wavelength sets the bounce rhythm, so tuning skip feel means tuning one band, not the whole sea.
- The **Surge Pop** (bite plus pop, height scaled by loaded face) needs the face's slope and the water's vertical velocity at the board, both from the same CPU twin. If the pop is tuned against a different field than the one on screen, it will feel rigged.
- **Boost as found water** (foam lines and standing waves, per the Hydro Thunder doc) must be marked from the same field's flow and crest data that Recommendations 2 and 3 visualise. The player should be able to see the fast water before they are on it: a foam line that pays out boost has to be the foam line the foam system drew, or the economy is lying.
- **Landing quality and wipeouts** (build 3 points 10 and 11) are judged against surface slope and relative velocity at touchdown, again the same samples. A landing that looks flat on screen must be flat in the data.
- **Kip's wake** is the proof of the whole stack: it is a wave somebody else made, it has to exist in the one field, carry foam from Recommendation 3, and be carveable per the two-state model. If riding Kip's wake feels different in kind from riding storm water, something forked that should not have.

## Suggested order of work

1. Recommendation 1 (one field, two readers), inside the existing M1 handling work. Everything else prices itself against this, same argument the Hydro Thunder doc made for feel before content.
2. Recommendation 4 (band split), as part of the same pass; it is organisation, not a separate project.
3. Recommendation 2 (peak mask crest glow), the first visible win, testable in screenshots.
4. Recommendation 5 (depth colour and wet line), cheap and it serves build 7's town work directly.
5. Recommendation 3 (foam with memory), the biggest single system, deliberately after the crest factor exists to feed it.
6. Recommendation 6 (FFT) only on playtest evidence.

## Sources

- Ang, Catling, Ciardi, Kozin (Rare Ltd.), "The Technical Art of Sea of Thieves," SIGGRAPH 2018 Talks. The primary source for the FFT ocean, peak mask colour, foam generation and persistence, sea-state foam behaviour, area specular, Snell's Window, and the shallow water simulation. https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf
- Microsoft, "Sea of Thieves, built with Azure PlayFab" case study. Source for the deterministic seed and shared state across servers, including waves. https://download.microsoft.com/download/2/0/4/2048B29B-BE99-4E87-848F-6784393BB717/Sea_Of_Thieves_built_with_Azure_PlayFab.pdf
- MCV/DEVELOP, "Rare's Sea of Thieves started with photorealistic water." Source for the Mark Lucas photorealistic-base quote, the film research, per-location water behaviours, and synchronisation for naval battles. https://mcvuk.com/development-news/rares-sea-of-thieves-started-with-photorealistic-water/
- Digital Foundry, "How Sea of Thieves' tech creates a unique gaming experience" (2018). Source for synchronised waves across systems, light piercing crests, storm spray against the ship, caustics, and the observation that reflections appear geometric rather than screen-space. https://www.digitalfoundry.net/articles/digitalfoundry-2018-sea-of-thieves-tech-analysis
- Tessendorf, "Simulating Ocean Water," SIGGRAPH 2001 course notes. The reference Rare's implementation is built on; also the source of the crest foam method and choppiness diagnostics.
- Epic Games Unreal Engine documentation on the Water system, Water Waves assets, and the Water Buoyancy Component, as summarised in: https://gamenewsline.com/unreal-water-system-one-surface-four-budgets/ and https://www.strayspark.studio/blog/ocean-water-simulation-ue5-guide (the built-in plugin's Gerstner generator, sixteen default waves, GPU wave data, sphere pontoon buoyancy, shallow-water simulation budgets).
- 2BITBOX, "SoT Ocean in Godot! #001," a detailed independent recreation of the Sea of Thieves ocean from the SIGGRAPH material. Used only for clearly labeled reconstruction reasoning (foam persistence mechanics, breaking diagnostics, spray driven by breaking events), never as evidence of what Rare shipped. https://2bitbox.com/sot-ocean-in-godot-001/

## Honesty notes

- Rare has not published cascade counts, texture resolutions, or frame costs for the ocean. Any numbers like that in circulation are third-party guesses, and none are used above.
- The claim that ships sample the same field on the CPU is an inference from Microsoft's determinism description, labeled as such where it appears.
- Spray in Sea of Thieves is confirmed as a visible effect (Digital Foundry, storm footage) but its implementation is not published; the spray guidance in Recommendation 3 is our design, informed by the recreation literature, not a report of Rare's system.
- Hurricane Party's current water implementation is Codex's, in the project, and I have not audited its code for this study. These recommendations are written against the design record and Matt's playtest feedback. If the current build already does one of these, the recommendation reads as "keep and tune it," and the done tests still apply.
