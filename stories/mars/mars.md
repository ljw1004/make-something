# ![A repaired expedition lander](icon.png) Mission to Mars

background: ![The waiting habitat seen through the lander windows on descent](assets/live-feedback/cover-before-crash.webp)
dialogs: ![Pale stone-gray](assets/dialogs.png)

Your lander crashes badly onto the surface. Can you patch things up and complete your science mission?

> NOTE: Promoted from the accepted Mars v12 reference on 4 November 2026. Fixed identities and recipes implement the 24-chapter story in design-brief.md. The unchanged v12 manuscript, production sources and review records are preserved under archive/2026.11.01 mars study/. Future revisions belong to this live copy. Chapter identifiers remain stable when chapters move.

> NOTE: Visual austerity applies throughout: every component must be original compact mission equipment, finite repurposed packing/service hardware or the minimum locally made part needed for the work. Add no decorative hardware, furniture, trim or new resources. Plain useful forms, hand markings and visible repairs carry the character.

## Crash landing

background: ![Crash landing](assets/live-feedback/lander-support-fit/crash-landing.webp)

*Emergency*

The stabiliser fin broke. I can’t steer. We’re coming in hot.

*Crash*

> NOTE: The thin reinforced-fabric starter habitat begins partly deflated. A patch closes its puncture; stored breathing gas then expands it without switching on any lamp. Electric lights remain off until the power chapter. A selected subrounded 25–30 cm stone fits below a sound low cross-member; the original legs continue carrying the lander. The astronaut rolls this stone a short distance, rather than carrying a boulder. The stone fits the existing gap below the sound lower cross-member just right of the ladder. It is an unloaded catch against further settling: the astronaut does not lift, jack or change the lander height. It remains until the permanent support is fitted. The astronaut stays suited outside through the next chapter.

**Goals**
- Stabilise the habitat -- `breathable-habitat`
- Stabilise the lander -- `rock-supported-lander`

**Hotspots**
- `deflated-habitat` (center 177.499998px, 350.000048px)
  - icon: ![deflated habitat](assets/survival/items/crash-landing-deflated-habitat.png)
- `patched-habitat` (center 177.499998px, 350.5000336px)
  - icon: ![patched habitat](assets/survival/items/crash-landing-patched-habitat.png)
- `breathable-habitat` (center 177.499998px, 350.5000336px)
  - icon: ![breathable habitat](assets/survival/items/crash-landing-breathable-habitat.png)
- `damaged-lander` (center 557.500008px, 381.9999704px)
  - icon: ![damaged lander](assets/survival/items/crash-landing-damaged-lander.png)
- `rock-supported-lander` (center 557.500008px, 382.499956px)
  - icon: ![rock supported lander](assets/survival/items/crash-landing-rock-supported-lander.png)

**Items**
- `deflated-habitat` Deflated habitat
  - icon: ![Deflated habitat](assets/survival/items/crash-landing-deflated-habitat.png)

- `patched-habitat` Patched habitat
  - icon: ![Patched habitat](assets/survival/items/crash-landing-patched-habitat.png)

  The blast drove stones through the fabric. The holes were close enough for one patch.

- `breathable-habitat` Inflated habitat
  - icon: ![Inflated habitat](assets/survival/items/crash-landing-breathable-habitat.png)

  The fabric pulls taut. The lamps are still dark.

- `damaged-lander` Damaged landing support
  - icon: ![Damaged landing support](assets/survival/items/crash-landing-damaged-lander.png)

- `rock-supported-lander` Lander with safety catch
  - icon: ![Lander with safety catch](assets/survival/items/crash-landing-rock-supported-lander.png)

  There’s a little clearance under the cross-member. If the leg gives, the frame will come down on the stone.

- `pressure-patch` Pressure patch
  - icon: ![Pressure patch](assets/survival/items/pressure-patch.png)

- `air-tanks` Air tanks
  - icon: ![Air tanks](assets/survival/reused/air-tanks.png)

- `rock` Rock
  - icon: ![Rock](assets/survival/items/rock.png)

  One broad, flat face. Too heavy to carry, but I can roll it.

**Combinations**
- `pressure-patch` [consume] @ `deflated-habitat` [transform] -> `patched-habitat` (tutorial)
- `air-tanks` [consume] @ `patched-habitat` [transform] -> `breathable-habitat`
- `rock` [consume] @ `damaged-lander` [transform] -> `rock-supported-lander`

## Air

background: ![Air](assets/survival/scenes/air.webp)

I’m still on suit air. I need the scrubber running before I move inside.

> NOTE: The astronaut stays suited outside. The deployed and powered solar panels retain a tight receiving rectangle over the panels. Their full cable artwork can extend beyond that rectangle. The scrubber has its own complete cable overlay and equipment-sized receiver, so either cable can be connected without hiding the other. The power goals disclose solar, scrubber and reserve charging in that order; communications is an independent goal. Three fixed identities are present at most. Cables are compatible dedicated lengths. The original array stays left of the starter dome and the scrubber right. Small reclaimed components mentioned later come from spares, not from disabling this life-support equipment. The steel pin is recovered in the following water chapter, keeping it out of this chapter’s cable work.

**Goals**
- Restore solar power -- `station-power`
- next: Restore the air scrubber -- `habitat-scrubber`[`power-cable`]
- next: Recharge the reserve battery -- `charged-reserve-battery`
- Restore comms -- `antenna-mount`[`unseated-antenna`]

**Hotspots**
- (three hotspots are a lot but okay here because the array connection, air scrubber and antenna mounting have three distinct physical jobs)
- `solar-array-base` (rebuff bad drops) (center 296.499996px, 366.5000792px)
  - icon: ![solar-array-base](assets/survival/items/air-solar-array-base.png)
  - hitbox: (center 157.500018px, 452.9999512px) (size 298.999974px, 80.0000592px)
- `deployed-solar-array` (rebuff bad drops) (center 296.499996px, 366.5000792px)
  - icon: ![deployed-solar-array](assets/survival/items/air-deployed-solar-array.png)
  - hitbox: (center 157.500018px, 398.9999872px) (size 298.999974px, 193.9999832px)
- `station-power` (rebuff bad drops) (center 296.499996px, 366.5000792px)
  - icon: ![station-power](assets/survival/items/air-station-power.png)
  - hitbox: (center 157.500018px, 398.9999872px) (size 298.999974px, 193.9999832px)
- `habitat-scrubber` (rebuff bad drops) (center 661.999962px, 393.4999768px)
  - icon: ![habitat-scrubber](assets/live-feedback/air-targets/scrubber-base.png)
  - hitbox: (center 686.000016px, 391.5000344px) (size 175.99998px, 182.9999624px)
- `antenna-mount` (rebuff bad drops) (center 575.49999px, 99.500004px)
  - icon: ![antenna-mount](assets/survival/items/air-antenna-mount.png)

**Items**
- `solar-array-base` Solar-panel base
  - icon: ![Solar-panel base](assets/survival/items/air-solar-array-base.png)

- `solar-panels` Solar panels
  - icon: ![Solar panels](assets/survival/reused/solar-panels.png)

- `deployed-solar-array` Deployed solar panels
  - icon: ![Deployed solar panels](assets/survival/items/air-deployed-solar-array.png)

- `station-power` Powered solar panels
  - icon: ![Powered solar panels](assets/survival/items/air-station-power.png)

- `power-cable` Power cable
  - icon: ![Power cable](assets/items/power-cable.png)

  A set of insulated leads from the repair kit. Long enough to reach either side of the hab.

- `habitat-scrubber` Air scrubber (compound)
  - icon: ![Air scrubber](assets/live-feedback/air-targets/scrubber-base.png)
  - unnamed slot: accepts `power-cable`, icon: ![power-cable](assets/live-feedback/air-targets/scrubber-connected.png)

- `antenna-mount` Antenna mounting (compound)
  - icon: ![Antenna mounting](assets/survival/items/air-antenna-mount.png)
  - unnamed slot: accepts `unseated-antenna`, icon: ![unseated-antenna](assets/survival/overlays/antenna-mount-unseated-antenna.png)

  [`unseated-antenna`] *Comms established*

  “Mara here, Mission Control. That looked bad. What’s the damage?”

- `unseated-antenna` Unseated antenna
  - icon: ![Unseated antenna](assets/survival/reused/unseated-antenna.png)

- `reserve-battery` Reserve battery
  - icon: ![Reserve battery](assets/fixed/items/reserve-battery.png)

  The battery lifts out of the station’s reserve supply for charging.

- `charged-reserve-battery` Charged reserve battery
  - icon: ![Charged reserve battery](assets/fixed/items/charged-reserve-battery.png)

  That’ll run the scrubber overnight.

**Combinations**
- `solar-panels` [consume] @ `solar-array-base` [transform] -> `deployed-solar-array`
- `power-cable` [consume] @ `deployed-solar-array` [transform] -> `station-power`
- `reserve-battery` [transform] @ `station-power` -> `charged-reserve-battery`

## Water

background: ![Water](assets/survival/scenes/water.webp)

There’s ice about fifteen metres from the hab. I can see a strip of it under the dust.

> NOTE: The same low, stable, non-overhanging ice bank is about fifteen metres from the starter habitat and returns during source-core collection. Its rusty band, dusty cap and neighbouring rock identify it. Both pot routes are legal: load ice before putting the pot on the heater, or put the empty pot on the heater and add ice there. The heater survives both routes; only the separate pot-on-heater overlay retires when the second route produces portable meltwater. Collection, closing the original pressure-capable lid, controlled melting, carrying inside and opening are bundled operations. The open-pot pictures show the contents after opening. The cartridge is from drinking-water service; its suitability for this favourable source is an accepted mission premise. Routine repeated trips supply later work with the same small pot.

**Goals**
- Melt a pot of ice -- `meltwater`
- next: Filter clean water -- `clean-water`

**Hotspots**
- (three hotspots are a lot but okay here because the ice bank, heater and temporary pot sitting on that heater have separate actions)
- `visible-ice` (center 372.499998px, 507.000084px)
  - icon: ![Visible ice](assets/survival/items/water-visible-ice.png)
- `heater` (rebuff bad drops) (center 600.6px, 658.32px)
  - icon: ![Battery heater](assets/live-feedback/battery-heater-base.png)
- `pot-on-heater` (rebuff bad drops) (center 620.88px, 589.112px)
  - icon: ![Empty pot on heater](assets/live-feedback/pot-empty.png)

**Items**
- `visible-ice` Visible ice
  - icon: ![Visible ice](assets/survival/items/water-visible-ice.png)

  A rusty band runs through the ice below the dust. There’s plenty of loose ice at the edge.

- `shovel`

- `ice-chunks` Ice chunks
  - icon: ![Ice chunks](assets/live-feedback/ice-chunks.png)

- `empty-pot` Empty pot
  - icon: ![Empty pot](assets/live-feedback/pot-empty.png)

  The galley pot has folding handles and a lid I can lock down.

- `pot-of-ice` Pot of ice
  - icon: ![Pot of ice](assets/live-feedback/pot-ice.png)

- `heater` Battery heater
  - icon: ![Battery heater](assets/live-feedback/battery-heater-base.png)

  Out here the air pressure is too low for an open pot of liquid water. I can heat the sealed pot on this base and carry it inside.

- `pot-on-heater` Empty pot on heater
  - icon: ![Empty pot on heater](assets/live-feedback/pot-empty.png)

- `meltwater` Pot of meltwater
  - icon: ![Pot of meltwater](assets/live-feedback/pot-meltwater.png)

  I take the pot inside and release the catch. The water’s brown.

- `fabric` Fabric
  - icon: ![Fabric](assets/survival/items/fabric.png)

  Washable cloth that sheds very little lint. I keep a clean supply for food and water.

- `reclaimed-water-cartridge` Reclaimed water cartridge
  - icon: ![Reclaimed water cartridge](assets/survival/items/reclaimed-water-cartridge.png)

  I salvaged the cartridge from the lander’s drinking-water system.

- `water-filter` Water filter
  - icon: ![Water filter](assets/survival/items/water-filter.png)

  The cloth takes out the grit. The cartridge removes dissolved salts that pass straight through the cloth.

- `clean-water` Pot of clean water
  - icon: ![Pot of clean water](assets/live-feedback/pot-clean-water.png)

  One pot of clear water. I’ll be making that trip several times a day.

- `steel-pin` Steel pin
  - icon: ![Steel pin](assets/materials/items/steel-pin.png)

  From a broken cargo restraint. The pin itself is straight.

**Combinations**
- `shovel` [preserve] @ `visible-ice` -> `ice-chunks`
- `ice-chunks` [consume] + `empty-pot` [transform] -> `pot-of-ice`
- `pot-of-ice` [transform] @ `heater` -> `meltwater`
- `empty-pot` [transform] @ `heater` -> `pot-on-heater`
- `ice-chunks` [consume] @ `pot-on-heater` [transform] -> `meltwater`
- `fabric` [consume] + `reclaimed-water-cartridge` [consume] -> `water-filter`
- `water-filter` [preserve] + `meltwater` [transform] -> `clean-water`

## `cave-shelter` Earth

background: ![`cave-shelter` Earth](assets/live-feedback/earth.webp)

The rock will shield me from radiation. There’s room inside the cave for the pressure tent.

> NOTE: The entrance is smaller and less regular than the deeper chamber. Natural rock partly masks the tent front; the tent fits snugly rather than occupying a huge empty stage. The initial floor is rough with hand-clearable stones, never major structural boulders. Shovelling clears loose stones, levels the shallow footprint and checks for sharp points without cutting structural rock. The insulated pressure hab rests directly on that prepared ground; its original reinforced floor includes rated base protection. There is no brick pad, exterior apron, entrance baffle, perimeter wall or separate underlay item. This shelter is established before the solar furnace or ceramics exist. The folded state is compact but has enough visible fabric to plausibly fill the final footprint.

> NOTE: The cave provides shielding; the rated tent contains breathable air. Inflation does not turn on lamps. Existing integrated air handling and regulated heat make the room usable. Lights fit directly to the inflated room, and only then does its window glow.

**Goals**
- Clear the tent footprint -- `cleared-cavern-bay`
- next: Inflate the room -- `pressurized-growing-room`
- next: Bring in light -- `lit-growing-room`

**Hotspots**
- `surveyed-cavern-floor` (center 384.499986px, 605.499948px)
  - icon: ![surveyed-cavern-floor](assets/live-feedback/earth-surveyed-cavern-floor.png)
- `cleared-cavern-bay` (center 384.499986px, 605.499948px)
  - icon: ![cleared-cavern-bay](assets/live-feedback/earth-cleared-cavern-bay.png)
- `sealed-growing-room` (center 384.499986px, 605.499948px)
  - icon: ![sealed-growing-room](assets/live-feedback/earth-sealed-growing-room.png)
- `pressurized-growing-room` (center 384.499986px, 605.499948px)
  - icon: ![pressurized-growing-room](assets/live-feedback/earth-pressurized-growing-room.png)
- `lit-growing-room` (center 384.499986px, 605.499948px)
  - icon: ![lit-growing-room](assets/live-feedback/earth-lit-growing-room.png)

**Items**
- `surveyed-cavern-floor` Rough cavern floor
  - icon: ![Rough cavern floor](assets/live-feedback/earth-surveyed-cavern-floor.png)

- `shovel` Shovel
  - icon: ![Shovel](assets/survival/items/shovel.png)

- `cleared-cavern-bay` Cleared cavern bay
  - icon: ![Cleared cavern bay](assets/live-feedback/earth-cleared-cavern-bay.png)

  I run a glove over the ground and knock off the last sharp edge.

- `folded-pressure-envelope` Folded insulated hab
  - icon: ![Folded insulated hab](assets/survival/items/folded-pressure-envelope.png)

  The insulated tent comes with a reinforced floor, an airlock and service fittings.

- `sealed-growing-room` Unfolded pressure room
  - icon: ![Unfolded pressure room](assets/live-feedback/earth-sealed-growing-room.png)

- `pressurized-growing-room` Inflated pressure room
  - icon: ![Inflated pressure room](assets/live-feedback/earth-pressurized-growing-room.png)

  The roof clears the rock. I can open the airlock all the way.

- `grow-light-rails` Grow-light rails
  - icon: ![Grow-light rails](assets/items/grow-light-rails.png)

- `lit-growing-room` Lit growing room
  - icon: ![Lit growing room](assets/live-feedback/earth-lit-growing-room.png)

  From outside the cave I can see the light in the little window.

- `air-tanks`

**Combinations**
- `shovel` [preserve] @ `surveyed-cavern-floor` [transform] -> `cleared-cavern-bay`
- `folded-pressure-envelope` [consume] @ `cleared-cavern-bay` [transform] -> `sealed-growing-room`
- `air-tanks` [consume] @ `sealed-growing-room` [transform] -> `pressurized-growing-room`
- `grow-light-rails` [consume] @ `pressurized-growing-room` [transform] -> `lit-growing-room`

## Fire

background: ![Fire](assets/live-feedback/fire.webp)

I need bricks for a berth and three planting beds. The survey found material I can fire just outside the cave.

> NOTE: The same outdoor solar furnace keeps its feet, reflector rim and receiver axis registered through assembly. Supported molds form bricks; a separate tray fires preformed loose granules for the garden. The selected local feed can make stable porous ceramic. No finished bricks are crushed for substrate. Later metal extraction adapts this furnace with high-temperature electrodes and controlled current; sunlight supplies heat, not chemical reduction.

**Goals**
- Build a solar furnace -- `solar-furnace`
- next: Fire bricks and growing granules
  - both: `ceramic-blocks`
  - and: `fired-granules`

**Hotspots**
- `reflector-base` (center 430.999998px, 474.0000216px)
  - icon: ![reflector base](assets/live-feedback/fire-reflector-base.png)
  - hitbox: (center 390px, 474px) (size 616px, 480px)
- `open-reflector` (center 430.999998px, 474.0000216px)
  - icon: ![open reflector](assets/live-feedback/fire-open-reflector.png)
  - hitbox: (center 376px, 474px) (size 588px, 480px)
- `solar-furnace` (center 430.999998px, 474.0000216px)
  - icon: ![assembled solar furnace](assets/live-feedback/fire-solar-furnace.png)
  - hitbox: (center 376px, 474px) (size 588px, 480px)

**Items**
- `reflector-base` Reflector base
  - icon: ![Reflector base](assets/live-feedback/fire-reflector-base.png)

- `open-reflector` Open reflector petals
  - icon: ![Open reflector petals](assets/live-feedback/fire-open-reflector.png)

  The braces lift a ring into place as the petals open. That’s where all the reflected sunlight meets.

- `solar-furnace` Assembled solar furnace
  - icon: ![Assembled solar furnace](assets/live-feedback/fire-solar-furnace.png)

- `reflector-petals` Reflector petals
  - icon: ![Reflector petals](assets/items/reflector-petals.png)

- `furnace-receiver` Furnace receiver
  - icon: ![Furnace receiver](assets/survival/items/furnace-receiver.png)

  A heat-resistant vessel for the material at the focus of the reflector.

- `regolith` Regolith
  - icon: ![Regolith](assets/survival/reused/regolith.png)

  The loose dust, grains and broken rock covering the ground.

- `regolith-sieve` Fine mesh sieve
  - icon: ![Fine mesh sieve](assets/items/regolith-sieve.png)

- `screened-regolith` Screened regolith
  - icon: ![Screened regolith](assets/items/screened-regolith.png)

- `ceramic-blocks` Ceramic blocks
  - icon: ![Ceramic blocks](assets/items/ceramic-blocks.png)

  The first bricks have cooled. I put my weight on one. It holds.

- `granule-charge` Granules ready to fire
  - icon: ![Granules ready to fire](assets/survival/items/granule-charge.png)

  For the beds I dampen the fine grains, roll them into pellets and leave them to dry.

- `fired-granules` Fired granules
  - icon: ![Fired granules](assets/survival/items/fired-granules.png)

  The pellets are hard and porous.

- `clean-water`

**Combinations**
- `reflector-petals` [consume] @ `reflector-base` [transform] -> `open-reflector`
- `furnace-receiver` [consume] @ `open-reflector` [transform] -> `solar-furnace`
- `regolith` [consume] + `regolith-sieve` [preserve] -> `screened-regolith`
- `screened-regolith` [consume] @ `solar-furnace` [preserve] -> `ceramic-blocks`
- `clean-water` [consume] + `screened-regolith` [consume] -> `granule-charge`
- `granule-charge` [transform] @ `solar-furnace` -> `fired-granules`

## A bed under the hill

background: ![A bed under the hill](assets/survival/scenes/a-bed-under-the-hill.webp)

I’ll leave the laboratory in the surface hab. I’m moving my bunk into the cave.

> NOTE: This is the rear-left sleeping alcove of the cave pressure hab, viewed toward its soft opaque partition from the growing area. The opposite rear-right service bay is offscreen. This view has no second exterior door, window or sink. Those belong to the single entrance/service end shown from inside in the garden scenes. Build the ceramic deck at its actual alcove before adding reflective insulation, then the thin camping mattress. The insulation lies directly on the ceramic deck, beneath the mattress. Its close-set blocks rest continuously on the floor; there are no ceramic rails spanning a gap. The existing heater warms the room. Ordinary smoothing and edge protection belong to the block operation.

**Goals**
- Make a sheltered berth -- `cave-berth`

**Hotspots**
- `berth-alcove` (center 405.500004px, 649.5000312px)
  - icon: ![berth alcove](assets/survival/items/a-bed-under-the-hill-berth-alcove.png)
- `ceramic-berth` (rebuff bad drops) (center 405.500004px, 649.5000312px)
  - icon: ![ceramic berth](assets/survival/items/a-bed-under-the-hill-ceramic-berth.png)
- `insulated-ceramic-berth` (rebuff bad drops) (center 405.500004px, 649.5000312px)
  - icon: ![insulated ceramic berth](assets/survival/items/a-bed-under-the-hill-insulated-ceramic-berth.png)
- `cave-berth` (rebuff bad drops) (center 405.500004px, 649.5000312px)
  - icon: ![cave berth](assets/survival/items/a-bed-under-the-hill-cave-berth.png)

**Items**
- `berth-alcove` Bed alcove
  - icon: ![Bed alcove](assets/survival/items/a-bed-under-the-hill-berth-alcove.png)

- `ceramic-berth` Ceramic berth base
  - icon: ![Ceramic berth base](assets/survival/items/a-bed-under-the-hill-ceramic-berth.png)

- `insulated-ceramic-berth` Insulated berth base
  - icon: ![Insulated berth base](assets/survival/items/a-bed-under-the-hill-insulated-ceramic-berth.png)

- `cabin-mattress` Cabin mattress
  - icon: ![Cabin mattress](assets/live-feedback/cabin-mattress.png)

- `cave-berth` Cave berth
  - icon: ![Cave berth](assets/survival/items/a-bed-under-the-hill-cave-berth.png)

  I put my boots beside the berth and stretch out. Beyond the partition the lamps are shining on an empty floor.

- `packing-foil` Packing foil
  - icon: ![Packing foil](assets/items/packing-foil.png)

  The bright surface reflects radiant heat.

- `insulation-felt` Insulation felt
  - icon: ![Insulation felt](assets/items/insulation-felt.png)

  Loose fibres trap air. I keep them clear of the food and the samples.

- `reflective-insulation` Reflective insulation
  - icon: ![Reflective insulation](assets/live-feedback/reflective-insulation.png)

**Combinations**
- `ceramic-blocks` [consume] @ `berth-alcove` [transform] -> `ceramic-berth`
- `reflective-insulation` [consume] @ `ceramic-berth` [transform] -> `insulated-ceramic-berth`
- `cabin-mattress` [consume] @ `insulated-ceramic-berth` [transform] -> `cave-berth`
- `packing-foil` [consume] + `insulation-felt` [consume] -> `reflective-insulation`

## One room for roots

background: ![One room for roots](assets/live-feedback/garden/construction-with-service-header.webp)

Potatoes on the left, soybeans against the far wall, lettuce on the right. Before I plant each bed I’ll run the drip line and check for dry patches.

> NOTE: These are three independent crop locations. Each accepts its own ceramic walls, permeable Fabric underlining, prepared medium and individual drip branch, in that order. The ceramic trough base is the selected water-retaining construction premise; Fabric cushions and separates the medium, and is not a waterproof liner. The shared feed header is original room service plumbing. Each drip operation connects its own emitters to that header. Routine metering, nutrients and replenishment are included, without recirculation or a return pump.

> NOTE: The potato bed alone accepts the loose opaque foil-backed cover. Potato planting and cover fitting may occur in either order; the seed overlay is drawn after the cover, preserving shoots above its loose flaps. Soybeans and lettuce never accept that cover. Leave room below the original potato rim for later hilling. The same three locations persist through tending, storm protection and harvest.

> NOTE: Grading and rinsing the fired granules uses clean water at the visible sink as one ordinary operation. The sink remains scenery. The qualified selected batch passes its leach and salinity checks; this is not a claim that firing makes all Martian dirt safe. Wastewater remains separate from clean water and crop feed. Controlled nutrients, salinity checks and finite-cycle maintenance remain part of cultivation.

**Goals**
- (three goals are a lot but okay here because each crop has its own visible bed and independent construction chain)
- Plant potatoes and shade their medium -- `watered-potato-bed`[`seed-potatoes`,`foil-backed-cloth`]
- Plant soybeans -- `watered-soybean-bed`[`soybean-seeds`]
- Plant lettuce -- `watered-lettuce-bed`[`lettuce-seeds`]

**Hotspots**
- (three hotspots are a lot but okay here because the three crop beds occupy separate established locations and replace their own construction states)
- `potato-plot` (center 134.999982px, 538.5000208px)
  - icon: ![Potato bed](assets/live-feedback/garden/potato-floor.png)
- `potato-bed-walls` (rebuff bad drops) (center 134.999982px, 538.5000208px)
  - icon: ![Potato bed](assets/live-feedback/garden/potato-ceramic.png)
- `lined-potato-bed` (rebuff bad drops) (center 134.999982px, 538.5000208px)
  - icon: ![Potato bed](assets/live-feedback/garden/potato-fabric.png)
- `filled-potato-bed` (rebuff bad drops) (center 134.999982px, 538.5000208px)
  - icon: ![Potato bed](assets/live-feedback/garden/potato-medium.png)
- `watered-potato-bed` (rebuff bad drops) (center 134.999982px, 538.5000208px)
  - icon: ![Potato bed](assets/live-feedback/garden/potato-dripped.png)
- `soybean-plot` (center 409.00002px, 467.0000544px)
  - icon: ![Soybean bed](assets/live-feedback/garden/soybean-floor.png)
- `soybean-bed-walls` (rebuff bad drops) (center 409.00002px, 467.0000544px)
  - icon: ![Soybean bed](assets/live-feedback/garden/soybean-ceramic.png)
- `lined-soybean-bed` (rebuff bad drops) (center 409.00002px, 467.0000544px)
  - icon: ![Soybean bed](assets/live-feedback/garden/soybean-fabric.png)
- `filled-soybean-bed` (rebuff bad drops) (center 409.00002px, 467.0000544px)
  - icon: ![Soybean bed](assets/live-feedback/garden/soybean-medium.png)
- `watered-soybean-bed` (rebuff bad drops) (center 409.00002px, 467.0000544px)
  - icon: ![Soybean bed](assets/live-feedback/garden/soybean-dripped.png)
- `lettuce-plot` (center 664.999998px, 538.5000208px)
  - icon: ![Lettuce bed](assets/live-feedback/garden/lettuce-floor.png)
- `lettuce-bed-walls` (rebuff bad drops) (center 664.999998px, 538.5000208px)
  - icon: ![Lettuce bed](assets/live-feedback/garden/lettuce-ceramic.png)
- `lined-lettuce-bed` (rebuff bad drops) (center 664.999998px, 538.5000208px)
  - icon: ![Lettuce bed](assets/live-feedback/garden/lettuce-fabric.png)
- `filled-lettuce-bed` (rebuff bad drops) (center 664.999998px, 538.5000208px)
  - icon: ![Lettuce bed](assets/live-feedback/garden/lettuce-medium.png)
- `watered-lettuce-bed` (rebuff bad drops) (center 664.999998px, 538.5000208px)
  - icon: ![Lettuce bed](assets/live-feedback/garden/lettuce-dripped.png)

**Items**
- `potato-plot` Potato bed site
  - icon: ![Potato bed site](assets/live-feedback/garden/potato-floor.png)

- `potato-bed-walls` Ceramic potato bed
  - icon: ![Ceramic potato bed](assets/live-feedback/garden/potato-ceramic.png)

- `lined-potato-bed` Fabric-lined potato bed
  - icon: ![Fabric-lined potato bed](assets/live-feedback/garden/potato-fabric.png)

  The cloth keeps the loose granules out of the joints between the bricks.

- `filled-potato-bed` Filled potato bed
  - icon: ![Filled potato bed](assets/live-feedback/garden/potato-medium.png)

- `watered-potato-bed` Watered potato bed (compound)
  - icon: ![Watered potato bed](assets/live-feedback/garden/potato-dripped.png)
  - unnamed slot: accepts `foil-backed-cloth`, icon: ![Loose potato cover](assets/live-feedback/garden/potato-foil-overlay.png)
  - unnamed slot: accepts `seed-potatoes`, icon: ![Planted potato](assets/live-feedback/garden/potato-seed-overlay.png)

  [`seed-potatoes`,`foil-backed-cloth`] The shoots have found their way through the flaps. The leaves get the light. The tubers stay in the dark.

- `soybean-plot` Soybean bed site
  - icon: ![Soybean bed site](assets/live-feedback/garden/soybean-floor.png)

- `soybean-bed-walls` Ceramic soybean bed
  - icon: ![Ceramic soybean bed](assets/live-feedback/garden/soybean-ceramic.png)

- `lined-soybean-bed` Fabric-lined soybean bed
  - icon: ![Fabric-lined soybean bed](assets/live-feedback/garden/soybean-fabric.png)

- `filled-soybean-bed` Unwatered soybean bed
  - icon: ![Unwatered soybean bed](assets/live-feedback/garden/soybean-medium.png)

- `watered-soybean-bed` Soybean bed (compound)
  - icon: ![Soybean bed](assets/live-feedback/garden/soybean-dripped.png)
  - unnamed slot: accepts `soybean-seeds`, icon: ![Planted soybean](assets/live-feedback/garden/soybean-seed-overlay.png)

  [`soybean-seeds`] The first pair of leaves has opened on each stem.

- `lettuce-plot` Lettuce bed site
  - icon: ![Lettuce bed site](assets/live-feedback/garden/lettuce-floor.png)

- `lettuce-bed-walls` Ceramic lettuce bed
  - icon: ![Ceramic lettuce bed](assets/live-feedback/garden/lettuce-ceramic.png)

- `lined-lettuce-bed` Fabric-lined lettuce bed
  - icon: ![Fabric-lined lettuce bed](assets/live-feedback/garden/lettuce-fabric.png)

- `filled-lettuce-bed` Filled lettuce bed
  - icon: ![Filled lettuce bed](assets/live-feedback/garden/lettuce-medium.png)

- `watered-lettuce-bed` Watered lettuce bed (compound)
  - icon: ![Watered lettuce bed](assets/live-feedback/garden/lettuce-dripped.png)
  - unnamed slot: accepts `lettuce-seeds`, icon: ![Planted lettuce](assets/live-feedback/garden/lettuce-seed-overlay.png)

  [`lettuce-seeds`] Two rows of seedlings, right down to the far end of the drip line.

- `growing-medium` Growing medium
  - icon: ![Growing medium](assets/survival/items/growing-medium.png)

  I rinse the dust out of the granules. Water soaks into the pores. There’s room for air between the grains.

- `drip-line` Drip line
  - icon: ![Drip line](assets/survival/items/drip-line.png)

  Each bed has a separate feed. The drippers deliver water and dissolved nutrients in short pulses. The soybeans get nitrogen in their feed.

- `seed-potatoes` Seed potatoes
  - icon: ![Seed potatoes](assets/items/seed-potatoes.png)

  Small tubers with shoots already starting at the eyes.

- `soybean-seeds` Soybean seeds
  - icon: ![Soybean seeds](assets/items/soybean-seeds.png)

  A short variety. The plants should fit under the lights.

- `lettuce-seeds` Lettuce seeds
  - icon: ![Lettuce seeds](assets/items/lettuce-seeds.png)

- `foil-backed-cloth` Foil-backed fabric
  - icon: ![Foil-backed fabric](assets/items/foil-backed-cloth.png)

  I back the foil with cloth so it won’t tear along the folds.

- `ceramic-blocks`
- `fired-granules`
- `clean-water`
- `packing-foil`
- `fabric`

**Combinations**
- `fired-granules` [consume] + `clean-water` [consume] -> `growing-medium`
- `packing-foil` [consume] + `fabric` [consume] -> `foil-backed-cloth`
- `ceramic-blocks` [consume] @ `potato-plot` [transform] -> `potato-bed-walls`
- `fabric` [consume] @ `potato-bed-walls` [transform] -> `lined-potato-bed`
- `growing-medium` [consume] @ `lined-potato-bed` [transform] -> `filled-potato-bed`
- `drip-line` [consume] @ `filled-potato-bed` [transform] -> `watered-potato-bed`
- `ceramic-blocks` [consume] @ `soybean-plot` [transform] -> `soybean-bed-walls`
- `fabric` [consume] @ `soybean-bed-walls` [transform] -> `lined-soybean-bed`
- `growing-medium` [consume] @ `lined-soybean-bed` [transform] -> `filled-soybean-bed`
- `drip-line` [consume] @ `filled-soybean-bed` [transform] -> `watered-soybean-bed`
- `ceramic-blocks` [consume] @ `lettuce-plot` [transform] -> `lettuce-bed-walls`
- `fabric` [consume] @ `lettuce-bed-walls` [transform] -> `lined-lettuce-bed`
- `growing-medium` [consume] @ `lined-lettuce-bed` [transform] -> `filled-lettuce-bed`
- `drip-line` [consume] @ `filled-lettuce-bed` [transform] -> `watered-lettuce-bed`

## `first-harvest` Under the leaves

background: ![Under the leaves](assets/survival/scenes/under-the-leaves.webp)

The potato stems are up to the rim. The weight of the pods is pulling the soybeans over. I can take a few leaves off the lettuce now.

> NOTE: These are the same planted crop zones, retaining their drip feeds. The original potato bed has enough unfilled depth for hilling; no collar or added wall is needed. Adding washed medium from the earlier batch includes lifting and replacing the existing loose cover around the stems. The chosen soybean cultivar benefits from support; a section of the salvaged synthetic cargo net hangs from the pressure hab's existing attachment tabs. No rods, rails, rings or wooden frame are fabricated. The two tending branches can be completed in either order.

> NOTE: The growing-potato-bed and growing-soybean-row identities first become available here, when these same plants are tall enough for hilling and net support. They are later growth states, not replacement beds or additional plantings. Keeping the tending receivers separate from the original planting states prevents global recipes from creating movable installed structures on an earlier board.

> NOTE: The lettuce is the later picking state of the same planted zone. A second section of the finite salvaged cargo net folds and ties into a sling basket, lined with fresh food-safe cloth. The same basket remains useful for every later harvest. Tending precedes the basket goal; next controls display, while the physically valid basket may be made earlier.

**Goals**
- Tend the growing crops
  - both: `hilled-potato-bed`
  - and: `supported-soybean-row`
- next: Make a lined basket for the harvest -- `lined-harvest-basket`
- next: Pick the first leaves -- `first-lettuce-harvest`


**Hotspots**
- (three hotspots are a lot but okay here because the two tended crops and the first lettuce occupy the three established beds)
- `growing-potato-bed` (rebuff bad drops) (center 140.000016px, 572.5000544px)
  - icon: ![Low-sided potato bed](assets/survival/items/under-the-leaves-growing-potato-bed.png)
- `hilled-potato-bed` (rebuff bad drops) (center 140.000016px, 572.5000544px)
  - icon: ![Hilled potato bed](assets/survival/items/under-the-leaves-hilled-potato-bed.png)
- `growing-soybean-row` (rebuff bad drops) (center 406.499964px, 487.4999704px)
  - icon: ![Unsupported soybean row](assets/survival/items/under-the-leaves-growing-soybean-row.png)
- `supported-soybean-row` (rebuff bad drops) (center 406.499964px, 487.4999704px)
  - icon: ![Supported soybean row](assets/survival/items/under-the-leaves-supported-soybean-row.png)
- `lettuce-tray` (rebuff bad drops) (center 668.000034px, 595.5000672px)
  - icon: ![Lettuce tray ready to pick](assets/survival/items/under-the-leaves-lettuce-tray.png)


**Items**
- `growing-potato-bed` Growing potato bed
  - icon: ![Growing potato bed](assets/survival/items/under-the-leaves-growing-potato-bed.png)

  There’s space below the rim for another layer of granules.

- `growing-soybean-row` Growing soybean row
  - icon: ![Growing soybean row](assets/survival/items/under-the-leaves-growing-soybean-row.png)

  The stems bend where the pods are filling out.

- `hilled-potato-bed` Hilled potato bed
  - icon: ![Hilled potato bed](assets/survival/items/under-the-leaves-hilled-potato-bed.png)

  I lift the flaps and mound the granules round the stems. One small potato was already showing.

- `supported-soybean-row` Supported soybean row
  - icon: ![Supported soybean row](assets/survival/items/under-the-leaves-supported-soybean-row.png)

  I hang a length of cargo net above the row. The pods rest in the mesh.

- `lined-harvest-basket` Lined harvest basket
  - icon: ![Lined harvest basket](assets/survival/items/lined-harvest-basket.png)

  A knot at each end makes two handles. The lining will catch even the smallest seeds.

- `cargo-mesh` Cargo net
  - icon: ![Cargo net](assets/survival/items/cargo-mesh.png)

  Enough netting for the beans, a basket and a piece to stretch over each bed.

- `first-lettuce-harvest` Lettuce harvest
  - icon: ![Lettuce harvest](assets/survival/items/first-lettuce-harvest.png)

  The outer leaves snap off cleanly. I leave the centre growing.

  There’s nothing that colour outside.

- `fabric`

- `lettuce-tray` Lettuce ready to pick
  - icon: ![Lettuce ready to pick](assets/survival/items/under-the-leaves-lettuce-tray.png)


**Combinations**
- `growing-medium` [consume] @ `growing-potato-bed` [transform] -> `hilled-potato-bed`
- `cargo-mesh` [consume] @ `growing-soybean-row` [transform] -> `supported-soybean-row`
- `cargo-mesh` [consume] + `fabric` [consume] -> `lined-harvest-basket`
- `lined-harvest-basket` @ `lettuce-tray` -> `first-lettuce-harvest`

## `water-problem` What the water carries

background: ![What the water carries](assets/live-feedback/shared-laboratory.webp)

Halfway through the next pot the filter stops dripping. There’s a layer of brown sludge on the cloth.

> NOTE: This is the same cloth/cartridge filter and the same small galley pot from Water. The funnel seats directly on the pot rim; there is no separate filter stand or specimen jar. Taking a small wet smear and fitting its coverslip is one operation. The ordinary slide icon is deliberately enlarged for recognition and dragging; only the microscope reading reveals detail. This first microscope field is wet filter sediment on glass, not ice. Tiny irregular brown grains and chips remain ambiguous between mineral structure and possible biological fragments; no recognizable anatomy or large plate establishes life. The later intact ice section uses the same rusty-brown material colour. The microscope faces the operator at the front of the table and the same registered background and receiver return in Something whole. This discovery follows the established farm and first harvest.

**Goals**
- Collect a trace of the sludge -- `sludge-microscope-slide`
- next: Examine it under the microscope -- `examined-sludge-slide`

**Hotspots**
- `water-filter` (rebuff bad drops) (center 224.64px, 303.84px)
  - icon: ![Clogged filter on the galley pot](assets/live-feedback/pot-filter-clogged.png)
- `laboratory-microscope` (rebuff bad drops) (center 560.04px, 271.768px)
  - icon: ![Laboratory microscope](assets/live-feedback/lab-microscope-hit.png)
  - create: `examined-sludge-slide` (center 560.04px, 324.096px)

**Items**
- `water-filter`

- `empty-microscope-slide` Microscope slide
  - icon: ![Microscope slide](assets/live-feedback/slide-empty.png)

- `sludge-microscope-slide` Sludge microscope slide
  - icon: ![Sludge microscope slide](assets/live-feedback/slide-prepared.png)

  A thin smear under the cover glass. I’ll put fresh cloth in the filter before the next trip.

- `laboratory-microscope` Laboratory microscope
  - icon: ![Laboratory microscope](assets/live-feedback/lab-microscope-hit.png)

  The stage can hold a slide below freezing while I examine it.

- `examined-sludge-slide` Examined sludge slide
  - icon: ![Examined sludge slide](assets/live-feedback/slide-prepared.png)

  ![Damaged fragments under magnification](assets/live-feedback/microscopy/filter-sediment.circle.webp)

  Two flakes with the same pattern along one edge. Possibly a crystal fracture.

  By the time I’ve melted the ice, poured it out and strained it, there’s very little left intact.

  I send the recording to Earth.

**Combinations**
- `empty-microscope-slide` [consume] @ `water-filter` -> `sludge-microscope-slide`
- `sludge-microscope-slide` [transform] @ `laboratory-microscope` -> `examined-sludge-slide`

## The ground we know

background: ![The ground we know](assets/live-feedback/local-core-laboratory.webp)

*Mara, Earth · Recorded message*

“I’ve watched that record six times.

“Can you get us ice from the same bank, clear of where you’ve been digging? We’d like a second core from across the gully. Same sort of layer, well away from the station.

“Keep them frozen. The lab here can look at what’s in the ice on either side.”

> NOTE: The source core penetrates untouched interior ice beside the hand-harvested edge. The narrow transparent receiver covers only the visible bank in the doorway. Collection includes sealing a thin clean liner; the earlier reflective insulation supplies a modest transfer wrap. Wrapping includes returning the sample to the existing laboratory cold storage, offscreen. Insulation delays warming and the sealed liner limits vapor loss; neither supplies cooling. Existing laboratory, rover and flight cold services maintain frozen specimens. There is no new refrigerated casket or storage fixture to build.

**Goals**
- Take an unmelted reference from the water source -- `sealed-source-core`
- next: Protect it before the farther expedition -- `stored-source-core`

**Hotspots**
- `visible-ice` (rebuff bad drops) (center 179.4px, 376.424px)
  - icon: ![Visible ice](assets/live-feedback/local-ice-hit.png)

**Items**
- `sealed-source-core` Cut source core
  - icon: ![Cut source core](assets/live-feedback/compact-sample-rack/cut-source-core.png)

  I seal the liner before I draw the core out of the barrel.

- `stored-source-core` Insulated source core
  - icon: ![Insulated source core](assets/live-feedback/compact-sample-rack/insulated-source-core.png)
  - from chapter `specimen-stow`: Local ice core

  The insulation buys me a few minutes to get the core into cold storage. I cut a second piece for the trip across the gully.

- `visible-ice`

- `reflective-insulation`

- `core-drill` Core drill
  - icon: ![Core drill](assets/items/core-drill.png)

  The barrel stays cold while it cuts. I can take a core without disturbing the layers.

**Combinations**
- `core-drill` [preserve] @ `visible-ice` -> `sealed-source-core`
- `sealed-source-core` [transform] + `reflective-insulation` [consume] -> `stored-source-core`

## Across the gully

background: ![Across the gully](assets/live-feedback/gully-revision/central-gully.webp)

The rover can’t get up the last ledge under its own power. I can get up there on foot.

> NOTE: The winch is anchored on sound rock at the central far ledge of a steep broken gully, with the ice well beyond it across an intervening plateau. A difficult surveyed foot scramble permits rigging and recovery. Its slack cable snakes down the central route, lying over the terrain and receding in perspective; it is not a straight hanging line. Rover arrival includes the winched climb, unhooking, reeling and the drive beyond the winch to the distant ice. The completed state retains the same winch and shows the same rover smaller, farther away than the winch and near the ice. Both states share an exact artwork canvas and centre. The reached receiver covers the actual brown-layer ice and nearby rover, and does not appear before the pull. The brown band matches the remote core; it supports a sampling association, not certainty about what formed it. Sampling includes a sealed clear liner, routine transfer insulation and existing rover cooling. Site stability, suited access and recovery rating remain qualified scene premises.

**Goals**
- Anchor the winch above the broken slope -- `anchored-winch`
- next: Bring the rover to the ice band -- `reached-ice-bank`
- next: Bring back ice from within the band -- `remote-ice-core`

**Hotspots**
- `bedrock-anchor` (rebuff bad drops) (center 441.000000012px, 282.9999999392px)
  - icon: ![Bedrock anchor](assets/live-feedback/gully-revision/central-bedrock-hit.png)
  - hitbox: (center 441.000000012px, 282.9999999392px) (size 240.000000006px, 180.0000000168px)
- `anchored-winch` (center 470.000000028px, 439.9999999848px)
  - icon: ![Winch with extended cable](assets/live-feedback/gully-revision/rigged-winch.png)
  - hitbox: (center 375.000000024px, 517.5000000272px) (size 230.000000022px, 485.0000000312px)
- `reached-ice-bank` (center 470.000000028px, 439.9999999848px)
  - icon: ![Rover beyond the winch at the distant ice bank](assets/live-feedback/gully-revision/reached-rover-and-ice.png)
  - hitbox: (center 526.000000032px, 162.49999998px) (size 255.999999996px, 144.9999999432px)

**Items**
- `bedrock-anchor` Bedrock anchor
  - icon: ![Bedrock anchor](assets/live-feedback/gully-revision/central-bedrock-hit.png)

- `anchored-winch` Winch with extended cable
  - icon: ![Winch with extended cable](assets/live-feedback/gully-revision/rigged-winch.png)

  I pay out the cable until it reaches the rover’s front tow point.

- `rover-winch` Winch
  - icon: ![Winch](assets/survival/items/rover-winch.png)

  I can anchor it above the slope and operate it from the driver’s seat.

- `expedition-rover` Expedition rover
  - icon: ![Expedition rover](assets/live-feedback/expedition-rover-corrected.png) (center 351px, 911.52px)

  There’s a refrigerated sample compartment behind the seat.

- `reached-ice-bank` Reached ice bank
  - icon: ![Rover beyond the winch at the distant ice bank](assets/live-feedback/gully-revision/reached-rover-and-ice.png)

  I leave the winch anchored for the return trip. It’s a long drive from there to the ice.

  The brown band is within reach of the drill.

- `remote-ice-core` Remote ice core
  - icon: ![Remote ice core](assets/live-feedback/compact-sample-rack/remote-ice-core.png)

  The band runs right through the core. I can follow it from one side of the liner to the other.

- `core-drill`

**Combinations**
- `rover-winch` [consume] @ `bedrock-anchor` -> `anchored-winch`
- `expedition-rover` [transform] @ `anchored-winch` [transform] -> `reached-ice-bank`
- `core-drill` [preserve] @ `reached-ice-bank` -> `remote-ice-core`

## Something whole

background: ![Something whole](assets/live-feedback/shared-laboratory.webp)

Both cores are in the lab. I’ll take a shaving from the brown band in the second one, thin enough to let light through.

> NOTE: The original remote core survives slide preparation and later boards the cabin as the remote specimen. Taking a small clear shaving with the existing clean laboratory tools, mounting it on a chilled slide, fitting its cover and returning the parent core to cold storage are one complete operation. No separate sectioning fixture is a player object. The microscope’s existing cooled stage holds the thin ice frozen during viewing. The ordinary slide icon carries a clearly visible brown sample patch but reveals no creature; magnification supplies the discovery. Both slides stay in the laboratory. The two original cores provide material for independent investigation; do not claim that leaving the examined shaving behind returns that exact individual inclusion. Morphology alone establishes neither age, chemistry nor origin.

**Goals**
- Prepare an ice microscope slide -- `sectioned-ice-core`
- next: Look through the ice -- `examined-ice-core`

**Hotspots**
- `laboratory-microscope` (rebuff bad drops) (center 560.04px, 271.768px)
  - icon: ![Laboratory microscope](assets/live-feedback/lab-microscope-hit.png)
  - create: `examined-ice-core` (center 560.04px, 324.096px)

**Items**
- `laboratory-microscope`

- `empty-microscope-slide`

- `remote-ice-core`

- `sectioned-ice-core` Ice microscope slide
  - icon: ![Ice microscope slide](assets/live-feedback/slide-prepared.png)

  To the naked eye, a brown streak.

- `examined-ice-core` Examined ice slide
  - icon: ![Examined ice slide](assets/live-feedback/slide-prepared.png)

  ![The complete outline in the ice section](assets/live-feedback/microscopy/whole-in-ice.circle.webp)

  Overlapping plates. Paired, jointed limbs.

  I send the picture to Earth.

  I leave the focus there for a long time.

**Combinations**
- `empty-microscope-slide` [consume] + `remote-ice-core` [preserve] -> `sectioned-ice-core`
- `sectioned-ice-core` [transform] @ `laboratory-microscope` -> `examined-ice-core`

## Metal from the red ground

background: ![Metal from the red ground](assets/live-feedback/metal-from-the-red-ground.webp)

*Mara, Earth · Recorded message*

“This is too important to wait for your scheduled return. Everyone here wants those two ice cores back as soon as possible.

“Your fuel drop won’t get there in time. You’ll have to improvise.”

I can make the fuel here. I’ll need iron to build the tanks and repair the lander.

> NOTE: This is direct molten-oxide electrolysis before the water-electrolysis chapter. Solar heat melts the selected local oxide/silicate bath; controlled current releases iron-rich metal and oxygen. The first process oxygen is not a collected inventory supply. There is no prior hydrogen, imported carbon packet, refining-flux token, meteoritic iron or salvaged bulk-iron substitute.

> NOTE: The two principal fictional advances are a compact adapted furnace able to sustain molten-oxide electrolysis, and a selected feed/process yielding workable iron. The user explicitly accepts iron canisters and support strong enough for this game. No alloying or carbon adjustment is implied, and precious biological carbon is conserved. Existing general repair tools provide the modest forming and joining operations; do not add qualification chores to play.

> NOTE: The furnace's mixed fate is deliberate: ceramic batches preserve it, then fitting electrodes transforms that same installation into its adapted state. Fire requires both useful ceramic products before this transformation can occur.

> NOTE: The high-temperature insert and insulated feedthroughs come from the furnace's mineral-analysis experiment. One shared electrical-repair controller and service readout, with temperature and pressure sensing, moves between scheduled metal, water-cell and fuel batches. Essential station services retain their own supply. Show a plain refractory receiver with necessary insulation and electrode contacts; no appliance casing, decorative dials or duplicated control cabinets. General repair tools provide forming and joining. These are finite allocated tools, not a limitless cache of laboratory machinery.

**Goals**
- Adapt the solar furnace -- `powered-reduction-furnace`
- next: Make usable iron from local minerals -- `iron-stock`

**Hotspots**
- `solar-furnace` (center 430.999998px, 474.0000216px)
  - icon: ![solar-furnace](assets/live-feedback/metal-from-the-red-ground-solar-furnace.png)
  - hitbox: (center 376px, 474px) (size 588px, 480px)
- `electrochemical-furnace` (center 430.999998px, 474.0000216px)
  - icon: ![electrochemical-furnace](assets/live-feedback/metal-from-the-red-ground-electrochemical-furnace.png)
  - hitbox: (center 376px, 474px) (size 588px, 480px)
- `powered-reduction-furnace` (center 430.999998px, 474.0000216px)
  - icon: ![powered-reduction-furnace](assets/live-feedback/metal-from-the-red-ground-powered-reduction-furnace.png)
  - hitbox: (center 376px, 474px) (size 588px, 480px)

**Items**
- `solar-furnace`

- `power-cable`

- `steel-pin`

- `laboratory-electrodes` High-temperature laboratory electrodes
  - icon: ![High-temperature laboratory electrodes](assets/survival/items/laboratory-electrodes.png)

  The electrode assembly from the mineral analysis experiment fits inside the furnace receiver.

- `electrochemical-furnace` Furnace with electrodes
  - icon: ![Furnace with electrodes](assets/live-feedback/metal-from-the-red-ground-electrochemical-furnace.png)

  The tips of both electrodes reach down into the receiver.

- `powered-reduction-furnace` Powered reduction furnace
  - icon: ![Powered reduction furnace](assets/live-feedback/metal-from-the-red-ground-powered-reduction-furnace.png)

  Sunlight supplies the heat to melt the minerals. The electrodes will pass a current through the melt.

- `iron-bearing-regolith` Iron-bearing regolith
  - icon: ![Iron-bearing regolith](assets/items/iron-bearing-regolith.png)

  A fresh tray from the same deposit I used for bricks. Among the red grains are dark, magnetic grains rich in iron oxide.

- `separator-electromagnet` Separator electromagnet
  - icon: ![Separator electromagnet](assets/materials/items/separator-electromagnet.png)

  A few turns of insulated wire around the steel pin from the cargo restraint.

  Current on. The dark grains cling.

  Current off. They drop into the tray.

- `iron-rich-concentrate` Iron-oxide concentrate
  - icon: ![Iron-oxide concentrate](assets/items/iron-rich-concentrate.png)

  More iron in this handful than in a whole tray of red dust. Still locked up in the minerals.

- `iron-stock` Iron
  - icon: ![Iron](assets/survival/items/iron-stock.png)

  The current separates the iron from the oxygen bound to it. Liquid iron collects at the bottom of the receiver.

  I cast the first bar.

**Combinations**
- `laboratory-electrodes` [consume] @ `solar-furnace` [transform] -> `electrochemical-furnace`
- `power-cable` [consume] @ `electrochemical-furnace` [transform] -> `powered-reduction-furnace`
- `power-cable` [consume] + `steel-pin` [consume] -> `separator-electromagnet`
- `separator-electromagnet` [preserve] + `iron-bearing-regolith` [consume] -> `iron-rich-concentrate`
- `iron-rich-concentrate` [consume] @ `powered-reduction-furnace` -> `iron-stock`

## Two gases from water

background: ![Two gases from water](assets/live-feedback/fuel/water-scene.webp)

The engine burns methane in oxygen. I can get the oxygen from water. I’ll need the hydrogen as well.

> NOTE: The cell's body and the common Empty tank are locally formed Iron. The unused service insert from the regenerative-power experiment supplies the membrane, electrodes and separate gas paths; it is distinct from the furnace electrodes and does not cannibalize breathing equipment. Allocated gas-service spares provide the necessary short grey valves, seals and dedicated connectors. Local canister strength and useful gas delivery pressure are accepted game premises. The station lead connects to the shared controller. Protective caps come with the insert. The methane station still needs its own power connection.

> NOTE: Two water-filling actions commission the two sides of one pictured vessel. The first replaces the empty cell with its hydrogen-ready state; the second preserves that state and creates a separate oxygen receiver over the right half. After the first fill, the hydrogen receiver covers the full vessel. The second fill adds the later-painted oxygen receiver over the right half, where it takes drop priority; the remaining exposed left half still receives hydrogen. Receiving areas are independent of the spigots’ painted size. Each rule has exactly one result. Empty tank can be made at the cell before or after water. Its reusable token represents the same limited batch of identical locally made vessels, with dedicated clean gas service, not a bottle switched indiscriminately between gases. Water filling and gas collection include repeated trips and batches.

**Goals**
- Fill both sides of the water cell -- `oxygen-outlet`
- next: Collect the gases separately
  - both: `hydrogen-cylinder`
  - and: `oxygen-cylinder`

**Hotspots**
- `water-electrolysis-cell` (rebuff bad drops) (center 296.000016px, 550.9999984px)
  - icon: ![Empty water cell](assets/live-feedback/fuel/cell-empty.png)
  - create: `empty-gas-tank` (center 427.44px, 506.4px)
- `hydrogen-cell` (rebuff bad drops) (center 296.000016px, 550.9999984px)
  - icon: ![Hydrogen side](assets/live-feedback/fuel/cell-hydrogen.png)
  - hitbox: (center 296.000016px, 550.9999984px) (size 300.000012px, 240.0000088px)
  - create: `empty-gas-tank` (center 163.999992px, 645.9999632px)
  - create: `hydrogen-cylinder` (center 156px, 506.4px)
- `oxygen-outlet` (rebuff bad drops) (center 364.999986px, 549.000056px)
  - icon: ![Oxygen side](assets/live-feedback/fuel/cell-oxygen-outlet.png)
  - hitbox: (center 370.99998px, 550.9999984px) (size 150.000006px, 240.0000088px)
  - create: `oxygen-cylinder` (center 430.000038px, 506.4px)

**Items**
- `salvaged-cell-internals` Reclaimed electrolyser insert
  - icon: ![Reclaimed electrolyser insert](assets/live-feedback/fuel/cell-insert.png)

  A spare from the power experiment. It has the electrodes and the membrane. I can make the casing.

- `water-electrolysis-cell` Empty water cell
  - icon: ![Empty water cell](assets/live-feedback/fuel/cell-empty.png)

  A membrane divides the cell. Both outlets are capped.

- `hydrogen-cell` H₂ outlet
  - icon: ![Hydrogen side](assets/live-feedback/fuel/cell-hydrogen.png)

  The station current splits water into hydrogen and oxygen. I can draw off hydrogen on the left. The right side needs another pot of water.

- `oxygen-outlet` O₂ outlet
  - icon: ![Oxygen side](assets/live-feedback/fuel/cell-oxygen-outlet.png)

  Second pot in. I open the oxygen outlet on the right.

- `empty-gas-tank` Empty tank
  - icon: ![Empty tank](assets/live-feedback/fuel/tank-empty.png)

  I fit a salvaged valve to each tank and mark it for one gas only.

- `hydrogen-cylinder` H₂ tank
  - icon: ![H₂ tank](assets/live-feedback/fuel/tank-h2.png)

- `oxygen-cylinder` O₂ tank
  - icon: ![O₂ tank](assets/live-feedback/fuel/tank-o2.png)

- `iron-stock`
- `clean-water`

**Combinations**
- `iron-stock` [consume] + `salvaged-cell-internals` [consume] -> `water-electrolysis-cell`
- `clean-water` [consume] @ `water-electrolysis-cell` [transform] -> `hydrogen-cell`
- `clean-water` [consume] @ `hydrogen-cell` -> `oxygen-outlet`
- `iron-stock` [consume] @ `water-electrolysis-cell` -> `empty-gas-tank`
- `iron-stock` [consume] @ `hydrogen-cell` -> `empty-gas-tank`
- `empty-gas-tank` [preserve] @ `hydrogen-cell` -> `hydrogen-cylinder`
- `empty-gas-tank` [preserve] @ `oxygen-outlet` -> `oxygen-cylinder`

## Fuel from air and water

background: ![Fuel from air and water](assets/live-feedback/fuel/fuel-scene.webp)

The lander runs on methane. I can make that by reacting hydrogen with carbon dioxide.

I’ve got the hydrogen. Most of the Martian atmosphere is carbon dioxide.

I can use one of the iron tanks as a reaction chamber.

> NOTE: Preparing the site includes adapting one of the same locally made empty tanks as the plain reaction chamber. The gas analyzer's nonessential carbon-analysis channel donates its nickel methanizer catalyst, small heater/sensor and sample-drying fittings; those original measurements stop. The microscope and specimen cooling remain intact. The existing shared controller and a simple water trap complete the equipment. A clear pale hand-marked CH₄ identifies the main converter body and remains visible as its feeds and power are fitted. Small ceramic pieces or found rocks keep the hot chamber clear of the ground. No new metal stock, supplied fuel plant, table, mounting frame or solar field appears.

> NOTE: The existing isolated atmospheric-service branch collects and releases CO₂ at useful pressure while breathing continues. Dedicated gas paths, compatible fittings, useful pressure differences and sufficient batch throughput are bounded mission capabilities. The original array has a load/time margin for scheduled processing while essential services remain powered. Gas production and recovered water are repeated batches, interrupted later by the storm. Oxygen never enters this plant. The same common Empty tank supplies the CO₂ and methane collection operations, representing dedicated members of the finite vessel batch.

**Goals**
- Connect both gases and power -- `fuel-assembly`[`hydrogen-cylinder`,`carbon-dioxide-cylinder`,`power-cable`]
- next: Collect methane for the return -- `methane-cylinder`

**Hotspots**
- `fuel-assembly` (center 390px, 574.9999824px)
  - icon: ![Methane-making installation](assets/live-feedback/fuel/reactor-base.png)
- `habitat-scrubber` (rebuff bad drops) (center 661.999962px, 393.4999768px)
  - icon: ![Air scrubber](assets/live-feedback/air-targets/fuel-scrubber-base.png)
  - hitbox: (center 686.000016px, 391.5000344px) (size 175.99998px, 182.9999624px)

**Items**
- `fuel-assembly` Methane-making installation (compound)
  - icon: ![Methane-making installation](assets/live-feedback/fuel/reactor-base.png)
  - unnamed slot: accepts `power-cable`, icon: ![Power](assets/live-feedback/fuel/reactor-power.png)
  - unnamed slot: accepts `hydrogen-cylinder`, icon: ![Hydrogen feed](assets/live-feedback/fuel/reactor-h2.png)
  - unnamed slot: accepts `carbon-dioxide-cylinder`, icon: ![Carbon dioxide feed](assets/live-feedback/fuel/reactor-co2.png)

  [`hydrogen-cylinder`,`carbon-dioxide-cylinder`,`power-cable`] Over the hot catalyst, hydrogen combines with carbon dioxide to make methane and water. Drops of water start collecting in the trap.

- `habitat-scrubber`
- `empty-gas-tank`

- `carbon-dioxide-cylinder` CO₂ tank
  - icon: ![CO₂ tank](assets/live-feedback/fuel/tank-co2.png)

  I draw carbon dioxide from the outside intake on the scrubber. The cabin air stays on its own circuit.

- `methane-cylinder` CH₄ tank
  - icon: ![CH₄ tank](assets/live-feedback/fuel/tank-ch4.png)

  First tank of methane. I feed the recovered water back to the cell and start another batch.

- `hydrogen-cylinder`
- `power-cable`

**Combinations**
- `empty-gas-tank` [preserve] @ `habitat-scrubber`[`power-cable`] -> `carbon-dioxide-cylinder`
- `empty-gas-tank` [preserve] @ `fuel-assembly`[`hydrogen-cylinder`,`carbon-dioxide-cylinder`,`power-cable`] -> `methane-cylinder`

## Amber noon

background: ![Amber noon](assets/live-feedback/storm-controls/amber-noon.webp)

It’s noon. Through the window of the surface hab the sky is amber.

*Mara, Earth · Recorded message*

“Dust storm moving in over your site. Expect very little from the array.

“You’ve enough reserve to ride it out. Provided you stop making fuel.”

> NOTE: This control visit takes place in the original surface starter habitat, which still houses the laboratory. Its round window looks onto the storm. A compact backing plate fits just two selectors, with no unused blank third bay. Their clear symbols are battery/lightning for power, and a tap and droplet for water service. The reusable key lies on the floor below. Selecting water reserve stops outdoor melting trips and switches the clean tank to essential use; there is no well to drain. Either reserve selector may be set first. The essential battery reserve carries air handling, reduced heat and laboratory cooling through the forecast. Hot processing stops; stored breathing gas and the scrubber remain available. Both selector states are required before proceeding. Pausing the manually operated gas batches is ordinary storm preparation, not a third control action.

**Goals**
- Put the station on reserve -- `reserve-power-selected`
- next: Secure the water reserve -- `water-service-secured`

**Hotspots**
- `reserve-power-selector` (rebuff bad drops) (center 249.500004px, 334.0000024px)
  - icon: ![Reserve power selector](assets/survival/items/amber-noon-reserve-power-selector.png)
- `reserve-power-selected` (rebuff bad drops) (center 249.500004px, 334.0000024px)
  - icon: ![Reserve power selected](assets/survival/items/amber-noon-reserve-power-selected.png)
- `water-service-control` (rebuff bad drops) (center 396.499974px, 334.0000024px)
  - icon: ![Water-service control](assets/survival/items/amber-noon-water-service-control.png)
- `water-service-secured` (rebuff bad drops) (center 396.499974px, 334.0000024px)
  - icon: ![Water service secured](assets/survival/items/amber-noon-water-service-secured.png)

**Items**
- `restored-power` Station solar array
  - icon: ![Station solar array](assets/survival/items/sun-on-the-floor-restored-power.png)

  The lamps brighten before I’ve finished the last panel. I bring the heat back up and restart the fuel plant.

- `service-key` Service key
  - icon: ![Service key](assets/fixed/items/service-key.png) (center 405.6px, 540.16px)

  One key fits both selectors. I can withdraw it after each turn.

- `reserve-power-selector` Reserve power selector
  - icon: ![Reserve power selector](assets/survival/items/amber-noon-reserve-power-selector.png)

- `reserve-power-selected` Reserve power selected
  - icon: ![Reserve power selected](assets/survival/items/amber-noon-reserve-power-selected.png)
  - from chapter `lander-repair`: Station power selector

  Scrubber running. Heat reduced. Both cores still at storage temperature.

- `water-service-control` Water-service control
  - icon: ![Water-service control](assets/survival/items/amber-noon-water-service-control.png)

- `water-service-secured` Water service secured
  - icon: ![Water service secured](assets/survival/items/amber-noon-water-service-secured.png)
  - from chapter `lander-repair`: Water service control

  The tank’s full. I can stay off the ice bank until the dust clears.

**Combinations**
- `service-key` [preserve] @ `reserve-power-selector` [transform] -> `reserve-power-selected`
- `service-key` [preserve] @ `water-service-control` [transform] -> `water-service-secured`

## Keep the roots alive

background: ![Keep the roots alive](assets/survival/scenes/keep-the-roots-alive.webp)

The temperature at the beds is dropping. I’ve stretched the last of the cargo net just above the leaves.

> NOTE: The entrance-end thermal screen uses original hab tabs and leaves the sink, door overlap and ventilation route usable. Separate lengths of dry, permeable Fabric cover the three crop beds, supported by the reserved cargo net only a hand-width above each crop's leaves. Their edges overlap the ceramic bed walls. Net ties reach original tabs; no poles, hoops, rails or new hardware are built. The net is taut on arrival. Fitting the Fabric adds the cloth at the same ties. Open the covers for shortened lamp periods and ordinary ventilation; the picture shows their closed arrangement. The original wall screen is drawn first and the crop covers afterward, preserving either installation order.

> NOTE: Low covers reduce air exchange and slow cooling; they supply no heat. This cave habitat is not an outdoor clear-sky radiation-frost case. Existing heaters and finite reserve power carry the temporary interruption. The same beds and drip feeds remain, with reduced watering as demand falls. No new thermal reservoir or player monitoring chores are added.

**Goals**
- Reduce heat and light losses -- `screened-growing-area`
- Cover the plants against cooling -- `covered-crops`

**Hotspots**
- `growing-room-service-rail` (center 399.00003px, 340.499984px)
  - icon: ![Entrance attachment tabs](assets/survival/items/keep-the-roots-alive-growing-room-service-rail.png)
- `screened-growing-area` (center 399.00003px, 340.499984px)
  - icon: ![Screened growing area](assets/survival/items/keep-the-roots-alive-screened-growing-area.png)
- `crop-canopy-supports` (center 390px, 373.0000608px)
  - icon: ![Crop beds needing covers](assets/live-feedback/garden/storm-cover-target.png)
- `covered-crops` (center 390px, 373.0000608px)
  - icon: ![Covered crops](assets/live-feedback/garden/storm-covered-crops.png)

**Items**
- `growing-room-service-rail` Entrance attachment tabs
  - icon: ![Entrance attachment tabs](assets/survival/items/keep-the-roots-alive-growing-room-service-rail.png)

  A row of tabs sewn into the fabric above the entrance.

- `screened-growing-area` Screened growing area
  - icon: ![Screened growing area](assets/survival/items/keep-the-roots-alive-screened-growing-area.png)

  Nice and cosy.

- `crop-canopy-supports` Crop beds needing covers
  - icon: ![Crop beds needing covers](assets/live-feedback/garden/storm-cover-target.png)

  The net is tied to the tabs above each bed. It can take the weight of a cloth cover.

- `covered-crops` Covered crops
  - icon: ![Covered crops](assets/live-feedback/garden/storm-covered-crops.png)

  The covers trap warm air around the plants. That slows heat loss while the heater runs on reserve power.

- `farm-thermal-screen` Farm thermal screen
  - icon: ![Farm thermal screen](assets/live-feedback/farm-thermal-screen.png)

- `fabric`

**Combinations**
- `reflective-insulation` [consume] + `fabric` [consume] -> `farm-thermal-screen`
- `farm-thermal-screen` [consume] @ `growing-room-service-rail` [transform] -> `screened-growing-area`
- `fabric` [consume] @ `crop-canopy-supports` [transform] -> `covered-crops`

## Sun on the floor

background: ![Sun on the floor](assets/survival/scenes/sun-on-the-floor.webp)

There’s a strip of sunlight on the floor of the hab. The array’s still giving me next to nothing.

> NOTE: Show only the original array left of the starter habitat door, with the scrubber right, matching Air. Its cables stay attached. Wiping this array restores the station supply so scheduled fuel batches can resume with the shared controller. There is no later industrial array or underground well.

> NOTE: Dust-covered solar panels is the storm-covered state of these same installed fields, introduced only here. It is a distinct receiving identity so the global cloth-cleaning rule cannot satisfy storm recovery before the storm. The ordinary Station solar array remains the earlier power installation; no second field is supplied by this state change.

**Goals**
- Wipe the panels and restore power -- `restored-power`

**Hotspots**
- `dust-covered-solar-panels` (rebuff bad drops) (center 161.999994px, 399.4999728px)
  - icon: ![Dust-covered solar panels](assets/survival/items/sun-on-the-floor-dust-covered-solar-panels.png)
- `restored-power` (rebuff bad drops) (center 161.999994px, 399.4999728px)
  - icon: ![restored power](assets/survival/items/sun-on-the-floor-restored-power.png)

**Items**

- `dust-covered-solar-panels` Dust-covered solar panels
  - icon: ![Dust-covered solar panels](assets/survival/items/sun-on-the-floor-dust-covered-solar-panels.png)

**Combinations**
- `fabric` [consume] @ `dust-covered-solar-panels` [transform] -> `restored-power`

## `lander-repair` The leg that stays

background: ![`lander-repair` The leg that stays](assets/live-feedback/lander-support-fit/lander-repair-scene.webp)

The stone’s still loose. The leg hasn’t moved since the landing.

> NOTE: The original stone remains an unloaded catch. Two qualified low broad ceramic stacks secure either side of the sound cross-member while the original legs remain stable; a central footer shares their firm bearing surface. These blocks do not act as lifting jacks. The shovel operation includes rolling the loose stone away, never lifting the vehicle with the shovel. Only the resulting clear gap accepts iron.

> NOTE: The final member is a short substantial square-section iron strut with a fitted saddle bearing under the original frame junction and a broad flat foot, visually comparable to the existing legs. Keep camera, ground texture/colour, ceramic registration, original feet and vehicle height unchanged. No ground bolts, giant framework or lift. Removal of both side stacks and the central ceramic footer is bundled after the permanent member is fitted. Its broad iron foot bears directly on firm ground; no temporary bricks remain in this or the next chapter. Material, buckling, bearing and procedural qualification are explicit future repair premises. This chapter-only receiver prevents premature repair construction on the crash board.

**Goals**
- Block the frame and lay its footing -- `ceramic-landing-footing`
- next: Roll the temporary stone clear -- `clear-support-gap`
- next: Fit the permanent iron support -- `level-launch-platform`

**Hotspots**
- `landing-footing-site` (rebuff bad drops) (center 479.500008px, 626.0000328px)
  - icon: ![landing-footing-site](assets/survival/items/the-leg-that-stays-landing-footing-site.png)
- `ceramic-landing-footing` (rebuff bad drops) (center 479.500008px, 626.0000328px)
  - icon: ![ceramic-landing-footing](assets/survival/items/the-leg-that-stays-ceramic-landing-footing.png)
- `clear-support-gap` (rebuff bad drops) (center 479.500008px, 626.0000328px)
  - icon: ![clear-support-gap](assets/survival/items/the-leg-that-stays-clear-support-gap.png)
- `level-launch-platform` (rebuff bad drops) (center 479.500008px, 626.0000328px)
  - icon: ![level-launch-platform](assets/live-feedback/lander-support-fit/lander-permanent-leg.png)

**Items**
- `landing-footing-site` Lower-frame support site
  - icon: ![Lower-frame support site](assets/survival/items/the-leg-that-stays-landing-footing-site.png)

  The original legs still carry the load. The cross-member above the stone is sound.

- `ceramic-landing-footing` Ceramic blocking and footing
  - icon: ![Ceramic blocking and footing](assets/survival/items/the-leg-that-stays-ceramic-landing-footing.png)

  One stack on each side of the stone. If the frame settles now, the blocks will take the load.

- `clear-support-gap` Clear support gap
  - icon: ![Clear support gap](assets/survival/items/the-leg-that-stays-clear-support-gap.png)

  The stone comes out with a push. There’s room now to fit the new leg.

- `level-launch-platform` Supported launch frame
  - icon: ![Supported launch frame](assets/live-feedback/lander-support-fit/lander-permanent-leg.png)

  The saddle fits snugly under the frame. I take out the last of the bricks and check the foot. It’s flat on solid ground.

- `ceramic-blocks`

- `shovel`

- `iron-stock`

**Combinations**
- `ceramic-blocks` [consume] @ `landing-footing-site` [transform] -> `ceramic-landing-footing`
- `shovel` [preserve] @ `ceramic-landing-footing` [transform] -> `clear-support-gap`
- `iron-stock` [consume] @ `clear-support-gap` [transform] -> `level-launch-platform`

## Fuel for the return

background: ![Fuel for the return](assets/live-feedback/lander-support-fit/lander-ports-scene.webp)

The lander can liquefy both gases on board. It takes a good many trips with the cylinders to fill the flight tanks.

> NOTE: These are the same locally made oxygen cylinders from water electrolysis and methane cylinders from the reaction plant, with unchanged labels, necks and service fittings. They contain ambient-temperature gases. The lander's already-equipped active tank conditioning accepts the gases and liquefies them inside its actual flight tanks; that integration is a declared future mission premise. Repeated production, deliveries and elapsed time fill the tanks using these same cylinders: two small bottles do not contain an entire ascent load.

> NOTE: Both transfer circuits work in either order and retain dedicated compatible fittings. No methane reactor, factory pads or extra array appears at the lander. The repaired lower support remains visible. Connecting each dedicated service hose is included in the tank delivery; the filled state shows it. The ports are marked O₂ and CH₄ before delivery. Departure preparation disconnects and stows the hoses before launch.

**Goals**
- Fill both separate ascent tanks
  - both: `methane-transferred`
  - and: `oxygen-transferred`

**Hotspots**
- `lander-methane-port` (rebuff bad drops) (center 602.000022px, 564.9999328px)
  - icon: ![lander-methane-port](assets/live-feedback/fuel/port-ch4.png)
- `methane-transferred` (center 602.000022px, 564.9999328px)
  - icon: ![methane-transferred](assets/live-feedback/fuel/transfer-ch4.png)
- `lander-oxygen-port` (rebuff bad drops) (center 185.00001px, 554.0000808px)
  - icon: ![lander-oxygen-port](assets/live-feedback/fuel/port-o2.png)
- `oxygen-transferred` (center 185.00001px, 554.0000808px)
  - icon: ![oxygen-transferred](assets/live-feedback/fuel/transfer-o2.png)

**Items**
- `lander-methane-port` Lander methane port
  - icon: ![Lander methane port](assets/live-feedback/fuel/port-ch4.png)

- `methane-transferred` Methane transferred
  - icon: ![Methane transferred](assets/live-feedback/fuel/transfer-ch4.png)

  The lander cools the methane until it condenses. Fuel tank full.

- `lander-oxygen-port` Lander oxygen port
  - icon: ![Lander oxygen port](assets/live-feedback/fuel/port-o2.png)

- `oxygen-transferred` Oxygen transferred
  - icon: ![Oxygen transferred](assets/live-feedback/fuel/transfer-o2.png)

  The oxygen goes through its own clean line. Oxidiser tank full.

- `methane-cylinder`

- `oxygen-cylinder`

**Combinations**
- `methane-cylinder` [consume] @ `lander-methane-port` [transform] -> `methane-transferred`
- `oxygen-cylinder` [consume] @ `lander-oxygen-port` [transform] -> `oxygen-transferred`

## Supper from the garden

background: ![The harvest](assets/survival/scenes/supper-from-the-garden.webp)

Mara says we’ve a few hours to wait for the rendezvous.

I think I’ll make supper.

> NOTE: Three independent harvest receivers occupy the same potato, soybean and lettuce beds. The sink remains visible scenery. One reusable lined basket gathers each crop in any order; each load is set aside on the clean counter before the next. Crop-result pictures illustrate collection with that same basket, not additional baskets. The later harvest identities are mature states of the established beds, not new plantings.

> NOTE: The clean-water item is the same cleaned galley pot used for water collection. Potatoes and soybeans may enter it in either order. Bean washing, soaking and draining, pot refills, and thorough cooking on the existing heater are bundled into those operations. Neither intermediate pot accepts lettuce: the cooked stew must exist first. Both original cores stay on existing laboratory cooling throughout; the microscope slides remain in the laboratory.

**Goals**
- (three goals are a lot but okay here because the basket can visit each of the three established crop beds independently)
- Harvest potatoes -- `harvested-potatoes`
- Harvest soybeans -- `soybeans-on-fabric`
- Harvest lettuce -- `supper-lettuce`
- next: Cook the beans and potatoes -- `potatoes-and-soybeans`
- next: Add fresh lettuce -- `stew-and-lettuce-supper`

**Hotspots**
- (three hotspots are a lot but okay here because each mature crop has its own established bed and the sink remains scenery)
- `harvest-potato-bed` (rebuff bad drops) (center 144.000012px, 505.4999584px)
  - icon: ![Potato bed ready to harvest](assets/live-feedback/garden/potato-harvest-target.png)
- `harvest-soybean-bed` (rebuff bad drops) (center 423.499986px, 457.999976px)
  - icon: ![Soybean bed ready to harvest](assets/live-feedback/garden/soybean-harvest-target.png)
- `harvest-lettuce-bed` (rebuff bad drops) (center 673.49997px, 581.9999496px)
  - icon: ![Lettuce bed ready to harvest](assets/live-feedback/garden/lettuce-harvest-target.png)

**Items**
- `harvest-potato-bed` Potato bed ready to harvest
  - icon: ![Potato bed ready to harvest](assets/live-feedback/garden/potato-harvest-target.png)

- `harvest-soybean-bed` Soybean bed ready to harvest
  - icon: ![Soybean bed ready to harvest](assets/live-feedback/garden/soybean-harvest-target.png)

- `harvest-lettuce-bed` Lettuce bed ready to harvest
  - icon: ![Lettuce bed ready to harvest](assets/live-feedback/garden/lettuce-harvest-target.png)

- `harvested-potatoes` Potato harvest
  - icon: ![Potato harvest](assets/survival/items/harvested-potatoes.png)

  I tip the granules out of the last fold in the cover. There’s another potato underneath.

- `soybeans-on-fabric` Soybean harvest
  - icon: ![Soybean harvest](assets/survival/items/soybeans-on-fabric.png)

- `supper-lettuce` Lettuce harvest
  - icon: ![Lettuce harvest](assets/survival/items/supper-lettuce.png)

  The plant I picked from first has grown a full head.

- `pot-of-potatoes` Potatoes in the pot
  - icon: ![Potatoes in the pot](assets/live-feedback/pot-potatoes.png)

- `pot-of-soybeans` Soybeans in the pot
  - icon: ![Soybeans in the pot](assets/live-feedback/pot-soybeans.png)

  I drain the soaked beans and put them on in fresh water.

- `potatoes-and-soybeans` Cooked potato and soybean stew
  - icon: ![Cooked potato and soybean stew](assets/live-feedback/pot-cooked-stew.png)

- `stew-and-lettuce-supper` Stew and lettuce supper
  - icon: ![Stew and lettuce supper](assets/live-feedback/pot-supper.png)

  The lettuce snaps between my teeth. The potatoes are soft.

  I send Mara the menu.

- `lined-harvest-basket`
- `clean-water`

**Combinations**
- `lined-harvest-basket` @ `harvest-potato-bed` -> `harvested-potatoes`
- `lined-harvest-basket` @ `harvest-soybean-bed` -> `soybeans-on-fabric`
- `lined-harvest-basket` @ `harvest-lettuce-bed` -> `supper-lettuce`
- `clean-water` [transform] + `harvested-potatoes` [consume] -> `pot-of-potatoes`
- `clean-water` [transform] + `soybeans-on-fabric` [consume] -> `pot-of-soybeans`
- `pot-of-potatoes` [transform] + `soybeans-on-fabric` [consume] -> `potatoes-and-soybeans`
- `pot-of-soybeans` [transform] + `harvested-potatoes` [consume] -> `potatoes-and-soybeans`
- `potatoes-and-soybeans` [transform] + `supper-lettuce` [consume] -> `stew-and-lettuce-supper`

## `specimen-stow` The things we take

background: ![The things we take](assets/live-feedback/compact-sample-rack/the-things-we-take.webp)

Flight has cleared me for rendezvous. I leave the slides in the lab.

> NOTE: Returning ice cores was part of the original mission. One compact cold rack has four close-spaced horizontal places in a two-by-two arrangement, with thin padding and simple restraints. The entire compartment is one receiving target: either original core may be installed first, then the other. Both remain visible in the upper places; the lower two remain empty because the mission ends early. All portable and fitted cores use a purely side-on horizontal profile without perspective or a visible circular end face. The laboratory slides and microscope stay behind. Each core stays in its thin sealed liner, with reused insulation for transfers between existing laboratory/rover cooling and the flight cold rack. The remote icon shows the ice exposed for identification in the cooled rack; removing and replacing its transfer wrap is bundled. Insulation only slows heat transfer; the established refrigeration keeps the samples cold. Fastening and connecting flight cooling are bundled in each drag. No new carrier-building step or examined-slice package is introduced.

**Goals**
- Secure both original cores on flight cooling -- `flight-sample-rack`[`stored-source-core`,`remote-ice-core`]

**Hotspots**
- `flight-sample-rack` (rebuff bad drops) (center 370.999999968px, 368.0000000456px)
  - icon: ![Four-sample return rack](assets/live-feedback/compact-sample-rack/sample-rack-target.png)

**Items**
- `flight-sample-rack` Four-sample return rack (compound)
  - icon: ![Four-sample return rack](assets/live-feedback/compact-sample-rack/sample-rack-target.png)
  - unnamed slot: accepts `stored-source-core`, icon: ![Local core secured](assets/live-feedback/compact-sample-rack/stowed-source-core.png)
  - unnamed slot: accepts `remote-ice-core`, icon: ![Remote core secured](assets/live-feedback/compact-sample-rack/stowed-remote-core.png)

  [`stored-source-core`,`remote-ice-core`] One from home, one from across the gully.

- `stored-source-core`
- `remote-ice-core`

## My hand on the switch

background: ![My hand on the switch](assets/survival/scenes/my-hand-on-the-switch.webp)

I take the pilot’s seat and close the hatch.

> NOTE: The removable arming plug is real physical flight hardware, kept separate during surface operations. Spacecraft arming plugs have actual precedent; this crew-accessible Mars-ascent enable socket is an explicit fictional adaptation, not a claim about an Apollo ignition key. The single combination is the complete deliberate launch operation: insert the plug, confirm arming, then press the existing START control. Insertion alone does not ignite the engine or power the entire cabin. Normal interlocks and ascent checks are bundled. Earlier goals establish repair, separate propellants and both original cores aboard. Only the dashboard is the receiving area; the windows are outside it. The completed appearance retains the physical plug protruding from its socket.

**Goals**
- Fit the arming plug and launch -- `ascent-underway`

**Hotspots**
- `flight-console` (rebuff bad drops) (center 315.999996px, 634.4999568px)
  - icon: ![Flight console](assets/survival/items/my-hand-on-the-switch-flight-console.png)
- `ascent-underway` (rebuff bad drops) (center 315.999996px, 634.4999568px)
  - icon: ![Ascent underway](assets/survival/items/my-hand-on-the-switch-ascent-underway.png)

**Items**
- `flight-console` Flight console
  - icon: ![Flight console](assets/survival/items/my-hand-on-the-switch-flight-console.png)

- `arming-plug` Arming plug
  - icon: ![Arming plug](assets/survival/items/arming-plug.png)

  The plug completes the launch circuit. Check for ARMED before pressing START.

- `ascent-underway` Ascent underway
  - icon: ![Ascent underway](assets/survival/items/my-hand-on-the-switch-ascent-underway.png)

  IGNITION. The engine pushes me back into the seat.

**Combinations**
- `arming-plug` [consume] @ `flight-console` [transform] -> `ascent-underway`

## The End

background: ![The End](assets/live-feedback/lander-support-fit/the-end.webp)

“Mara, I’m on my way. Got a little Martian with me.”

> NOTE: Show the ascent cabin roughly 30–60 metres above the surface, viewed from just above it toward the completed base or in a wide scene that includes both. Preserve the recognizable cabin, lower stage and new support, original array, cave and nearby ice. This is ascent above the base, not an orbital rendezvous or Earth arrival. The player has already made the launch command.
