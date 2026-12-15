# ![A grey 2CV](assets/icon.png) Citroën 2CV

background: ![The grey 2CV outside the factory gates](assets/cover.webp)

Build a classic 1952 Citroën, a car you can completely understand inside out.

## `flat-twin-engine` The flat-twin engine

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le moteur bicylindre à plat*

Levallois, just outside Paris, April 1952. The 2CV’s engine has two cylinders lying flat, one on each side of the crankshaft.

**Goals**
- Sealed piston -- `sealed-piston`
- next: Boxer twin -- `boxer-twin`
- Crank in its cradle -- `crank-in-crankcase`

**Items**

- `piston` Piston
  - icon: ![Piston](assets/items/01-a.webp)

  ---

  {Short skirt with a round eye and an empty groove near the crown.}

- `piston-ring` Ring
  - icon: ![Ring](assets/items/01-b.webp)

  ---

  {A narrow hoop seen on edge.}

- `crank-and-captive-rods` Crank and captive rods
  - icon: ![Crank and captive rods](assets/items/01-c.webp)

  ---

  {Two eyes on long rods meet opposite throws in the middle.}

- `crankcase-half` Crankcase half
  - icon: ![Crankcase half](assets/items/01-d.webp)

  ---

  {A dark round seat lies between two open sides.}

- `piston-pin` Pivot pin
  - icon: ![Pivot pin](assets/items/01-e.webp)

  ---

  {Short hollow steel cylinder.}

- `finned-barrel` Finned barrel
  - icon: ![Finned barrel](assets/items/01-f.webp)

  ---

  {Parallel fins around a straight open bore.}

- `sealed-piston` Sealed piston
  - icon: ![Sealed piston](assets/items/01-1.webp)

  ---

  {A bright ring fills the groove near the crown.}

- `crank-in-crankcase` Crank in its cradle
  - icon: ![Crank in its cradle](assets/items/01-2.webp)

  ---

  {Two rods reach out through the sides.}

- `crank-and-first-piston` Crank and first piston
  - icon: ![Crank and first piston](assets/items/01-3.webp)

  ---

  {The skirt cups one rod eye.}

- `pinned-piston` Piston assembly
  - icon: ![Piston assembly](assets/items/01-4.webp)

  Look at the other end of the connecting rod. It’s a closed ring. Citroën had to put the rod on while pressing the crankshaft together.

  ---

  {The end of the steel pin sits in the hole in the piston skirt.}

  **Piston assembly**

  ![Piston assembly](assets/items/01-4.webp)

  A steel pin lets the connecting rod tilt as the piston slides straight along its cylinder. Look at the other end of the rod. Its big eye is a closed ring, trapped on the crankshaft when Citroën pressed the shaft together in sections.

- `crank-and-both-pistons` Crank and both pistons
  - icon: ![Crank and both pistons](assets/items/01-5.webp)

  ---

  {The second skirt meets the other eye.}

- `both-pistons-pinned` Pinned pair
  - icon: ![Pinned pair](assets/items/01-6.webp)

  ---

  {Both pivot ends show.}

- `twin-with-one-barrel` Half-barrelled twin
  - icon: ![Half-barrelled twin](assets/items/01-7.webp)

  ---

  {Fins surround one piston. A bright pin end shows in the skirt of the other.}

- `boxer-twin` Boxer twin
  - icon: ![Boxer twin](assets/items/01-8.webp)
  - from chapter `valve-timing` icon: ![Boxer twin](assets/items/03-a.webp)

  ---

  {The pistons slide apart and together as the crank turns.}

  **Boxer twin**

  ![Boxer twin](assets/items/01-8.webp)

  The two pistons of this flat engine draw together and move apart like a boxer’s gloves. Each cylinder measures 62 mm across and each piston travels 62 mm. Between them they sweep about 375 cubic centimetres.

- `first-piston-in-barrel` First barrel fitted
  - icon: ![First barrel fitted](assets/items/01-9.webp)

  ---

  {Cooling fins surround one piston while the opposite rod is bare.}

- `second-piston-unpinned` Second piston exposed
  - icon: ![Second piston exposed](assets/items/01-j.webp)

  ---

  {One piston sits inside a finned barrel. The other has an empty hole in its skirt.}

**Combinations**
- `piston-ring` [consume] + `piston` [consume] -> `sealed-piston` (tutorial)
- `crank-and-captive-rods` [consume] + `crankcase-half` [consume] -> `crank-in-crankcase`
- `sealed-piston` [consume] + `crank-in-crankcase` [consume] -> `crank-and-first-piston`
- `piston-pin` [consume] + `crank-and-first-piston` [consume] -> `pinned-piston`
- `sealed-piston` [consume] + `pinned-piston` [consume] -> `crank-and-both-pistons`
- `piston-pin` [consume] + `crank-and-both-pistons` [consume] -> `both-pistons-pinned`
- `finned-barrel` [consume] + `both-pistons-pinned` [consume] -> `twin-with-one-barrel`
- `finned-barrel` [consume] + `twin-with-one-barrel` [consume] -> `boxer-twin`
- `finned-barrel` [consume] + `pinned-piston` [consume] -> `first-piston-in-barrel`
- `finned-barrel` [consume] + `crank-and-both-pistons` [consume] -> `second-piston-unpinned`
- `sealed-piston` [consume] + `first-piston-in-barrel` [consume] -> `second-piston-unpinned`
- `piston-pin` [consume] + `second-piston-unpinned` [consume] -> `twin-with-one-barrel`


## `cylinder-head-assembly` The cylinder head

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

Each cylinder head has one valve to let petrol and air in and another to let burnt gases out.

**Goals**
- Sprung head -- `sprung-head`
- next: Cylinder head -- `cylinder-head`
- Pivoted rocker -- `pivoted-rocker`

**Items**

- `head-casting` Head casting
  - icon: ![Head casting](assets/items/02-a.webp)

  ---

  {Two seats in a finned block.}

- `inlet-valve` Inlet valve
  - icon: ![Inlet valve](assets/items/02-b.webp)

  ---

  {Broad mushroom on a polished stem.}

- `exhaust-valve` Exhaust valve
  - icon: ![Exhaust valve](assets/items/02-c.webp)

  ---

  {Smaller mushroom on a slender stem.}

- `valve-spring` Valve spring
  - icon: ![Valve spring](assets/items/02-d.webp)

  ---

  {Close coil with a retaining cup.}

- `rocker-arm` Rocker
  - icon: ![Rocker](assets/items/02-e.webp)

  ---

  {Short double-ended arm.}

- `rocker-spindle` Rocker spindle
  - icon: ![Rocker spindle](assets/items/02-f.webp)

  ---

  {A short pin with a hole down the middle.}

- `pushrod-and-follower` Pushrod and follower
  - icon: ![Pushrod and follower](assets/items/02-g.webp)

  ---

  {Slender rod with a flat foot.}

- `rocker-cover` Rocker cover
  - icon: ![Rocker cover](assets/items/02-h.webp)

  ---

  {Shallow pressed lid with a sealing lip.}

- `head-without-exhaust-valve` Head without exhaust valve
  - icon: ![Head without exhaust valve](assets/items/02-1.webp)

  ---

  {Large seat occupied.}

- `head-with-bare-stems` Head with bare stems
  - icon: ![Head with bare stems](assets/items/02-2.webp)

  ---

  {Two stems project through the casting.}

- `sprung-head` Sprung head
  - icon: ![Sprung head](assets/items/02-3.webp)

  ---

  {Coils surround both stems.}

- `head-without-inlet-valve` Head without inlet valve
  - icon: ![Head without inlet valve](assets/items/02-4.webp)

  ---

  {Small seat occupied.}

- `pivoted-rocker` Pivoted rocker
  - icon: ![Pivoted rocker](assets/items/02-5.webp)

  ---

  {Round spindle through the fulcrum.}

- `head-with-rockers` Head with rockers
  - icon: ![Head with rockers](assets/items/02-6.webp)

  ---

  {Short arms touch the valve stems.}

- `head-with-pushrods` Head with pushrods
  - icon: ![Head with pushrods](assets/items/02-7.webp)

  ---

  {Each rocker spans the gap between a long pushrod and a valve spring.}

- `cylinder-head` Cylinder head
  - icon: ![Cylinder head](assets/items/02-8.webp)
  - from chapter `valve-timing` icon: ![Cylinder head](assets/items/03-f.webp)

  ---

  {A cut in the lid shows the rockers tipping and valves lifting.}

  **Cylinder head**

  ![Cylinder head](assets/items/02-8.webp)

  Two rockers sit under the cover of *la culasse*, the cylinder head. Each works like a seesaw. A rod from the camshaft lifts one end and the other presses a valve open. The spring shuts it again.

- `head-with-pushrods-only` Head with pushrods only
  - icon: ![Head with pushrods only](assets/items/02-9.webp)

  ---

  {Two rods rise beside the valve springs.}

**Combinations**
- `inlet-valve` [consume] + `head-casting` [consume] -> `head-without-exhaust-valve`
- `exhaust-valve` [consume] + `head-without-exhaust-valve` [consume] -> `head-with-bare-stems`
- `valve-spring` [consume] + `head-with-bare-stems` [consume] -> `sprung-head`
- `exhaust-valve` [consume] + `head-casting` [consume] -> `head-without-inlet-valve`
- `rocker-spindle` [consume] + `rocker-arm` [consume] -> `pivoted-rocker`
- `pivoted-rocker` [consume] + `sprung-head` [consume] -> `head-with-rockers`
- `pushrod-and-follower` [consume] + `head-with-rockers` [consume] -> `head-with-pushrods`
- `rocker-cover` [consume] + `head-with-pushrods` [consume] -> `cylinder-head`
- `inlet-valve` [consume] + `head-without-inlet-valve` [consume] -> `head-with-bare-stems`
- `pushrod-and-follower` [consume] + `sprung-head` [consume] -> `head-with-pushrods-only`
- `pivoted-rocker` [consume] + `head-with-pushrods-only` [consume] -> `head-with-pushrods`


## `valve-timing` Valve timing

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

Both pistons move in and out together. The timing of the valves decides which cylinder gets a fresh charge of petrol and air.

**Goals**
- Timing gears -- `open-timing-drive`
- next: Four-stroke twin -- `four-stroke-twin`
- Shimmed head -- `shimmed-head`

**Items**

- `crank-gear` Crank gear
  - icon: ![Crank gear](assets/items/03-b.webp)

  ---

  {A small toothed wheel with a red mark.}

- `camshaft` Camshaft
  - icon: ![Camshaft](assets/items/03-c.webp)

  ---

  {Rounded lobes spaced along the shaft.}

- `timing-wheel` Timing wheel
  - icon: ![Timing wheel](assets/items/03-d.webp)

  ---

  {Wheel twice the diameter of the small gear.}

- `second-crankcase-half` Case mate
  - icon: ![Case mate](assets/items/03-e.webp)

  ---

  {Two round bearing seats on a bolted casting.}

- `head-shim` Cylinder head shim
  - icon: ![Cylinder head shim](assets/items/03-g.webp)

  ---

  {Thin ring as wide as a barrel mouth.}

- `geared-twin` Geared twin
  - icon: ![Geared twin](assets/items/03-1.webp)

  ---

  {Small wheel centred on the crank.}

- `geared-camshaft` Geared camshaft
  - icon: ![Geared camshaft](assets/items/03-2.webp)

  The big gear has twice as many teeth as the small one. The crankshaft turns twice while the camshaft turns once.

  ---

  {Large wheel centred on the cam.}

- `open-timing-drive` Timing gears
  - icon: ![Timing gears](assets/items/03-3.webp)

  ---

  {Two marked gears turn in opposite directions.}

  **Timing gears**

  ![Timing gears](assets/items/03-3.webp)

  Watch the marks on the two gears. The small gear on the crankshaft turns twice while the larger one on the camshaft turns once. Each inlet valve opens just once in four strokes of its piston.

- `shimmed-head` Shimmed head
  - icon: ![Shimmed head](assets/items/03-4.webp)

  ---

  {A copper-coloured ring lies flat against the face of the head.}

- `enclosed-timing-drive` Enclosed timing drive
  - icon: ![Enclosed timing drive](assets/items/03-5.webp)

  ---

  {A bolted casing covers the timing wheels.}

- `one-headed-twin` One-headed twin
  - icon: ![One-headed twin](assets/items/03-6.webp)

  ---

  {One bank has a lid and two rods.}

- `four-stroke-twin` Four-stroke twin
  - icon: ![Four-stroke twin](assets/items/03-7.webp)
  - from chapter `engine-lubrication`: Twin without oil pump
  - from chapter `engine-lubrication` icon: ![Four-stroke twin](assets/items/04-i.webp)

  ---

  {Both heads sit at opposite ends of the barrels.}

**Combinations**
- `crank-gear` [consume] + `boxer-twin` [consume] -> `geared-twin`
- `camshaft` [consume] + `timing-wheel` [consume] -> `geared-camshaft`
- `geared-camshaft` [consume] + `geared-twin` [consume] -> `open-timing-drive`
- `head-shim` [consume] + `cylinder-head` [consume] -> `shimmed-head`
- `second-crankcase-half` [consume] + `open-timing-drive` [consume] -> `enclosed-timing-drive`
- `shimmed-head` [consume] + `enclosed-timing-drive` [consume] -> `one-headed-twin`
- `shimmed-head` [consume] + `one-headed-twin` [consume] -> `four-stroke-twin`

## `engine-lubrication` The engine oil pump

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La pompe à huile*

Two litres of oil serve the whole engine. The pump draws oil up from the sump and sends it to the bearings.

**Goals**
- Oil pump -- `pump-with-pickup`
- next: Oiled twin -- `oiled-twin`
- Relief valve -- `relief-valve`

**Items**

- `inner-pump-gear` Inner wheel
  - icon: ![Inner wheel](assets/items/04-a.webp)

  ---

  {Thirteen teeth round a small wheel.}

- `outer-pump-gear` Outer wheel
  - icon: ![Outer wheel](assets/items/04-b.webp)

  ---

  {Sixteen teeth face into a ring.}

- `oil-pump-body` Pump body
  - icon: ![Pump body](assets/items/04-c.webp)

  ---

  {Shallow round recess with two ports.}

- `oil-pickup` Mesh pickup
  - icon: ![Mesh pickup](assets/items/04-d.webp)

  ---

  {A curved tube widens into a flat mesh strainer at the bottom.}

- `relief-valve-housing` Relief housing
  - icon: ![Relief housing](assets/items/04-e.webp)

  ---

  {A narrow valve seat at the foot of a copper pipe.}

- `relief-valve-ball` Steel ball
  - icon: ![Steel ball](assets/items/04-f.webp)

  ---

  {Bright sphere.}

- `relief-spring` Relief spring
  - icon: ![Relief spring](assets/items/04-g.webp)

  ---

  {Short steel coil.}

- `oil-cooler` Oil cooler
  - icon: ![Oil cooler](assets/items/04-h.webp)

  ---

  {Upright bank of thin tubes with two feet.}

- `oil-pump-gears` Offset gears
  - icon: ![Offset gears](assets/items/04-1.webp)

  ---

  {The wheels touch on one side and leave a crescent on the other.}

- `open-oil-pump` Open oil pump
  - icon: ![Open oil pump](assets/items/04-2.webp)

  ---

  {An open passage runs from the left side of the gears to the outlet at the top.}

- `pump-with-pickup` Oil pump
  - icon: ![Oil pump](assets/items/04-3.webp)

  ---

  {The strainer sits in a pool of amber oil at the lower left. Oil rises through the curved pipe, travels up the left side between the turning wheels and comes out at the top right.}

  **Oil pump**

  ![Oil pump](assets/items/04-3.webp)

  Oil rises from the sump through the mesh at the bottom left. The camshaft turns the inner wheel, drawing oil into the widening gaps between the teeth. At the top right the teeth mesh again and squeeze oil out towards the bearings. In a running engine the pump stays full.

- `seated-ball` Seated ball
  - icon: ![Seated ball](assets/items/04-4.webp)

  ---

  {Sphere closes the small opening.}

- `relief-valve` Relief valve
  - icon: ![Relief valve](assets/items/04-5.webp)

  ---

  {Spring between ball and plug.}

- `pressure-pump` Pressure pump
  - icon: ![Pressure pump](assets/items/04-6.webp)

  ---

  {A pipe connects the outlet to the spring-loaded ball.}

- `twin-with-pump` Twin with pump
  - icon: ![Twin with pump](assets/items/04-7.webp)

  ---

  {The curved pickup pipe reaches down into the sump below the crank.}

- `oiled-twin` Oiled twin
  - icon: ![Oiled twin](assets/items/04-8.webp)
  - from chapter `dynamo-and-cooling`: Twin without fan
  - from chapter `dynamo-and-cooling` icon: ![Oiled twin](assets/items/05-i.webp)

  ---

  {The pump dips a curved pipe into the sump. Two pipes reach up to the cooler.}

- `pump-body-with-pickup` Pump body with pickup
  - icon: ![Pump body with pickup](assets/items/04-9.webp)

  ---

  {The curved pipe rises from the strainer to the empty pump housing.}

- `twin-with-oil-cooler` Twin with oil cooler
  - icon: ![Twin with oil cooler](assets/items/04-j.webp)

  ---

  {A bank of tubes spans the top of the engine.}

**Combinations**
- `inner-pump-gear` [consume] + `outer-pump-gear` [consume] -> `oil-pump-gears`
- `oil-pump-gears` [consume] + `oil-pump-body` [consume] -> `open-oil-pump`
- `oil-pickup` [consume] + `open-oil-pump` [consume] -> `pump-with-pickup`
- `relief-valve-ball` [consume] + `relief-valve-housing` [consume] -> `seated-ball`
- `relief-spring` [consume] + `seated-ball` [consume] -> `relief-valve`
- `relief-valve` [consume] + `pump-with-pickup` [consume] -> `pressure-pump`
- `pressure-pump` [consume] + `four-stroke-twin` [consume] -> `twin-with-pump`
- `oil-cooler` [consume] + `twin-with-pump` [consume] -> `oiled-twin`
- `oil-pickup` [consume] + `oil-pump-body` [consume] -> `pump-body-with-pickup`
- `oil-cooler` [consume] + `four-stroke-twin` [consume] -> `twin-with-oil-cooler`
- `oil-pump-gears` [consume] + `pump-body-with-pickup` [consume] -> `pump-with-pickup`
- `pressure-pump` [consume] + `twin-with-oil-cooler` [consume] -> `oiled-twin`


## `dynamo-and-cooling` The dynamo and cooling fan

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

Even in a traffic jam the engine needs a breeze. The crankshaft drives both the cooling fan and the dynamo.

**Goals**
- Six-volt dynamo -- `six-volt-dynamo`
- next: Air-cooled twin -- `air-cooled-twin`
- Cooling jacket -- `cooling-jacket`

**Items**

- `wound-field` Dynamo frame with coils
  - icon: ![Dynamo frame with coils](assets/items/05-a.webp)

  ---

  {Copper coils line the inside of the iron frame.}

- `fan-guard` Fan guard
  - icon: ![Fan guard](assets/items/05-b.webp)

  ---

  {Four arms cross a round wire mesh. The hole in the middle takes the starting handle.}

- `dynamo-armature` Armature
  - icon: ![Armature](assets/items/05-c.webp)

  ---

  {Iron core with copper bars and a segmented end.}

- `dynamo-brush-carrier` Brush carrier
  - icon: ![Brush carrier](assets/items/05-d.webp)

  ---

  {Dark blocks facing into a ring.}

- `fan-hub` Fan hub
  - icon: ![Fan hub](assets/items/05-e.webp)

  ---

  {Boss with a flange.}

- `eight-blade-fan` Eight-blade fan
  - icon: ![Eight-blade fan](assets/items/05-f.webp)

  ---

  {Eight swept blades around an open centre.}

- `air-collector` Air collector
  - icon: ![Air collector](assets/items/05-g.webp)

  ---

  {Round mouth widening into two broad shoulders.}

- `cylinder-shroud` Cylinder shroud
  - icon: ![Cylinder shroud](assets/items/05-h.webp)

  ---

  {A folded hood with ribs down one side.}

- `dynamo-without-brushes` Dynamo without brushes
  - icon: ![Dynamo without brushes](assets/items/05-2.webp)

  ---

  {Segmented nose shows in the middle.}

- `six-volt-dynamo` Six-volt dynamo
  - icon: ![Six-volt dynamo](assets/items/05-3.webp)

  ---

  {Dark blocks touch the copper segments.}

- `cooling-fan` Cooling fan
  - icon: ![Cooling fan](assets/items/05-4.webp)

  If the battery runs low, there’s still *la manivelle*. The starting handle goes through the middle of the fan guard to reach the crankshaft.

  ![A turn by hand](assets/turn.webp)

  ---

  {Boss fills the fan centre.}

  **Cooling fan**

  ![A turn by hand](assets/turn.webp)

  The fan and its hub turn with the engine. When the battery is too weak for the starter, *la manivelle*, the starting handle, can reach through the guard and turn the engine by the same hub.

- `cooling-jacket` Cooling jacket
  - icon: ![Cooling jacket](assets/items/05-5.webp)

  ---

  {Ducts turn out towards both sides.}

- `twin-with-dynamo` Twin with dynamo
  - icon: ![Twin with dynamo](assets/items/05-6.webp)

  ---

  {Copper and iron ring on the crank.}

- `shrouded-twin` Shrouded twin
  - icon: ![Shrouded twin](assets/items/05-7.webp)

  ---

  {Round intake frames the dynamo.}

- `twin-with-fan` Twin with fan
  - icon: ![Twin with fan](assets/items/05-1.webp)

  ---

  {Eight blades fill the round intake between the cylinders.}

- `air-cooled-twin` Air-cooled twin
  - icon: ![Air-cooled twin](assets/items/05-8.webp)
  - from chapter `inlet-and-exhaust` icon: ![Air-cooled twin](assets/items/08-h.webp)

  ---

  {The fan turns behind a fixed wire guard.}

  **Air-cooled twin**

  ![Air-cooled twin](assets/items/05-8.webp)

  Behind the wire guard the fan turns once for every turn of the crankshaft. There’s no fan belt to slip. Even at a standstill the fan blows air across the oil cooler and the fins of both cylinders.

**Combinations**
- `dynamo-armature` [consume] + `wound-field` [consume] -> `dynamo-without-brushes`
- `dynamo-brush-carrier` [consume] + `dynamo-without-brushes` [consume] -> `six-volt-dynamo`
- `fan-hub` [consume] + `eight-blade-fan` [consume] -> `cooling-fan`
- `cylinder-shroud` [consume] + `air-collector` [consume] -> `cooling-jacket`
- `six-volt-dynamo` [consume] + `oiled-twin` [consume] -> `twin-with-dynamo`
- `cooling-jacket` [consume] + `twin-with-dynamo` [consume] -> `shrouded-twin`
- `cooling-fan` [consume] + `shrouded-twin` [consume] -> `twin-with-fan`
- `fan-guard` [consume] + `twin-with-fan` [consume] -> `air-cooled-twin`

## `petrol-tank-and-pump` The petrol gauge

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La jauge à essence*

How much petrol is left? To read the gauge on a 1952 2CV, the driver has to get out.

**Goals**
- Tank with line -- `complete-piped-tank`
- next: Fuel supply -- `fuel-supply`
- Petrol pump -- `petrol-pump`

**Items**

- `petrol-tank` Tank
  - icon: ![Tank](assets/items/06-a.webp)

  ---

  {Two sockets in the top of a tank cut open to show the petrol level.}

- `filler-neck` Filler neck
  - icon: ![Filler neck](assets/items/06-b.webp)

  ---

  {Bent tube with a collar.}

- `petrol-dipstick` Petrol dipstick
  - icon: ![Petrol dipstick](assets/items/06-c.webp)

  ---

  {Long graduated strip.}

  **Petrol dipstick**

  ![Petrol dipstick](assets/items/06-c.webp)

  The wet mark on *la jauge à essence* shows how much petrol is left. The saloon’s dipstick lives in the filler neck. It’s nearly a metre long. The van driver kept a much shorter one in the tool kit.

- `petrol-pickup` Filtered pickup
  - icon: ![Filtered pickup](assets/items/06-d.webp)

  ---

  {Narrow tube with a mesh foot.}

- `petrol-pump-body` Pump body
  - icon: ![Pump body](assets/items/06-e.webp)

  ---

  {Chamber with two valve seats.}

- `check-valve` Check valve
  - icon: ![Check valve](assets/items/06-f.webp)

  ---

  {A flat disc against a circular seat.}

- `petrol-pump-diaphragm` Diaphragm
  - icon: ![Diaphragm](assets/items/06-g.webp)

  ---

  {A flexible red membrane with a stem in the middle.}

- `petrol-pump-lever` Pump lever
  - icon: ![Pump lever](assets/items/06-h.webp)

  ---

  {A short arm with a pivot.}

- `petrol-line` Petrol line
  - icon: ![Petrol line](assets/items/06-i.webp)

  ---

  {Long formed pipe with a short rubber end.}

- `tank-with-filler` Tank with filler
  - icon: ![Tank with filler](assets/items/06-1.webp)

  ---

  {Tube rises from the side.}

- `tank-with-gauge` Tank with gauge
  - icon: ![Tank with gauge](assets/items/06-2.webp)

  ---

  {Strip runs down the filler.}

- `tank-with-gauge-and-pickup` Tank with pickup
  - icon: ![Tank with pickup](assets/items/06-3.webp)

  ---

  {The marked dipstick and the mesh foot of the pickup both reach into the petrol.}

- `valved-pump` Valved pump
  - icon: ![Valved pump](assets/items/06-4.webp)

  ---

  {One disc sits above its seat and the other below.}

- `pump-with-diaphragm` Pump with diaphragm
  - icon: ![Pump with diaphragm](assets/items/06-5.webp)

  ---

  {A membrane spans the chamber.}

- `petrol-pump` Petrol pump
  - icon: ![Petrol pump](assets/items/06-6.webp)

  ---

  {The lever rocks, the red membrane flexes and the two discs lift off their seats in turn.}

  **Petrol pump**

  ![Petrol pump](assets/items/06-6.webp)

  The engine rocks a lever on the petrol pump. As the red diaphragm moves down, one valve opens to let petrol in from the tank. On the way up, that valve shuts and the other opens to let petrol out to the carburettor.

- `complete-piped-tank` Tank with line
  - icon: ![Tank with line](assets/items/06-7.webp)

  Under the petrol cap is a long stick. Pull it out and the wet mark tells you how much petrol is left.

  ---

  {The dipstick hangs from the red cap. A copper pipe leads away from the pickup beside it.}

- `fuel-supply` Fuel supply
  - icon: ![Fuel supply](assets/items/06-8.webp)
  - from chapter `inlet-and-exhaust`: Petrol pump and line
  - from chapter `inlet-and-exhaust` icon: ![Petrol pump and line](assets/items/08-i.webp)

  ---

  {The pipe joins the inlet on the side of the pump.}

- `tank-with-pickup-only` Tank with open filler socket
  - icon: ![Tank with open filler socket](assets/items/06-9.webp)

  ---

  {Pickup drops into the top.}

- `tank-without-gauge` Tank without gauge
  - icon: ![Tank without gauge](assets/items/06-x.webp)

  ---

  {Tall neck and pickup share the tank.}

- `tank-with-pickup-and-line` Tank with pickup and line
  - icon: ![Tank with pickup and line](assets/items/06-j.webp)

  ---

  {A pipe leaves the tank beside an empty filler socket.}

- `piped-tank-without-gauge` Piped tank without gauge
  - icon: ![Piped tank without gauge](assets/items/06-k.webp)

  ---

  {A filler neck and a long outlet pipe sit on the tank.}

**Combinations**
- `filler-neck` [consume] + `petrol-tank` [consume] -> `tank-with-filler`
- `petrol-dipstick` [consume] + `tank-with-filler` [consume] -> `tank-with-gauge`
- `petrol-pickup` [consume] + `tank-with-gauge` [consume] -> `tank-with-gauge-and-pickup`
- `check-valve` [consume] + `petrol-pump-body` [consume] -> `valved-pump`
- `petrol-pump-diaphragm` [consume] + `valved-pump` [consume] -> `pump-with-diaphragm`
- `petrol-pump-lever` [consume] + `pump-with-diaphragm` [consume] -> `petrol-pump`
- `petrol-line` [consume] + `tank-with-gauge-and-pickup` [consume] -> `complete-piped-tank`
- `petrol-pump` [consume] + `complete-piped-tank` [consume] -> `fuel-supply`
- `petrol-pickup` [consume] + `petrol-tank` [consume] -> `tank-with-pickup-only`
- `filler-neck` [consume] + `tank-with-pickup-only` [consume] -> `tank-without-gauge`
- `petrol-dipstick` [consume] + `tank-without-gauge` [consume] -> `tank-with-gauge-and-pickup`
- `petrol-line` [consume] + `tank-with-pickup-only` [consume] -> `tank-with-pickup-and-line`
- `petrol-line` [consume] + `tank-without-gauge` [consume] -> `piped-tank-without-gauge`
- `filler-neck` [consume] + `tank-with-pickup-and-line` [consume] -> `piped-tank-without-gauge`
- `petrol-dipstick` [consume] + `piped-tank-without-gauge` [consume] -> `complete-piped-tank`

- `petrol-pickup` [consume] + `tank-with-filler` [consume] -> `tank-without-gauge`

## `carburettor` The Solex carburettor

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le carburateur Solex*

One carburettor mixes petrol and air for both cylinders. A float keeps the petrol at just the right level.

**Goals**
- Float chamber -- `float-chamber`
- next: Solex carburettor -- `solex-carburettor`
- Throttle -- `throttle`

**Items**

- `float-bowl` Float bowl
  - icon: ![Float bowl](assets/items/07-a.webp)

  ---

  {An open section through a deep cup.}

- `carburettor-float` Float
  - icon: ![Float](assets/items/07-b.webp)

  ---

  {Rounded brass pontoon.}

- `inlet-needle-and-lid` Inlet needle and lid
  - icon: ![Inlet needle and lid](assets/items/07-c.webp)

  ---

  {A narrow pin below the lid and a brass socket on top.}

- `air-throat` Air throat
  - icon: ![Air throat](assets/items/07-d.webp)

  ---

  {Vertical passage with a wide middle.}

- `venturi-tube` Venturi tube
  - icon: ![Venturi tube](assets/items/07-e.webp)

  ---

  {Tube pinched at the waist.}

- `jet-and-nozzle` Carburettor jet
  - icon: ![Carburettor jet](assets/items/07-f.webp)

  ---

  {A brass jet feeds a narrow copper nozzle.}

  **Carburettor jet**

  ![Carburettor jet](assets/items/07-f.webp)

  The jet, *le gicleur*, measures out petrol for the nozzle in the carburettor. Even a small change in the hole affects the mixture. Citroën’s handbook warned drivers against clearing a blocked jet with a needle or wire.

- `throttle-spindle` Throttle spindle
  - icon: ![Throttle spindle](assets/items/07-g.webp)

  ---

  {Rod with a slot.}

- `throttle-butterfly` Butterfly
  - icon: ![Butterfly](assets/items/07-h.webp)

  ---

  {Thin round plate.}

- `fuel-delivery-pipe` Delivery pipe
  - icon: ![Delivery pipe](assets/items/07-i.webp)

  ---

  {A short copper pipe with a bend at the top.}

- `bowl-with-float` Bowl with float
  - icon: ![Bowl with float](assets/items/07-1.webp)

  ---

  {Brass pontoon in the cup.}

- `float-chamber` Float chamber
  - icon: ![Float chamber](assets/items/07-2.webp)

  ---

  {The brass float rises and falls with the petrol. Its arm lifts the needle under the lid.}

  **Float chamber**

  ![Float chamber](assets/items/07-2.webp)

  Inside the Solex carburettor a brass float rides on the petrol. As the bowl fills, the float lifts a needle that shuts off the supply. As the engine uses petrol, the float drops and the needle lets more in.

- `narrow-throat` Narrow throat
  - icon: ![Narrow throat](assets/items/07-3.webp)

  ---

  {Passage pinches in the middle.}

- `throat-with-fuel-nozzle` Throat with fuel nozzle
  - icon: ![Throat with fuel nozzle](assets/items/07-4.webp)

  ---

  {The nozzle projects into the narrowest part of the tube.}

- `throat-with-spindle` Throat with spindle
  - icon: ![Throat with spindle](assets/items/07-5.webp)

  ---

  {A spindle runs through both walls below the nozzle.}

- `throttle` Throttle
  - icon: ![Throttle](assets/items/07-6.webp)

  ---

  {The nozzle pokes into the narrow throat above the round disc on its spindle.}

- `carburettor-with-open-inlet` Carburettor with open inlet
  - icon: ![Carburettor with open inlet](assets/items/07-7.webp)

  ---

  {Bowl joins the passage at nozzle height.}

- `solex-carburettor` Solex carburettor
  - icon: ![Solex carburettor](assets/items/07-8.webp)
  - from chapter `inlet-and-exhaust` icon: ![Solex carburettor](assets/items/08-a.webp)

  ---

  {A bent pipe enters the lid above the moving float. Beside the bowl, the round plate tips below the nozzle.}

  **Solex carburettor**

  ![Solex carburettor](assets/items/07-8.webp)

  One Solex 22 ZACI feeds both cylinders of the 1952 2CV. Air speeds up through its narrow throat, where the lower pressure draws in petrol. The float keeps the fuel level steady and the butterfly controls how much mixture reaches the engine.

- `throat-with-venturi-and-spindle` Throat with venturi and spindle
  - icon: ![Throat with venturi and spindle](assets/items/07-j.webp)

  ---

  {The narrow brass tube sits above the spindle.}

- `throttle-without-jet` Throttle without jet
  - icon: ![Throttle without jet](assets/items/07-k.webp)

  ---

  {A brass disc on its spindle below the narrow throat. The nozzle opening is empty.}

- `float-chamber-with-pipe` Float chamber with pipe
  - icon: ![Float chamber with pipe](assets/items/07-m.webp)

  ---

  {A curved pipe leaves the lid above the float.}

**Combinations**
- `carburettor-float` [consume] + `float-bowl` [consume] -> `bowl-with-float`
- `inlet-needle-and-lid` [consume] + `bowl-with-float` [consume] -> `float-chamber`
- `venturi-tube` [consume] + `air-throat` [consume] -> `narrow-throat`
- `jet-and-nozzle` [consume] + `narrow-throat` [consume] -> `throat-with-fuel-nozzle`
- `throttle-spindle` [consume] + `throat-with-fuel-nozzle` [consume] -> `throat-with-spindle`
- `throttle-butterfly` [consume] + `throat-with-spindle` [consume] -> `throttle`
- `float-chamber` [consume] + `throttle` [consume] -> `carburettor-with-open-inlet`
- `fuel-delivery-pipe` [consume] + `carburettor-with-open-inlet` [consume] -> `solex-carburettor`
- `throttle-spindle` [consume] + `narrow-throat` [consume] -> `throat-with-venturi-and-spindle`
- `jet-and-nozzle` [consume] + `throat-with-venturi-and-spindle` [consume] -> `throat-with-spindle`
- `throttle-butterfly` [consume] + `throat-with-venturi-and-spindle` [consume] -> `throttle-without-jet`
- `jet-and-nozzle` [consume] + `throttle-without-jet` [consume] -> `throttle`
- `fuel-delivery-pipe` [consume] + `float-chamber` [consume] -> `float-chamber-with-pipe`
- `float-chamber-with-pipe` [consume] + `throttle` [consume] -> `solex-carburettor`


## `inlet-and-exhaust` The inlet and exhaust pipes

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

The inlet and exhaust pipes share a manifold. Heat from the exhaust helps the incoming petrol evaporate.

**Goals**
- Filtered intake -- `filtered-intake`
- next: Carburetted twin -- `breathing-twin`
- Exhaust -- `exhaust`

**Items**

- `manifold` Manifold
  - icon: ![Manifold](assets/items/08-b.webp)

  ---

  {Paired pipes meet a flat flange in the middle. One pipe has a side outlet.}

  **Manifold**

  ![Manifold](assets/items/08-b.webp)

  The carburettor sits over the round opening in the middle. From here, one pipe carries petrol and air to both cylinders. The other carries hot exhaust gases away.

  Just below the carburettor, heat from the exhaust passes through the metal and helps the petrol evaporate. The two streams stay separate.

- `carburettor-spacer` Carburettor spacer
  - icon: ![Carburettor spacer](assets/items/08-c.webp)

  ---

  {A dark, flat ring.}

- `air-cleaner` Air cleaner
  - icon: ![Air cleaner](assets/items/08-d.webp)

  ---

  {Round can with an elbow.}

- `exhaust-pipe` Exhaust pipe
  - icon: ![Exhaust pipe](assets/items/08-e.webp)

  ---

  {Bent pipe with an open collar and a cylindrical expansion chamber.}

- `silencer` Silencer
  - icon: ![Silencer](assets/items/08-f.webp)

  ---

  {A long can with a side socket and two straps.}

- `tailpipe` Tailpipe
  - icon: ![Tailpipe](assets/items/08-g.webp)

  ---

  {Slender pipe with a turned end.}

- `insulated-manifold` Insulated manifold
  - icon: ![Insulated manifold](assets/items/08-1.webp)

  ---

  {Block sits on the top flange.}

- `manifold-with-carburettor` Manifold with carburettor
  - icon: ![Manifold with carburettor](assets/items/08-2.webp)

  ---

  {Carburettor over the fork.}

- `filtered-intake` Filtered intake
  - icon: ![Filtered intake](assets/items/08-3.webp)

  ---

  {The round air cleaner caps the throat.}

- `silencer-with-inlet` Silencer with inlet
  - icon: ![Silencer with inlet](assets/items/08-4.webp)

  ---

  {The pipe from the expansion chamber enters the side socket.}

- `exhaust` Exhaust
  - icon: ![Exhaust](assets/items/08-5.webp)

  ---

  {A long inlet pipe rises at one end of the silencer. A short tailpipe bends away at the other.}

- `twin-with-inlet` Twin with inlet
  - icon: ![Twin with inlet](assets/items/08-6.webp)

  ---

  {Both pairs of pipes meet the tops of the heads.}

- `fuelled-twin` Fuelled twin
  - icon: ![Fuelled twin](assets/items/08-7.webp)

  ---

  {A short fuel line reaches the bowl.}

- `breathing-twin` Carburetted twin
  - icon: ![Carburetted twin](assets/items/08-8.webp)
  - from chapter `ignition` icon: ![Carburetted twin](assets/items/09-i.webp)

  ---

  {A thin copper pipe reaches the carburettor under the air cleaner. A thicker pipe drops to the exhaust chambers below the engine.}

- `silencer-with-outlet` Silencer with outlet
  - icon: ![Silencer with outlet](assets/items/08-9.webp)

  ---

  {The tailpipe bends away from the end of the silencer.}

- `twin-with-exhaust` Twin with exhaust
  - icon: ![Twin with exhaust](assets/items/08-j.webp)

  ---

  {The exhaust runs below the engine and the air cleaner sits above it.}

- `solex-with-cleaner` Solex with cleaner
  - icon: ![Solex with cleaner](assets/items/08-k.webp)

  ---

  {A round can caps the throat above the float chamber. The mounting foot is still bare.}

**Combinations**
- `carburettor-spacer` [consume] + `manifold` [consume] -> `insulated-manifold`
- `solex-carburettor` [consume] + `insulated-manifold` [consume] -> `manifold-with-carburettor`
- `air-cleaner` [consume] + `manifold-with-carburettor` [consume] -> `filtered-intake`
- `exhaust-pipe` [consume] + `silencer` [consume] -> `silencer-with-inlet`
- `tailpipe` [consume] + `silencer-with-inlet` [consume] -> `exhaust`
- `filtered-intake` [consume] + `air-cooled-twin` [consume] -> `twin-with-inlet`
- `fuel-supply` [consume] + `twin-with-inlet` [consume] -> `fuelled-twin`
- `exhaust` [consume] + `fuelled-twin` [consume] -> `breathing-twin`
- `tailpipe` [consume] + `silencer` [consume] -> `silencer-with-outlet`
- `exhaust-pipe` [consume] + `silencer-with-outlet` [consume] -> `exhaust`
- `exhaust` [consume] + `twin-with-inlet` [consume] -> `twin-with-exhaust`
- `fuel-supply` [consume] + `twin-with-exhaust` [consume] -> `breathing-twin`

- `air-cleaner` [consume] + `solex-carburettor` [consume] -> `solex-with-cleaner`
- `solex-with-cleaner` [consume] + `insulated-manifold` [consume] -> `filtered-intake`

## `ignition` The ignition coil

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Les bougies*

The battery supplies six volts. Each spark plug needs several thousand, which is where the ignition coil comes in.

**Goals**
- Double-ended coil -- `double-ended-coil`
- next: 375 cc engine -- `firing-twin`
- Ignition switchgear -- `ignition-switchgear`

**Items**

- `ignition-coil-core` Iron core
  - icon: ![Iron core](assets/items/09-a.webp)

  ---

  {Bundle of dark iron strips.}

- `secondary-winding` Fine winding
  - icon: ![Fine winding](assets/items/09-b.webp)

  ---

  {Many fine turns of copper.}

- `primary-winding` Primary winding
  - icon: ![Primary winding](assets/items/09-c.webp)

  ---

  {Fewer turns of thick wire.}

- `coil-case` Coil case
  - icon: ![Coil case](assets/items/09-d.webp)

  ---

  {Triangular metal case with a terminal at each end.}

- `points-box` Points box
  - icon: ![Points box](assets/items/09-e.webp)

  ---

  {Small housing with a cam and a fixed contact.}

- `moving-point` Moving point
  - icon: ![Moving point](assets/items/09-f.webp)

  ---

  {Spring arm with a contact button.}

- `condenser` Condenser
  - icon: ![Condenser](assets/items/09-g.webp)

  ---

  {Small metal can on a wire.}

- `plug-lead` Plug lead
  - icon: ![Plug lead](assets/items/09-h.webp)

  ---

  {Insulated lead ending in a ceramic plug.}

- `wound-core` Wound core
  - icon: ![Wound core](assets/items/09-1.webp)

  ---

  {Fine wire surrounds the iron.}

- `coupled-windings` Coupled windings
  - icon: ![Coupled windings](assets/items/09-2.webp)

  ---

  {Thicker turns surround the first winding.}

- `double-ended-coil` Double-ended coil
  - icon: ![Double-ended coil](assets/items/09-3.webp)

  ---

  {Cut case shows nested windings.}

- `contact-breaker` Contact breaker
  - icon: ![Contact breaker](assets/items/09-4.webp)

  ---

  {Two contact tips meet.}

- `ignition-switchgear` Ignition switchgear
  - icon: ![Ignition switchgear](assets/items/09-5.webp)

  ---

  {The moving arm meets the fixed contact beside the little metal can.}

- `switched-coil` Switched coil
  - icon: ![Switched coil](assets/items/09-6.webp)

  ---

  {Thin wire links box and coil.}

- `twin-ignition` Twin ignition
  - icon: ![Twin ignition](assets/items/09-7.webp)

  Both plugs spark at once. One lights a fresh mixture of petrol and air. The other sparks harmlessly in the burnt gases.

  ---

  {The points box sits below the coil. A thick lead runs from each end of the coil to a plug.}

- `firing-twin` 375 cc engine
  - icon: ![375 cc engine](assets/items/09-8.webp)
  - from chapter `clutch-assembly` icon: ![375 cc engine](assets/items/10-i.webp)

  ---

  {The contacts open below the fan and both plugs flash at once.}

  **375 cc engine**

  ![375 cc engine](assets/items/09-8.webp)

  The points behind the fan trigger two sparks together on every turn of the crankshaft. The cylinders take turns delivering power. With both plugs firing together, the engine needs no distributor to choose between them.

- `points-box-with-condenser` Points box with condenser
  - icon: ![Points box with condenser](assets/items/09-9.webp)

  ---

  {Can at one side of the cam.}

- `coil-with-leads` Coil with leads
  - icon: ![Coil with leads](assets/items/09-j.webp)

  ---

  {Two cables run from the ends of the coil to the plugs.}

**Combinations**
- `secondary-winding` [consume] + `ignition-coil-core` [consume] -> `wound-core`
- `primary-winding` [consume] + `wound-core` [consume] -> `coupled-windings`
- `coil-case` [consume] + `coupled-windings` [consume] -> `double-ended-coil`
- `moving-point` [consume] + `points-box` [consume] -> `contact-breaker`
- `condenser` [consume] + `contact-breaker` [consume] -> `ignition-switchgear`
- `ignition-switchgear` [consume] + `double-ended-coil` [consume] -> `switched-coil`
- `plug-lead` [consume] + `switched-coil` [consume] -> `twin-ignition`
- `twin-ignition` [consume] + `breathing-twin` [consume] -> `firing-twin`
- `condenser` [consume] + `points-box` [consume] -> `points-box-with-condenser`
- `moving-point` [consume] + `points-box-with-condenser` [consume] -> `ignition-switchgear`
- `plug-lead` [consume] + `double-ended-coil` [consume] -> `coil-with-leads`
- `ignition-switchgear` [consume] + `coil-with-leads` [consume] -> `twin-ignition`


## `clutch-assembly` The clutch

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

At a red light the driver can stay in gear with the engine running. Pressing the clutch pedal disconnects the engine from the gearbox.

**Goals**
- Lined disc -- `lined-disc`
- next: Twin with clutch -- `twin-with-clutch`
- Clamping unit -- `clamping-unit`

**Items**

- `flywheel` Flywheel
  - icon: ![Flywheel](assets/items/10-a.webp)

  ---

  {Heavy disc with a turned outer step.}

- `starter-ring` Starter ring
  - icon: ![Starter ring](assets/items/10-b.webp)

  ---

  {Fine teeth round a thin hoop.}

- `driven-plate` Driven plate
  - icon: ![Driven plate](assets/items/10-c.webp)

  ---

  {Flat web with a splined centre.}

- `friction-lining` Friction lining
  - icon: ![Friction lining](assets/items/10-d.webp)

  ---

  {Wide brown annulus.}

- `clutch-cover` Clutch cover
  - icon: ![Clutch cover](assets/items/10-e.webp)

  ---

  {An open cover with six spring seats.}

- `clutch-spring` Coil spring
  - icon: ![Coil spring](assets/items/10-f.webp)

  ---

  {Short thick coil.}

- `pressure-plate` Pressure plate
  - icon: ![Pressure plate](assets/items/10-g.webp)

  ---

  {Thick smooth ring.}

- `release-finger` Release finger
  - icon: ![Release finger](assets/items/10-h.webp)

  ---

  {A short lever with a pin at one end.}

- `toothed-flywheel` Toothed flywheel
  - icon: ![Toothed flywheel](assets/items/10-1.webp)

  ---

  {A fringe of teeth surrounds the weight.}

- `lined-disc` Lined disc
  - icon: ![Lined disc](assets/items/10-2.webp)

  ---

  {Brown facing leaves the central splines clear.}

- `sprung-cover` Sprung cover
  - icon: ![Sprung cover](assets/items/10-3.webp)

  ---

  {Coils stand in the pockets.}

- `loaded-cover` Loaded cover
  - icon: ![Loaded cover](assets/items/10-4.webp)

  ---

  {Pressure ring bears against six coils.}

- `clamping-unit` Clamping unit
  - icon: ![Clamping unit](assets/items/10-5.webp)

  ---

  {Three fingers point inwards.}

- `flywheel-and-disc` Flywheel and disc
  - icon: ![Flywheel and disc](assets/items/10-6.webp)

  ---

  {Lining against the flywheel.}

- `clutch` Clutch
  - icon: ![Clutch](assets/items/10-7.webp)

  ---

  {The centre ring presses on the three fingers. The pressure plate moves back against the springs.}

  **Clutch**

  ![Clutch](assets/items/10-7.webp)

  With the pedal up, springs clamp the lined disc against the flywheel. Pressing the pedal pushes a graphite ring against three levers, lifting the pressure plate. The disc and gearbox shaft can then stop while the engine keeps running.

- `twin-with-clutch` Assembled twin
  - icon: ![Twin with clutch](assets/items/10-8.webp)
  - from chapter `engine-and-controls` icon: ![Twin with clutch](assets/items/25-e.webp)

  ---

  {The toothed flywheel slides onto the crankshaft flange, followed by the lined disc and the spring cover.}

  **Assembled twin**

  ![The three stages of fitting the clutch to the flat twin](assets/items/10-8.webp)

  The flywheel bolts to the end of the crankshaft. The mechanic centres the lined disc on the flywheel and bolts the spring cover over it.

  The flywheel and cover now turn together. The splined hole in the middle of the disc is waiting for the gearbox shaft.

**Combinations**
- `starter-ring` [consume] + `flywheel` [consume] -> `toothed-flywheel`
- `friction-lining` [consume] + `driven-plate` [consume] -> `lined-disc`
- `clutch-spring` [consume] + `clutch-cover` [consume] -> `sprung-cover`
- `pressure-plate` [consume] + `sprung-cover` [consume] -> `loaded-cover`
- `release-finger` [consume] + `loaded-cover` [consume] -> `clamping-unit`
- `lined-disc` [consume] + `toothed-flywheel` [consume] -> `flywheel-and-disc`
- `clamping-unit` [consume] + `flywheel-and-disc` [consume] -> `clutch`
- `clutch` [consume] + `firing-twin` [consume] -> `twin-with-clutch`

## `gearbox` Inside the gearbox

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La boîte de vitesses*

Power enters the gearbox on the top shaft. It leaves through the eight teeth at the end of the lower shaft.

**Goals**
- Shaft with hub -- `shaft-with-hub`
- next: Gear train -- `gearbox-internals`
- Output shaft with bearing -- `supported-gear-train`

**Items**

- `input-shaft` Input shaft
  - icon: ![Input shaft](assets/items/11-a.webp)

  ---

  {Four white marks on the splined end of a long shaft.}

- `free-gear` Free gear
  - icon: ![Free gear](assets/items/11-b.webp)

  ---

  {Toothed wheel with a smooth bore.}

- `splined-hub` Splined hub
  - icon: ![Splined hub](assets/items/11-c.webp)

  ---

  {Short boss with straight ridges.}

- `sliding-sleeve` Sliding sleeve
  - icon: ![Sliding sleeve](assets/items/11-d.webp)

  ---

  {Wide ring with an outside groove.}

- `intermediate-train` Output shaft and gears
  - icon: ![Output shaft and gears](assets/items/11-e.webp)

  ---

  {Three steel gears behind a small pinion with a red ring.}

- `intermediate-train-bearing` Bearing
  - icon: ![Bearing](assets/items/11-f.webp)

  ---

  {Steel races around a row of balls.}

- `reverse-idler` Reverse idler
  - icon: ![Reverse idler](assets/items/11-g.webp)

  ---

  {Small toothed wheel on a pin.}

- `gearbox-case` Gearbox case
  - icon: ![Gearbox case](assets/items/11-h.webp)

  ---

  {Cut-open housing with parallel seats.}

- `cone-ring` Cone ring
  - icon: ![Cone ring](assets/items/11-i.webp)

  ---

  {Tapered brass ring.}

- `shaft-with-free-gear` Shaft with free gear
  - icon: ![Shaft with free gear](assets/items/11-1.webp)

  ---

  {An annular gap separates gear and shaft.}

- `shaft-with-cone` Shaft with cone
  - icon: ![Shaft with cone](assets/items/11-2.webp)

  ---

  {Taper against the gear.}

- `shaft-with-hub` Shaft with hub
  - icon: ![Shaft with hub](assets/items/11-3.webp)

  ---

  {Splines beside the taper.}

- `selectable-gear` Selectable gear
  - icon: ![Selectable gear](assets/items/11-4.webp)

  ---

  {Grooved sleeve over the hub.}

- `supported-gear-train` Output shaft with bearing
  - icon: ![Output shaft with bearing](assets/items/11-5.webp)

  ---

  {The bearing sits just behind the pinion.}

- `case-with-lower-train` Case with output shaft
  - icon: ![Case with output shaft](assets/items/11-6.webp)

  ---

  {Stepped gears low in the case.}

- `gearbox-with-lower-train-and-idler` Case with reverse
  - icon: ![Case with reverse](assets/items/11-7.webp)

  ---

  {A small orange gear sits beside the lower row of steel gears.}

- `gearbox-internals` Gear train
  - icon: ![Gear train](assets/items/11-8.webp)
  - from chapter `gear-selection` icon: ![Gear train](assets/items/12-i.webp)

  ---

  {The splined shaft and the pinion with the red ring below it turn in opposite directions.}

  **Gear train**

  ![Gear train](assets/items/11-8.webp)

  The clutch drives the upper shaft. Follow the meshing teeth down to the lower shaft, which turns the other way. The drive leaves through the eight teeth at its end, marked here with a red ring. The small gear at the side comes into play only in reverse.

- `case-with-forward-gears` Case with forward gears
  - icon: ![Case with forward gears](assets/items/11-9.webp)

  ---

  {An empty side seat beside the two rows.}

- `gearbox-with-idler-only` Case with idler
  - icon: ![Case with idler](assets/items/11-j.webp)

  ---

  {A small reverse gear inside the otherwise empty case.}

**Combinations**
- `free-gear` [consume] + `input-shaft` [consume] -> `shaft-with-free-gear`
- `cone-ring` [consume] + `shaft-with-free-gear` [consume] -> `shaft-with-cone`
- `splined-hub` [consume] + `shaft-with-cone` [consume] -> `shaft-with-hub`
- `sliding-sleeve` [consume] + `shaft-with-hub` [consume] -> `selectable-gear`
- `intermediate-train-bearing` [consume] + `intermediate-train` [consume] -> `supported-gear-train`
- `supported-gear-train` [consume] + `gearbox-case` [consume] -> `case-with-lower-train`
- `reverse-idler` [consume] + `case-with-lower-train` [consume] -> `gearbox-with-lower-train-and-idler`
- `selectable-gear` [consume] + `gearbox-with-lower-train-and-idler` [consume] -> `gearbox-internals`
- `selectable-gear` [consume] + `case-with-lower-train` [consume] -> `case-with-forward-gears`
- `reverse-idler` [consume] + `case-with-forward-gears` [consume] -> `gearbox-internals`
- `reverse-idler` [consume] + `gearbox-case` [consume] -> `gearbox-with-idler-only`
- `supported-gear-train` [consume] + `gearbox-with-idler-only` [consume] -> `gearbox-with-lower-train-and-idler`


## `gear-selection` The gear lever

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le levier de vitesses*

The gear lever sticks out of the dashboard. The driver twists it, then pushes or pulls.

**Goals**
- Selector lid -- `selector-lid`
- next: Four-speed gearbox -- `four-speed-gearbox`
- Dashboard gear lever -- `dash-change`

**Items**

- `selector-rail` Selector rail
  - icon: ![Selector rail](assets/items/12-a.webp)

  ---

  {Straight bar with notches.}

- `selector-fork` Fork
  - icon: ![Fork](assets/items/12-b.webp)

  ---

  {Two prongs below a round eye.}

- `gearbox-lid` Box lid
  - icon: ![Box lid](assets/items/12-c.webp)

  ---

  {Flat cover with guides.}

- `detent` Detent
  - icon: ![Detent](assets/items/12-d.webp)

  ---

  {Ball on a short spring.}

- `change-rod` Change rod
  - icon: ![Change rod](assets/items/12-e.webp)

  ---

  {Long rod with a bent end.}

- `gear-change-handle` Handle
  - icon: ![Handle](assets/items/12-f.webp)

  ---

  {Round black knob.}

- `gear-lever-guide` Guide tube
  - icon: ![Guide tube](assets/items/12-g.webp)

  ---

  {Sleeve with a mounting flange.}

- `gear-lever` Gear lever
  - icon: ![Gear lever](assets/items/12-h.webp)

  ---

  {Ball pivot between two short arms.}

- `sliding-fork` Sliding fork
  - icon: ![Sliding fork](assets/items/12-1.webp)

  ---

  {Prongs hang from the rail.}

- `lid-with-fork` Lid with fork
  - icon: ![Lid with fork](assets/items/12-2.webp)

  ---

  {A rail slides through two guides under the lid.}

- `selector-lid` Selector lid
  - icon: ![Selector lid](assets/items/12-3.webp)

  ---

  {A spring presses down on a notch.}

- `change-handle` Change handle
  - icon: ![Change handle](assets/items/12-4.webp)

  ---

  {Black ball on a bent end.}

- `guided-handle` Guided handle
  - icon: ![Guided handle](assets/items/12-5.webp)

  ---

  {The rod runs through a sleeve and bends up to a black knob.}

- `dash-change` Dashboard gear lever
  - icon: ![Dashboard gear lever](assets/items/12-6.webp)

  Citroën called fourth gear *la surmultipliée*. On a level road the driver could change up and keep the same speed with the engine turning more slowly.

  ---

  {The rod has a black knob at one end and a short lever pointing down at the other.}

- `gearbox-with-selector` Gearbox with selector
  - icon: ![Gearbox with selector](assets/items/12-7.webp)

  ---

  {The fork enters the groove in the sliding sleeve.}

- `four-speed-gearbox` Four-speed gearbox
  - icon: ![Four-speed gearbox](assets/items/12-8.webp)
  - from chapter `final-drive` icon: ![Four-speed gearbox](assets/items/13-h.webp)

  ---

  {The black knob moves back and forth. The short lever pivots and slides the brass fork the other way.}

  **Four-speed gearbox**

  ![Four-speed gearbox](assets/items/12-8.webp)

  Pull the dashboard knob towards you. The short lever on the gearbox pivots and pushes the fork away from you. The fork slides a sleeve along the shaft to engage a gear.

  Push the knob in for second and pull it back for third. At the same engine speed the wheels turn faster in third. Citroën’s handbook suggests a slight downhill stretch or a tailwind as a good time to try fourth, *la surmultipliée*.

- `guided-rod` Guided rod
  - icon: ![Guided rod](assets/items/12-9.webp)

  ---

  {Sleeve around a bare bent rod.}

- `guided-rod-with-lever` Guided rod with lever
  - icon: ![Guided rod with lever](assets/items/12-l.webp)

  ---

  {The rod runs through its tube to the upright lever.}

**Combinations**
- `selector-fork` [consume] + `selector-rail` [consume] -> `sliding-fork`
- `sliding-fork` [consume] + `gearbox-lid` [consume] -> `lid-with-fork`
- `detent` [consume] + `lid-with-fork` [consume] -> `selector-lid`
- `gear-change-handle` [consume] + `change-rod` [consume] -> `change-handle`
- `gear-lever-guide` [consume] + `change-handle` [consume] -> `guided-handle`
- `gear-lever` [consume] + `guided-handle` [consume] -> `dash-change`
- `selector-lid` [consume] + `gearbox-internals` [consume] -> `gearbox-with-selector`
- `dash-change` [consume] + `gearbox-with-selector` [consume] -> `four-speed-gearbox`
- `gear-lever-guide` [consume] + `change-rod` [consume] -> `guided-rod`
- `gear-change-handle` [consume] + `guided-rod` [consume] -> `guided-handle`
- `gear-lever` [consume] + `guided-rod` [consume] -> `guided-rod-with-lever`
- `gear-change-handle` [consume] + `guided-rod-with-lever` [consume] -> `dash-change`


## `final-drive` The differential

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

On a bend the outside wheel travels farther. The differential lets it turn faster than the inside wheel.

**Goals**
- Differential -- `differential`
- next: Transaxle -- `transaxle`
- Gearbox with supports -- `gearbox-with-supports`

**Items**

- `differential-cage` Differential cage
  - icon: ![Differential cage](assets/items/13-a.webp)

  ---

  {Open frame with two side seats.}

- `side-gear` Side gear
  - icon: ![Side gear](assets/items/13-b.webp)

  ---

  {Broad bevel with a splined eye.}

- `planet-gear` Planet gear
  - icon: ![Planet gear](assets/items/13-c.webp)

  ---

  {Small bevel with a plain bore.}

- `cross-pin` Cross pin
  - icon: ![Cross pin](assets/items/13-d.webp)

  ---

  {A straight pin long enough to cross the cage.}

- `crown-wheel` Crown wheel
  - icon: ![Crown wheel](assets/items/13-e.webp)

  ---

  {Large toothed ring with bolt holes.}

- `differential-supports` Differential supports
  - icon: ![Differential supports](assets/items/13-g.webp)

  ---

  {Two curved arms with a round seat on each side.}

- `cage-with-side-gears` Cage with side gears
  - icon: ![Cage with side gears](assets/items/13-1.webp)

  ---

  {Large bevels face each other.}

- `cage-with-planets` Cage with planets
  - icon: ![Cage with planets](assets/items/13-2.webp)

  ---

  {Smaller bevels sit between the large pair.}

- `differential` Differential
  - icon: ![Differential](assets/items/13-3.webp)

  ---

  {With the cage held still, the two large gears turn in opposite directions. The small ones spin on the cross pin.}

  **Differential**

  ![Differential](assets/items/13-3.webp)

  Hold the differential cage still and turn one front wheel. The little gears spin on their cross pin and turn the opposite wheel backwards. On a bend the cage itself turns too. The outside wheel gains just as much speed as the inside wheel loses.

- `crowned-differential` Crowned differential
  - icon: ![Crowned differential](assets/items/13-4.webp)

  ---

  {Wide teeth surround the cage.}

- `gearbox-with-supports` Gearbox with supports
  - icon: ![Gearbox with supports](assets/items/13-6.webp)

  ---

  {The two arms reach past the pinion on the lower shaft.}

- `transaxle` Transaxle
  - icon: ![Transaxle](assets/items/13-7.webp)
  - from chapter `front-drive-shafts` icon: ![Transaxle](assets/items/15-i.webp)

  Imagine pushing the car in neutral. The wheels turn the differential and the little pinion, but the shaft from the engine stays still.

  ---

  {The red mark on the differential goes round with the crown wheel. The gear lever and the four white marks on the upper shaft stay still.}

  **Transaxle**

  ![Transaxle](assets/items/13-7.webp)

  The gearbox and differential share one housing. Under power, the eight teeth of the pinion drive the 31 teeth of the crown wheel. It takes nearly four turns of the pinion to turn the differential once.

  Here the car is rolling straight ahead in neutral. Both front wheels turn together and drive the gears from the other end.

**Combinations**
- `side-gear` [consume] + `differential-cage` [consume] -> `cage-with-side-gears`
- `planet-gear` [consume] + `cage-with-side-gears` [consume] -> `cage-with-planets`
- `cross-pin` [consume] + `cage-with-planets` [consume] -> `differential`
- `crown-wheel` [consume] + `differential` [consume] -> `crowned-differential`
- `differential-supports` [consume] + `four-speed-gearbox` [consume] -> `gearbox-with-supports`
- `crowned-differential` [consume] + `gearbox-with-supports` [consume] -> `transaxle`

## `front-drum-brakes` The front drum brakes

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Les freins à tambour*

Inside each front brake drum, two curved shoes press outwards to slow it down.

**Goals**
- Wheel actuator -- `wheel-actuator`
- next: Front brake -- `front-brake`
- Lined shoe -- `lined-shoe`

**Items**

- `wheel-cylinder` Wheel cylinder
  - icon: ![Wheel cylinder](assets/items/14-a.webp)

  ---

  {Short tube with a central inlet.}

- `piston-cup` Piston cup
  - icon: ![Piston cup](assets/items/14-b.webp)

  ---

  {Round plunger with a flat outer face.}

- `wheel-cylinder-boot` Dust boot
  - icon: ![Dust boot](assets/items/14-c.webp)

  ---

  {Pleated rubber sleeve.}

- `brake-shoe` Shoe
  - icon: ![Shoe](assets/items/14-d.webp)

  ---

  {Curved steel rib.}

- `brake-lining` Lining
  - icon: ![Lining](assets/items/14-e.webp)

  ---

  {Long curved strip.}

- `front-brake-backplate` Backplate
  - icon: ![Backplate](assets/items/14-f.webp)

  ---

  {Round plate with anchors at the bottom.}

- `brake-shoe-return-spring` Return spring
  - icon: ![Return spring](assets/items/14-g.webp)

  ---

  {Stretched coil with hooks.}

- `front-drum` Front drum
  - icon: ![Front drum](assets/items/14-h.webp)

  ---

  {Deep ribbed ring with the front face cut away.}

- `opposed-pistons` Opposed pistons
  - icon: ![Opposed pistons](assets/items/14-1.webp)

  ---

  {A plunger sticks out of each end.}

- `wheel-actuator` Wheel actuator
  - icon: ![Wheel actuator](assets/items/14-2.webp)

  ---

  {Rubber boots close both ends.}

- `lined-shoe` Lined shoe
  - icon: ![Lined shoe](assets/items/14-3.webp)

  ---

  {Brown strip follows the outer curve.}

- `anchored-shoes` Anchored shoes
  - icon: ![Anchored shoes](assets/items/14-4.webp)

  ---

  {Two arcs stand on lower pivots.}

- `retracting-shoes` Retracting shoes
  - icon: ![Retracting shoes](assets/items/14-5.webp)

  ---

  {Spring bridges the upper ends.}

- `open-brake` Open brake
  - icon: ![Open brake](assets/items/14-6.webp)

  ---

  {The cylinder fits between the tops of the shoes. A spring links the shoes just below it.}

- `front-brake` Front brake
  - icon: ![Front brake](assets/items/14-7.webp)
  - from chapter `front-drive-shafts` icon: ![Front brake](assets/items/15-h.webp)

  ---

  {Cut drum shows the shoes spreading then returning.}

  **Front brake**

  ![Front brake](assets/items/14-7.webp)

  The 2CV’s front brake sits beside the gearbox. The drum turns with the drive shaft while the backplate stays still. Hydraulic pressure spreads the shoes against the drum and a spring pulls them clear again.

- `shoes-with-cylinder` Shoes with cylinder
  - icon: ![Shoes with cylinder](assets/items/14-8.webp)

  ---

  {A curved shoe meets each end of the cylinder at the top of the plate.}

- `backplate-with-cylinder` Backplate with cylinder
  - icon: ![Backplate with cylinder](assets/items/14-9.webp)

  ---

  {The small cylinder sits above the bare shoe pivots.}

**Combinations**
- `piston-cup` [consume] + `wheel-cylinder` [consume] -> `opposed-pistons`
- `wheel-cylinder-boot` [consume] + `opposed-pistons` [consume] -> `wheel-actuator`
- `brake-lining` [consume] + `brake-shoe` [consume] -> `lined-shoe`
- `lined-shoe` [consume] + `front-brake-backplate` [consume] -> `anchored-shoes`
- `brake-shoe-return-spring` [consume] + `anchored-shoes` [consume] -> `retracting-shoes`
- `wheel-actuator` [consume] + `retracting-shoes` [consume] -> `open-brake`
- `front-drum` [consume] + `open-brake` [consume] -> `front-brake`
- `wheel-actuator` [consume] + `anchored-shoes` [consume] -> `shoes-with-cylinder`
- `brake-shoe-return-spring` [consume] + `shoes-with-cylinder` [consume] -> `open-brake`
- `wheel-actuator` [consume] + `front-brake-backplate` [consume] -> `backplate-with-cylinder`
- `lined-shoe` [consume] + `backplate-with-cylinder` [consume] -> `shoes-with-cylinder`


## `front-drive-shafts` The front drive shafts

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

The front wheels have to drive the car even as they steer and ride over bumps. The joints in the drive shafts let them do all three.

**Goals**
- Cardan joint -- `cardan-joint`
- next: Front drive -- `front-drive`
- Booted shaft -- `booted-shaft`

**Items**

- `crosspiece` Crosspiece
  - icon: ![Crosspiece](assets/items/15-a.webp)

  ---

  {Four short arms.}

- `bearing-cup` Bearing cup
  - icon: ![Bearing cup](assets/items/15-b.webp)

  ---

  {Short steel cup with an open bore.}

- `inner-yoke` Inner yoke
  - icon: ![Inner yoke](assets/items/15-c.webp)

  ---

  {Fork on a drive flange.}

- `sliding-yoke` Sliding yoke
  - icon: ![Sliding yoke](assets/items/15-d.webp)

  ---

  {Fork on a hollow splined tube.}

- `drive-shaft` Drive shaft
  - icon: ![Drive shaft](assets/items/15-e.webp)

  ---

  {Long shaft with ridges at one end.}

- `outer-joint` Outer joint
  - icon: ![Outer joint](assets/items/15-f.webp)

  ---

  {Second hinged cross with a wheel stub.}

- `rubber-gaiter` Rubber gaiter
  - icon: ![Rubber gaiter](assets/items/15-g.webp)

  ---

  {Concertina sleeve.}

- `bearing-cross` Bearing cross
  - icon: ![Bearing cross](assets/items/15-1.webp)

  ---

  {Caps on all four arms of the cross.}

- `half-joint` Half joint
  - icon: ![Half joint](assets/items/15-2.webp)

  ---

  {One fork takes opposing caps.}

- `cardan-joint` Cardan joint
  - icon: ![Cardan joint](assets/items/15-3.webp)

  ---

  {Two forks share the cross.}

- `wheel-shaft` Wheel shaft
  - icon: ![Wheel shaft](assets/items/15-4.webp)

  ---

  {Outer joint on one end.}

- `booted-shaft` Booted shaft
  - icon: ![Booted shaft](assets/items/15-5.webp)

  ---

  {Rubber pleats surround the shaft between the splines and the joint.}

- `articulated-shaft` Articulated shaft
  - icon: ![Articulated shaft](assets/items/15-6.webp)

  ---

  {Straight splines enter the sliding fork.}

- `inboard-brakes` Inboard brakes
  - icon: ![Inboard brakes](assets/items/15-7.webp)

  The front brake drums sit beside the gearbox. That saves each front wheel from having to carry a heavy drum up and down over every bump.

  ---

  {Round drums flank the gearbox.}

  **Inboard brakes**

  ![Inboard brakes](assets/items/15-7.webp)

  A front wheel can be a long way from its brake. The drum stays beside the gearbox while the wheel bobs over the cobbles. The same jointed shaft that drives the wheel carries the braking force back to it.

- `front-drive` Front drive
  - icon: ![Front drive](assets/items/15-8.webp)
  - from chapter `engine-and-controls` icon: ![Front drive](assets/items/25-d.webp)

  ---

  {Two shafts reach out from the drums.}

- `shaft-with-gaiter` Shaft with gaiter
  - icon: ![Shaft with gaiter](assets/items/15-9.webp)

  ---

  {Rubber folds over the ridges.}

- `sliding-half-joint` Sliding half joint
  - icon: ![Sliding half joint](assets/items/15-j.webp)

  ---

  {One fork of the bearing cross ends in a hollow sleeve.}

**Combinations**
- `bearing-cup` [consume] + `crosspiece` [consume] -> `bearing-cross`
- `bearing-cross` [consume] + `inner-yoke` [consume] -> `half-joint`
- `sliding-yoke` [consume] + `half-joint` [consume] -> `cardan-joint`
- `outer-joint` [consume] + `drive-shaft` [consume] -> `wheel-shaft`
- `rubber-gaiter` [consume] + `wheel-shaft` [consume] -> `booted-shaft`
- `booted-shaft` [consume] + `cardan-joint` [consume] -> `articulated-shaft`
- `front-brake` [consume] + `transaxle` [consume] -> `inboard-brakes`
- `articulated-shaft` [consume] + `inboard-brakes` [consume] -> `front-drive`
- `rubber-gaiter` [consume] + `drive-shaft` [consume] -> `shaft-with-gaiter`
- `outer-joint` [consume] + `shaft-with-gaiter` [consume] -> `booted-shaft`
- `bearing-cross` [consume] + `sliding-yoke` [consume] -> `sliding-half-joint`
- `inner-yoke` [consume] + `sliding-half-joint` [consume] -> `cardan-joint`


## `rack-and-pinion-steering` Rack and pinion steering

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La crémaillère*

Inside the front axle tube is a toothed bar called the steering rack. Turning the wheel slides it from side to side.

**Goals**
- Steering gear -- `steering-gear`
- next: Steering axle -- `steering-axle`
- Jointed track rod -- `jointed-track-rod`

**Items**

- `steering-rack` Rack
  - icon: ![Rack](assets/items/16-a.webp)

  ---

  {Long bar with a strip of teeth.}

- `rack-guide-shoe` Guide shoe
  - icon: ![Guide shoe](assets/items/16-b.webp)

  ---

  {Broad pad on a short spring.}

- `front-axle-tube` Front axle tube
  - icon: ![Front axle tube](assets/items/16-c.webp)

  ---

  {Long tube with an inspection slot.}

- `steering-pinion` Steering pinion
  - icon: ![Steering pinion](assets/items/16-d.webp)

  ---

  {Small toothed wheel on a short shaft.}

- `bare-steering-column` Column
  - icon: ![Column](assets/items/16-e.webp)

  ---

  {Long straight shaft.}

- `steering-wheel` Steering wheel
  - icon: ![Steering wheel](assets/items/16-f.webp)

  ---

  {Slender rim around spokes.}

- `ball-end` Ball end
  - icon: ![Ball end](assets/items/16-g.webp)

  ---

  {Brass ball on a short stud.}

- `track-rod` Track rod
  - icon: ![Track rod](assets/items/16-h.webp)

  ---

  {A small eye at one end and a wide socket at the other.}

- `tube-with-rack` Tube with rack
  - icon: ![Tube with rack](assets/items/16-1.webp)

  ---

  {Teeth show through the slot.}

- `guided-rack` Guided rack
  - icon: ![Guided rack](assets/items/16-2.webp)

  ---

  {Pad bears against the back of the bar.}

- `steering-gear` Steering gear
  - icon: ![Steering gear](assets/items/16-3.webp)

  ---

  {The pinion meshes with the rack. A spring holds a flat pad against the other side of the rack.}

- `steering-column` Steering column
  - icon: ![Steering column](assets/items/16-4.webp)

  ---

  {Wheel at the upper end.}

- `jointed-track-rod` Jointed track rod
  - icon: ![Jointed track rod](assets/items/16-5.webp)

  ---

  {The stud passes through the small eye. The wide socket is still empty.}

- `column-on-rack` Column on rack
  - icon: ![Column on rack](assets/items/16-6.webp)

  ---

  {Column continues the pinion axis.}

- `steering-axle` Steering axle
  - icon: ![Steering axle](assets/items/16-7.webp)
  - from chapter `front-wheel-hubs` icon: ![Steering axle](assets/items/17-h.webp)

  ---

  {The rack moves both rods sideways. An empty socket travels with each rod.}

- `linked-rack` Linked rack
  - icon: ![Linked rack](assets/items/16-8.webp)

  ---

  {Rods extend from the centre connection.}

- `rack-with-pinion` Rack with pinion
  - icon: ![Rack with pinion](assets/items/16-9.webp)

  ---

  {A small gear meshes with the exposed rack.}

**Combinations**
- `steering-rack` [consume] + `front-axle-tube` [consume] -> `tube-with-rack`
- `rack-guide-shoe` [consume] + `tube-with-rack` [consume] -> `guided-rack`
- `steering-pinion` [consume] + `guided-rack` [consume] -> `steering-gear`
- `steering-wheel` [consume] + `bare-steering-column` [consume] -> `steering-column`
- `ball-end` [consume] + `track-rod` [consume] -> `jointed-track-rod`
- `steering-column` [consume] + `steering-gear` [consume] -> `column-on-rack`
- `jointed-track-rod` [consume] + `column-on-rack` [consume] -> `steering-axle`
- `jointed-track-rod` [consume] + `steering-gear` [consume] -> `linked-rack`
- `steering-column` [consume] + `linked-rack` [consume] -> `steering-axle`
- `steering-pinion` [consume] + `tube-with-rack` [consume] -> `rack-with-pinion`
- `rack-guide-shoe` [consume] + `rack-with-pinion` [consume] -> `steering-gear`


## `front-wheel-hubs` The front wheel hubs

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

Each front wheel spins on a hub. A steering arm turns the whole hub to point the wheel round a bend.

**Goals**
- Hinged arm -- `hinged-arm`
- next: Front suspension -- `front-suspension`
- Turning hub -- `turning-hub`

**Items**

- `front-swivel` Swivel
  - icon: ![Swivel](assets/items/17-a.webp)

  ---

  {Upright casting with two ears.}

- `kingpin-bush` Bush
  - icon: ![Bush](assets/items/17-b.webp)

  ---

  {Short bronze tube.}

- `kingpin` Kingpin
  - icon: ![Kingpin](assets/items/17-c.webp)

  ---

  {Long plain pin.}

- `leading-arm` Leading arm
  - icon: ![Leading arm](assets/items/17-d.webp)

  ---

  {Bent arm with a large pivot eye.}

- `front-hub` Hub
  - icon: ![Hub](assets/items/17-e.webp)

  ---

  {Flange with three studs.}

- `wheel-bearing` Wheel bearing
  - icon: ![Wheel bearing](assets/items/17-f.webp)

  ---

  {Broad double race.}

- `steering-arm` Steering arm
  - icon: ![Steering arm](assets/items/17-g.webp)

  ---

  {Short lever with a ball at the end.}

- `leading-arm-bearing` Arm bearing
  - icon: ![Arm bearing](assets/items/17-i.webp)

  ---

  {Wide ring of bearings.}

- `bushed-swivel` Bushed swivel
  - icon: ![Bushed swivel](assets/items/17-1.webp)

  ---

  {Bronze lines the holes in both ears.}

- `arm-with-swivel` Arm with swivel
  - icon: ![Arm with swivel](assets/items/17-2.webp)

  ---

  {Bushes align with the end boss.}

- `hinged-arm` Hinged arm
  - icon: ![Hinged arm](assets/items/17-3.webp)

  ---

  {Pin through the aligned bores.}

- `turning-hub` Turning hub
  - icon: ![Turning hub](assets/items/17-4.webp)

  ---

  {Bearing behind the studs.}

- `arm-with-hub` Arm with hub
  - icon: ![Arm with hub](assets/items/17-5.webp)

  ---

  {Flange faces out from the swivel.}

- `steerable-arm` Steerable arm
  - icon: ![Steerable arm](assets/items/17-6.webp)

  ---

  {A short lever with a round tip sticks out above the studded hub.}

- `axle-with-bearings` Axle with bearings
  - icon: ![Axle with bearings](assets/items/17-7.webp)

  ---

  {Bearings surround both tube ends. The sockets on the rods are still open.}

- `front-suspension` Front suspension
  - icon: ![Front suspension](assets/items/17-8.webp)
  - from chapter `suspension-dampers` icon: ![Front suspension](assets/items/19-i.webp)

  ---

  {The arms now sit in the two sockets. The three studs circle each hub as the hubs turn from side to side.}

  **Front suspension**

  ![Front suspension](assets/items/17-8.webp)

  Turn the steering wheel and a toothed bar slides inside the front axle. This rack pushes one rod and pulls the other. Ball joints let the rods change angle as the suspension arms rise and fall over bumps.

  Watch the three studs on each hub. They circle as the car rolls. When the driver steers, the whole circle swings sideways.

- `arm-with-lever` Arm with lever
  - icon: ![Arm with lever](assets/items/17-9.webp)

  ---

  {Lever sticks out from the swivel.}

**Combinations**
- `kingpin-bush` [consume] + `front-swivel` [consume] -> `bushed-swivel`
- `bushed-swivel` [consume] + `leading-arm` [consume] -> `arm-with-swivel`
- `kingpin` [consume] + `arm-with-swivel` [consume] -> `hinged-arm`
- `wheel-bearing` [consume] + `front-hub` [consume] -> `turning-hub`
- `turning-hub` [consume] + `hinged-arm` [consume] -> `arm-with-hub`
- `steering-arm` [consume] + `arm-with-hub` [consume] -> `steerable-arm`
- `leading-arm-bearing` [consume] + `steering-axle` [consume] -> `axle-with-bearings`
- `steerable-arm` [consume] + `axle-with-bearings` [consume] -> `front-suspension`
- `steering-arm` [consume] + `hinged-arm` [consume] -> `arm-with-lever`
- `turning-hub` [consume] + `arm-with-lever` [consume] -> `steerable-arm`

## `rear-wheels-and-brakes` The rear wheels and brakes

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

At the back, three nuts hold each wheel directly against its brake drum. There’s no drive shaft here.

**Goals**
- Rear corner -- `rear-corner`
- next: Rear suspension -- `rear-suspension`
- Rear beam -- `rear-beam`

**Items**

- `trailing-arm` Trailing arm
  - icon: ![Trailing arm](assets/items/18-a.webp)

  ---

  {Long arm with spindle at one end.}

- `rear-brake-plate` Rear brake plate
  - icon: ![Rear brake plate](assets/items/18-b.webp)

  ---

  {Round plate with two shoes and a cylinder.}

- `rear-hub-drum` Rear hub drum
  - icon: ![Rear hub drum](assets/items/18-c.webp)

  ---

  {Ribbed cup with three projecting studs.}

- `hub-bearing` Hub bearing
  - icon: ![Hub bearing](assets/items/18-d.webp)

  ---

  {Steel ring with rolling balls.}

- `spindle-cap` Spindle cap
  - icon: ![Spindle cap](assets/items/18-e.webp)

  ---

  {Round pressed cap.}

- `rear-axle-tube` Rear tube
  - icon: ![Rear tube](assets/items/18-f.webp)

  ---

  {Long hollow beam.}

- `pivot-bearing` Pivot bearing
  - icon: ![Pivot bearing](assets/items/18-g.webp)

  ---

  {Wide steel race.}

- `travel-stop` Travel stop
  - icon: ![Travel stop](assets/items/18-h.webp)

  ---

  {Squat rubber block.}

- `arm-with-brake` Arm with brake
  - icon: ![Arm with brake](assets/items/18-1.webp)

  ---

  {Shoes surround the spindle.}

- `rear-arm-with-brake-and-stop` Limited arm
  - icon: ![Limited arm](assets/items/18-2.webp)

  ---

  {A rubber block sits above the pivot. The open brake surrounds the spindle at the other end.}

- `bearing-drum` Bearing drum
  - icon: ![Bearing drum](assets/items/18-3.webp)

  ---

  {Bearing inside the drum centre.}

- `rear-arm-with-drum-and-stop` Arm with drum
  - icon: ![Arm with drum](assets/items/18-4.webp)

  ---

  {The arm carries a rubber block at the pivot and a studded drum at the other end.}

- `rear-corner` Rear corner
  - icon: ![Rear corner](assets/items/18-5.webp)

  ---

  {A pale cap covers the centre of the drum. A dark rubber block sits above the arm pivot.}

- `rear-beam` Rear beam
  - icon: ![Rear beam](assets/items/18-6.webp)

  ---

  {Races surround both ends.}

- `rear-suspension` Rear suspension
  - icon: ![Rear suspension](assets/items/18-7.webp)
  - from chapter `chassis-and-suspension` icon: ![Rear suspension](assets/items/21-g.webp)

  ---

  {Both long arms point behind the tube.}

  **Rear suspension**

  ![Rear suspension](assets/items/18-7.webp)

  Each rear wheel bolts to its brake drum with three nuts. The handbook has a trick for lining up the holes after a puncture. Hang the wheel on the lowest stud first. Its own weight keeps the drum from turning.

- `arm-with-stop` Arm with stop
  - icon: ![Arm with stop](assets/items/18-8.webp)

  ---

  {Rubber block on the short end.}

- `rear-arm-with-drum-no-stop` Arm with brake drum
  - icon: ![Arm with brake drum](assets/items/18-9.webp)

  ---

  {The drum covers the brake plate on the arm.}

- `rear-hub-without-stop` Rear hub without stop
  - icon: ![Rear hub without stop](assets/items/18-j.webp)

  ---

  {A cap closes the end of the hub beside the bare arm.}

**Combinations**
- `rear-brake-plate` [consume] + `trailing-arm` [consume] -> `arm-with-brake`
- `travel-stop` [consume] + `arm-with-brake` [consume] -> `rear-arm-with-brake-and-stop`
- `hub-bearing` [consume] + `rear-hub-drum` [consume] -> `bearing-drum`
- `bearing-drum` [consume] + `rear-arm-with-brake-and-stop` [consume] -> `rear-arm-with-drum-and-stop`
- `spindle-cap` [consume] + `rear-arm-with-drum-and-stop` [consume] -> `rear-corner`
- `pivot-bearing` [consume] + `rear-axle-tube` [consume] -> `rear-beam`
- `rear-corner` [consume] + `rear-beam` [consume] -> `rear-suspension`
- `travel-stop` [consume] + `trailing-arm` [consume] -> `arm-with-stop`
- `rear-brake-plate` [consume] + `arm-with-stop` [consume] -> `rear-arm-with-brake-and-stop`
- `bearing-drum` [consume] + `arm-with-brake` [consume] -> `rear-arm-with-drum-no-stop`
- `travel-stop` [consume] + `rear-arm-with-drum-no-stop` [consume] -> `rear-arm-with-drum-and-stop`
- `spindle-cap` [consume] + `rear-arm-with-drum-no-stop` [consume] -> `rear-hub-without-stop`
- `travel-stop` [consume] + `rear-hub-without-stop` [consume] -> `rear-corner`


## `suspension-dampers` The suspension dampers

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le batteur*

The tall tin beside each wheel is one of two dampers that settle it after a bump. Its French name also means “drummer”.

**Goals**
- Pivot damper -- `pivot-damper`
- next: Damped front suspension -- `damped-front-suspension`
- Inertia damper -- `inertia-damper`

**Items**

- `friction-plate` Friction plate
  - icon: ![Friction plate](assets/items/19-a.webp)

  ---

  {Flat annulus with a rough face.}

- `pressure-disc` Pressure disc
  - icon: ![Pressure disc](assets/items/19-b.webp)

  ---

  {Smooth steel disc.}

- `clamping-spring` Clamping spring
  - icon: ![Clamping spring](assets/items/19-c.webp)

  ---

  {Broad circular spring seen end on.}

- `damper-cover` Damper cover
  - icon: ![Damper cover](assets/items/19-d.webp)

  ---

  {Shallow circular lid.}

- `inertia-damper-can` Vertical can
  - icon: ![Vertical can](assets/items/19-e.webp)

  ---

  {Tall tube with a mounting foot.}

- `inertia-damper-spring` Support spring
  - icon: ![Support spring](assets/items/19-f.webp)

  ---

  {Tall narrow coil.}

- `inertia-damper-weight` Iron weight
  - icon: ![Iron weight](assets/items/19-g.webp)

  ---

  {Long cylindrical slug.}

- `inertia-damper-lid` Can lid
  - icon: ![Can lid](assets/items/19-h.webp)

  ---

  {Circular end with a rolled edge.}

- `friction-pair` Friction pair
  - icon: ![Friction pair](assets/items/19-1.webp)

  ---

  {Smooth disc meets rough face.}

- `loaded-friction-pair` Loaded friction pair
  - icon: ![Loaded friction pair](assets/items/19-2.webp)

  ---

  {Coil bears against the disc.}

- `pivot-damper` Pivot damper
  - icon: ![Pivot damper](assets/items/19-3.webp)

  ---

  {A dark lid closes the stack of discs.}

- `sprung-can` Sprung can
  - icon: ![Sprung can](assets/items/19-4.webp)

  ---

  {Spring at the bottom of the tube.}

- `weighted-can` Weighted can
  - icon: ![Weighted can](assets/items/19-5.webp)

  ---

  {Heavy slug above the coil.}

- `inertia-damper` Inertia damper
  - icon: ![Inertia damper](assets/items/19-6.webp)

  Inside *le batteur* is a lump of iron on a spring. When the wheel jumps up, the iron lags behind and checks the bounce.

  ---

  {The weight lags behind the bouncing can.}

  **Inertia damper**

  ![Inertia damper](assets/items/19-6.webp)

  Inside the tall metal cylinder of *le batteur*, an iron weight rides on a spring. When a bump tosses the wheel upwards, the weight lags behind. Its pull on the spring helps to steady the wheel.

- `friction-damped-front` Friction-damped front
  - icon: ![Friction-damped front](assets/items/19-7.webp)

  ---

  {Round caps at the arm pivots.}

- `damped-front-suspension` Damped front suspension
  - icon: ![Damped front suspension](assets/items/19-8.webp)
  - from chapter `chassis-and-suspension` icon: ![Damped front suspension](assets/items/21-f.webp)

  ![Rear arm with its pivot at the left and brake drum at the right](assets/rear-mounts.webp)

  The rear arm has the same two places for dampers. A round friction damper fits at the pivot and a tall can goes beside the wheel. The rear pair will go on when both axles are on the chassis.

  ---

  {Round covers cap the arm pivots. Tall cans stand beside the hubs.}

- `front-with-inertia-dampers` Front with inertia dampers
  - icon: ![Front with inertia dampers](assets/items/19-9.webp)

  ---

  {Cans at both outer ends.}

**Combinations**
- `pressure-disc` [consume] + `friction-plate` [consume] -> `friction-pair`
- `clamping-spring` [consume] + `friction-pair` [consume] -> `loaded-friction-pair`
- `damper-cover` [consume] + `loaded-friction-pair` [consume] -> `pivot-damper`
- `inertia-damper-spring` [consume] + `inertia-damper-can` [consume] -> `sprung-can`
- `inertia-damper-weight` [consume] + `sprung-can` [consume] -> `weighted-can`
- `inertia-damper-lid` [consume] + `weighted-can` [consume] -> `inertia-damper`
- `pivot-damper` [consume] + `front-suspension` [consume] -> `friction-damped-front`
- `inertia-damper` [consume] + `friction-damped-front` [consume] -> `damped-front-suspension`
- `inertia-damper` [consume] + `front-suspension` [consume] -> `front-with-inertia-dampers`
- `pivot-damper` [consume] + `front-with-inertia-dampers` [consume] -> `damped-front-suspension`

## `suspension-springs` The suspension springs

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Les pots de suspension*

Look under either side of a 2CV and you’ll see a long steel canister. It holds the springs for both wheels on that side.

**Goals**
- Spring unit -- `spring-unit`
- next: Spring pot -- `spring-pot`

**Items**

- `tie-rod` Tie rod
  - icon: ![Tie rod](assets/items/20-a.webp)

  ---

  {Long rod with a threaded outer end.}

- `compression-cup` Compression cup
  - icon: ![Compression cup](assets/items/20-b.webp)

  ---

  {Wide flanged disc with a small centre hole.}

- `suspension-spring` Suspension spring
  - icon: ![Suspension spring](assets/items/20-c.webp)

  ---

  {Long horizontal coil.}

- `spring-pot-shell` Steel pot
  - icon: ![Steel pot](assets/items/20-f.webp)

  ---

  {Horizontal cylinder open in section.}

- `end-guide` End guide
  - icon: ![End guide](assets/items/20-g.webp)

  ---

  {Annular guide and end stop.}

- `rod-eye` Rod eye
  - icon: ![Rod eye](assets/items/20-h.webp)

  ---

  {Round eye with a threaded socket.}

- `pull-rod` Pull rod
  - icon: ![Pull rod](assets/items/20-1.webp)

  ---

  {Cup sits at the inner end.}

- `spring-on-rod` Spring on rod
  - icon: ![Spring on rod](assets/items/20-2.webp)

  ---

  {Coil lies between the cup and the free end.}

- `spring-unit` Spring unit
  - icon: ![Spring unit](assets/items/20-3.webp)

  ---

  {A guide surrounds the narrow rod just beyond the coil.}

- `pot-with-bare-rod-ends` Pot with bare rod ends
  - icon: ![Pot with bare rod ends](assets/items/20-8.webp)

  Each rod passes right through its spring. As a wheel rises it pulls the rod outwards, squeezing the spring between the inner cup and the end of the pot.

  ---

  {Two cups face across a small gap.}

- `spring-pot` Spring pot
  - icon: ![Spring pot](assets/items/20-9.webp)
  - from chapter `chassis-and-suspension` icon: ![Spring pot](assets/items/21-d.webp)

  ---

  {Each rod moves outwards in turn. Its inner cup compresses the coil against the end guide.}

  **Spring pot**

  ![Spring pot](assets/items/20-9.webp)

  Each side of the 2CV has a spring pot, *un pot de suspension*. A rising wheel pulls its rod outwards. The cup inside squeezes the coil against the end of the pot. The whole pot can also slide a little, passing some of the movement on to the other spring.

**Combinations**
- `compression-cup` [consume] + `tie-rod` [consume] -> `pull-rod`
- `suspension-spring` [consume] + `pull-rod` [consume] -> `spring-on-rod`
- `end-guide` [consume] + `spring-on-rod` [consume] -> `spring-unit`
- `spring-unit` [consume] + `spring-pot-shell` [consume] -> `pot-with-bare-rod-ends`
- `rod-eye` [consume] + `pot-with-bare-rod-ends` [consume] -> `spring-pot`

## `chassis-and-suspension` The chassis and suspension

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

The axle tubes lie across the chassis. The spring pots run lengthways, linking the front wheels to the rear ones.

**Goals**
- Engine bed -- `engine-bed`
- next: Sprung chassis -- `sprung-platform`
- Complete spring linkage -- `complete-spring-linkage`

**Items**

- `chassis-platform` Platform
  - icon: ![Platform](assets/items/21-a.webp)

  ---

  {Two long rails with a ribbed floor between them. An opening at each end exposes the mounting points.}

- `front-mounts` Front mounts
  - icon: ![Front mounts](assets/items/21-b.webp)

  ---

  {Rubber block between two plates.}

- `gearbox-mount` Gearbox mount
  - icon: ![Gearbox mount](assets/items/21-c.webp)

  ---

  {Wide block in a cradle.}

- `auxiliary-spring` Auxiliary spring
  - icon: ![Auxiliary spring](assets/items/21-e.webp)

  ---

  {Short broad coil.}

- `knife-edge` Suspension knife edge
  - icon: ![Suspension knife edge](assets/items/21-h.webp)

  ---

  {Short rocking bar with a sharp ridge.}

  **Suspension knife edge**

  ![Suspension knife edge](assets/items/21-h.webp)

  A short pin, *un couteau*, connects the eye of a spring rod to a suspension arm. The weight of the car rests on the narrow edges of just four pins.

- `platform-with-front-mounts` Platform with front mounts
  - icon: ![Platform with front mounts](assets/items/21-1.webp)

  ---

  {Rubber on the front extensions.}

- `engine-bed` Engine bed
  - icon: ![Engine bed](assets/items/21-2.webp)

  ---

  {A rubber mount sits on each front rail. A wider block rests on a crosspiece behind them.}

- `pot-on-auxiliary-springs` Pot on auxiliary springs
  - icon: ![Pot on auxiliary springs](assets/items/21-3.webp)

  ---

  {Extra coils around the outer guides.}

- `complete-spring-linkage` Complete spring linkage
  - icon: ![Complete spring linkage](assets/items/21-4.webp)

  ---

  {Crossbars through the rod eyes.}

- `platform-with-front-axle` Platform with front axle
  - icon: ![Platform with front axle](assets/items/21-5.webp)

  ---

  {Front arms reach forward.}

- `two-axle-platform` Two-axle platform
  - icon: ![Two-axle platform](assets/items/21-6.webp)

  ---

  {The steering column rises from the front axle. Matching dampers now sit on the rear arms too.}

- `sprung-platform` Sprung chassis
  - icon: ![Sprung chassis](assets/items/21-7.webp)
  - from chapter `wheels-and-jack` icon: ![Sprung chassis](assets/items/22-i.webp)

  Citroën’s handbook says the suspension can take a rough track at 60 km/h.

  *« L’expérience est amusante. N’en faites pas une habitude. »*

  “It’s fun. Don’t make a habit of it.”

  ---

  {The front arms rise, then the rear ones. Each pot slides a little between the two short coils at its ends.}

  **Sprung chassis**

  ![Sprung chassis](assets/items/21-7.webp)

  A rising front wheel pulls the spring pot forwards, squeezing the rear spring before the back wheel reaches the bump. The short coils at the ends let the pot slide back again.

  In 1953 Citroën told owners the suspension could take a rough track at 60 km/h, then added a word of caution.

  *« L’expérience est amusante. N’en faites pas une habitude. »*

  “It’s fun. Don’t make a habit of it.”

- `platform-with-rear-axle` Platform with rear axle
  - icon: ![Platform with rear axle](assets/items/21-8.webp)

  ---

  {Rear beam below the tail.}

- `platform-with-gearbox-mount` Platform with gearbox mount
  - icon: ![Platform with gearbox mount](assets/items/21-9.webp)

  ---

  {A single padded crosspiece between the rails.}

**Combinations**
- `front-mounts` [consume] + `chassis-platform` [consume] -> `platform-with-front-mounts`
- `gearbox-mount` [consume] + `platform-with-front-mounts` [consume] -> `engine-bed`
- `auxiliary-spring` [consume] + `spring-pot` [consume] -> `pot-on-auxiliary-springs`
- `knife-edge` [consume] + `pot-on-auxiliary-springs` [consume] -> `complete-spring-linkage`
- `damped-front-suspension` [consume] + `engine-bed` [consume] -> `platform-with-front-axle`
- `rear-suspension` [consume] + `platform-with-front-axle` [consume] -> `two-axle-platform`
- `complete-spring-linkage` [consume] + `two-axle-platform` [consume] -> `sprung-platform`
- `rear-suspension` [consume] + `engine-bed` [consume] -> `platform-with-rear-axle`
- `damped-front-suspension` [consume] + `platform-with-rear-axle` [consume] -> `two-axle-platform`
- `gearbox-mount` [consume] + `chassis-platform` [consume] -> `platform-with-gearbox-mount`
- `front-mounts` [consume] + `platform-with-gearbox-mount` [consume] -> `engine-bed`


## `wheels-and-jack` The wheels and jack

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

Inside each narrow tyre is a tube you can patch. For a puncture on a country road, there’s a jack to stow beside the rear wheel.

**Goals**
- Road wheel -- `road-wheel`
- next: Equipped platform -- `equipped-platform`
- Wheel jack -- `jack-with-brace`

**Items**

- `inner-tube` Inner tube
  - icon: ![Inner tube](assets/items/22-a.webp)

  ---

  {Dark rubber ring with a stem.}

- `valve-core` Valve core
  - icon: ![Valve core](assets/items/22-b.webp)

  ---

  {Small brass insert.}

- `tyre` Tyre
  - icon: ![Tyre](assets/items/22-c.webp)

  ---

  {Slim tread around rounded sidewalls.}

- `wheel-rim` Rim
  - icon: ![Rim](assets/items/22-d.webp)

  ---

  {Deep rolled channel with a solid centre.}

- `wheel-nut` Wheel nut
  - icon: ![Wheel nut](assets/items/22-e.webp)

  ---

  {Tapered hexagon.}

- `jack-body` Jack
  - icon: ![Jack](assets/items/22-f.webp)

  ---

  {Tall folded channel on a foot.}

- `lifting-screw` Lifting screw
  - icon: ![Lifting screw](assets/items/22-g.webp)

  ---

  {Long thread with a socket.}

- `wheel-brace` Wheel brace
  - icon: ![Wheel brace](assets/items/22-h.webp)

  ---

  {Cranked handle ending in a hexagon.}

- `airtight-tube` Airtight tube
  - icon: ![Airtight tube](assets/items/22-1.webp)

  ---

  {Valve projects through the rubber.}

- `tyre-with-valved-tube` Tyre with tube
  - icon: ![Tyre with tube](assets/items/22-2.webp)

  ---

  {A brass valve projects from the inner edge of the tyre.}

- `road-wheel` Road wheel
  - icon: ![Road wheel](assets/items/22-3.webp)
  - name after creating `platform-without-wheel-nuts`: Spare wheel
  - from chapter `final-assembly` icon: ![Road wheel](assets/items/37-g.webp)

  ---

  {Tyre around a solid centre with three holes.}

  **Road wheel**

  ![Road wheel](assets/items/22-3.webp)

  The 1952 saloon has five wheels with narrow 125 × 400 tyres. Four go on the road. The fifth, *la roue de secours*, lies flat in the boot and will fit any of the four corners.

- `screw-jack` Screw jack
  - icon: ![Screw jack](assets/items/22-4.webp)

  ---

  {Threaded screw rises from the jack.}

- `jack-with-brace` Wheel jack
  - icon: ![Wheel jack](assets/items/22-5.webp)

  ![The six flats of a wheel nut line up with the socket on the wheel brace](assets/brace-socket.webp)

  The handle that winds up the jack also fits the three wheel nuts.

  ---

  {Crank enters the screw.}

  **Wheel jack**

  ![Wheel jack](assets/items/22-5.webp)

  One handle does two jobs at the roadside. The wheel brace fits the three nuts on the wheel and the screw that raises the jack.

- `platform-without-wheel-nuts` Platform without wheel nuts
  - icon: ![Platform without wheel nuts](assets/items/22-6.webp)

  Four wheels on the hubs and one left over. That’s the spare. It will lie flat behind the rear seat.

  ---

  {Four rims cover the hubs.}

- `rolling-platform` Rolling platform
  - icon: ![Rolling platform](assets/items/22-7.webp)

  ---

  {Three nuts on each hub.}

- `equipped-platform` Equipped platform
  - icon: ![Equipped platform](assets/items/22-8.webp)
  - from chapter `engine-and-controls` icon: ![Equipped platform](assets/items/25-f.webp)

  ---

  {Three nuts show on each visible wheel face. The jack lies in its bracket beside the rear wheel.}

- `wheels-and-jack-on-platform` Wheels and jack on platform
  - icon: ![Wheels and jack on platform](assets/items/22-j.webp)

  ---

  {The jack lies along a rear frame rail. The studs on the wheels are still bare.}

- `tyre-with-unvalved-tube` Tube in tyre
  - icon: ![Tube in tyre](assets/items/22-0.webp)

  ---

  {A dark rubber lip shows inside the tyre.}

**Combinations**
- `valve-core` [consume] + `inner-tube` [consume] -> `airtight-tube`
- `airtight-tube` [consume] + `tyre` [consume] -> `tyre-with-valved-tube`
- `wheel-rim` [consume] + `tyre-with-valved-tube` [consume] -> `road-wheel`
- `lifting-screw` [consume] + `jack-body` [consume] -> `screw-jack`
- `wheel-brace` [consume] + `screw-jack` [consume] -> `jack-with-brace`
- `road-wheel` [consume] + `sprung-platform` [consume] -> `platform-without-wheel-nuts`
- `wheel-nut` [consume] + `platform-without-wheel-nuts` [consume] -> `rolling-platform`
- `jack-with-brace` [consume] + `rolling-platform` [consume] -> `equipped-platform`
- `inner-tube` [consume] + `tyre` [consume] -> `tyre-with-unvalved-tube`
- `valve-core` [consume] + `tyre-with-unvalved-tube` [consume] -> `tyre-with-valved-tube`
- `jack-with-brace` [consume] + `platform-without-wheel-nuts` [consume] -> `wheels-and-jack-on-platform`
- `wheel-nut` [consume] + `wheels-and-jack-on-platform` [consume] -> `equipped-platform`


## `pedals-and-master-cylinder` The brake pedal and master cylinder

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

The brake pedal works all four brakes at once. The master cylinder sends pressure through the fluid in the pipes.

**Goals**
- Pedal pair -- `pedal-pair`
- next: Foot brake -- `foot-brake`
- Master cylinder with reservoir -- `master-cylinder-with-reservoir`

**Items**

- `pedal-bracket` Pedal bracket
  - icon: ![Pedal bracket](assets/items/23-a.webp)

  ---

  {Side cheeks with matching holes.}

- `pedal-shaft` Pedal shaft
  - icon: ![Pedal shaft](assets/items/23-b.webp)

  ---

  {Long steel pin.}

- `brake-pedal` Brake pedal
  - icon: ![Brake pedal](assets/items/23-c.webp)

  ---

  {Round pad on a long lever with a short tail below the pivot.}

- `clutch-pedal` Clutch pedal
  - icon: ![Clutch pedal](assets/items/23-d.webp)

  ---

  {Second lever with a cable eye.}

- `master-cylinder` Master cylinder
  - icon: ![Master cylinder](assets/items/23-e.webp)

  ---

  {Cutaway cylinder with a round opening at each end.}

- `master-cylinder-return-spring` Return spring
  - icon: ![Return spring](assets/items/23-f.webp)

  ---

  {Long light coil.}

- `pressure-piston` Pressure piston
  - icon: ![Pressure piston](assets/items/23-g.webp)

  ---

  {Rubber cup and pushrod.}

- `brake-fluid-reservoir` Reservoir
  - icon: ![Reservoir](assets/items/23-h.webp)

  ---

  {Cream pot with a red lid.}

- `brake-pipes` Brake pipes
  - icon: ![Brake pipes](assets/items/23-i.webp)

  ---

  {Metal tube branching at a union.}

- `pedal-pivot` Pedal pivot
  - icon: ![Pedal pivot](assets/items/23-1.webp)

  ---

  {Shaft spans the cheeks.}

- `brake-lever` Brake lever
  - icon: ![Brake lever](assets/items/23-2.webp)

  ---

  {The pedal stands upright on the shaft.}

- `pedal-pair` Pedal pair
  - icon: ![Pedal pair](assets/items/23-3.webp)

  ---

  {The clutch and brake pedals sit side by side on one shaft. The brake lever extends below it.}

- `sprung-bore` Sprung bore
  - icon: ![Sprung bore](assets/items/23-4.webp)

  ---

  {Coil at the closed end.}

- `pressure-cylinder` Pressure cylinder
  - icon: ![Pressure cylinder](assets/items/23-5.webp)

  ---

  {Pushrod sticks out behind the cup.}

- `master-cylinder-with-reservoir` Master cylinder with reservoir
  - icon: ![Master cylinder with reservoir](assets/items/23-6.webp)

  Look for a tiny hole below the reservoir. As soon as the rubber cup passes it, the pedal can build up pressure in the brake pipes.

  ---

  {The reservoir screws into the cylinder wall. A narrow passage opens just ahead of the black rubber cup.}

- `pedals-with-master-cylinder` Pedals with master cylinder
  - icon: ![Pedals with master cylinder](assets/items/23-7.webp)

  ---

  {Pushrod meets the brake pedal.}

- `foot-brake` Foot brake
  - icon: ![Foot brake](assets/items/23-8.webp)
  - from chapter `engine-and-controls` icon: ![Foot brake](assets/items/25-g.webp)

  ---

  {One pedal swings, its rod pushing a cup down the bore towards a branched line.}

  **Foot brake**

  ![Foot brake](assets/items/23-8.webp)

  The brake pedal gives the driver leverage over a piston in the master cylinder. The pressure it creates travels through the fluid to all four brakes. At each drum that pressure acts across the whole face of each piston to spread the shoes.

- `clutch-lever` Clutch lever
  - icon: ![Clutch lever](assets/items/23-9.webp)

  ---

  {Lever on the left end of the shaft.}

- `sprung-bore-with-reservoir` Sprung bore with reservoir
  - icon: ![Sprung bore with reservoir](assets/items/23-k.webp)

  ---

  {The brass union on the reservoir sits on the raised seat of the cylinder.}

- `piped-master-cylinder` Piped master cylinder
  - icon: ![Piped master cylinder](assets/items/23-l.webp)

  ---

  {Pipes leave the end of the cylinder below the reservoir.}

**Combinations**
- `pedal-shaft` [consume] + `pedal-bracket` [consume] -> `pedal-pivot`
- `brake-pedal` [consume] + `pedal-pivot` [consume] -> `brake-lever`
- `clutch-pedal` [consume] + `brake-lever` [consume] -> `pedal-pair`
- `master-cylinder-return-spring` [consume] + `master-cylinder` [consume] -> `sprung-bore`
- `pressure-piston` [consume] + `sprung-bore` [consume] -> `pressure-cylinder`
- `brake-fluid-reservoir` [consume] + `pressure-cylinder` [consume] -> `master-cylinder-with-reservoir`
- `master-cylinder-with-reservoir` [consume] + `pedal-pair` [consume] -> `pedals-with-master-cylinder`
- `brake-pipes` [consume] + `pedals-with-master-cylinder` [consume] -> `foot-brake`
- `clutch-pedal` [consume] + `pedal-pivot` [consume] -> `clutch-lever`
- `brake-pedal` [consume] + `clutch-lever` [consume] -> `pedal-pair`
- `brake-fluid-reservoir` [consume] + `sprung-bore` [consume] -> `sprung-bore-with-reservoir`
- `pressure-piston` [consume] + `sprung-bore-with-reservoir` [consume] -> `master-cylinder-with-reservoir`
- `brake-pipes` [consume] + `master-cylinder-with-reservoir` [consume] -> `piped-master-cylinder`
- `piped-master-cylinder` [consume] + `pedal-pair` [consume] -> `foot-brake`


## `handbrake` The handbrake

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le frein à main*

The handbrake pulls on the two front brakes by cable. It needs no brake fluid.

**Goals**
- Handbrake pull -- `handbrake-pull`
- next: Parking brake -- `parking-brake`
- Cable expander -- `cable-expander`

**Items**

- `handbrake-slide` Handbrake slide
  - icon: ![Handbrake slide](assets/items/24-a.webp)

  ---

  {Long toothed strip.}

- `handbrake-pawl` Pawl
  - icon: ![Pawl](assets/items/24-b.webp)

  ---

  {Hook on a pivot.}

- `catch-spring` Catch spring
  - icon: ![Catch spring](assets/items/24-c.webp)

  ---

  {Spring clip bent over at both ends.}

- `handbrake-handle` Handle
  - icon: ![Handle](assets/items/24-d.webp)

  ---

  {Bent black grip.}

- `relay-lever` Relay lever
  - icon: ![Relay lever](assets/items/24-e.webp)

  ---

  {Long lever with two cable eyes near the lower pivot.}

- `brake-cable` Brake cable
  - icon: ![Brake cable](assets/items/24-f.webp)

  ---

  {Wire in a sleeve with a loop at each end.}

- `shoe-lever` Shoe lever
  - icon: ![Shoe lever](assets/items/24-g.webp)

  ---

  {Narrow lever on a pivot.}

- `brake-shoe-spreader` Spreader
  - icon: ![Spreader](assets/items/24-h.webp)

  ---

  {Bar with forked ends.}

- `handbrake-ratchet` Ratchet
  - icon: ![Ratchet](assets/items/24-1.webp)

  ---

  {Hook engages a tooth.}

- `sprung-ratchet` Sprung ratchet
  - icon: ![Sprung ratchet](assets/items/24-2.webp)

  ---

  {The clip bears down on the catch.}

- `handbrake-pull` Handbrake pull
  - icon: ![Handbrake pull](assets/items/24-3.webp)

  ---

  {A bent grip projects from the slide. A pale spring arches over the pawl at the teeth.}

- `expander` Expander
  - icon: ![Expander](assets/items/24-4.webp)

  ---

  {Forked bar rests on the lever.}

- `cable-expander` Cable expander
  - icon: ![Cable expander](assets/items/24-5.webp)

  ---

  {The cable meets the tip of a short lever. A forked bar projects from its pivot.}

- `lever-with-both-cables` Lever with both cables
  - icon: ![Lever with both cables](assets/items/24-6.webp)

  ---

  {Two cables leave the short end of the lever.}

- `parking-brake` Parking brake
  - icon: ![Parking brake](assets/items/24-7.webp)
  - from chapter `engine-and-controls` icon: ![Parking brake](assets/items/25-h.webp)

  ---

  {The pull attaches to the long end of the lever.}

  **Parking brake**

  ![Parking brake](assets/items/24-7.webp)

  The 2CV’s handbrake, *le frein à main*, works on the front wheels. The handle travels farther than the cable ends, giving the driver extra leverage. A catch holds the slide so the cables stay taut after the driver lets go.

- `cabled-lever` Cabled lever
  - icon: ![Cabled lever](assets/items/24-8.webp)

  ---

  {Cable ends at a short pivoted arm.}

- `handle-and-pawl-on-slide` Handle and pawl on slide
  - icon: ![Handle and pawl on slide](assets/items/24-j.webp)

  ---

  {Bent grip at the end of the slide, with the catch exposed.}

**Combinations**
- `handbrake-pawl` [consume] + `handbrake-slide` [consume] -> `handbrake-ratchet`
- `catch-spring` [consume] + `handbrake-ratchet` [consume] -> `sprung-ratchet`
- `handbrake-handle` [consume] + `sprung-ratchet` [consume] -> `handbrake-pull`
- `shoe-lever` [consume] + `brake-shoe-spreader` [consume] -> `expander`
- `expander` [consume] + `brake-cable` [consume] -> `cable-expander`
- `cable-expander` [consume] + `relay-lever` [consume] -> `lever-with-both-cables`
- `lever-with-both-cables` [consume] + `handbrake-pull` [consume] -> `parking-brake`
- `shoe-lever` [consume] + `brake-cable` [consume] -> `cabled-lever`
- `brake-shoe-spreader` [consume] + `cabled-lever` [consume] -> `cable-expander`
- `handbrake-handle` [consume] + `handbrake-ratchet` [consume] -> `handle-and-pawl-on-slide`
- `catch-spring` [consume] + `handle-and-pawl-on-slide` [consume] -> `handbrake-pull`


## `engine-and-controls` Fitting the engine and controls

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La traction avant*

The front wheels pull the car along. The engine and gearbox sit just over them.

**Goals**
- Front drive with release -- `front-drive-with-release`
- next: Rolling chassis -- `working-chassis`
- Pedal box -- `pedal-box`

**Items**

- `release-fork` Release fork
  - icon: ![Release fork](assets/items/25-a.webp)

  ---

  {Fork with two short prongs and an eye at the other end.}

- `graphite-ring` Graphite ring
  - icon: ![Graphite ring](assets/items/25-b.webp)

  ---

  {Dark annulus in a holder.}

- `clutch-cable` Clutch cable
  - icon: ![Clutch cable](assets/items/25-c.webp)

  ---

  {Flexible line with a small ring on the end.}

- `accelerator` Accelerator
  - icon: ![Accelerator](assets/items/25-i.webp)

  ---

  {Slim pedal and a long rod.}

- `release-bearing-and-fork` Release bearing and fork
  - icon: ![Release bearing and fork](assets/items/25-1.webp)

  ---

  {The prongs cradle the ring.}

- `clutch-release` Clutch release
  - icon: ![Clutch release](assets/items/25-2.webp)

  ---

  {The fork holds a dark ring at one end and the cable at the other.}

- `front-drive-with-release` Front drive with release
  - icon: ![Front drive with release](assets/items/25-3.webp)

  ---

  {Dark ring in the bell mouth.}

- `pedal-box` Pedal box
  - icon: ![Pedal box](assets/items/25-4.webp)

  ---

  {A narrow accelerator beside two round pedals, on the driver’s right.}

- `power-unit` Power unit
  - icon: ![Power unit](assets/items/25-5.webp)

  ---

  {The fan faces out and the clutch disappears into the gearbox housing.}

- `powered-platform` Powered platform
  - icon: ![Powered platform](assets/items/25-6.webp)

  ---

  {Twin across the nose and shafts to both hubs.}

- `powered-chassis-with-pedals` Chassis with pedals
  - icon: ![Chassis with pedals](assets/items/25-7.webp)

  ---

  {Three pedals stand behind the engine and gearbox. A dark cable runs from the pedals to the clutch fork.}

- `working-chassis` Rolling chassis
  - icon: ![Rolling chassis](assets/items/25-8.webp)
  - from chapter `final-assembly` icon: ![Rolling chassis](assets/items/37-a.webp)

  The 2CV takes its name from its French tax rating, *deux chevaux*. The engine develops nine horsepower.

  ---

  {Three pedals rise below the steering wheel. Two sleeved cables branch out from the handbrake lever.}

  **Rolling chassis**

  ![The tank between the rear rails and the petrol line running forward to the pump](assets/chassis-fuel.webp)

  Look between the frame rails at the back. The dipstick marks the filler neck of the petrol tank. Follow the copper pipe from the other opening all the way to the pump on the engine.

  The name *deux chevaux* comes from the car’s French tax rating of two horsepower. The engine actually delivers nine. It drives the front wheels through the clutch and gearbox, leaving the floor clear of a long propeller shaft.

- `powered-chassis-with-handbrake` Chassis with handbrake
  - icon: ![Chassis with handbrake](assets/items/25-9.webp)

  ---

  {Cables lead to the two drums.}

- `fork-with-cable` Fork with cable
  - icon: ![Fork with cable](assets/items/25-j.webp)

  ---

  {A cable at the outer end of the fork.}

- `platform-with-pedals` Platform with pedals
  - icon: ![Platform with pedals](assets/items/25-k.webp)

  ---

  {Three pedals rise above the chassis.}

**Combinations**
- `graphite-ring` [consume] + `release-fork` [consume] -> `release-bearing-and-fork`
- `clutch-cable` [consume] + `release-bearing-and-fork` [consume] -> `clutch-release`
- `clutch-release` [consume] + `front-drive` [consume] -> `front-drive-with-release`
- `accelerator` [consume] + `foot-brake` [consume] -> `pedal-box`
- `twin-with-clutch` [consume] + `front-drive-with-release` [consume] -> `power-unit`
- `power-unit` [consume] + `equipped-platform` [consume] -> `powered-platform`
- `pedal-box` [consume] + `powered-platform` [consume] -> `powered-chassis-with-pedals`
- `parking-brake` [consume] + `powered-chassis-with-pedals` [consume] -> `working-chassis`
- `parking-brake` [consume] + `powered-platform` [consume] -> `powered-chassis-with-handbrake`
- `pedal-box` [consume] + `powered-chassis-with-handbrake` [consume] -> `working-chassis`
- `clutch-cable` [consume] + `release-fork` [consume] -> `fork-with-cable`
- `graphite-ring` [consume] + `fork-with-cable` [consume] -> `clutch-release`
- `pedal-box` [consume] + `equipped-platform` [consume] -> `platform-with-pedals`
- `power-unit` [consume] + `platform-with-pedals` [consume] -> `powered-chassis-with-pedals`


## `electric-starter` The electric starter

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La tirette du démarreur*

The key switches on the ignition. To turn the engine over, the driver pulls a knob on the dashboard.

**Goals**
- Pull starter -- `pull-starter`
- next: Starting circuit -- `starting-circuit`
- Battery with lead -- `battery-with-lead`

**Items**

- `starter-case` Starter case
  - icon: ![Starter case](assets/items/26-a.webp)

  ---

  {Cylindrical case with an open end.}

- `starter-armature` Starter armature
  - icon: ![Starter armature](assets/items/26-b.webp)

  ---

  {Copper drum on a long shaft.}

- `starter-brush-plate` Brush plate
  - icon: ![Brush plate](assets/items/26-c.webp)

  ---

  {Flat end with two carbon blocks.}

- `starter-pinion` Starter pinion
  - icon: ![Starter pinion](assets/items/26-d.webp)

  ---

  {Small gear on a sleeve.}

- `battery-case` Battery case
  - icon: ![Battery case](assets/items/26-e.webp)

  ---

  {Box divided into three wells.}

- `battery-cell` Cell
  - icon: ![Cell](assets/items/26-f.webp)

  ---

  {Stack of plates with two projecting tabs.}

- `cell-link` Cell link
  - icon: ![Cell link](assets/items/26-g.webp)

  ---

  {Heavy lead bridge.}

- `pull-switch` Pull switch
  - icon: ![Pull switch](assets/items/26-h.webp)

  ---

  {A switch with a long fork.}

- `battery-lead` Battery lead
  - icon: ![Battery lead](assets/items/26-i.webp)

  ---

  {Thick insulated cable with a clamp.}

- `rotor-in-starter` Rotor in starter
  - icon: ![Rotor in starter](assets/items/26-1.webp)

  ---

  {Shaft projects through the field.}

- `starter-motor` Electric motor
  - icon: ![Electric motor](assets/items/26-2.webp)

  ---

  {Brushes touch the copper end.}

- `geared-starter` Geared starter
  - icon: ![Geared starter](assets/items/26-3.webp)

  ---

  {Small gear on the end opposite the brushes.}

- `filled-battery` Filled battery
  - icon: ![Filled battery](assets/items/26-4.webp)

  ---

  {Plate stacks in three wells.}

- `six-volt-battery` Six-volt battery
  - icon: ![Six-volt battery](assets/items/26-5.webp)

  ---

  {Two short bridges join neighbouring cells. The red and black posts are clear.}

- `battery-with-lead` Battery with lead
  - icon: ![Battery with lead](assets/items/26-6.webp)

  ---

  {Clamp grips the red positive post.}

- `pull-starter` Pull starter
  - icon: ![Pull starter](assets/items/26-7.webp)

  ---

  {A fork reaches down from the switch on top of the motor to the small gear on the shaft.}

- `starting-circuit` Starting circuit
  - icon: ![Starting circuit](assets/items/26-8.webp)
  - from chapter `electrical-system` icon: ![Starting circuit](assets/items/35-h.webp)

  ---

  {The heavy lead connects the red post to the switch on the starter.}

  **Starting circuit**

  ![Starting circuit](assets/items/26-8.webp)

  Turning the key on this 2CV will give you a spark once the engine turns. It takes a separate pull on *la tirette*, the dashboard knob, to connect the six-volt battery to the starter motor. Its small gear turns the big toothed ring on the flywheel.

- `motor-with-switch` Motor with switch
  - icon: ![Motor with switch](assets/items/26-k.webp)

  ---

  {Brushes around the shaft below the pull switch.}

**Combinations**
- `starter-armature` [consume] + `starter-case` [consume] -> `rotor-in-starter`
- `starter-brush-plate` [consume] + `rotor-in-starter` [consume] -> `starter-motor`
- `starter-pinion` [consume] + `starter-motor` [consume] -> `geared-starter`
- `battery-cell` [consume] + `battery-case` [consume] -> `filled-battery`
- `cell-link` [consume] + `filled-battery` [consume] -> `six-volt-battery`
- `battery-lead` [consume] + `six-volt-battery` [consume] -> `battery-with-lead`
- `pull-switch` [consume] + `geared-starter` [consume] -> `pull-starter`
- `battery-with-lead` [consume] + `pull-starter` [consume] -> `starting-circuit`
- `pull-switch` [consume] + `starter-motor` [consume] -> `motor-with-switch`
- `starter-pinion` [consume] + `motor-with-switch` [consume] -> `pull-starter`


## `adjustable-headlamps` Adjustable headlamps

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

A boot full of potatoes makes the headlamps point too high. One knob on the dashboard lowers both beams.

**Goals**
- Headlamp -- `headlamp`
- next: Adjustable headlamps -- `paired-headlamps`
- Adjuster -- `headlamp-adjuster`

**Items**

- `lamp-bowl` Lamp bowl
  - icon: ![Lamp bowl](assets/items/27-a.webp)

  ---

  {Deep round shell.}

- `reflector` Reflector
  - icon: ![Reflector](assets/items/27-b.webp)

  ---

  {Silver dish with a centre hole.}

- `headlamp-bulb` Bulb
  - icon: ![Bulb](assets/items/27-c.webp)

  ---

  {Glass pear on a metal base.}

- `lens-and-rim` Lens and rim
  - icon: ![Lens and rim](assets/items/27-d.webp)

  ---

  {Fluted glass in a bright ring.}

- `lamp-bar` Lamp bar
  - icon: ![Lamp bar](assets/items/27-e.webp)

  ---

  {Cross tube on pivoting feet.}

- `adjusting-lever` Adjusting lever
  - icon: ![Adjusting lever](assets/items/27-f.webp)

  ---

  {Short crank with a threaded eye.}

- `adjusting-rod` Adjusting rod
  - icon: ![Adjusting rod](assets/items/27-g.webp)

  ---

  {Long threaded stem.}

- `headlamp-adjusting-knob` Knob
  - icon: ![Knob](assets/items/27-h.webp)

  ---

  {Fluted black wheel.}

- `silvered-bowl` Silvered bowl
  - icon: ![Silvered bowl](assets/items/27-1.webp)

  ---

  {Silver dish inside the shell.}

- `lamp-with-bulb` Lamp with bulb
  - icon: ![Lamp with bulb](assets/items/27-2.webp)

  ---

  {The bulb sits in a silver reflector inside the grey lamp bowl.}

- `headlamp` Headlamp
  - icon: ![Headlamp](assets/items/27-3.webp)

  ---

  {Bright rim holds the patterned glass.}

- `tilting-bar` Tilting bar
  - icon: ![Tilting bar](assets/items/27-4.webp)

  ---

  {A lever hangs from the cross tube, with a round eye at its foot.}

- `headlamp-adjuster` Adjuster
  - icon: ![Adjuster](assets/items/27-5.webp)

  ---

  {Knob caps the long stem.}

- `adjustable-bar` Adjustable bar
  - icon: ![Adjustable bar](assets/items/27-6.webp)

  ---

  {The threaded tip projects through the eye of the lever.}

- `paired-headlamps` Adjustable headlamps
  - icon: ![Adjustable headlamps](assets/items/27-7.webp)
  - from chapter `bonnet-and-front-wings` icon: ![Adjustable headlamps](assets/items/34-i.webp)

  Citroën supplied one tubular spanner for adjusting the headlamps, changing the spark plugs and undoing the drain plugs on the engine and gearbox.

  ---

  {The adjuster screw moves the lever beneath the bar. Both round lamps tip together.}

  **Adjustable headlamps**

  ![Adjustable headlamps](assets/items/27-7.webp)

  A heavy load in the boot lowers the back of the car and points the beams upwards. The driver can lower both beams together with the knob on the dashboard. The tool kit included a tubular spanner for setting up the lamps. It also fitted the spark plugs and the engine and gearbox drain plugs.

- `reflector-with-bulb` Reflector with bulb
  - icon: ![Reflector with bulb](assets/items/27-8.webp)

  ---

  {Bulb sits in the dish.}

- `lamps-with-tilt-lever` Lamps with tilt lever
  - icon: ![Lamps with tilt lever](assets/items/27-j.webp)

  ---

  {A short lever hangs between the headlamps.}

**Combinations**
- `reflector` [consume] + `lamp-bowl` [consume] -> `silvered-bowl`
- `headlamp-bulb` [consume] + `silvered-bowl` [consume] -> `lamp-with-bulb`
- `lens-and-rim` [consume] + `lamp-with-bulb` [consume] -> `headlamp`
- `adjusting-lever` [consume] + `lamp-bar` [consume] -> `tilting-bar`
- `headlamp-adjusting-knob` [consume] + `adjusting-rod` [consume] -> `headlamp-adjuster`
- `headlamp-adjuster` [consume] + `tilting-bar` [consume] -> `adjustable-bar`
- `headlamp` [consume] + `adjustable-bar` [consume] -> `paired-headlamps`
- `headlamp-bulb` [consume] + `reflector` [consume] -> `reflector-with-bulb`
- `reflector-with-bulb` [consume] + `lamp-bowl` [consume] -> `lamp-with-bulb`
- `headlamp` [consume] + `tilting-bar` [consume] -> `lamps-with-tilt-lever`
- `headlamp-adjuster` [consume] + `lamps-with-tilt-lever` [consume] -> `paired-headlamps`


## `speedometer-assembly` The speedometer

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le compteur de vitesse*

A brass gear on the gearbox output turns a flexible cable. At the other end, a needle shows the driver how fast the car is going.

**Goals**
- Counting instrument -- `counting-instrument`
- next: Speedometer -- `speedometer-with-cable`
- Speed cable -- `speed-cable`

**Items**

- `speedometer-case` Speedometer case
  - icon: ![Speedometer case](assets/items/28-a.webp)

  ---

  {Round shell with a rear boss.}

- `speedometer-magnet` Magnet
  - icon: ![Magnet](assets/items/28-b.webp)

  ---

  {Two-pole rotor on a short stem.}

- `drag-cup` Drag cup
  - icon: ![Drag cup](assets/items/28-c.webp)

  ---

  {The front of the cup is cut away on either side of the spindle.}

- `speedometer-hairspring` Hairspring
  - icon: ![Hairspring](assets/items/28-d.webp)

  ---

  {Flat spiral with a central eye.}

- `speedometer-dial` Dial
  - icon: ![Dial](assets/items/28-e.webp)

  ---

  {Pale disc with a scale and a rectangular window.}

- `speedometer-pointer` Pointer
  - icon: ![Pointer](assets/items/28-f.webp)

  ---

  {Fine red needle.}

- `speedometer-cable-core` Cable core and pinion
  - icon: ![Cable core and pinion](assets/items/28-g.webp)

  ---

  {A flexible shaft with a square tip and a small brass gear at the other end.}

- `speedometer-cable-sheath` Cable sheath
  - icon: ![Cable sheath](assets/items/28-h.webp)

  ---

  {A bent black sleeve cut open between two brass nuts.}

- `odometer` Odometer
  - icon: ![Odometer](assets/items/28-i.webp)

  ---

  {Row of small number drums.}

- `magnetic-drive` Magnetic drive
  - icon: ![Magnetic drive](assets/items/28-1.webp)

  ---

  {Rotor in the round case.}

- `speed-cup` Speed cup
  - icon: ![Speed cup](assets/items/28-2.webp)

  The magnet spins inside the cup without touching it. It sets up tiny electric currents in the metal. Their magnetic field drags the cup round.

  ---

  {The tips of the red magnet stop short of the copper rim.}

- `sprung-instrument` Sprung instrument
  - icon: ![Sprung instrument](assets/items/28-3.webp)

  ---

  {Spiral surrounds the spindle.}

- `counting-instrument` Counting instrument
  - icon: ![Counting instrument](assets/items/28-4.webp)

  ---

  {A spiral spring curls round the spindle above the row of number drums.}

- `dial-without-pointer` Dial without pointer
  - icon: ![Dial without pointer](assets/items/28-5.webp)

  ---

  {The window in the dial lines up with the number drums.}

- `speed-cable` Speed cable
  - icon: ![Speed cable](assets/items/28-6.webp)

  ---

  {The shaft shows between the brass nuts. A small gear sits at the lower end.}

- `speedometer` Speedometer head
  - icon: ![Speedometer head](assets/items/28-7.webp)

  ---

  {Red needle over a pale scale.}

- `speedometer-with-cable` Speedometer
  - icon: ![Speedometer](assets/items/28-8.webp)
  - from chapter `windscreen-wipers` icon: ![Speedometer](assets/items/29-h.webp)

  ---

  {The brass gear turns steadily and the needle holds at 16 km/h. The cable runs up from the gear and curves into the back of the dial.}

  **Speedometer**

  ![Speedometer](assets/items/28-8.webp)

  The gearbox output turns a flexible cable. At the back of the speedometer, the cable spins a magnet inside a cup. The magnetic pull turns the cup and its needle against a fine spring. Rev the engine at a standstill and the needle stays at zero.

- `cup-with-mileage-counter` Cup with mileage counter
  - icon: ![Cup with mileage counter](assets/items/28-9.webp)

  ---

  {Small wheels below the spindle.}

- `cabled-dial` Cabled dial
  - icon: ![Cabled dial](assets/items/28-o.webp)

  ---

  {Cable behind the dial with the pointer still to fit.}

**Combinations**
- `speedometer-magnet` [consume] + `speedometer-case` [consume] -> `magnetic-drive`
- `drag-cup` [consume] + `magnetic-drive` [consume] -> `speed-cup`
- `speedometer-hairspring` [consume] + `speed-cup` [consume] -> `sprung-instrument`
- `odometer` [consume] + `sprung-instrument` [consume] -> `counting-instrument`
- `speedometer-dial` [consume] + `counting-instrument` [consume] -> `dial-without-pointer`
- `speedometer-cable-core` [consume] + `speedometer-cable-sheath` [consume] -> `speed-cable`
- `speedometer-pointer` [consume] + `dial-without-pointer` [consume] -> `speedometer`
- `speed-cable` [consume] + `speedometer` [consume] -> `speedometer-with-cable`
- `odometer` [consume] + `speed-cup` [consume] -> `cup-with-mileage-counter`
- `speedometer-hairspring` [consume] + `cup-with-mileage-counter` [consume] -> `counting-instrument`
- `speed-cable` [consume] + `dial-without-pointer` [consume] -> `cabled-dial`
- `speedometer-pointer` [consume] + `cabled-dial` [consume] -> `speedometer-with-cable`


## `windscreen-wipers` The windscreen wipers

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Les essuie-glaces*

The cable from the gearbox drives both the speedometer and the windscreen wipers. What happens at a red light in the rain?

**Goals**
- Two-way wiper drive -- `two-way-wiper-drive`
- next: Cable-driven wipers -- `speedometer-and-wipers`
- Linked blades -- `linked-blades`

**Items**

- `wiper-box` Wiper box
  - icon: ![Wiper box](assets/items/29-a.webp)

  ---

  {A small casting with a spiral gear above the cable socket.}

- `reduction-wheel` Reduction wheel
  - icon: ![Reduction wheel](assets/items/29-b.webp)

  ---

  {Large gear with an off-centre pin.}

- `wiper-drive-clutch` Drive clutch
  - icon: ![Drive clutch](assets/items/29-c.webp)

  ---

  {Sliding collar with a spring.}

- `manual-wiper-knob` Hand knob
  - icon: ![Hand knob](assets/items/29-d.webp)

  ---

  {Small wheel on a shaft.}

- `wiper-arm` Wiper arm
  - icon: ![Wiper arm](assets/items/29-e.webp)

  ---

  {Thin arm on a short crank.}

- `wiper-blade` Blade
  - icon: ![Blade](assets/items/29-f.webp)

  ---

  {Slim black strip in a channel.}

- `cross-link` Cross link
  - icon: ![Cross link](assets/items/29-g.webp)

  ---

  {Slender link with an eye at each end.}

- `wiper-gearing` Wiper gearing
  - icon: ![Wiper gearing](assets/items/29-1.webp)

  ---

  {Pin projects from a large wheel.}

- `selectable-drive` Selectable drive
  - icon: ![Selectable drive](assets/items/29-2.webp)

  ---

  {A spring on the right connects to the collar in the middle.}

- `two-way-wiper-drive` Two-way wiper drive
  - icon: ![Two-way wiper drive](assets/items/29-3.webp)

  ---

  {Knob at the front of the housing.}

- `wiper` Wiper
  - icon: ![Wiper](assets/items/29-4.webp)

  ---

  {Long blade at the tip.}

- `linked-blades` Linked blades
  - icon: ![Linked blades](assets/items/29-5.webp)

  ---

  {Matching arms at either end of the bar.}

- `wiper-mechanism` Wiper mechanism
  - icon: ![Wiper mechanism](assets/items/29-6.webp)

  ---

  {Crank reaches one end of the link.}

- `speedometer-and-wipers` Cable-driven wipers
  - icon: ![Cable-driven wipers](assets/items/29-7.webp)
  - from chapter `dashboard-and-heater` icon: ![Cable-driven wipers](assets/items/36-g.webp)

  ---

  {The cable runs up from the small gear, through the left side of the wiper box and on to the dial. When the gear stops, both blades stop and the needle reads zero.}

  **Cable-driven wipers**

  ![Cable-driven wipers](assets/items/29-7.webp)

  One cable runs from the gearbox to the speedometer. A screw on that spinning cable also drives the wipers, *les essuie-glaces*.

  Pull the knob and the blades sweep faster as the car gathers speed. At a red light the cable stops.

  ![The marked knob works both blades while the cable and speedometer stand still](assets/wipers-by-hand.webp)

  Turn the same knob by hand and the blades sweep the glass again. Watch the mark on the knob turn while the little gear below the dial stays still.

- `drive-with-speedometer` Drive with speedometer
  - icon: ![Drive with speedometer](assets/items/29-9.webp)

  ---

  {The silver screw fits round the shaft between the brass nuts. The cable continues up to the dial.}

**Combinations**
- `reduction-wheel` [consume] + `wiper-box` [consume] -> `wiper-gearing`
- `wiper-drive-clutch` [consume] + `wiper-gearing` [consume] -> `selectable-drive`
- `manual-wiper-knob` [consume] + `selectable-drive` [consume] -> `two-way-wiper-drive`
- `wiper-blade` [consume] + `wiper-arm` [consume] -> `wiper`
- `wiper` [consume] + `cross-link` [consume] -> `linked-blades`
- `linked-blades` [consume] + `two-way-wiper-drive` [consume] -> `wiper-mechanism`
- `speedometer-with-cable` [consume] + `wiper-mechanism` [consume] -> `speedometer-and-wipers`
- `speedometer-with-cable` [consume] + `two-way-wiper-drive` [consume] -> `drive-with-speedometer`
- `linked-blades` [consume] + `drive-with-speedometer` [consume] -> `speedometer-and-wipers`


## `bench-seat` The bench seat

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La banquette*

The bench seat hangs on strips of webbing. The rubber loops at the ends stretch when you sit down.

**Goals**
- Removable bench -- `removable-bench`
- Sprung seat strap -- `sprung-seat-strap`

**Items**

- `bench-frame` Bench frame
  - icon: ![Bench frame](assets/items/30-a.webp)

  ---

  {Bent steel tubing with a rail down the middle.}

- `seat-strap` Seat strap
  - icon: ![Seat strap](assets/items/30-b.webp)

  ---

  {Long strip of canvas with a hem at each end.}

- `seat-strap-hook` Hook
  - icon: ![Hook](assets/items/30-c.webp)

  ---

  {Bent wire with a straight side to fit the hem.}

- `rubber-loop` Rubber loop
  - icon: ![Rubber loop](assets/items/30-d.webp)

  ---

  {Thick black ring.}

- `seat-cover` Seat cover
  - icon: ![Seat cover](assets/items/30-f.webp)

  ---

  {Two panels of quilted grey cloth curl over the front edge.}

- `seat-foot` Seat mounting foot
  - icon: ![Seat mounting foot](assets/items/30-g.webp)

  ---

  {Peg beneath a rubber pad.}

- `seat-catch` Rear catch
  - icon: ![Rear catch](assets/items/30-h.webp)

  ---

  {Curved hook on a pivot.}

- `hooked-seat-strap` Hooked seat strap
  - icon: ![Hooked seat strap](assets/items/30-1.webp)

  ---

  {Wire hooks through both hems.}

- `hook-and-loop` Hook and loop
  - icon: ![Hook and loop](assets/items/30-0.webp)

  ---

  {Black rubber ring through the bent wire.}

- `sprung-seat-strap` Sprung seat strap
  - icon: ![Sprung seat strap](assets/items/30-2.webp)

  On the front bench, 24 straps support the cushion and 20 shorter ones support your back.

  ---

  {Rubber loops on the hooks at both ends of the strap.}

- `frame-on-feet` Frame on feet
  - icon: ![Frame on feet](assets/items/30-k.webp)

  ---

  {Two pegs point down from the front bends.}

- `frame-with-catch` Frame with catch
  - icon: ![Frame with catch](assets/items/30-l.webp)

  ---

  {A hook hangs from the rear bend.}

- `sprung-seat-and-back` Sprung seat and back
  - icon: ![Sprung seat and back](assets/items/30-m.webp)

  ---

  {Straps span both halves of the seat and both halves of the backrest.}

- `frame-with-floor-fittings` Frame with floor fittings
  - icon: ![Frame with floor fittings](assets/items/30-q.webp)

  ---

  {Two pegs at the front and a hook at the rear.}

- `sprung-bench-on-feet` Sprung bench on feet
  - icon: ![Sprung bench on feet](assets/items/30-6.webp)

  ---

  {Two front pegs project below the frame. Straps fill both seat and backrest.}

- `sprung-bench-with-catch` Sprung bench with catch
  - icon: ![Sprung bench with catch](assets/items/30-r.webp)

  ---

  {A hook hangs at the rear of the frame. Straps fill both seat and backrest.}

- `covered-frame` Covered frame
  - icon: ![Covered frame](assets/items/30-u.webp)

  ---

  {Quilted cloth with rubber loops visible along the sides.}

- `sprung-bench-with-floor-fittings` Sprung bench with floor fittings
  - icon: ![Sprung bench with floor fittings](assets/items/30-9.webp)

  ---

  {Pegs and a hook below two sets of straps.}

- `upholstered-bench-on-feet` Upholstered bench on feet
  - icon: ![Upholstered bench on feet](assets/items/30-7.webp)

  ---

  {Grey cloth above the two front pegs.}

- `upholstered-bench-with-catch` Upholstered bench with catch
  - icon: ![Upholstered bench with catch](assets/items/30-v.webp)

  ---

  {Grey cloth with a hook below the backrest.}

- `removable-bench` Removable bench
  - icon: ![Removable bench](assets/items/30-8.webp)
  - from chapter `final-assembly` icon: ![Removable bench](assets/items/37-c.webp)

  At lunchtime, lift out the rear bench and set it on the grass. Take out the front one as well and there’s seating for four.

  ---

  {Two upholstered places on one frame with feet and a catch.}

  **Removable bench**

  ![Removable bench](assets/items/30-8.webp)

  Release the rear catch and lift the front feet of *la banquette* out of the floor. Take both benches out onto the grass and four people can sit down to a picnic.

  To adjust the front bench, the driver tipped it towards the steering wheel and moved the two pegs to a new position. The handbook reminded drivers to plug the hole left behind.

  Under the cushion, 24 canvas straps hang from wire hooks on rubber loops. Another 20 shorter straps support your back. The loops stretch as you sit down. Citroën warned that a tight or stiff slipcover could spoil the ride.

  The original *drap gris* was half wool, half cotton. The first checks appeared in March 1953.

**Combinations**
- `seat-strap-hook` [consume] + `seat-strap` [consume] -> `hooked-seat-strap`
- `rubber-loop` [consume] + `seat-strap-hook` [consume] -> `hook-and-loop`
- `rubber-loop` [consume] + `hooked-seat-strap` [consume] -> `sprung-seat-strap`
- `hook-and-loop` [consume] + `seat-strap` [consume] -> `sprung-seat-strap`
- `sprung-seat-strap` [consume] + `bench-frame` [consume] -> `sprung-seat-and-back`
- `seat-foot` [consume] + `bench-frame` [consume] -> `frame-on-feet`
- `sprung-seat-strap` [consume] + `frame-on-feet` [consume] -> `sprung-bench-on-feet`
- `seat-catch` [consume] + `bench-frame` [consume] -> `frame-with-catch`
- `sprung-seat-strap` [consume] + `frame-with-catch` [consume] -> `sprung-bench-with-catch`
- `seat-foot` [consume] + `frame-with-catch` [consume] -> `frame-with-floor-fittings`
- `sprung-seat-strap` [consume] + `frame-with-floor-fittings` [consume] -> `sprung-bench-with-floor-fittings`
- `seat-catch` [consume] + `frame-on-feet` [consume] -> `frame-with-floor-fittings`
- `seat-foot` [consume] + `sprung-seat-and-back` [consume] -> `sprung-bench-on-feet`
- `seat-catch` [consume] + `sprung-seat-and-back` [consume] -> `sprung-bench-with-catch`
- `seat-cover` [consume] + `sprung-seat-and-back` [consume] -> `covered-frame`
- `seat-foot` [consume] + `sprung-bench-with-catch` [consume] -> `sprung-bench-with-floor-fittings`
- `seat-catch` [consume] + `sprung-bench-on-feet` [consume] -> `sprung-bench-with-floor-fittings`
- `seat-foot` [consume] + `covered-frame` [consume] -> `upholstered-bench-on-feet`
- `seat-cover` [consume] + `sprung-bench-on-feet` [consume] -> `upholstered-bench-on-feet`
- `seat-catch` [consume] + `covered-frame` [consume] -> `upholstered-bench-with-catch`
- `seat-cover` [consume] + `sprung-bench-with-catch` [consume] -> `upholstered-bench-with-catch`
- `seat-foot` [consume] + `upholstered-bench-with-catch` [consume] -> `removable-bench`
- `seat-catch` [consume] + `upholstered-bench-on-feet` [consume] -> `removable-bench`
- `seat-cover` [consume] + `sprung-bench-with-floor-fittings` [consume] -> `removable-bench`

## `doors-and-windows` The doors and windows

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*« Œufs frais du jour »*

Fresh eggs laid today. The farmer who ordered this car wants a hen and the word *œufs* painted on the doors.

**Goals**
- Folding window -- `folding-window`
- next: Door pair -- `door-pair`
- Rear door with glass -- `rear-door-with-glass`

**Items**

- `front-door` Front door panel
  - icon: ![Front door panel](assets/items/31-a.webp)

  ---

  {Grey panel with a tall open frame and a white hen above the red letters ŒUFS.}

- `middle-pillar` Middle pillar
  - icon: ![Middle pillar](assets/items/31-b.webp)

  ---

  {Tall post with two hinge sections.}

- `door-lock` Lock
  - icon: ![Lock](assets/items/31-c.webp)

  ---

  {Sliding tongue in a case.}

- `door-handle` Handle
  - icon: ![Handle](assets/items/31-d.webp)

  ---

  {Bright lever on a square spindle.}

- `upper-door-glass` Upper glass
  - icon: ![Upper glass](assets/items/31-e.webp)

  ---

  {Shallow pane with a catch.}

- `lower-door-glass` Lower glass
  - icon: ![Lower glass](assets/items/31-f.webp)

  ---

  {Shallow pane with a small latch.}

- `folding-hinge` Folding hinge
  - icon: ![Folding hinge](assets/items/31-g.webp)

  ---

  {Horizontal channel.}

- `rear-door` Rear door
  - icon: ![Rear door](assets/items/31-h.webp)

  ---

  {Panel with a curved rear corner.}

- `rear-door-glass` Fixed glass
  - icon: ![Fixed glass](assets/items/31-i.webp)

  ---

  {Single curved pane in rubber.}

- `hanging-door` Hanging door
  - icon: ![Hanging door](assets/items/31-1.webp)

  ---

  {Hinge down the rear edge.}

- `door-latch` Door latch
  - icon: ![Door latch](assets/items/31-2.webp)

  ---

  {Lever enters the square opening.}

- `hanging-door-with-latch` Hanging door with latch
  - icon: ![Hanging door with latch](assets/items/31-3.webp)

  ---

  {Lever at the front edge and pillar at the rear.}

- `upper-window` Upper window
  - icon: ![Upper window](assets/items/31-4.webp)

  ---

  {Hinge on the lower edge.}

- `folding-window` Folding window
  - icon: ![Folding window](assets/items/31-5.webp)

  The bottom half of the window folds up and clips to the outside. There’s just room to rest an elbow on the door.

  ---

  {The lower pane tilts out from the hinge beneath the upper glass.}

- `rear-door-with-glass` Rear door with glass
  - icon: ![Rear door with glass](assets/items/31-6.webp)

  ---

  {Single pane fills the rear opening.}

- `hanging-door-with-window` Hanging door with window
  - icon: ![Hanging door with window](assets/items/31-9.webp)

  ---

  {Two panes above the painted hen and a pillar at the rear edge.}

- `fitted-front-door` Front door
  - icon: ![Front door](assets/items/31-7.webp)

  ---

  {A bright handle sits below the two panes. The lower pane folds up above the painted hen. The hinge pillar runs down the rear edge of the door.}

  **Front door**

  ![Front door](assets/items/31-7.webp)

  The front door hangs from its rear edge. The lower half of the window swings out and clips against the upper pane. That leaves room for an elbow on the sill and saves fitting a winding mechanism inside the door.

  Someone painted their business logo on this door. *Œufs* means eggs.

- `door-pair` Door pair
  - icon: ![Door pair](assets/items/31-8.webp)
  - from chapter `final-assembly` icon: ![Door pair](assets/items/37-f.webp)

  ---

  {Front and rear doors meet on a shared central hinge post.}

- `lower-window-with-hinge` Lower window with hinge
  - icon: ![Lower window with hinge](assets/items/31-0.webp)

  ---

  {The hinge runs along the top of the lower pane.}

- `panel-with-window` Door panel with window
  - icon: ![Door panel with window](assets/items/31-j.webp)

  ---

  {Two panes meet at a horizontal hinge above the hen. The front edge has no handle.}

- `panel-with-latch` Door panel with latch
  - icon: ![Door panel with latch](assets/items/31-k.webp)

  ---

  {A bright handle projects from the front edge beneath an empty window frame.}

- `glazed-panel-with-latch` Front door ready to hang
  - icon: ![Front door ready to hang](assets/items/31-l.webp)

  ---

  {A handle below two panes. The hinge edge stands free of the pillar.}

**Combinations**
- `door-handle` [consume] + `door-lock` [consume] -> `door-latch`
- `folding-hinge` [consume] + `upper-door-glass` [consume] -> `upper-window`
- `lower-door-glass` [consume] + `upper-window` [consume] -> `folding-window`
- `rear-door-glass` [consume] + `rear-door` [consume] -> `rear-door-with-glass`
- `middle-pillar` [consume] + `front-door` [consume] -> `hanging-door`
- `door-latch` [consume] + `hanging-door` [consume] -> `hanging-door-with-latch`
- `folding-window` [consume] + `hanging-door` [consume] -> `hanging-door-with-window`
- `folding-window` [consume] + `hanging-door-with-latch` [consume] -> `fitted-front-door`
- `door-latch` [consume] + `hanging-door-with-window` [consume] -> `fitted-front-door`
- `rear-door-with-glass` [consume] + `fitted-front-door` [consume] -> `door-pair`
- `folding-hinge` [consume] + `lower-door-glass` [consume] -> `lower-window-with-hinge`
- `upper-door-glass` [consume] + `lower-window-with-hinge` [consume] -> `folding-window`

- `folding-window` [consume] + `front-door` [consume] -> `panel-with-window`
- `door-latch` [consume] + `front-door` [consume] -> `panel-with-latch`
- `middle-pillar` [consume] + `panel-with-window` [consume] -> `hanging-door-with-window`
- `middle-pillar` [consume] + `panel-with-latch` [consume] -> `hanging-door-with-latch`
- `door-latch` [consume] + `panel-with-window` [consume] -> `glazed-panel-with-latch`
- `folding-window` [consume] + `panel-with-latch` [consume] -> `glazed-panel-with-latch`
- `middle-pillar` [consume] + `glazed-panel-with-latch` [consume] -> `fitted-front-door`

## `canvas-roof` The canvas roof

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*La capote en toile*

The canvas roof extends right over the luggage. Even the rear window fits into the cloth.

**Goals**
- Sealed header -- `sealed-header`
- next: Canvas roof -- `long-roof`
- Framed rear glass -- `framed-rear-glass`

**Items**

- `long-hood` Long hood
  - icon: ![Long hood](assets/items/32-a.webp)

  ---

  {Dark cloth curves down at the tail.}

- `roof-bow` Roof bow
  - icon: ![Roof bow](assets/items/32-b.webp)

  ---

  {Short view along a tubular support.}

- `front-crossbar` Front crossbar
  - icon: ![Front crossbar](assets/items/32-c.webp)

  ---

  {Straight rail with hooked ends.}

- `front-seal` Front seal
  - icon: ![Front seal](assets/items/32-d.webp)

  ---

  {Soft strip with a hollow lip.}

- `rear-window-frame` Rear window frame
  - icon: ![Rear window frame](assets/items/32-e.webp)

  ---

  {Small oblong frame.}

- `rear-window` Rear window
  - icon: ![Rear window](assets/items/32-f.webp)

  ---

  {Small pane with rounded corners.}

- `hood-tension-strap` Canvas roof strap
  - icon: ![Canvas roof strap](assets/items/32-g.webp)

  ---

  {Webbing with a ring.}

- `hood-hook` Rear hook
  - icon: ![Rear hook](assets/items/32-h.webp)

  ---

  {Curled metal tab.}

- `supported-canvas` Supported canvas
  - icon: ![Supported canvas](assets/items/32-1.webp)

  ---

  {Two bows under the cloth.}

- `sealed-header` Sealed header
  - icon: ![Sealed header](assets/items/32-2.webp)

  ---

  {Soft lip along the bar.}

- `roof-with-header` Roof with header
  - icon: ![Roof with header](assets/items/32-3.webp)

  ---

  {Bar across the front.}

- `pull-strap` Pull strap
  - icon: ![Pull strap](assets/items/32-4.webp)

  ---

  {Metal hook through the ring.}

- `framed-rear-glass` Framed rear glass
  - icon: ![Framed rear glass](assets/items/32-5.webp)

  To get at the luggage, roll up the end of the roof.

  ---

  {Pale glass fills the oblong.}

- `glazed-hood` Glazed hood
  - icon: ![Glazed hood](assets/items/32-6.webp)

  ---

  {A dark bar runs along the front edge of the canvas. A framed window fills the opening at the rear.}

- `long-roof` Canvas roof
  - icon: ![Canvas roof](assets/items/32-7.webp)
  - from chapter `final-assembly` icon: ![Canvas roof](assets/items/37-i.webp)

  ---

  {Two straps with hooks hang from the edge of the canvas below the rear window.}

  **Canvas roof**

  ![Canvas roof](assets/items/32-7.webp)

  The canvas roof rolls back halfway or all the way to the rear window. Below the glass, the same cloth forms the boot lid.

  The driver’s handbook asks you to use the two straps to open and close the boot. Pushing on the wooden bar left dirty handprints and wore out the canvas.

- `strapped-hood` Strapped hood
  - icon: ![Strapped hood](assets/items/32-8.webp)

  ---

  {A strap and hook at the tail of the canvas.}

- `canvas-with-rear-window` Canvas with rear window
  - icon: ![Canvas with rear window](assets/items/32-j.webp)

  ---

  {A small pane sits in the sloping tail of the cloth.}

- `bowed-roof-with-glass` Bowed roof with glass
  - icon: ![Bowed roof with glass](assets/items/32-l.webp)

  ---

  {Two bows lift the cloth ahead of the small window.}

**Combinations**
- `roof-bow` [consume] + `long-hood` [consume] -> `supported-canvas`
- `front-seal` [consume] + `front-crossbar` [consume] -> `sealed-header`
- `sealed-header` [consume] + `supported-canvas` [consume] -> `roof-with-header`
- `hood-hook` [consume] + `hood-tension-strap` [consume] -> `pull-strap`
- `rear-window` [consume] + `rear-window-frame` [consume] -> `framed-rear-glass`
- `framed-rear-glass` [consume] + `roof-with-header` [consume] -> `glazed-hood`
- `pull-strap` [consume] + `glazed-hood` [consume] -> `long-roof`
- `pull-strap` [consume] + `roof-with-header` [consume] -> `strapped-hood`
- `framed-rear-glass` [consume] + `strapped-hood` [consume] -> `long-roof`
- `framed-rear-glass` [consume] + `long-hood` [consume] -> `canvas-with-rear-window`
- `roof-bow` [consume] + `canvas-with-rear-window` [consume] -> `bowed-roof-with-glass`
- `framed-rear-glass` [consume] + `supported-canvas` [consume] -> `bowed-roof-with-glass`
- `sealed-header` [consume] + `bowed-roof-with-glass` [consume] -> `glazed-hood`


## `body-shell-fittings` The body shell

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

You’re looking forwards through the empty body. The flap below the windscreen lets in fresh air.

**Goals**
- Fresh air vent -- `adjustable-vent`
- next: Body with rear wings -- `body-with-rear-wings`
- Glazed windscreen -- `windscreen-with-rubber`

**Items**

- `body-shell` Body shell
  - icon: ![Body shell](assets/items/33-a.webp)

  ---

  {Open doorways between a short scuttle and solid rear quarters.}

- `vent-flap` Vent flap
  - icon: ![Vent flap](assets/items/33-b.webp)

  ---

  {Long hinged strip.}

- `flyscreen` Flyscreen
  - icon: ![Flyscreen](assets/items/33-c.webp)

  ---

  {Fine mesh in a narrow frame.}

- `vent-screw` Vent screw
  - icon: ![Vent screw](assets/items/33-d.webp)

  ---

  {Threaded rod and knob.}

- `windscreen` Windscreen
  - icon: ![Windscreen](assets/items/33-e.webp)

  ---

  {Broad slightly rounded pane.}

- `screen-rubber` Screen rubber
  - icon: ![Screen rubber](assets/items/33-f.webp)

  ---

  {Continuous black lip.}

- `rear-view-mirror` Rear-view mirror
  - icon: ![Rear-view mirror](assets/items/33-g.webp)

  ---

  {A small mirror on a curved stalk with a mounting foot.}

- `sun-visor` Sun visor
  - icon: ![Sun visor](assets/items/33-h.webp)

  ---

  {A hinged shade with a green label on its back.}

- `rear-wing` Rear wing
  - icon: ![Rear wing](assets/items/33-i.webp)

  ---

  {Skirt with a shallow wheel opening.}

- `screened-vent` Screened vent
  - icon: ![Screened vent](assets/items/33-1.webp)

  ---

  {Hinged strip covers the gauze.}

- `adjustable-vent` Fresh air vent
  - icon: ![Fresh air vent](assets/items/33-2.webp)

  ---

  {A screw reaches the flap as it tips away from the screen.}

  **Fresh air vent**

  ![Fresh air vent](assets/items/33-2.webp)

  A turn of the knob opens *le volet d’aération*, the flap just below the windscreen. As the car moves, fresh air comes in through a strip of fine mesh. The flies stay outside.

- `ventilated-shell` Ventilated shell
  - icon: ![Ventilated shell](assets/items/33-3.webp)

  ---

  {Slot below the screen opening.}

- `windscreen-with-rubber` Glazed windscreen
  - icon: ![Glazed windscreen](assets/items/33-4.webp)

  ---

  {Black edge around glass.}

- `shell-with-vent-and-windscreen` Glazed shell
  - icon: ![Glazed shell](assets/items/33-5.webp)

  ---

  {Windscreen above the flap.}

- `vented-shell-with-mirror` Body with mirror
  - icon: ![Body with mirror](assets/items/33-6.webp)

  ---

  {The stalk hangs from the centre of the top rail.}

- `body-with-mirror-and-visor` Passenger cabin
  - icon: ![Passenger cabin](assets/items/33-7.webp)

  *Mémento d’entretien*

  Fold down the driver’s sun visor and there’s a green label. Citroën put the essentials of the maintenance handbook there.

  ---

  {The shade hangs to the left of the mirror.}

  **Passenger cabin**

  ![Passenger cabin](assets/items/33-7.webp)

  The mirror and sun visor hang from the rail above the windscreen. Fold the visor down and there’s a green label. Citroën printed the essentials of the maintenance handbook on the back of the driver’s shade, *le pare-soleil*.

- `body-with-rear-wings` Body with rear wings
  - icon: ![Body with rear wings](assets/items/33-8.webp)
  - from chapter `final-assembly`: Empty body
  - from chapter `final-assembly` icon: ![Empty body](assets/items/37-b.webp)

  ---

  {Rear wings curve over the wheel openings. The doorways and roof are open.}

- `vented-shell-with-visor` Body with visor
  - icon: ![Body with visor](assets/items/33-9.webp)

  ---

  {The visor hangs from the driver’s side of the rail.}

- `shell-with-windscreen` Shell with windscreen
  - icon: ![Shell with windscreen](assets/items/33-j.webp)

  ---

  {A rubber rim surrounds the front glass.}

- `shell-with-screen-and-mirror` Glazed shell with mirror
  - icon: ![Glazed shell with mirror](assets/items/33-k.webp)

  ---

  {A small mirror hangs from the centre of the rail above the glass.}

- `shell-with-screen-and-visor` Glazed shell with visor
  - icon: ![Glazed shell with visor](assets/items/33-l.webp)

  ---

  {The visor with its green label hangs above the left side of the glass.}

- `shell-ready-for-its-vent` Shell ready for its vent
  - icon: ![Shell ready for its vent](assets/items/33-m.webp)

  ---

  {The mirror and visor hang above the glass. The slot below is still open.}

**Combinations**
- `vent-flap` [consume] + `flyscreen` [consume] -> `screened-vent`
- `vent-screw` [consume] + `screened-vent` [consume] -> `adjustable-vent`
- `adjustable-vent` [consume] + `body-shell` [consume] -> `ventilated-shell`
- `screen-rubber` [consume] + `windscreen` [consume] -> `windscreen-with-rubber`
- `windscreen-with-rubber` [consume] + `ventilated-shell` [consume] -> `shell-with-vent-and-windscreen`
- `rear-view-mirror` [consume] + `shell-with-vent-and-windscreen` [consume] -> `vented-shell-with-mirror`
- `sun-visor` [consume] + `vented-shell-with-mirror` [consume] -> `body-with-mirror-and-visor`
- `sun-visor` [consume] + `shell-with-vent-and-windscreen` [consume] -> `vented-shell-with-visor`
- `rear-view-mirror` [consume] + `vented-shell-with-visor` [consume] -> `body-with-mirror-and-visor`
- `rear-wing` [consume] + `body-with-mirror-and-visor` [consume] -> `body-with-rear-wings`
- `windscreen-with-rubber` [consume] + `body-shell` [consume] -> `shell-with-windscreen`
- `adjustable-vent` [consume] + `shell-with-windscreen` [consume] -> `shell-with-vent-and-windscreen`
- `rear-view-mirror` [consume] + `shell-with-windscreen` [consume] -> `shell-with-screen-and-mirror`
- `sun-visor` [consume] + `shell-with-windscreen` [consume] -> `shell-with-screen-and-visor`
- `sun-visor` [consume] + `shell-with-screen-and-mirror` [consume] -> `shell-ready-for-its-vent`
- `rear-view-mirror` [consume] + `shell-with-screen-and-visor` [consume] -> `shell-ready-for-its-vent`
- `adjustable-vent` [consume] + `shell-with-screen-and-mirror` [consume] -> `vented-shell-with-mirror`
- `adjustable-vent` [consume] + `shell-with-screen-and-visor` [consume] -> `vented-shell-with-visor`
- `adjustable-vent` [consume] + `shell-ready-for-its-vent` [consume] -> `body-with-mirror-and-visor`

## `bonnet-and-front-wings` The bonnet and front wings

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le capot*

The bonnet is made of thin sheet steel. Those long ribs stiffen it.

**Goals**
- Citroën grille -- `citroen-grille`
- next: Front bodywork -- `nose-with-headlamps`
- Wings and bumper -- `wings-and-bumper`

**Items**

- `bonnet` Bonnet
  - icon: ![Bonnet](assets/items/34-a.webp)

  ---

  {Long arched sheet with close ribs.}

- `grille-mesh` Grille mesh
  - icon: ![Grille mesh](assets/items/34-b.webp)

  ---

  {Tapered panel of fine wires.}

- `oval-trim` Oval trim
  - icon: ![Oval trim](assets/items/34-c.webp)

  ---

  {Bright upright oval.}

- `chevrons` Chevrons
  - icon: ![Chevrons](assets/items/34-d.webp)

  ---

  {Two stacked angles on a backing strip.}

- `hinge-strip` Hinge strip
  - icon: ![Hinge strip](assets/items/34-e.webp)

  ---

  {Continuous rolled edge.}

- `bumper-with-number-plate` Front bumper
  - icon: ![Front bumper](assets/items/34-f.webp)

  ---

  {Two brackets behind a slim grey blade. The black plate reads 375 BF 75.}

- `front-carrier-and-cheeks` Front carrier and cheeks
  - icon: ![Front carrier and cheeks](assets/items/34-g.webp)

  ---

  {Vented panels on a low support.}

- `front-wing` Front wing
  - icon: ![Front wing](assets/items/34-h.webp)

  ---

  {Bulging arch with a deep wheel opening.}

- `grille-with-oval` Grille with oval
  - icon: ![Grille with oval](assets/items/34-1.webp)

  ---

  {Oval at the top of the mesh.}

- `citroen-grille` Citroën grille
  - icon: ![Citroën grille](assets/items/34-2.webp)

  ---

  {Double angle in the oval.}

- `hinged-bonnet` Hinged bonnet
  - icon: ![Hinged bonnet](assets/items/34-3.webp)

  ---

  {Hinge along the high edge.}

- `hinged-bonnet-with-grille` Bonnet with grille
  - icon: ![Bonnet with grille](assets/items/34-4.webp)

  ---

  {Mesh closes the nose.}

- `wing-with-vents` Wing with vents
  - icon: ![Wing with vents](assets/items/34-5.webp)

  ---

  {Two curved wings on a common carrier.}

- `wings-and-bumper` Wings and bumper
  - icon: ![Wings and bumper](assets/items/34-6.webp)

  ---

  {The wings arch over the ends of the carrier. The number plate sits between them.}

- `front-panels` Front panels
  - icon: ![Front panels](assets/items/34-7.webp)

  ---

  {Deep arches flank the ribbed bonnet above the bumper.}

- `nose-with-headlamps` Front bodywork
  - icon: ![Front bodywork](assets/items/34-8.webp)
  - from chapter `final-assembly` icon: ![Front bodywork](assets/items/37-d.webp)

  Citroën liked to retell a joke from the 1948 Paris Motor Show. A journalist wanted to know whether the tin opener cost extra.

  ---

  {Pair of lamps on their own bar above the grille and number plate.}

  **Front bodywork**

  ![Front bodywork](assets/items/34-8.webp)

  The headlamps stand on a bar so the ribbed bonnet can lift between them, grille and all.

  The plate on the bumper reads 375 BF 75. In 1952 the last two digits identified the *département*. Here 75 meant the Seine, which included Paris and some of its suburbs. The 375 is a nod to the engine’s size in cubic centimetres.

  Citroën later told a story about the 2CV’s debut at the 1948 Paris Motor Show. A journalist asked whether the tin opener cost extra.

- `bonnet-with-grille` Bonnet with grille only
  - icon: ![Bonnet with grille only](assets/items/34-9.webp)

  ---

  {The chevrons sit on the ribbed nose.}

- `carrier-with-bumper` Carrier with bumper
  - icon: ![Carrier with bumper](assets/items/34-j.webp)

  ---

  {Two brackets hold a slim bumper across the front of the carrier.}

- `wings-with-headlamps` Wings with headlamps
  - icon: ![Wings with headlamps](assets/items/34-k.webp)

  ---

  {Two lamps stand on a bar between the wings. The space for the bonnet is open.}

**Combinations**
- `oval-trim` [consume] + `grille-mesh` [consume] -> `grille-with-oval`
- `chevrons` [consume] + `grille-with-oval` [consume] -> `citroen-grille`
- `hinge-strip` [consume] + `bonnet` [consume] -> `hinged-bonnet`
- `citroen-grille` [consume] + `hinged-bonnet` [consume] -> `hinged-bonnet-with-grille`
- `front-carrier-and-cheeks` [consume] + `front-wing` [consume] -> `wing-with-vents`
- `bumper-with-number-plate` [consume] + `wing-with-vents` [consume] -> `wings-and-bumper`
- `bumper-with-number-plate` [consume] + `front-carrier-and-cheeks` [consume] -> `carrier-with-bumper`
- `front-wing` [consume] + `carrier-with-bumper` [consume] -> `wings-and-bumper`
- `hinged-bonnet-with-grille` [consume] + `wings-and-bumper` [consume] -> `front-panels`
- `paired-headlamps` [consume] + `front-panels` [consume] -> `nose-with-headlamps`
- `paired-headlamps` [consume] + `wings-and-bumper` [consume] -> `wings-with-headlamps`
- `hinged-bonnet-with-grille` [consume] + `wings-with-headlamps` [consume] -> `nose-with-headlamps`
- `citroen-grille` [consume] + `bonnet` [consume] -> `bonnet-with-grille`
- `hinge-strip` [consume] + `bonnet-with-grille` [consume] -> `hinged-bonnet-with-grille`


## `electrical-system` The electrical system

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

Follow the longest branch of the wiring loom. It runs all the way back to the number plate lamp.

**Goals**
- Horn control -- `horn-control`
- next: Wiring and battery -- `wiring-and-battery`

**Items**

- `wiring-loom` Wiring loom
  - icon: ![Wiring loom](assets/items/35-a.webp)

  ---

  {Bound wires with branching ends.}

- `regulator` Regulator
  - icon: ![Regulator](assets/items/35-b.webp)

  ---

  {Shallow metal box with four terminals.}

- `horn` Horn
  - icon: ![Horn](assets/items/35-e.webp)

  ---

  {Round metal diaphragm with a ring of bolts and a mounting strip.}

- `lighting-stalk` Lighting stalk
  - icon: ![Lighting stalk](assets/items/35-f.webp)

  ---

  {Narrow lever with a push end.}

- `number-plate-lamp` Number plate lamp
  - icon: ![Number plate lamp](assets/items/35-g.webp)

  ---

  {Half-moon with a red window.}

- `regulated-loom` Regulated loom
  - icon: ![Regulated loom](assets/items/35-1.webp)

  ---

  {Four wires fan out to separate terminals.}

- `horn-control` Horn control
  - icon: ![Horn control](assets/items/35-4.webp)

  ---

  {A wire leads from the stalk to the horn.}

- `loom-with-controls` Loom with controls
  - icon: ![Loom with controls](assets/items/35-5.webp)

  ---

  {Switch wire joins the main branch.}

- `lighting-loom` Lighting loom
  - icon: ![Lighting loom](assets/items/35-6.webp)

  One bulb does two jobs. It shines red through the tail lamp and white through a clear window over the number plate.

  ---

  {The regulator, horn switch and red rear lamp each have a branch.}

  **Lighting loom**

  ![Lighting loom](assets/items/35-6.webp)

  The longest wire reaches the single lamp at the back of the 2CV. One bulb shines red through the curved lens at following traffic and white through a clear window onto the number plate.

- `loom-with-rear-lamp` Regulated loom with lamp
  - icon: ![Regulated loom with lamp](assets/items/35-7.webp)

  ---

  {A red lamp hangs from the longest branch. Four wires end at the regulator.}

- `wiring-and-battery` Wiring and battery
  - icon: ![Wiring and battery](assets/items/35-8.webp)
  - from chapter `final-assembly` icon: ![Wiring and battery](assets/items/37-h.webp)

  ---

  {A thick cable goes to the starter. Thinner wires branch off to the regulator, horn and rear lamp.}

- `loom-with-horn` Loom with horn
  - icon: ![Loom with horn](assets/items/35-j.webp)

  ---

  {The stalk and horn meet one upper branch.}

- `loom-with-lamp` Loom with lamp
  - icon: ![Loom with lamp](assets/items/35-k.webp)

  ---

  {A red lamp hangs from the long black lead. Four short wires end in bare rings.}

- `loom-with-lamp-and-horn` Loom with lamp and horn
  - icon: ![Loom with lamp and horn](assets/items/35-l.webp)

  ---

  {A horn above the stalk and a red lamp below. Four leads still have bare rings.}

**Combinations**
- `regulator` [consume] + `wiring-loom` [consume] -> `regulated-loom`
- `horn` [consume] + `lighting-stalk` [consume] -> `horn-control`
- `horn-control` [consume] + `regulated-loom` [consume] -> `loom-with-controls`
- `number-plate-lamp` [consume] + `loom-with-controls` [consume] -> `lighting-loom`
- `number-plate-lamp` [consume] + `regulated-loom` [consume] -> `loom-with-rear-lamp`
- `horn-control` [consume] + `loom-with-rear-lamp` [consume] -> `lighting-loom`
- `starting-circuit` [consume] + `lighting-loom` [consume] -> `wiring-and-battery`
- `horn-control` [consume] + `wiring-loom` [consume] -> `loom-with-horn`
- `regulator` [consume] + `loom-with-horn` [consume] -> `loom-with-controls`
- `number-plate-lamp` [consume] + `wiring-loom` [consume] -> `loom-with-lamp`
- `regulator` [consume] + `loom-with-lamp` [consume] -> `loom-with-rear-lamp`
- `horn-control` [consume] + `loom-with-lamp` [consume] -> `loom-with-lamp-and-horn`
- `number-plate-lamp` [consume] + `loom-with-horn` [consume] -> `loom-with-lamp-and-horn`
- `regulator` [consume] + `loom-with-lamp-and-horn` [consume] -> `lighting-loom`

## `dashboard-and-heater` The dashboard and heater

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*Le tableau de bord*

Under the dashboard shelf, a fabric duct brings warm air from the engine to your feet.

**Goals**
- Warm air supply -- `warm-air-supply`
- next: Dashboard -- `dashboard-with-heater`
- Switch panel -- `switch-panel`

**Items**

- `warm-air-scoop` Warm air scoop
  - icon: ![Warm air scoop](assets/items/36-a.webp)

  ---

  {Curved sheet metal funnel.}

- `fabric-duct` Fabric duct
  - icon: ![Fabric duct](assets/items/36-b.webp)

  ---

  {Ribbed flexible tube.}

- `air-flap` Air flap
  - icon: ![Air flap](assets/items/36-c.webp)

  ---

  {Round disc on a lever with a black knob.}

- `footwell-outlet` Footwell outlet
  - icon: ![Footwell outlet](assets/items/36-d.webp)

  ---

  {A round sleeve with a flat mounting bracket.}

- `ammeter` Ammeter
  - icon: ![Ammeter](assets/items/36-e.webp)

  ---

  {Small scale with a centre zero.}

- `key-switch` Key switch
  - icon: ![Key switch](assets/items/36-f.webp)

  ---

  {Short barrel with a key.}

- `bare-switch-panel` Panel
  - icon: ![Panel](assets/items/36-h.webp)

  ---

  {A dark panel with a large round opening on the left and a smaller one on the right.}

- `dashboard-shelf` Dashboard shelf
  - icon: ![Dashboard shelf](assets/items/36-i.webp) (center 390px, 352px)

  ---

  {A low shelf with a round socket at the left end.}

- `heater-duct` Heater duct
  - icon: ![Heater duct](assets/items/36-1.webp)

  ---

  {Tube round the neck of the scoop.}

- `controlled-outlet` Controlled outlet
  - icon: ![Controlled outlet](assets/items/36-2.webp)

  ---

  {A black knob sticks out from the side of the sleeve.}

- `warm-air-supply` Warm air supply
  - icon: ![Warm air supply](assets/items/36-3.webp)

  ---

  {Tube links scoop to outlet.}

- `meter-panel` Meter panel
  - icon: ![Meter panel](assets/items/36-6.webp)

  ---

  {Scale in one opening.}

- `panel-with-key` Panel with key
  - icon: ![Panel with key](assets/items/36-7.webp)

  ---

  {Barrel in one opening.}

- `switch-panel` Switch panel
  - icon: ![Switch panel](assets/items/36-0.webp)

  The ignition key also opens the driver’s door. The first 2CV drivers had no key to lose.

  ---

  {Key beside the meter.}

  **Switch panel**

  ![Switch panel](assets/items/36-0.webp)

  The ammeter beside the ignition switch shows whether the battery is charging or discharging. From December 1950 the ignition key also opened the driver’s door. The starter still had its own pull knob.

- `shelf-with-instruments` Shelf with instruments
  - icon: ![Shelf with instruments](assets/items/36-4.webp)

  ---

  {Dial at the left, arms above.}

- `dashboard-with-instruments` Dashboard with instruments
  - icon: ![Dashboard with instruments](assets/items/36-5.webp)

  ---

  {A small ammeter with a key beside it sits lower than the speedometer.}

- `dashboard-with-heater` Dashboard
  - icon: ![Dashboard](assets/items/36-8.webp)
  - from chapter `final-assembly` icon: ![Dashboard](assets/items/37-e.webp)

  ---

  {The dial sits to the left of the key and ammeter, with wipers above and a curved air duct below.}

  **Dashboard**

  ![Dashboard](assets/items/36-8.webp)

  The 2CV’s dashboard, *le tableau de bord*, puts the speedometer beside the left windscreen pillar, just left of the steering wheel. The key and ammeter sit further in. Above the shelf the wipers reach up the glass, and below it a duct brings warm air to the passengers’ feet.

- `shelf-with-switches` Shelf with switches
  - icon: ![Shelf with switches](assets/items/36-9.webp)

  ---

  {The switch panel leaves the round socket free.}

- `shelf-with-heater` Shelf with heater
  - icon: ![Shelf with heater](assets/items/36-j.webp)

  ---

  {A curved duct hangs below the bare shelf.}

- `heated-shelf-with-wipers` Shelf with heater and wipers
  - icon: ![Shelf with heater and wipers](assets/items/36-k.webp)

  ---

  {The wipers stand above the shelf and the air duct hangs below. The space beside the dial is empty.}

- `heated-shelf-with-switches` Shelf with heater and switches
  - icon: ![Shelf with heater and switches](assets/items/36-l.webp)

  ---

  {The key and ammeter sit above the duct. The round socket is empty.}

**Combinations**
- `warm-air-scoop` [consume] + `fabric-duct` [consume] -> `heater-duct`
- `air-flap` [consume] + `footwell-outlet` [consume] -> `controlled-outlet`
- `controlled-outlet` [consume] + `heater-duct` [consume] -> `warm-air-supply`
- `ammeter` [consume] + `bare-switch-panel` [consume] -> `meter-panel`
- `key-switch` [consume] + `meter-panel` [consume] -> `switch-panel`
- `key-switch` [consume] + `bare-switch-panel` [consume] -> `panel-with-key`
- `ammeter` [consume] + `panel-with-key` [consume] -> `switch-panel`
- `speedometer-and-wipers` [consume] + `dashboard-shelf` [consume] -> `shelf-with-instruments`
- `switch-panel` [consume] + `shelf-with-instruments` [consume] -> `dashboard-with-instruments`
- `switch-panel` [consume] + `dashboard-shelf` [consume] -> `shelf-with-switches`
- `speedometer-and-wipers` [consume] + `shelf-with-switches` [consume] -> `dashboard-with-instruments`
- `warm-air-supply` [consume] + `dashboard-shelf` [consume] -> `shelf-with-heater`
- `speedometer-and-wipers` [consume] + `shelf-with-heater` [consume] -> `heated-shelf-with-wipers`
- `warm-air-supply` [consume] + `shelf-with-instruments` [consume] -> `heated-shelf-with-wipers`
- `switch-panel` [consume] + `shelf-with-heater` [consume] -> `heated-shelf-with-switches`
- `warm-air-supply` [consume] + `shelf-with-switches` [consume] -> `heated-shelf-with-switches`
- `warm-air-supply` [consume] + `dashboard-with-instruments` [consume] -> `dashboard-with-heater`
- `switch-panel` [consume] + `heated-shelf-with-wipers` [consume] -> `dashboard-with-heater`
- `speedometer-and-wipers` [consume] + `heated-shelf-with-switches` [consume] -> `dashboard-with-heater`

## `final-assembly` Fitting the body to the chassis

background: ![Scuffed earth in the workshop yard](assets/yard.webp)

*« Quatre roues sous un parapluie »*

Four wheels under an umbrella. Once the body is bolted down, a clear floor gives the mechanic room to kneel inside the car.

**Goals**
- Body on chassis -- `body-on-chassis`
- next: 1952 Citroën 2CV -- `citroen-2cv-1952`

**Items**

- `body-on-chassis` Body on chassis
  - icon: ![Body on chassis](assets/items/37-1.webp)

  ---

  {The steering column rises into the empty cabin.}

- `car-with-spare-wheel` Car with spare wheel
  - icon: ![Car with spare wheel](assets/items/37-j.webp)

  ---

  {A spare wheel lies flat in the luggage space.}

- `car-with-wiring` Car with wiring
  - icon: ![Car with wiring](assets/items/37-k.webp)

  ---

  {Red wiring runs across the panel below the windscreen. The battery sits in front of it.}

- `car-with-wired-dashboard` Car with wired dashboard
  - icon: ![Car with wired dashboard](assets/items/37-q.webp)

  ---

  {The battery sits in front of the dashboard. The wipers rest on the glass.}

- `wired-car-with-spare` Wired car with spare
  - icon: ![Wired car with spare](assets/items/37-r.webp)

  ---

  {The battery is up front and the spare wheel lies flat at the back.}

- `cabin-ready-for-seats` Cabin ready for seats
  - icon: ![Cabin ready for seats](assets/items/37-3.webp)

  ---

  {The wipers rest on the glass, the battery sits ahead of the windscreen and the spare lies behind the seat mounts.}

- `furnished-car` Furnished car
  - icon: ![Furnished car](assets/items/37-4.webp)

  ---

  {Two grey benches sit between the open doorways.}

- `car-with-front-panels` Car with front panels
  - icon: ![Car with front panels](assets/items/37-6.webp)

  ---

  {The ribbed bonnet covers the engine. Both doorways are open.}

- `car-with-doors` Car with doors
  - icon: ![Car with doors](assets/items/37-l.webp)

  ---

  {The doors meet at the centre pillars. The engine is still exposed.}

- `furnished-car-with-roof` Furnished car with roof
  - icon: ![Furnished car with roof](assets/items/37-m.webp)

  ---

  {The canvas covers both benches. The doorways and engine bay are open.}

- `car-ready-for-its-roof` Car ready for its roof
  - icon: ![Car ready for its roof](assets/items/37-7.webp)

  ---

  {The nose and four doors are in place below the open roof.}

- `car-without-doors` Car without doors
  - icon: ![Car without doors](assets/items/37-o.webp)

  ---

  {Open doorways below the canvas roof. The bonnet covers the engine.}

- `car-without-front-panels` Car without front panels
  - icon: ![Car without front panels](assets/items/37-n.webp)

  ---

  {The canvas covers the cabin and the doors are shut. The engine is exposed.}

- `citroen-2cv-1952` 1952 Citroën 2CV
  - icon: ![1952 Citroën 2CV](assets/items/37-8.webp)
  - from chapter `ploughed-field` icon: ![The 2CV crossing the furrows](assets/items/38-road.webp)

  *« Et maintenant, bonne route avec votre 2 CV ! »*

  “And now, enjoy the drive in your 2CV!”

  From Citroën’s letter to new owners, March 1953.

  ---

  {The canvas runs all the way from the windscreen to the tail.}

  **1952 Citroën 2CV**

  ![The 2CV crossing the furrows](assets/items/38-road.webp)

  Citroën called the idea *« quatre roues sous un parapluie »*, four wheels under an umbrella. The 1952 2CV seats four under a canvas roof. A 375 cc flat twin drives the front wheels.

  The front and rear springs on each side share a sliding case. Watch a front wheel climb a ridge. The rear spring already feels the pull before the back wheel reaches the ridge.

  In the story of the farmer and the ploughed field, the test was whether a basket of eggs could make the crossing intact.

  Citroën closed its 1953 letter to new owners with a wish for a good journey.

  *« Et maintenant, bonne route avec votre 2 CV ! »*

**Combinations**
- `body-with-rear-wings` [consume] + `working-chassis` [consume] -> `body-on-chassis`
- `road-wheel` [consume] + `body-on-chassis` [consume] -> `car-with-spare-wheel`
- `wiring-and-battery` [consume] + `body-on-chassis` [consume] -> `car-with-wiring`
- `dashboard-with-heater` [consume] + `car-with-wiring` [consume] -> `car-with-wired-dashboard`
- `wiring-and-battery` [consume] + `car-with-spare-wheel` [consume] -> `wired-car-with-spare`
- `road-wheel` [consume] + `car-with-wiring` [consume] -> `wired-car-with-spare`
- `road-wheel` [consume] + `car-with-wired-dashboard` [consume] -> `cabin-ready-for-seats`
- `dashboard-with-heater` [consume] + `wired-car-with-spare` [consume] -> `cabin-ready-for-seats`
- `removable-bench` [consume] + `cabin-ready-for-seats` [consume] -> `furnished-car`
- `nose-with-headlamps` [consume] + `furnished-car` [consume] -> `car-with-front-panels`
- `door-pair` [consume] + `furnished-car` [consume] -> `car-with-doors`
- `long-roof` [consume] + `furnished-car` [consume] -> `furnished-car-with-roof`
- `door-pair` [consume] + `car-with-front-panels` [consume] -> `car-ready-for-its-roof`
- `nose-with-headlamps` [consume] + `car-with-doors` [consume] -> `car-ready-for-its-roof`
- `long-roof` [consume] + `car-with-front-panels` [consume] -> `car-without-doors`
- `nose-with-headlamps` [consume] + `furnished-car-with-roof` [consume] -> `car-without-doors`
- `long-roof` [consume] + `car-with-doors` [consume] -> `car-without-front-panels`
- `door-pair` [consume] + `furnished-car-with-roof` [consume] -> `car-without-front-panels`
- `long-roof` [consume] + `car-ready-for-its-roof` [consume] -> `citroen-2cv-1952`
- `door-pair` [consume] + `car-without-doors` [consume] -> `citroen-2cv-1952`
- `nose-with-headlamps` [consume] + `car-without-front-panels` [consume] -> `citroen-2cv-1952`

## `ploughed-field` A drive across a ploughed field

background: ![Watercolour of a ploughed field](assets/road.webp)

*« … traverser un champ labouré avec un panier d’œufs sans en casser un seul. »*

A farmer should be able to drive across a ploughed field with a basket of eggs without breaking a single one.

**Goals**
- 1952 Citroën 2CV -- `citroen-2cv-1952`
