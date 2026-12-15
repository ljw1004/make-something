# ![Gold-lined Bullet tank](icon.png) Royal Enfield Bullet

background: ![The black and gold Bullet on sunlit stone](assets/cover.png)

Build a Royal Enfield Bullet 350 from scratch. Follow the power from one piston to the back wheel.

## `bench1` Piston and crank

background: ![Work surface](assets/jali.webp)

*Piston and crank*

Between one thump of the Bullet and the next, the crank turns twice.

**Goals**
- Piston rings in place -- `slug`
- next: Rod inside the piston -- `aligned`
- next: Piston and crank in motion -- `crank`
- Crankpin in the flywheel -- `ecc`

**Items**
- `piston` Piston
  - icon: ![Piston](assets/items/piston.webp)

  ---

  {Three empty grooves run round the piston above a circular hole.}

- `rings` Piston ring
  - icon: ![Piston ring](assets/items/rings.webp)

  ---

  **Piston ring**

  ![Piston ring](assets/items/rings.webp)

  {The two ends of a narrow metal hoop stop just short of touching.}

  A piston ring is a springy metal hoop. It presses out against the wall of the cylinder as the piston slides up and down.

  On this Bullet the top two rings keep the hot gases above the piston. The bottom one wipes away excess oil. Even a new ring has a gap in it. The ends need room to move closer together as the metal heats up.

- `rod` Connecting rod
  - icon: ![Connecting rod](assets/items/rod.webp)

  ---

  {The small eye has a bronze lining. A dark steel ring lines the larger eye.}

- `bush` Floating bush
  - icon: ![Floating bush](assets/items/bush.webp)

  ---

  {A silver sleeve has a small oil hole and a dark ring round its opening.}

- `fly` Flywheel
  - icon: ![Flywheel](assets/items/fly.webp)

  ---

  {A heavy disc has a large hole well away from its centre.}

- `pin` Crankpin
  - icon: ![Crankpin](assets/items/pin.webp)

  ---

  {A steel pin has a broad circular shoulder.}

- `wrist` Piston pivot pin
  - icon: ![Piston pivot pin](assets/items/wrist.webp)

  ---

  {A hollow pin is long enough to pass through both sides of the piston.}

- `slug` Piston ready for its rod
  - icon: ![Piston ready for its rod](assets/items/slug.webp)

  ---

  {Three bands fill the grooves above the empty pin hole.}

- `lined` Connecting rod
  - icon: ![Connecting rod](assets/items/lined.webp)

  ---

  **Connecting rod**

  ![Connecting rod](assets/items/lined.webp)

  {A silver sleeve fits inside the dark ring at the wide end of the rod.}

  The connecting rod joins the piston to the crank. A pin through the small end lets the rod swing as the piston goes up and down.

  Look inside the big end. The silver sleeve is called a floating bush. The crankpin can turn inside it, and the sleeve itself can turn inside the rod. A tiny hole lets oil reach both surfaces.

- `ecc` Crank
  - icon: ![Crank](assets/items/ecc.webp)

  ---

  {A steel pin projects from the flywheel above its centre.}

- `aligned` Unpinned piston and rod
  - icon: ![Unpinned piston and rod](assets/items/aligned.webp)

  ---

  {The holes on both sides of the piston line up with the small eye of the rod.}

- `pivot` Piston and rod
  - icon: ![Piston and rod](assets/items/pivot.webp)

  ---

  {A hollow pin sits flush with the piston. The large eye of the rod hangs free.}

- `crank` Crank assembly
  - icon: ![Crank assembly](assets/items/crank-animated.webp)
  - from chapter `bench2` icon: ![Crank assembly](assets/items/crank-2.webp)

  ---

  **Crank assembly**

  ![Crank assembly](assets/items/crank-animated.webp)

  {In the cutaway, the closed eye of the rod slips over the crankpin. The near end of the shaft slides into place. As the crank turns, the piston moves straight up and down.}

  Watch the bottom of the connecting rod go round like a bicycle pedal. Its pin sits 45 mm off centre, so the piston travels 90 mm from top to bottom.

  The rod has a closed eye. It slips over the crankpin before the second flywheel goes on. In this cutaway you can see the whole far flywheel and just the centre of the near one. The flywheels store energy as the burning petrol drives the piston down. That keeps the crank turning through the next three strokes.

**Combinations**
- `rings` [consume] + `piston` [transform] -> `slug` (tutorial)
- `bush` [consume] + `rod` [transform] -> `lined`
- `pin` [consume] + `fly` [transform] -> `ecc`
- `lined` [consume] + `slug` [transform] -> `aligned`
- `wrist` [consume] + `aligned` [transform] -> `pivot`
- `pivot` [consume] + `ecc` [transform] -> `crank`

## `bench2` Crankcase and cylinder

background: ![Work surface](assets/jali.webp)

*Crankcase and cylinder*

Air flowing between the fins keeps the iron cylinder cool.

**Goals**
- Main bearing in the crankcase -- `seat`
- next: Iron barrel over the piston -- `short`
- Base gasket in place
  - either: `sealed`
  - or: `gasketed`

**Items**
- `case` Crankcase
  - icon: ![Crankcase](assets/items/case.webp)

  ---

  {The crankcase has a flat top and a round seat for a bearing in the back wall.}

- `bearing` Main bearing
  - icon: ![Main bearing](assets/items/bearing.webp)

  ---

  {Small rollers form a circle between two rings.}

- `barrel` Iron barrel
  - icon: ![Iron barrel](assets/items/barrel.webp)

  ---

  {Black fins surround a hollow iron cylinder called the barrel.}

- `base` Base gasket
  - icon: ![Base gasket](assets/items/base.webp)

  ---

  {A thin copper-coloured gasket curves round the opening for the cylinder.}

- `seat` Crankcase ready for the crank
  - icon: ![Crankcase ready for the crank](assets/items/seat.webp)

  ---

  {A ring of rollers surrounds the opening in the empty crankcase.}

- `sealed` Iron barrel
  - icon: ![Iron barrel](assets/items/sealed.webp)

  ---

  {A narrow seam runs along the bottom flange.}

- `bottom` Crankcase and piston
  - icon: ![Crankcase and piston](assets/items/bottom.webp)

  ---

  {The flywheel sits on a shaft in the bearing. The piston stands above the crankcase.}

- `gasketed` Crankcase with base gasket
  - icon: ![Crankcase with base gasket](assets/items/gasketed.webp)

  ---

  {A thin copper-coloured gasket lies on the ledge around the piston.}

- `short` Iron-barrel engine
  - icon: ![Iron-barrel engine](assets/items/short-animated.webp)
  - from chapter `bench4` icon: ![Iron-barrel engine](assets/items/short-4.webp)

  ---

  **Iron-barrel engine**

  ![Iron-barrel engine](assets/items/short-animated.webp)

  {In the cutaway, the piston slides between the straight walls of the iron cylinder.}

  This engine takes its name from the barrel, the cast-iron cylinder the piston slides in. The fins give the passing air a large surface to cool.

  Why call it a 350? The cylinder is about 70 mm across and the piston travels 90 mm from top to bottom. In one stroke it sweeps out 346 cubic centimetres. The name rounds that up.

**Combinations**
- `bearing` [consume] + `case` [transform] -> `seat`
- `base` [consume] + `barrel` [transform] -> `sealed`
- `crank` [consume] + `seat` [transform] -> `bottom`
- `base` [consume] + `bottom` [transform] -> `gasketed`
- `barrel` [consume] + `gasketed` [transform] -> `short`
- `sealed` [consume] + `bottom` [transform] -> `short`

## `bench3` Cylinder head

background: ![Work surface](assets/jali.webp)

*Cylinder head*

The engine breathes in through the larger valve and out through the smaller one.

**Goals**
- Both valves in their seats -- `valves`
- next: Springs on both valves -- `sprung`
- next: Rocker arms over the valves -- `levers`
- next: Compression release in place -- `head`

**Items**
- `casting` Cylinder head casting
  - icon: ![Cylinder head casting](assets/items/casting.webp)

  ---

  {Two curved passages lead to round seats for the valves.}

- `inlet` Inlet valve
  - icon: ![Inlet valve](assets/items/inlet.webp)

  ---

  {A thin stem ends in a broad mushroom head.}

- `exhaust` Exhaust valve
  - icon: ![Exhaust valve](assets/items/exhaust.webp)

  ---

  {A thin stem ends in a small mushroom head.}

- `spring` Valve spring
  - icon: ![Valve spring](assets/items/spring.webp)

  ---

  {A close coil stands between two silver collars.}

- `rocker` Rocker arm
  - icon: ![Rocker arm](assets/items/rocker.webp)

  ---

  {A short crooked lever has a round pivot near the middle.}

- `release` Compression release
  - icon: ![Compression release](assets/items/release.webp)

  ---

  {A little valve has a brass threaded body and a lever on top.}

- `incast` Head without exhaust valve
  - icon: ![Head without exhaust valve](assets/items/incast.webp)

  ---

  {A stem rises on the left. The opening on the right is empty.}

- `excast` Head without inlet valve
  - icon: ![Head without inlet valve](assets/items/excast.webp)

  ---

  {A stem rises on the right. The opening on the left is empty.}

- `valves` Head without springs
  - icon: ![Head without springs](assets/items/valves.webp)

  ---

  {Two long stems project above the casting.}

- `sprung` Head without rocker arms
  - icon: ![Head without rocker arms](assets/items/sprung.webp)

  ---

  {A coil surrounds each stem. Bright caps hold the tops.}

- `levers` Cylinder head
  - icon: ![Cylinder head](assets/items/levers.webp)

  ---

  {Two short arms rest on the stem tips with a gap between them.}

- `head` Cylinder head
  - icon: ![Cylinder head](assets/items/head.webp)
  - from chapter `bench4` icon: ![Cylinder head](assets/items/head-4.webp)

  The two big valves let the engine breathe. The little one makes it easier for the rider to kick the engine over.

  ---

  **Cylinder head**

  ![Cylinder head](assets/items/head.webp)

  {A small brass release sits between the two rocker arms.}

  The cylinder head seals the top of the cylinder. Air and petrol enter through the larger valve. Hot gases leave through the smaller one. Each valve sheds heat through its metal seat whenever the spring pulls it shut.

  The little brass fitting on top is the compression release. It opens a third valve to let trapped air escape. The rider can feel the kick starter get easier to push.

**Combinations**
- `inlet` [consume] + `casting` [transform] -> `incast`
- `exhaust` [consume] + `casting` [transform] -> `excast`
- `exhaust` [consume] + `incast` [transform] -> `valves`
- `inlet` [consume] + `excast` [transform] -> `valves`
- `spring` [consume] + `valves` [transform] -> `sprung`
- `rocker` [consume] + `sprung` [transform] -> `levers`
- `release` [consume] + `levers` [transform] -> `head`

## `bench4` Valve timing

background: ![Work surface](assets/jali.webp)

*Valve timing*

Each valve opens just once in two turns of the crank.

**Goals**
- Both cam wheels in mesh -- `cams`
- next: Pushrods on the cams -- `followers`
- next: Four-stroke engine -- `timed`

**Items**
- `small` Crank gear
  - icon: ![Crank gear](assets/items/small.webp)

  ---

  {Two pale dots sit just inside the teeth of a small steel gear.}

- `outcam` Exhaust cam wheel
  - icon: ![Exhaust cam wheel](assets/items/outcam.webp)

  ---

  {A rounded brass bump rises from the face of a gear. Two dots mark one edge and a single dot marks another.}

- `incam` Inlet cam wheel
  - icon: ![Inlet cam wheel](assets/items/incam.webp)

  ---

  {One pale dot marks the edge of a gear beside a rounded brass bump.}

- `push` Pushrods
  - icon: ![Pushrods](assets/items/push.webp)

  ---

  {Two long rods stand on flat sliding feet.}

- `drive` Engine without exhaust cam
  - icon: ![Engine without exhaust cam](assets/items/drive.webp)

  ---

  {Two dots on the small gear face the nearest empty shaft.}

- `onecam` Engine without inlet cam
  - icon: ![Engine without inlet cam](assets/items/onecam.webp)

  ---

  {The double dots meet where the two gears mesh. A single dot faces the empty shaft.}

- `cams` Engine
  - icon: ![Engine](assets/items/cams.webp)

  Each cam wheel has twice as many teeth as the small gear. The crank turns twice while the cams turn once.

  ---

  {The single dots on the two large wheels meet above the small gear.}

- `followers` Engine ready for its head
  - icon: ![Engine ready for its head](assets/items/followers.webp)

  ---

  {Each foot rests on a cam. As the cam turns, its bump lifts the foot and pushes the rod up.}

- `timed` Four-stroke engine
  - icon: ![Four-stroke engine](assets/items/timed-animated.webp)
  - from chapter `bench5` icon: ![Four-stroke engine](assets/items/timed-5.webp)

  ---

  **Four-stroke engine**

  ![Four-stroke engine](assets/items/timed-animated.webp)

  {In the moving cutaway each rising rod tips a rocker to open a valve. The piston rises once with both valves shut and once with the exhaust valve open.}

  Watch the two long pushrods. A bump on a turning cam lifts a rod. The rocker arm at the top tips like a seesaw and pushes a valve open.

  The piston goes down twice in one cycle. The first time, the inlet valve opens to let air and petrol in. The piston rises and squeezes the mixture. A spark sets it alight.

  This time the burning gases drive the piston down. On the way back up, the piston pushes the gases out through the exhaust valve.

**Combinations**
- `small` [consume] + `short` [transform] -> `drive`
- `outcam` [consume] + `drive` [transform] -> `onecam`
- `incam` [consume] + `onecam` [transform] -> `cams`
- `push` [consume] + `cams` [transform] -> `followers`
- `head` [consume] + `followers` [transform] -> `timed`

## `bench5` Oil circulation

background: ![Work surface](assets/jali.webp)

*Oil circulation*

The larger of the two pumps clears oil from around the flywheels.

**Goals**
- Spindle inside the timing cover -- `worm`
- next: Both oil pumps on the spindle -- `pumps`
- next: Oil filter in place -- `filtered`
- next: Oil supply to the engine -- `oiled`

**Items**
- `chest` Timing cover
  - icon: ![Timing cover](assets/items/chest.webp)

  ---

  {Two round seats and a pair of short copper pipes stand out on an aluminium cover.}

- `shaft` Pump spindle
  - icon: ![Pump spindle](assets/items/shaft.webp)

  ---

  {A shaft has teeth in its middle and a round pin at either end.}

- `feed` Feed pump disc
  - icon: ![Feed pump disc](assets/items/feed.webp)

  ---

  {A small round disc holds a plunger in a straight slot.}

- `return` Return pump disc
  - icon: ![Return pump disc](assets/items/return.webp)

  ---

  {A wide plunger sits in a slot across the disc.}

- `filter` Oil filter
  - icon: ![Oil filter](assets/items/filter.webp)

  ---

  {Metal caps hold a cylinder of pale felt.}

- `worm` Timing cover
  - icon: ![Timing cover](assets/items/worm.webp)

  ---

  {A shaft bridges the two open circles.}

- `fed` Timing cover without return pump
  - icon: ![Timing cover without return pump](assets/items/fed.webp)

  ---

  {A narrow plunger sits in the left circle. The right seat is empty.}

- `scav` Timing cover without feed pump
  - icon: ![Timing cover without feed pump](assets/items/scav.webp)

  ---

  {A broad plunger sits in the right circle. The left seat is empty.}

- `pumps` Timing cover
  - icon: ![Timing cover](assets/items/pumps.webp)

  ---

  **Timing cover**

  ![Timing cover](assets/items/pumps.webp)

  {The two discs share a spindle. The right plunger is wider.}

  The timing cover protects the gears that open the valves. It also houses two pumps. One sends oil to the crankpin. The larger one clears oil from around the flywheels and sends it up to the rocker arms.

  A 1914 drawing shows two pumps on an earlier Royal Enfield too. Its oil tank sat behind the saddle post. The Bullet carries its oil in the crankcase.

- `filtered` Timing cover
  - icon: ![Timing cover](assets/items/filtered.webp)

  ---

  {A pale felt filter sits below the pump discs in the timing cover.}

- `oiled` Engine
  - icon: ![Engine](assets/items/oiled.webp)
  - from chapter `bench10` icon: ![Engine](assets/items/oiled-10.webp)

  ---

  {The timing cover sits over the gears. An oil pipe runs up to the rocker arms.}

**Combinations**
- `shaft` [consume] + `chest` [transform] -> `worm`
- `feed` [consume] + `worm` [transform] -> `fed`
- `return` [consume] + `worm` [transform] -> `scav`
- `return` [consume] + `fed` [transform] -> `pumps`
- `feed` [consume] + `scav` [transform] -> `pumps`
- `filter` [consume] + `pumps` [transform] -> `filtered`
- `filtered` [consume] + `timed` [transform] -> `oiled`

## `bench6` Carburettor

background: ![Work surface](assets/jali.webp)

*Carburettor*

A twist of the throttle lets more air and petrol into the engine.

**Goals**
- Needle in the throttle slide -- `meter`
- next: Needle in the jet and float on its hinge -- `level`
- next: Float chamber in place -- `carb`
- Jet in the carburettor body -- `nozzle`

**Items**
- `body` Carburettor body
  - icon: ![Carburettor body](assets/items/body.webp)

  ---

  {A horizontal air passage crosses a vertical slide bore.}

- `slide` Throttle slide
  - icon: ![Throttle slide](assets/items/slide.webp)

  ---

  {A short silver piston has a hole in its base.}

- `needle` Tapered needle
  - icon: ![Tapered needle](assets/items/needle.webp)

  ---

  {A fine brass rod tapers almost to a point.}

- `jet` Needle jet
  - icon: ![Needle jet](assets/items/jet.webp)

  ---

  {A narrow hole runs through a short brass tube.}

- `bowl` Float chamber
  - icon: ![Float chamber](assets/items/bowl.webp)

  ---

  {A hollow cup has a wide lip and a drain at the bottom.}

- `float` Carburettor float
  - icon: ![Carburettor float](assets/items/float.webp)

  ---

  {Two amber lobes share a hinge and a small upright needle.}

- `meter` Throttle slide
  - icon: ![Throttle slide](assets/items/meter.webp)

  ---

  {A brass point hangs from the silver cylinder.}

- `hinged` Carburettor without slide
  - icon: ![Carburettor without slide](assets/items/hinged.webp)

  ---

  {The float hangs beneath the jet. The bore at the top is open.}

- `level` Carburettor without float chamber
  - icon: ![Carburettor without float chamber](assets/items/level.webp)

  ---

  {The long needle enters the jet from above. Beside it, a short needle rises from the float hinge to the fuel inlet.}

- `nozzle` Carburettor body
  - icon: ![Carburettor body](assets/items/nozzle.webp)

  ---

  {A brass tube stands beneath an empty vertical bore.}

- `throttle` Carburettor without float
  - icon: ![Carburettor without float](assets/items/throttle.webp)

  ---

  {The long needle enters the jet from above. An empty hinge sits below the body.}

- `carb` Carburettor
  - icon: ![Carburettor](assets/items/carb-animated.webp)
  - from chapter `bench21` icon: ![Carburettor](assets/items/carb-21.webp)

  ---

  **Carburettor**

  ![Carburettor](assets/items/carb-animated.webp)

  {The cutaway shows the slide and needle rising together. A metal bowl encloses the floats on the bike.}

  The carburettor uses two needles for quite different jobs. A twist of the throttle lifts the slide and lets more air into the engine. Watch the long needle rise with it. Its thinner tip leaves more room for petrol to flow through the jet.

  The short needle works like the valve in a water tank. As the petrol level rises, the float pushes the needle up and shuts off the supply. As the engine uses petrol, the float drops and the chamber fills again.

**Combinations**
- `needle` [consume] + `slide` [transform] -> `meter`
- `jet` [consume] + `body` [transform] -> `nozzle`
- `meter` [consume] + `nozzle` [transform] -> `throttle`
- `float` [consume] + `nozzle` [transform] -> `hinged`
- `meter` [consume] + `hinged` [transform] -> `level`
- `float` [consume] + `throttle` [transform] -> `level`
- `bowl` [consume] + `level` [transform] -> `carb`

## `bench7` Ignition

background: ![Work surface](assets/jali.webp)

*Ignition*

It takes thousands of volts to make a spark jump the tiny gap in the plug.

**Goals**
- Ignition coil -- `coil`
- next: Spark across the gap -- `spark`
- Lead on the spark plug -- `capped`

**Items**
- `core` Iron core
  - icon: ![Iron core](assets/items/core.webp)

  ---

  {A stack of thin iron strips has flat ends.}

- `fine` Fine inner winding
  - icon: ![Fine inner winding](assets/items/fine.webp)

  ---

  {Many fine copper turns form a long hollow sleeve.}

- `thick` Thick outer winding
  - icon: ![Thick outer winding](assets/items/thick.webp)

  ---

  {Widely spaced red turns form a second sleeve.}

- `points` Contact breaker
  - icon: ![Contact breaker](assets/items/points.webp)

  ---

  {A little lobed cam sits under a hinged arm with two silver contacts.}

- `plug` Spark plug
  - icon: ![Spark plug](assets/items/plug.webp)

  ---

  **Spark plug**

  ![Spark plug](assets/items/plug.webp)

  {A ribbed white insulator ends in a threaded shell and a hooked electrode.}

  In 1956 Alfred Barboza and John Noronha set off from Madras on a Bullet to study in England. They reached Redditch 170 days later on the same spark plug.

  Look at the tiny gap between the metal tips. Each spark that jumps across it lights the mixture of air and petrol in the cylinder.

- `lead` Plug lead
  - icon: ![Plug lead](assets/items/lead.webp)

  ---

  {A short loop of black cable ends in a deep rubber cap.}

- `inside` Coil core
  - icon: ![Coil core](assets/items/inside.webp)

  ---

  {Fine copper lines surround the middle of the core.}

- `coil` Ignition coil
  - icon: ![Ignition coil](assets/items/coil.webp)

  ---

  {Thick turns wrap around the fine winding.}

- `capped` Spark plug and lead
  - icon: ![Spark plug and lead](assets/items/capped.webp)

  ---

  {The black elbow grips the top of the white plug.}

- `breaker` Ignition coil
  - icon: ![Ignition coil](assets/items/breaker.webp)

  ---

  {A red wire runs from the coil to the hinged contact breaker.}

- `wiredplug` Coil and spark plug
  - icon: ![Coil and spark plug](assets/items/wiredplug.webp)

  ---

  {A thick black lead arches from the coil to the plug. The lower winding has a free end.}

- `spark` Ignition system
  - icon: ![Ignition system](assets/items/spark-animated.webp)
  - from chapter `bench21` icon: ![Ignition system](assets/items/spark-21.webp)

  ---

  **Ignition system**

  ![Ignition system](assets/items/spark-animated.webp)

  {In the demonstration, two leads run to a workshop battery beside the coil. A spark jumps as the contacts open. On the bike, the coil sits in a black can and a cap covers the contacts.}

  The workshop battery on the left powers this demonstration. The Bullet carries its own battery on the frame.

  Watch the little pair of contacts below the spark plug. The moment they part, a spark jumps across the gap in the plug.

  Two wires wind round the same iron core in the ignition coil. While the contacts touch, current from the battery flows through the thick wire and builds a magnetic field. When they part, the field collapses. Each turn of the fine wire adds a little voltage. Together they produce several thousand volts.

**Combinations**
- `fine` [consume] + `core` [transform] -> `inside`
- `thick` [consume] + `inside` [transform] -> `coil`
- `lead` [consume] + `plug` [transform] -> `capped`
- `points` [consume] + `coil` [transform] -> `breaker`
- `capped` [consume] + `coil` [transform] -> `wiredplug`
- `points` [consume] + `wiredplug` [transform] -> `spark`
- `capped` [consume] + `breaker` [transform] -> `spark`

## `bench8` Clutch

background: ![Work surface](assets/jali.webp)

*Clutch*

The clutch lets the rider stop in gear without stalling the engine.

**Goals**
- Friction disc in the drum -- `outer`
- next: Clutch plates together -- `pack`
- next: Pressure plate on the stack -- `loose`
- next: Clutch springs in place -- `clutch`
- Steel plate on the clutch centre -- `inner`

**Items**
- `basket` Clutch drum
  - icon: ![Clutch drum](assets/items/basket.webp)

  ---

  {Square slots interrupt the rim of a toothed basket.}

- `friction` Friction disc
  - icon: ![Friction disc](assets/items/friction.webp)

  ---

  {Brown pads form a ring with outward tabs.}

- `centre` Clutch centre
  - icon: ![Clutch centre](assets/items/centre.webp)

  ---

  {Ridges run along the outside of a silver hub.}

- `steel` Steel clutch plate
  - icon: ![Steel clutch plate](assets/items/steel.webp)

  ---

  {Teeth point inwards around the hole in a steel plate. A section is cut away to show where the plates touch.}

- `plate` Pressure plate
  - icon: ![Pressure plate](assets/items/plate.webp)

  ---

  {Six round seats circle the pressure plate.}

- `cap` Spring cap
  - icon: ![Spring cap](assets/items/cap.webp)

  ---

  {Six coil springs sit under a round cap.}

- `outer` Clutch drum
  - icon: ![Clutch drum](assets/items/outer.webp)

  ---

  {Brown segments sit in the outer slots.}

- `inner` Clutch centre
  - icon: ![Clutch centre](assets/items/inner.webp)

  ---

  {The inner teeth meet the ridges on the hub.}

- `pack` Clutch pack
  - icon: ![Clutch pack](assets/items/pack.webp)

  ---

  {A cutaway shows the flat steel plate resting against the pads on the friction disc.}

- `loose` Unclamped clutch
  - icon: ![Unclamped clutch](assets/items/loose.webp)

  ---

  {The shallow plate rests over the stack.}

- `clutch` Clutch
  - icon: ![Clutch](assets/items/clutch.webp)
  - from chapter `bench11` icon: ![Clutch](assets/items/clutch-11.webp)

  ---

  **Clutch**

  ![Clutch](assets/items/clutch.webp)

  {Six springs press the stack of plates together.}

  The clutch lets the engine keep running while the bike waits in gear at a junction.

  One set of plates turns with the engine. The other turns with the gearbox shaft. Springs squeeze the stack together so the two sets grip. When the rider pulls the clutch lever, a rod through the shaft lifts the pressure plate and the two sets can slip past each other.

**Combinations**
- `friction` [consume] + `basket` [transform] -> `outer`
- `steel` [consume] + `centre` [transform] -> `inner`
- `inner` [consume] + `outer` [transform] -> `pack`
- `plate` [consume] + `pack` [transform] -> `loose`
- `cap` [consume] + `loose` [transform] -> `clutch`

## `bench9` Four-speed gearbox

background: ![Work surface](assets/jali.webp)

*Four-speed gearbox*

A tap of the rider’s right heel takes the Bullet straight from fourth gear to neutral.

**Goals**
- Both shafts in the gearbox -- `pair`
- next: Gear pedal on the gearbox -- `pedal`
- next: Neutral finder in place -- `box`

**Items**
- `gearcase` Gearbox casing
  - icon: ![Gearbox casing](assets/items/gearcase.webp)

  ---

  {A section through a silver case reveals two parallel rows of bearing seats.}

- `main` Mainshaft
  - icon: ![Mainshaft](assets/items/main.webp)

  ---

  {A ridged shaft passes through a short hollow sleeve.}

- `lay` Layshaft
  - icon: ![Layshaft](assets/items/lay.webp)

  ---

  {A row of gears of different sizes shares the shorter shaft.}

- `slider` Sliding gear
  - icon: ![Sliding gear](assets/items/slider.webp)

  ---

  {Two toothed rims flank a narrow groove.}

- `fork` Selector fork
  - icon: ![Selector fork](assets/items/fork.webp)

  ---

  {Two short gold fingers open out below a round pivot.}

- `change` Gear pedal
  - icon: ![Gear pedal](assets/items/change.webp)

  ---

  {A curved lever ends in a ribbed rubber pad.}

- `neutral` Neutral finder
  - icon: ![Neutral finder](assets/items/neutral.webp)

  ---

  **Neutral finder**

  ![Neutral finder](assets/items/neutral.webp)

  {A short lever has a broad flat heel pad.}

  Finding neutral means stopping the gear lever halfway between first and second. That was easier when riders changed gear by hand beside the petrol tank.

  In 1946 Royal Enfield gave riders a shortcut. A tap of the right heel on a separate lever takes the gearbox from second, third or fourth straight into neutral. The engine can turn without driving the wheel.

- `forkedgear` Sliding gear and fork
  - icon: ![Sliding gear and fork](assets/items/forkedgear.webp)

  ---

  {The fork straddles the groove in the gear. The shaft hole through its centre is open.}

- `select` Mainshaft
  - icon: ![Mainshaft](assets/items/select.webp)

  ---

  {A narrow groove runs around the sliding gear on the loose shaft.}

- `shift` Mainshaft
  - icon: ![Mainshaft](assets/items/shift.webp)

  ---

  {A gold fork sits in the groove.}

- `lower` Gearbox without mainshaft
  - icon: ![Gearbox without mainshaft](assets/items/lower.webp)

  ---

  {A cluster of gears fills the lower row. Two empty bearings face each other above it.}

- `upper` Gearbox without layshaft
  - icon: ![Gearbox without layshaft](assets/items/upper.webp)

  ---

  {The mainshaft sits above an empty row of bearings.}

- `pair` Gearbox
  - icon: ![Gearbox](assets/items/pair.webp)

  ---

  {Each large gear faces a small one on the other shaft.}

- `pedal` Gearbox
  - icon: ![Gearbox](assets/items/pedal.webp)

  ---

  {A long pedal projects in front of the case.}

- `box` Four-speed gearbox
  - icon: ![Four-speed gearbox](assets/items/box.webp)
  - from chapter `bench10` icon: ![Four-speed gearbox](assets/items/box-10.webp)

  An early Royal Enfield had just two speeds. Each had its own drum, and a steel band gripped it from the inside.

  ---

  **Four-speed gearbox**

  ![Four-speed gearbox](assets/items/box.webp)

  {A second, shorter pedal sits behind the change lever.}

  The brass selector fork sits in a groove around a gear on the upper shaft. The gear spins freely between the tips of the fork. A tap on the pedal makes the fork slide the gear along the shaft.

  In first gear, power travels down to the lower shaft and back up. Nearly fifteen turns of the engine give one strong turn of the back wheel. In fourth, power goes straight through the gearbox.

**Combinations**
- `slider` [consume] + `main` [transform] -> `select`
- `fork` [consume] + `slider` [transform] -> `forkedgear`
- `forkedgear` [consume] + `main` [transform] -> `shift`
- `fork` [consume] + `select` [transform] -> `shift`
- `lay` [consume] + `gearcase` [transform] -> `lower`
- `shift` [consume] + `lower` [transform] -> `pair`
- `shift` [consume] + `gearcase` [transform] -> `upper`
- `lay` [consume] + `upper` [transform] -> `pair`
- `change` [consume] + `pair` [transform] -> `pedal`
- `neutral` [consume] + `pedal` [transform] -> `box`

## `bench10` Kick-start and engine plates

background: ![Work surface](assets/jali.webp)

*Kick starter and engine mounts*

A push on the kick starter turns the engine through the gearbox.

**Goals**
- Kick starter on the gearbox -- `kicker`
- next: Engine and gearbox -- `twins`
- Rear plates on the engine -- `mounted`

**Items**
- `ratchet` Kick-start ratchet
  - icon: ![Kick-start ratchet](assets/items/ratchet.webp)

  ---

  **Kick-start ratchet**

  ![Kick-start ratchet](assets/items/ratchet.webp)

  {A short catch rests against a tooth on a small wheel.}

  The kick-start ratchet lets the rider turn the engine with a downward push of the foot. A catch grips a tooth and turns a shaft in the gearbox.

  The teeth have a steep face on one side and a slope on the other. On the way back up, the catch slips over the slopes. The lever can return without turning the engine backwards.

- `kick` Kick lever
  - icon: ![Kick lever](assets/items/kick.webp)

  ---

  {A long bent crank ends in a hinged rubber tread.}

- `pawl` Gearbox
  - icon: ![Gearbox](assets/items/pawl.webp)

  ---

  {A small ratchet sits on the lower shaft.}

- `kicker` Four-speed gearbox
  - icon: ![Four-speed gearbox](assets/items/kicker.webp)

  ---

  {The long kick lever rises from the lower shaft on the right of the gearbox.}

- `mount` Rear engine plates
  - icon: ![Rear engine plates](assets/items/mount.webp)

  ---

  {The mounting plates have two widely spaced groups of holes.}

- `mounted` Engine ready for the gearbox
  - icon: ![Engine ready for the gearbox](assets/items/mounted.webp)

  ---

  {Black mounting plates project behind the crankcase.}

- `twins` Engine and gearbox
  - icon: ![Engine and gearbox](assets/items/twins.webp)
  - from chapter `bench11` icon: ![Engine and gearbox](assets/items/twins-11.webp)

  ---

  {The separate gearbox sits on the black plates just behind the crankcase.}

**Combinations**
- `ratchet` [consume] + `box` [transform] -> `pawl`
- `kick` [consume] + `pawl` [transform] -> `kicker`
- `mount` [consume] + `oiled` [transform] -> `mounted`
- `kicker` [consume] + `mounted` [transform] -> `twins`

## `bench11` Primary drive

background: ![Work surface](assets/jali.webp)

*Primary drive*

A short chain under the left cover connects the engine to the clutch.

**Goals**
- Both sprockets inside the chain -- `ends`
- next: Primary drive on the two shafts -- `chain`
- next: Alternator on the crank -- `unit`
- Inner chaincase on the engine and gearbox -- `shell`

**Items**
- `primary` Inner chaincase
  - icon: ![Inner chaincase](assets/items/primary.webp)

  ---

  {The inner half of the chaincase has a large round end and a smaller one.}

- `sprocket` Engine sprocket
  - icon: ![Engine sprocket](assets/items/sprocket.webp)

  ---

  {A small wheel has deep round spaces between its teeth.}

- `duplex` Primary chain
  - icon: ![Primary chain](assets/items/duplex.webp)

  ---

  {Two rows of links form one closed loop. One end curves more tightly than the other.}

- `rotor` Alternator
  - icon: ![Alternator](assets/items/rotor.webp)

  ---

  **Alternator**

  ![Alternator](assets/items/rotor.webp)

  {Copper windings surround a magnetic rotor in a circular frame.}

  The alternator turns some of the engine’s power into electricity. A magnet spins on the end of the crank inside a ring of stationary copper coils.

  As the poles sweep past, the current in the coils changes direction. A device called a rectifier makes it flow one way to charge the battery.

- `shell` Power unit
  - icon: ![Power unit](assets/items/shell.webp)

  ---

  {Two shafts project through the chaincase. The crank is at the narrow end.}

- `frontcase` Primary chain without clutch
  - icon: ![Primary chain without clutch](assets/items/frontcase.webp)

  ---

  {The small sprocket fits inside the tighter curve. The wider end of the chain is empty.}

- `backcase` Primary chain without engine sprocket
  - icon: ![Primary chain without engine sprocket](assets/items/backcase.webp)

  ---

  {The teeth on the clutch drum fit inside the wider end of the chain.}

- `ends` Primary chain assembly
  - icon: ![Primary chain assembly](assets/items/ends.webp)

  ---

  {The chain wraps around both sprockets. The two holes at their centres line up with the shafts on the engine and gearbox.}

- `chain` Primary drive
  - icon: ![Primary drive](assets/items/chain-animated.webp)

  ---

  **Primary drive**

  ![Primary drive](assets/items/chain-animated.webp)

  {With the clutch lever pulled in, the drum turns more slowly than the small sprocket. The centre of the clutch stays still.}

  The primary drive takes power from the crank to the clutch. The chain runs in oil under the left engine cover. Its two rows of links form an endless loop, so the small sprocket and the clutch drum slide onto their shafts together, already inside the chain.

  The small sprocket has 25 teeth and the drum has 56. The drum turns just under half as fast as the crank.

  Watch the centre of the clutch. The rider has pulled in the clutch lever, so the drum spins around it while the centre stays still.

- `unit` Power unit
  - icon: ![Power unit](assets/items/unit.webp)
  - from chapter `bench20`: Open power unit
  - from chapter `bench20` icon: ![Open power unit](assets/items/unit-20.webp)

  ---

  {A magnet on the crank sits inside a ring of copper coils. The chain is visible behind the alternator.}

**Combinations**
- `primary` [consume] + `twins` [transform] -> `shell`
- `sprocket` [consume] + `duplex` [transform] -> `frontcase`
- `clutch` [consume] + `duplex` [transform] -> `backcase`
- `clutch` [consume] + `frontcase` [transform] -> `ends`
- `sprocket` [consume] + `backcase` [transform] -> `ends`
- `ends` [consume] + `shell` [transform] -> `chain`
- `rotor` [consume] + `chain` [transform] -> `unit`

## `bench12` Front drum brake

background: ![Work surface](assets/jali.webp)

*Brakes*

Inside the front drum, two brake shoes push outwards to slow the wheel.

**Goals**
- Linings on both shoes -- `shoes`
- next: Shoes against the cams -- `drumplate`
- next: Link between the arms -- `frontbrake`
- Cams in the brake plate -- `spread`

**Items**
- `brakeplate` Front brake plate
  - icon: ![Front brake plate](assets/items/brakeplate.webp)

  ---

  {Two pivots stand on opposite sides of a circular plate.}

- `shoe` Brake shoes
  - icon: ![Brake shoes](assets/items/shoe.webp)

  ---

  {Two curved metal shoes have broad outer edges.}

- `lining` Brake linings
  - icon: ![Brake linings](assets/items/lining.webp)

  ---

  {Two rust-coloured strips follow the curves of the shoes.}

- `cam` Brake cams
  - icon: ![Brake cams](assets/items/cam.webp)

  ---

  {Two short shafts have flat ends and outside arms. One arm reaches farther for the brake cable.}

- `link` Brake link rod
  - icon: ![Brake link rod](assets/items/link.webp)

  ---

  {A slim rod ends in two round joints.}

- `shoes` Brake shoes
  - icon: ![Brake shoes](assets/items/shoes.webp)

  ---

  {Two curved shoes have brown friction strips along their outer edges.}

- `spread` Front brake plate
  - icon: ![Front brake plate](assets/items/spread.webp)

  ---

  {Two arms stick out from the plate. The flat ends of the shafts face the shoes.}

- `drumplate` Front brake without link rod
  - icon: ![Front brake without link rod](assets/items/drumplate.webp)

  ---

  {The shoes rest against the cams. Springs pull the shoes together. The outside arms are still separate.}

- `frontbrake` Front brake
  - icon: ![Front brake](assets/items/frontbrake-animated.webp)
  - from chapter `bench13` icon: ![Front brake](assets/items/frontbrake-13.webp)

  ---

  **Front brake**

  ![Front brake](assets/items/frontbrake-animated.webp)

  {A slim rod links the two arms. In the cutaway the longer arm pulls the rod up. Both cams turn and the shoes spread slightly before the springs pull them back.}

  The front brake presses two curved shoes against the inside of a spinning drum. Watch the thin rod between the arms. One cable pulls on the longer arm and the rod makes the other arm move with it.

  Each arm turns a cam that pushes a shoe outwards. Both shoes face the same way around the drum. As the bike rolls forwards, the drum itself helps pull each shoe more firmly into contact.

**Combinations**
- `lining` [consume] + `shoe` [transform] -> `shoes`
- `cam` [consume] + `brakeplate` [transform] -> `spread`
- `shoes` [consume] + `spread` [transform] -> `drumplate`
- `link` [consume] + `drumplate` [transform] -> `frontbrake`

## `bench13` Front wheel

background: ![Work surface](assets/jali.webp)

*Front wheel*

When the brake stops the hub, it’s the spokes that stop the rim.

**Goals**
- Hub in the middle of the rim -- `centred`
- next: Spokes from hub to rim -- `lace`
- next: Tyre on the rim -- `shod`
- next: Front brake in the drum -- `front`
- Inner tube in the tyre -- `boot`

**Items**
- `hub` Front hub and drum
  - icon: ![Front hub and drum](assets/items/hub.webp)

  ---

  {An open drum has a flange pierced by small holes.}

- `spoke` Front spoke
  - icon: ![Front spoke](assets/items/spoke.webp)

  ---

  {The bent wire spans the gap between hub and rim. A brass nut called a nipple fits the threaded end.}

- `rim` Front rim
  - icon: ![Front rim](assets/items/rim.webp)

  ---

  {A bright circular channel has a line of small holes.}

- `tube` Inner tube
  - icon: ![Inner tube](assets/items/tube.webp)

  ---

  {A smooth charcoal hoop has a short brass valve.}

- `tyre` Ribbed front tyre
  - icon: ![Ribbed front tyre](assets/items/tyre.webp)

  ---

  {Fine ribs follow the circumference of a thick black tyre.}

- `centred` Front hub inside rim
  - icon: ![Front hub inside rim](assets/items/centred.webp)

  ---

  {The drum sits at the centre of the bare rim. A clear gap separates the two rows of holes.}

- `lace` Front wheel without tyre
  - icon: ![Front wheel without tyre](assets/items/lace.webp)

  ---

  {Each wire reaches the inside of the bright rim.}

- `boot` Front tyre
  - icon: ![Front tyre](assets/items/boot.webp)

  ---

  {The inner tube shows at the inside lip with its little valve.}

- `shod` Front wheel and open drum
  - icon: ![Front wheel and open drum](assets/items/shod.webp)

  ---

  **Front wheel and open drum**

  ![Front wheel and open drum](assets/items/shod.webp)

  {A ribbed tyre surrounds the rim. The open drum is still visible.}

  The hollow drum at the hub receives the front brake. Look at the spokes where they join the edge of the hub.

  Follow a spoke from the rim towards the hub. It misses the centre by quite a distance. That angle gives the spoke leverage. When the brake slows the hub, some spokes pull harder on the rim and slow it too.

- `front` Front wheel
  - icon: ![Front wheel](assets/items/front.webp)
  - from chapter `bench18` icon: ![Front wheel](assets/items/front-18.webp)

  ---

  **Front wheel**

  ![Front wheel](assets/items/front.webp)

  {The brake plate closes the hub. Its two arms are linked.}

  The brake grips the wheel at its centre, the hub. The tyre grips the road out at the rim. The spokes connect the two.

**Combinations**
- `hub` [consume] + `rim` [transform] -> `centred`
- `spoke` [consume] + `centred` [transform] -> `lace`
- `tube` [consume] + `tyre` [transform] -> `boot`
- `boot` [consume] + `lace` [transform] -> `shod`
- `frontbrake` [consume] + `shod` [transform] -> `front`

## `bench14` Rear wheel and cush drive

background: ![Work surface](assets/jali.webp)

*Rear wheel and cush drive*

Rubber blocks inside the hub soften each tug of the chain.

**Goals**
- Cushioned hub inside the rim -- `rearcentred`
- next: Spokes in place -- `rearlace`
- next: Tyre on the rim -- `quick`
- next: Sprocket on the rear wheel -- `rear`
- Rear brake inside the drum -- `rearbrake`

**Items**
- `rearhub` Rear hub
  - icon: ![Rear hub](assets/items/rearhub.webp)

  ---

  {Deep pockets surround the centre of a hub.}

- `rubber` Rubber blocks
  - icon: ![Rubber blocks](assets/items/rubber.webp)

  ---

  {Four curved rubber blocks each have a slot for a metal blade.}

- `toothed` Sprocket drum
  - icon: ![Sprocket drum](assets/items/toothed.webp)

  ---

  {Four blades stand out from the back of the toothed drum.}

- `rearplate` Rear brake
  - icon: ![Rear brake](assets/items/rearplate.webp)

  ---

  {A single arm projects from the smaller brake plate.}

- `hoop` Rear rim
  - icon: ![Rear rim](assets/items/hoop.webp)

  ---

  {Holes for the spokes run along the channel between two polished edges.}

- `backtyre` Rear tyre and tube
  - icon: ![Rear tyre and tube](assets/items/backtyre.webp)

  ---

  {Rows of staggered blocks form the tread.}

- `wires` Rear spoke
  - icon: ![Rear spoke](assets/items/wires.webp)

  ---

  {A long bright spoke has a small head at one end.}

- `cush` Cushioned rear hub
  - icon: ![Cushioned rear hub](assets/items/cush.webp)

  ---

  {Four black blocks fill the pockets around the hub. Each block has a slot in the middle.}

- `rearbrake` Rear brake and sprocket
  - icon: ![Rear brake and sprocket](assets/items/rearbrake.webp)

  ---

  {A single brake arm lies inside the ring of sprocket teeth.}

- `barecentre` Bare hub inside rim
  - icon: ![Bare hub inside rim](assets/items/barecentre.webp)

  ---

  {The hub sits in the middle of the rim with all four pockets open.}

- `rearcentred` Cush drive
  - icon: ![Cush drive](assets/items/rearcentred.webp)

  Those four slots are where the pull of the chain reaches the wheel. The rubber takes the jolt.

  ---

  **Cush drive**

  ![Cush drive](assets/items/cush.webp)

  {The hub sits inside the bare rim. The slots in the rubber blocks face out.}

  A single-cylinder engine delivers its power in a series of pulses. The cush drive softens each pulse on its way to the back wheel.

  Four metal blades on the back of the sprocket drum fit into the slots in these rubber blocks. Each time the chain pulls, the blades squeeze the rubber a little.

- `rearlace` Rear wheel without tyre
  - icon: ![Rear wheel without tyre](assets/items/rearlace.webp)

  ---

  {Crossed spokes join the hub to the rim. The little nuts are still accessible inside the rim.}

- `quick` Rear wheel without sprocket
  - icon: ![Rear wheel without sprocket](assets/items/quick.webp)

  ---

  {Block tread surrounds the spokes. Rubber pockets remain visible at the centre.}

- `rear` Rear wheel
  - icon: ![Rear wheel](assets/items/rear.webp)
  - from chapter `bench18` icon: ![Rear wheel](assets/items/rear-18.webp)

  ---

  **Rear wheel**

  ![Rear wheel](assets/items/rear.webp)

  {The ring of teeth covers the rubber pockets at the hub.}

  A puncture on the back wheel presents a small puzzle. How do you get the wheel out when there’s a chain wrapped round the sprocket?

  On this Bullet the chain and sprocket can stay on the bike. The wheel slides sideways just far enough for the rubber blocks in its hub to slip off the blades on the brake drum.

**Combinations**
- `rubber` [consume] + `rearhub` [transform] -> `cush`
- `rearplate` [consume] + `toothed` [transform] -> `rearbrake`
- `rearhub` [consume] + `hoop` [transform] -> `barecentre`
- `rubber` [consume] + `barecentre` [transform] -> `rearcentred`
- `cush` [consume] + `hoop` [transform] -> `rearcentred`
- `wires` [consume] + `rearcentred` [transform] -> `rearlace`
- `backtyre` [consume] + `rearlace` [transform] -> `quick`
- `rearbrake` [consume] + `quick` [transform] -> `rear`

## `bench15` Telescopic fork

background: ![Work surface](assets/jali.webp)

*Front fork*

The oil in the fork keeps the bike from bouncing after a bump.

**Goals**
- Tubes inside the sliders -- `telescopic`
- next: Springs in both legs -- `leg`
- next: Front fork -- `forks`

**Items**
- `sliderleg` Fork sliders
  - icon: ![Fork sliders](assets/items/sliderleg.webp)

  ---

  {An opening in each slider shows amber oil above the axle clamp.}

- `stanchion` Fork tubes
  - icon: ![Fork tubes](assets/items/stanchion.webp)

  ---

  {Both polished tubes have open ends.}

- `coilleg` Fork springs
  - icon: ![Fork springs](assets/items/coilleg.webp)

  ---

  {Two long steel coils have closely spaced ends.}

- `crown` Fork yoke and stem
  - icon: ![Fork yoke and stem](assets/items/crown.webp)

  ---

  {A crosspiece has a socket on each side of an upright spindle.}

- `guard` Front mudguard
  - icon: ![Front mudguard](assets/items/guard.webp)

  ---

  {A triangular support holds the curved black guard.}

- `telescopic` Fork legs without springs
  - icon: ![Fork legs without springs](assets/items/telescopic.webp)

  ---

  {A narrow tube slides inside each wider one. Oil shows in the lower openings and the upper tubes have room for the springs.}

- `leg` Fork legs
  - icon: ![Fork legs](assets/items/leg.webp)

  ---

  {The coil springs sit above the oil in both legs.}

- `pairlegs` Fork without mudguard
  - icon: ![Fork without mudguard](assets/items/pairlegs.webp)

  ---

  {Two legs stand either side of the steering stem.}

- `forks` Front fork
  - icon: ![Front fork](assets/items/forks-animated.webp)
  - from chapter `bench18` icon: ![Front fork](assets/items/forks-18.webp)

  ---

  **Front fork**

  ![Front fork](assets/items/forks-animated.webp)

  {A curved guard bridges the two lower legs. In the demonstration, both sliders rise and fall together and the cutaway shows amber oil inside them.}

  The front fork holds the wheel and lets the rider steer. Watch both legs shorten together, just as they do over a bump.

  Springs inside the fork push the wheel back down. Look for the amber oil in the lower part of each leg. As the leg shortens, oil squeezes through narrow passages. This slows the bounce and warms the oil a little.

**Combinations**
- `stanchion` [consume] + `sliderleg` [transform] -> `telescopic`
- `coilleg` [consume] + `telescopic` [transform] -> `leg`
- `leg` [consume] + `crown` [transform] -> `pairlegs`
- `guard` [consume] + `pairlegs` [transform] -> `forks`

## `bench16` Frame and rear suspension

background: ![Work surface](assets/jali.webp)

*Frame and rear suspension*

When the back wheel hits a bump, the swinging arm lets it rise under the saddle.

**Goals**
- Rear suspension unit -- `shock`
- Frame, stand and rear suspension -- `frame`

**Items**
- `framebare` Main frame
  - icon: ![Main frame](assets/items/framebare.webp)

  ---

  {Two folding footrests stick out behind the open space for the engine.}

- `arm` Swinging arm
  - icon: ![Swinging arm](assets/items/arm.webp)

  ---

  {Two rails run from a pivot tube to slotted ends.}

- `damper` Rear damper
  - icon: ![Rear damper](assets/items/damper.webp)

  ---

  {A polished piston rod enters a cylinder with an eye at each end of the unit.}

- `springback` Rear coil spring
  - icon: ![Rear coil spring](assets/items/springback.webp)

  ---

  {A broad chrome coil has flat end turns.}

- `stand` Centre stand
  - icon: ![Centre stand](assets/items/stand.webp)

  ---

  {A crossbar joins the two feet. A short lever sticks out for the rider’s foot.}

- `shock` Rear suspension unit
  - icon: ![Rear suspension unit](assets/items/shock.webp)

  ---

  {A chrome spring wraps round the damper body.}

- `hinge` Frame
  - icon: ![Frame](assets/items/hinge.webp)

  ---

  {The rear arm reaches back from the low frame pivot.}

- `standing` Frame
  - icon: ![Frame](assets/items/standing.webp)

  ---

  {The stand reaches down from the frame. The pivot for the swinging arm is still free.}

- `supported` Frame
  - icon: ![Frame](assets/items/supported.webp)

  ---

  {The arm extends behind the stand. Two pairs of mounting points face each other across the gap.}

- `sprungframe` Frame without stand
  - icon: ![Frame without stand](assets/items/sprungframe.webp)

  ---

  {A pair of spring units slopes down to the swinging arm.}

- `frame` Frame
  - icon: ![Frame](assets/items/frame.webp)
  - from chapter `bench18` icon: ![Frame](assets/items/frame-18.webp)

  ---

  **Frame**

  ![Frame](assets/items/frame.webp)

  {Two feet reach down beneath the pivot. A spring unit joins each side of the arm to the frame.}

  Follow the two springs down from the frame. They meet the swinging arm that carries the back wheel. When the wheel hits a bump, the arm pivots up and squeezes the springs. An oil damper inside each spring slows the bounce.

  In 1948 two Bullet riders won gold medals at the International Six Days Trial in Italy. A year later you could buy a road-going 350 with the same kind of rear suspension.

**Combinations**
- `springback` [consume] + `damper` [transform] -> `shock`
- `arm` [consume] + `framebare` [transform] -> `hinge`
- `shock` [consume] + `hinge` [transform] -> `sprungframe`
- `stand` [consume] + `sprungframe` [transform] -> `frame`
- `stand` [consume] + `framebare` [transform] -> `standing`
- `arm` [consume] + `standing` [transform] -> `supported`
- `stand` [consume] + `hinge` [transform] -> `supported`
- `shock` [consume] + `supported` [transform] -> `frame`

## `bench17` Headlamp and controls

background: ![Work surface](assets/jali.webp)

*Headlamp and controls*

The headlamp and speedometer share a metal housing called the casquette.

**Goals**
- Headlamp -- `beam`
- next: Headlamp and controls in place -- `bars`

**Items**
- `casque` Casquette
  - icon: ![Casquette](assets/items/casque.webp)

  ---

  {A broad black casting has a round mouth, a small ammeter and an empty socket on top.}

- `mirror` Reflector
  - icon: ![Reflector](assets/items/mirror.webp)

  ---

  {A bright shallow bowl has a central hole.}

- `bulb` Headlamp bulb
  - icon: ![Headlamp bulb](assets/items/bulb.webp)

  ---

  {A clear globe sits on a brass base.}

- `lens` Headlamp lens
  - icon: ![Headlamp lens](assets/items/lens.webp)

  ---

  {Vertical ribs cross a glass disc in a chrome rim.}

- `speedo` Speedometer
  - icon: ![Speedometer](assets/items/speedo.webp)

  ---

  {A needle rests at the low end of a dial.}

- `handle` Handlebar
  - icon: ![Handlebar](assets/items/handle.webp)

  ---

  {Two bent grips flank a straight clamping area. Two round mirrors rise above the levers.}

- `lit` Headlamp without lens
  - icon: ![Headlamp without lens](assets/items/lit.webp)

  ---

  {A glass globe occupies the centre of the silver bowl.}

- `beam` Headlamp
  - icon: ![Headlamp](assets/items/beam.webp)

  ---

  **Headlamp**

  ![Headlamp](assets/items/beam.webp)

  {A ribbed lens covers the reflector.}

  A small bright bulb has to light a long stretch of road. The curved reflector behind it catches light that would otherwise shine backwards and sends it out through the glass.

  The ridges in the lens bend the light to spread the beam across the road.

- `face` Casquette without speedometer
  - icon: ![Casquette without speedometer](assets/items/face.webp)

  ---

  {A chrome rim fills the mouth between two small lamps. The round socket on top is empty.}

- `metered` Casquette
  - icon: ![Casquette](assets/items/metered.webp)

  ---

  {The speedometer sits beside the ammeter. The large opening at the front is empty.}

- `clamped` Casquette
  - icon: ![Casquette](assets/items/clamped.webp)

  ---

  {The handlebar sits across the casting. The large openings at the front and on top are empty.}

- `unlit` Casquette without headlamp
  - icon: ![Casquette without headlamp](assets/items/unlit.webp)

  ---

  {Two dials sit in front of the handlebar. The large opening below them is empty.}

- `undialled` Casquette without speedometer
  - icon: ![Casquette without speedometer](assets/items/undialled.webp)

  ---

  {The headlamp sits below the handlebar. A round socket beside the little ammeter is empty.}

- `dash` Casquette
  - icon: ![Casquette](assets/items/dash.webp)

  ---

  {The speedometer sits beside the smaller ammeter above the headlamp.}

- `bars` Casquette
  - icon: ![Casquette](assets/items/bars.webp)
  - from chapter `bench18` icon: ![Casquette](assets/items/bars-18.webp)

  Indian riders call the two little lamps above the headlight the “tiger eyes”.

  ---

  **Casquette**

  ![Casquette](assets/items/bars.webp)

  {A wide handlebar sits behind the two dials. The ribbed headlamp fills the front of the casting.}

  *Casquette* is French for a cap. This one sits on top of the fork. Royal Enfield introduced it in 1954 to house the headlamp and instruments in a single casting.

  The front wheel spins a flexible shaft inside a cable that runs up to the speedometer. The faster it turns, the farther the needle swings. The smaller dial is an ammeter. It shows whether the battery is gaining or losing charge.

**Combinations**
- `bulb` [consume] + `mirror` [transform] -> `lit`
- `lens` [consume] + `lit` [transform] -> `beam`
- `beam` [consume] + `casque` [transform] -> `face`
- `speedo` [consume] + `face` [transform] -> `dash`
- `handle` [consume] + `dash` [transform] -> `bars`
- `speedo` [consume] + `casque` [transform] -> `metered`
- `handle` [consume] + `casque` [transform] -> `clamped`
- `beam` [consume] + `metered` [transform] -> `dash`
- `handle` [consume] + `metered` [transform] -> `unlit`
- `speedo` [consume] + `clamped` [transform] -> `unlit`
- `beam` [consume] + `clamped` [transform] -> `undialled`
- `handle` [consume] + `face` [transform] -> `undialled`
- `beam` [consume] + `unlit` [transform] -> `bars`
- `speedo` [consume] + `undialled` [transform] -> `bars`

## `bench18` Rolling chassis

background: ![Work surface](assets/jali.webp)

*Rolling chassis*

Even at this stage you could wheel the Bullet out of the workshop.

**Goals**
- Steering bearings and rear mudguard on the frame -- `readyframe`
- next: Fork through the steering bearings -- `steered`
- next: Both wheels and handlebar on the chassis -- `roller`

**Items**
- `race` Steering bearing
  - icon: ![Steering bearing](assets/items/race.webp)

  ---

  {A single row of steel balls sits between two rings.}

- `backguard` Rear mudguard
  - icon: ![Rear mudguard](assets/items/backguard.webp)

  ---

  {A red tail light sits between two amber indicators on the black mudguard.}

- `neck` Frame without rear mudguard
  - icon: ![Frame without rear mudguard](assets/items/neck.webp)

  ---

  {Bright rings line the top and bottom of the steering head.}

- `guarded` Frame without steering bearing
  - icon: ![Frame without steering bearing](assets/items/guarded.webp)

  ---

  {A black arc rises over the back end. The steering socket is empty.}

- `readyframe` Frame ready for the fork
  - icon: ![Frame ready for the fork](assets/items/readyframe.webp)

  ---

  {The steering bearings sit at the front of the frame and the mudguard curves over the back.}

- `steered` Chassis
  - icon: ![Chassis](assets/items/steered.webp)

  ---

  {The fork stem projects through the steering bearings. Its top is bare.}

- `frontonly` Chassis with front wheel
  - icon: ![Chassis with front wheel](assets/items/frontonly.webp)

  ---

  {Only the front wheel is on the chassis. The fork stem projects above the yoke.}

- `rearonly` Chassis with rear wheel
  - icon: ![Chassis with rear wheel](assets/items/rearonly.webp)

  ---

  {The wheel sits beneath the rear mudguard. The fork ends are bare.}

- `bothwheels` Chassis without Casquette
  - icon: ![Chassis without Casquette](assets/items/bothwheels.webp)

  ---

  {The chassis stands on both wheels. The fork stem sticks up between the tops of the fork legs.}

- `guards` Chassis without wheels
  - icon: ![Chassis without wheels](assets/items/guards.webp)

  ---

  {The headlamp sits above the fork. Two guards hang over empty wheel spaces.}

- `firstfront` Chassis without rear wheel
  - icon: ![Chassis without rear wheel](assets/items/firstfront.webp)

  ---

  {The ribbed tyre nestles under the forward guard.}

- `firstrear` Chassis without front wheel
  - icon: ![Chassis without front wheel](assets/items/firstrear.webp)

  ---

  {The block tread sits beneath the red lamp.}

- `roller` Rolling chassis
  - icon: ![Rolling chassis](assets/items/roller.webp)
  - from chapter `bench21` icon: ![Rolling chassis](assets/items/roller-21.webp)

  ---

  **Rolling chassis**

  ![Rolling chassis](assets/items/roller.webp)

  {Both tyres meet the same line. The centre of the frame is empty.}

  A rolling chassis is a frame on wheels that can already roll and steer. Where the fork turns inside the frame, two rings of steel balls carry the load. One sits at the top and one at the bottom. Their spacing keeps the fork steady under braking.

  The big gap below the top tube could take quite different engines. In 1949 Royal Enfield’s 350 Bullet and 500 Twin shared a frame, front fork and rear suspension.

**Combinations**
- `race` [consume] + `frame` [transform] -> `neck`
- `backguard` [consume] + `frame` [transform] -> `guarded`
- `backguard` [consume] + `neck` [transform] -> `readyframe`
- `race` [consume] + `guarded` [transform] -> `readyframe`
- `forks` [consume] + `readyframe` [transform] -> `steered`
- `bars` [consume] + `steered` [transform] -> `guards`
- `front` [consume] + `steered` [transform] -> `frontonly`
- `rear` [consume] + `steered` [transform] -> `rearonly`
- `rear` [consume] + `frontonly` [transform] -> `bothwheels`
- `front` [consume] + `rearonly` [transform] -> `bothwheels`
- `bars` [consume] + `frontonly` [transform] -> `firstfront`
- `bars` [consume] + `rearonly` [transform] -> `firstrear`
- `bars` [consume] + `bothwheels` [transform] -> `roller`
- `front` [consume] + `guards` [transform] -> `firstfront`
- `rear` [consume] + `guards` [transform] -> `firstrear`
- `rear` [consume] + `firstfront` [transform] -> `roller`
- `front` [consume] + `firstrear` [transform] -> `roller`

## `bench19` Petrol tank and toolbox

background: ![Work surface](assets/jali.webp)

*Petrol tank and toolbox*

At the factory near Madras, painters still stripe Bullet tanks by hand.

**Goals**
- Petrol tank ready for the frame -- `tank`
- Tools in the box -- `tools`

**Items**
- `tankbody` Petrol tank
  - icon: ![Petrol tank](assets/items/tankbody.webp)

  ---

  {Gold lines follow the curve of a black shell. The filler is open and a small threaded outlet projects underneath.}

- `badge` Winged tank badge
  - icon: ![Winged tank badge](assets/items/badge.webp)

  ---

  {Two gold wings flank a red enamel centre.}

- `tap` Petrol tap
  - icon: ![Petrol tap](assets/items/tap.webp)

  ---

  {A little brass lever crosses a threaded valve with a short pipe below.}

- `lid` Filler cap
  - icon: ![Filler cap](assets/items/lid.webp)

  ---

  {A low silver dome has a thin sealing lip.}

- `tapped` Tank with open filler
  - icon: ![Tank with open filler](assets/items/tapped.webp)

  ---

  {A brass tap hangs from the low rear corner. The filler neck is open.}

- `cappedtank` Tank without petrol tap
  - icon: ![Tank without petrol tap](assets/items/cappedtank.webp)

  ---

  {A silver cap closes the filler. The outlet underneath is bare.}

- `closed` Tank without badge
  - icon: ![Tank without badge](assets/items/closed.webp)

  ---

  {A cap and tap close the two openings. The black panel between the gold lines is bare.}

- `badged` Petrol tank
  - icon: ![Petrol tank](assets/items/badged.webp)

  ---

  {A red badge sits between the gold lines. The filler and outlet are open.}

- `uncapped` Tank with open filler
  - icon: ![Tank with open filler](assets/items/uncapped.webp)

  ---

  {The badge sits above the tap. The filler neck is open.}

- `untapped` Tank without petrol tap
  - icon: ![Tank without petrol tap](assets/items/untapped.webp)

  ---

  {The cap and badge are in place. The outlet underneath is bare.}

- `tank` Petrol tank
  - icon: ![Petrol tank](assets/items/tank.webp)
  - from chapter `bench22` icon: ![Petrol tank](assets/items/tank-22.webp)

  The gold lines are called Madras stripes. The painter has to keep them the same distance apart as the tank curves away under the brush.

  ---

  **Petrol tank**

  ![Petrol tank](assets/items/tank.webp)

  {A red and gold badge sits inside two sweeping gold lines.}

  How do you press a flat sheet of steel into the shape of a petrol tank? At the new factory near Madras, engineer Harry Sandford built a press from the landing gear of a wrecked Dakota aircraft.

  The tank straddles the frame. Petrol runs down to the carburettor by gravity. A vent in the cap lets air in as the tank empties.

- `pouch` Empty tool roll
  - icon: ![Empty tool roll](assets/items/pouch.webp)

  ---

  {Three stitched pockets open at different heights on a folded piece of canvas.}

- `spanner` Ring spanner
  - icon: ![Ring spanner](assets/items/spanner.webp)

  ---

  {Two ring ends of different sizes share a flat handle.}

- `toolbox` Empty toolbox
  - icon: ![Empty toolbox](assets/items/toolbox.webp)

  ---

  {The black door swings out to reveal an empty five-sided box.}

- `toolroll` Tool roll
  - icon: ![Tool roll](assets/items/toolroll.webp)

  ---

  {A bright ring end projects from a canvas pocket.}

- `boxroll` Toolbox with empty roll
  - icon: ![Toolbox with empty roll](assets/items/boxroll.webp)

  ---

  {An empty canvas pocket faces out through the open door.}

- `boxspanner` Toolbox with spanner
  - icon: ![Toolbox with spanner](assets/items/boxspanner.webp)

  ---

  {A silver spanner rests inside the open box. Both rings are visible.}

- `tools` Toolbox
  - icon: ![Toolbox](assets/items/tools.webp)
  - from chapter `bench22` icon: ![Toolbox](assets/items/tools-22.webp)

  Before a long trip on his 1975 Bullet, the writer Kartik Ware had the bike overhauled. His mechanic still gave him a long list of spares to take along.

  ---

  **Toolbox**

  ![Toolbox](assets/items/tools.webp)

  {The door stands open. The ring of the spanner shows above the canvas pocket inside the box.}

  The Bullet carries its tools in a metal box just below the saddle. Inside, a canvas roll keeps the spanners from rattling against one another.

  In 1997 forty Bullet riders left Delhi for the Himalayan pass of Khardung La. Their mechanic, Shiv Chandra Ghisad, had already ridden up from Pune to join them. By the time he got home he’d covered 5,200 km.

**Combinations**
- `tap` [consume] + `tankbody` [transform] -> `tapped`
- `lid` [consume] + `tankbody` [transform] -> `cappedtank`
- `badge` [consume] + `tankbody` [transform] -> `badged`
- `lid` [consume] + `tapped` [transform] -> `closed`
- `tap` [consume] + `cappedtank` [transform] -> `closed`
- `badge` [consume] + `tapped` [transform] -> `uncapped`
- `tap` [consume] + `badged` [transform] -> `uncapped`
- `badge` [consume] + `cappedtank` [transform] -> `untapped`
- `lid` [consume] + `badged` [transform] -> `untapped`
- `badge` [consume] + `closed` [transform] -> `tank`
- `lid` [consume] + `uncapped` [transform] -> `tank`
- `tap` [consume] + `untapped` [transform] -> `tank`
- `spanner` [consume] + `pouch` [transform] -> `toolroll`
- `spanner` [consume] + `toolbox` [transform] -> `boxspanner`
- `pouch` [consume] + `toolbox` [transform] -> `boxroll`
- `pouch` [consume] + `boxspanner` [transform] -> `tools`
- `spanner` [consume] + `boxroll` [transform] -> `tools`
- `toolroll` [consume] + `toolbox` [transform] -> `tools`

## `bench20` Saddle and engine covers

background: ![Work surface](assets/jali.webp)

*Saddle and engine covers*

The saddle cover keeps the rain out, and the engine covers keep the oil in.

**Goals**
- Covered saddle -- `saddle`
- Primary and rocker covers in place -- `enclosed`

**Items**
- `pan` Saddle pan
  - icon: ![Saddle pan](assets/items/pan.webp)

  ---

  {A curved rail rises from the back of the metal base.}

- `foam` Saddle foam
  - icon: ![Saddle foam](assets/items/foam.webp)

  ---

  {A thick layer of honey-coloured foam dips towards the front.}

- `cover` Saddle cover
  - icon: ![Saddle cover](assets/items/cover.webp)

  ---

  {A strap crosses the ribbed black cover. Pale piping runs along the edge.}

- `cushion` Uncovered saddle
  - icon: ![Uncovered saddle](assets/items/cushion.webp)

  ---

  {The foam rests on the curved metal pan.}

- `saddle` Saddle
  - icon: ![Saddle](assets/items/saddle.webp)
  - from chapter `bench22` icon: ![Saddle](assets/items/saddle-22.webp)

  ---

  **Saddle**

  ![Saddle](assets/items/saddle.webp)

  {A slim bright seam runs under the ribbed black saddle.}

  In December 1950 Winifred Wells strapped a suitcase to her Bullet 350. She rode from Perth to Sydney and back in three weeks.

  This later Bullet has a long saddle for two. Foam spreads their weight over a steel pan. The passenger has a handrail at the back and a pair of footrests that fold up against the frame. The rider’s footrests share a fixed bar under the engine.

- `covers` Primary chaincase cover
  - icon: ![Primary chaincase cover](assets/items/covers.webp)

  ---

  {One aluminium cover has a broad rounded end and a narrower one.}

- `rockercap` Rocker cover
  - icon: ![Rocker cover](assets/items/rockercap.webp)

  ---

  {A small rounded cap has two nuts on top.}

- `capfirst` Power unit without a chaincase cover
  - icon: ![Power unit without a chaincase cover](assets/items/capfirst.webp)

  ---

  {Two caps sit on the cylinder head. The clutch and alternator are exposed.}

- `primaryfirst` Power unit without rocker covers
  - icon: ![Power unit without rocker covers](assets/items/primaryfirst.webp)

  ---

  {A long cover hides the clutch. The rockers are still visible.}

- `enclosed` Power unit
  - icon: ![Power unit](assets/items/enclosed.webp)
  - from chapter `bench21` icon: ![Power unit](assets/items/enclosed-21.webp)

  ---

  {Two caps sit on the cylinder head. The long chaincase cover is on the left of the engine.}

**Combinations**
- `foam` [consume] + `pan` [transform] -> `cushion`
- `cover` [consume] + `cushion` [transform] -> `saddle`
- `covers` [consume] + `unit` [transform] -> `primaryfirst`
- `rockercap` [consume] + `unit` [transform] -> `capfirst`
- `covers` [consume] + `capfirst` [transform] -> `enclosed`
- `rockercap` [consume] + `primaryfirst` [transform] -> `enclosed`

## `bench21` Engine installation and final drive

background: ![Work surface](assets/jali.webp)

*Engine and rear chain*

A second chain carries power from the gearbox to the rear wheel.

**Goals**
- Power unit in the frame -- `engined`
- next: Chain to the rear wheel -- `driven`
- next: Chain guard in place -- `chainshield`
- next: Intake, electrics and exhaust in place -- `runner`

**Items**
- `chainguard` Chain guard
  - icon: ![Chain guard](assets/items/chainguard.webp)

  ---

  {A black channel curves down at one end. Two short stays hang below it.}

- `airbox` Air cleaner
  - icon: ![Air cleaner](assets/items/airbox.webp)

  ---

  **Air cleaner**

  ![Air cleaner](assets/items/airbox.webp)

  {A metal bracket runs down the side of a tall black box. A short rubber sleeve projects from the top.}

  The air cleaner traps dust before it can enter the engine. Its bracket fixes to the frame. The carburettor sits on the engine, which shakes as it runs.

  The ribbed rubber sleeve joins the two. It can flex while keeping dust out of the clean air on its way to the carburettor.

- `battery` Battery and carrier
  - icon: ![Battery and carrier](assets/items/battery.webp)

  ---

  {A strap holds the battery in a tray. A rubber cap covers the terminals.}

- `finalchain` Rear chain
  - icon: ![Rear chain](assets/items/finalchain.webp)

  ---

  **Rear chain**

  ![Rear chain](assets/items/finalchain.webp)

  {The two ends of the chain lie slightly apart along the lower run.}

  The rear chain takes power from a small sprocket on the gearbox to a larger one on the back wheel. The small sprocket has 16 teeth and the large one has 38. The gearbox sprocket has to turn more than twice to turn the wheel once.

  Look for the small gap in the lower run. A joining link closes the chain after it goes round both sprockets.

- `pipe` Exhaust system
  - icon: ![Exhaust system](assets/items/pipe.webp)

  ---

  **Exhaust system**

  ![Exhaust system](assets/items/pipe.webp)

  {A curved chrome pipe leads into a long straight silencer.}

  On his 1975 Bullet, the writer Kartik Ware could pick out the tapping of the valves and the sound of the chain near his left foot. Above them both came the thump of the exhaust.

  Each time the exhaust valve opens, a pulse of hot gas travels down the pipe. The wide silencer softens those pulses.

- `engined` Chassis without rear chain
  - icon: ![Chassis without rear chain](assets/items/engined.webp)

  ---

  {The engine sits in the frame. A cutaway shows the two bare sprockets on the far side.}

- `driven` Chassis
  - icon: ![Chassis](assets/items/driven.webp)

  ---

  {The chain runs from the small sprocket on the gearbox to the large one on the back wheel.}

- `chainshield` Chassis
  - icon: ![Chassis](assets/items/chainshield.webp)

  ![Mountings for the air cleaner and battery carrier](assets/items/mountings.webp)

  The two bolts on this side hold the air cleaner. The battery carrier fits on the far side. We’ll fit the air cleaner first.

  ---

  {A black guard follows the chain round the top of the rear sprocket. Two mounting points show beneath the top tube, one on either side of the frame.}

- `plugged` Chassis
  - icon: ![Chassis](assets/items/plugged.webp)

  ---

  {A black coil hangs from the frame just behind the cylinder.}

- `fuelled` Chassis
  - icon: ![Chassis](assets/items/fuelled.webp)

  ---

  {The silver carburettor sits behind the cylinder. Its round inlet faces the rear wheel.}

- `piped` Chassis
  - icon: ![Chassis](assets/items/piped.webp)

  ---

  {A chrome pipe curves down from the front of the cylinder head.}

- `cleaner` Chassis
  - icon: ![Chassis](assets/items/cleaner.webp)

  ---

  {The air cleaner sits beneath the top tube. Its rubber sleeve points towards the cylinder.}

- `unsupplied` Chassis
  - icon: ![Chassis](assets/items/unsupplied.webp)

  ---

  {The coil hangs beside the silver carburettor.}

- `sparking` Chassis
  - icon: ![Chassis](assets/items/sparking.webp)

  ---

  {The exhaust curves down in front of the cylinder. The coil is behind it.}

- `breathing` Chassis
  - icon: ![Chassis](assets/items/breathing.webp)

  ---

  {The carburettor and exhaust pipe sit on opposite sides of the cylinder.}

- `sideboxes` Chassis
  - icon: ![Chassis](assets/items/sideboxes.webp)

  ---

  {The black air cleaner sits in front of the battery and opens towards the engine.}

- `cleanplug` Chassis
  - icon: ![Chassis](assets/items/cleanplug.webp)

  ---

  {The coil hangs between the air cleaner and the cylinder.}

- `airway` Chassis
  - icon: ![Chassis](assets/items/airway.webp)

  ---

  {A ribbed sleeve joins the air cleaner to the carburettor.}

- `cleanpipe` Chassis
  - icon: ![Chassis](assets/items/cleanpipe.webp)

  ---

  {The exhaust curves under the engine. A gap separates the air cleaner from the head.}

- `nobattery` Chassis
  - icon: ![Chassis](assets/items/nobattery.webp)

  ---

  {The carburettor sits behind the cylinder. Both mounting brackets are still bare.}

- `cleanwired` Chassis
  - icon: ![Chassis](assets/items/cleanwired.webp)

  ---

  {There’s a gap for the carburettor between the air cleaner and the cylinder.}

- `cleaninlet` Chassis
  - icon: ![Chassis](assets/items/cleaninlet.webp)

  ---

  {A rubber sleeve joins the air cleaner to the carburettor. The battery sits on the far side.}

- `cleanignition` Chassis
  - icon: ![Chassis](assets/items/cleanignition.webp)

  ---

  {A sleeve joins the carburettor to the air cleaner. The coil hangs beside it.}

- `cleanside` Chassis
  - icon: ![Chassis](assets/items/cleanside.webp)

  ---

  {The battery sits beside the air cleaner. The exhaust bends down in front of the cylinder.}

- `cleanlit` Chassis
  - icon: ![Chassis](assets/items/cleanlit.webp)

  ---

  {The exhaust leaves the front of the cylinder head. The air cleaner stands behind it.}

- `airflow` Chassis
  - icon: ![Chassis](assets/items/airflow.webp)

  ---

  {The air cleaner and carburettor lead into the cylinder. A chrome pipe leads out.}

- `openport` Chassis without exhaust
  - icon: ![Chassis without exhaust](assets/items/openport.webp)

  ---

  {A sleeve joins the air cleaner to the carburettor. The exhaust port is open.}

- `openinlet` Chassis without carburettor
  - icon: ![Chassis without carburettor](assets/items/openinlet.webp)

  ---

  {A gap separates the air cleaner from the inlet on the cylinder head.}

- `openplug` Chassis without ignition
  - icon: ![Chassis without ignition](assets/items/openplug.webp)

  ---

  {The carburettor and exhaust meet the head. There’s a gap beside the carburettor for the coil.}

- `opentray` Chassis without battery
  - icon: ![Chassis without battery](assets/items/opentray.webp)

  ---

  {The battery carrier fits on the far side of the frame, behind the air cleaner.}

- `runner` Motorcycle chassis
  - icon: ![Motorcycle chassis](assets/items/runner.webp)
  - from chapter `bench22` icon: ![Motorcycle chassis](assets/items/runner-22.webp)

  ---

  {The engine sits between the wheels. The chain runs down the left side and the exhaust down the right.}

**Combinations**
- `enclosed` [consume] + `roller` [transform] -> `engined`
- `finalchain` [consume] + `engined` [transform] -> `driven`
- `chainguard` [consume] + `driven` [transform] -> `chainshield`
- `spark` [consume] + `chainshield` [transform] -> `plugged`
- `carb` [consume] + `chainshield` [transform] -> `fuelled`
- `pipe` [consume] + `chainshield` [transform] -> `piped`
- `airbox` [consume] + `chainshield` [transform] -> `cleaner`
- `spark` [consume] + `fuelled` [transform] -> `unsupplied`
- `carb` [consume] + `plugged` [transform] -> `unsupplied`
- `spark` [consume] + `piped` [transform] -> `sparking`
- `pipe` [consume] + `plugged` [transform] -> `sparking`
- `carb` [consume] + `piped` [transform] -> `breathing`
- `pipe` [consume] + `fuelled` [transform] -> `breathing`
- `battery` [consume] + `cleaner` [transform] -> `sideboxes`
- `spark` [consume] + `cleaner` [transform] -> `cleanplug`
- `airbox` [consume] + `plugged` [transform] -> `cleanplug`
- `carb` [consume] + `cleaner` [transform] -> `airway`
- `airbox` [consume] + `fuelled` [transform] -> `airway`
- `pipe` [consume] + `cleaner` [transform] -> `cleanpipe`
- `airbox` [consume] + `piped` [transform] -> `cleanpipe`
- `spark` [consume] + `breathing` [transform] -> `nobattery`
- `carb` [consume] + `sparking` [transform] -> `nobattery`
- `pipe` [consume] + `unsupplied` [transform] -> `nobattery`
- `battery` [consume] + `cleanplug` [transform] -> `cleanwired`
- `spark` [consume] + `sideboxes` [transform] -> `cleanwired`
- `battery` [consume] + `airway` [transform] -> `cleaninlet`
- `carb` [consume] + `sideboxes` [transform] -> `cleaninlet`
- `spark` [consume] + `airway` [transform] -> `cleanignition`
- `carb` [consume] + `cleanplug` [transform] -> `cleanignition`
- `airbox` [consume] + `unsupplied` [transform] -> `cleanignition`
- `battery` [consume] + `cleanpipe` [transform] -> `cleanside`
- `pipe` [consume] + `sideboxes` [transform] -> `cleanside`
- `spark` [consume] + `cleanpipe` [transform] -> `cleanlit`
- `pipe` [consume] + `cleanplug` [transform] -> `cleanlit`
- `airbox` [consume] + `sparking` [transform] -> `cleanlit`
- `carb` [consume] + `cleanpipe` [transform] -> `airflow`
- `pipe` [consume] + `airway` [transform] -> `airflow`
- `airbox` [consume] + `breathing` [transform] -> `airflow`
- `battery` [consume] + `cleanignition` [transform] -> `openport`
- `spark` [consume] + `cleaninlet` [transform] -> `openport`
- `carb` [consume] + `cleanwired` [transform] -> `openport`
- `battery` [consume] + `cleanlit` [transform] -> `openinlet`
- `spark` [consume] + `cleanside` [transform] -> `openinlet`
- `pipe` [consume] + `cleanwired` [transform] -> `openinlet`
- `battery` [consume] + `airflow` [transform] -> `openplug`
- `carb` [consume] + `cleanside` [transform] -> `openplug`
- `pipe` [consume] + `cleaninlet` [transform] -> `openplug`
- `spark` [consume] + `airflow` [transform] -> `opentray`
- `carb` [consume] + `cleanlit` [transform] -> `opentray`
- `pipe` [consume] + `cleanignition` [transform] -> `opentray`
- `airbox` [consume] + `nobattery` [transform] -> `opentray`
- `battery` [consume] + `opentray` [transform] -> `runner`
- `spark` [consume] + `openplug` [transform] -> `runner`
- `carb` [consume] + `openinlet` [transform] -> `runner`
- `pipe` [consume] + `openport` [transform] -> `runner`

## `bench22` Tank, saddle and fittings

background: ![Work surface](assets/jali.webp)

*Tank, saddle and fittings*

On this Bullet the right foot changes gear and the left works the back brake.

**Goals**
- Royal Enfield Bullet 350 -- `bullet`

**Items**
- `rests` Footrests
  - icon: ![Footrests](assets/items/rests.webp)

  ---

  {Two rubber footrests share a steel bar with a pair of mounting lugs.}

- `guardbox` Chassis
  - icon: ![Chassis](assets/items/guardbox.webp)

  ---

  {The toolbox fills the triangle below the bare saddle rails.}

- `guardtank` Bullet
  - icon: ![Bullet](assets/items/guardtank.webp)

  ---

  {The gold-lined tank sits above the finned cylinder.}

- `guardseat` Bullet
  - icon: ![Bullet](assets/items/guardseat.webp)

  ---

  {The saddle sits above the rear wheel. The top tube is bare.}

- `roadgear` Chassis
  - icon: ![Chassis](assets/items/roadgear.webp)

  ---

  {A rubber footrest sticks out below the kick starter.}

- `guardedbox` Bullet
  - icon: ![Bullet](assets/items/guardedbox.webp)

  ---

  {The toolbox sits behind the air cleaner. The saddle rails are bare.}

- `guardedsaddle` Bullet
  - icon: ![Bullet](assets/items/guardedsaddle.webp)

  ---

  {The toolbox sits under the saddle. The top tube is bare.}

- `guardedbike` Bullet
  - icon: ![Bullet](assets/items/guardedbike.webp)

  ---

  {The saddle meets the tank above an empty triangle in the frame.}

- `roadbox` Chassis
  - icon: ![Chassis](assets/items/roadbox.webp)

  ---

  {The toolbox and both footrests sit above the exhaust. The top tube and seat rails are bare.}

- `roadtank` Bullet
  - icon: ![Bullet](assets/items/roadtank.webp)

  ---

  {The tank sits above the engine. The rider’s footrest sits just above the exhaust.}

- `roadseat` Bullet
  - icon: ![Bullet](assets/items/roadseat.webp)

  ---

  {Two rubber footrests project below the saddle. The top tube is bare.}

- `barebar` Bullet without footrests
  - icon: ![Bullet without footrests](assets/items/barebar.webp)

  ---

  {The gear pedal projects just above the exhaust. There’s no footrest behind it.}

- `barerails` Bullet without a saddle
  - icon: ![Bullet without a saddle](assets/items/barerails.webp)

  ---

  {The gold-lined tank ends just ahead of the bare saddle rails.}

- `baretube` Bullet without a tank
  - icon: ![Bullet without a tank](assets/items/baretube.webp)

  ---

  {The top tube runs from the saddle to the steering head.}

- `baretriangle` Bullet without a toolbox
  - icon: ![Bullet without a toolbox](assets/items/baretriangle.webp)

  ---

  {The triangle between the spring and the air cleaner is empty.}

- `bullet` Royal Enfield Bullet 350
  - icon: ![Royal Enfield Bullet 350](assets/items/bullet.webp)
  - from chapter `bench23` icon: ![Running Bullet](assets/items/running-animated.webp)

  ---

  **Royal Enfield Bullet 350**

  ![Royal Enfield Bullet 350](assets/items/running-animated.webp)

  {Gold lines curve around the black tank. In the running cutaway the clutch centre turns with the drum. The short chain drives the clutch and the long one turns the back wheel.}

  This Indian Bullet 350 dates from around 2000. Follow the two chains from its single cylinder to the back wheel. In top gear the crank turns just over five times for each turn of the wheel.

  In 1956 the first Bullets arrived at the new factory near Madras in wooden crates. The factory in Redditch, England, sent parts for fifty bikes a month. The workers in India assembled them and gradually took over making the parts too.

**Combinations**
- `tools` [consume] + `runner` [transform] -> `guardbox`
- `tank` [consume] + `runner` [transform] -> `guardtank`
- `saddle` [consume] + `runner` [transform] -> `guardseat`
- `rests` [consume] + `runner` [transform] -> `roadgear`
- `tools` [consume] + `guardtank` [transform] -> `guardedbox`
- `tank` [consume] + `guardbox` [transform] -> `guardedbox`
- `tools` [consume] + `guardseat` [transform] -> `guardedsaddle`
- `saddle` [consume] + `guardbox` [transform] -> `guardedsaddle`
- `tank` [consume] + `guardseat` [transform] -> `guardedbike`
- `saddle` [consume] + `guardtank` [transform] -> `guardedbike`
- `tools` [consume] + `roadgear` [transform] -> `roadbox`
- `rests` [consume] + `guardbox` [transform] -> `roadbox`
- `tank` [consume] + `roadgear` [transform] -> `roadtank`
- `rests` [consume] + `guardtank` [transform] -> `roadtank`
- `saddle` [consume] + `roadgear` [transform] -> `roadseat`
- `rests` [consume] + `guardseat` [transform] -> `roadseat`
- `tools` [consume] + `guardedbike` [transform] -> `barebar`
- `tank` [consume] + `guardedsaddle` [transform] -> `barebar`
- `saddle` [consume] + `guardedbox` [transform] -> `barebar`
- `tools` [consume] + `roadtank` [transform] -> `barerails`
- `tank` [consume] + `roadbox` [transform] -> `barerails`
- `rests` [consume] + `guardedbox` [transform] -> `barerails`
- `tools` [consume] + `roadseat` [transform] -> `baretube`
- `saddle` [consume] + `roadbox` [transform] -> `baretube`
- `rests` [consume] + `guardedsaddle` [transform] -> `baretube`
- `tank` [consume] + `roadseat` [transform] -> `baretriangle`
- `saddle` [consume] + `roadtank` [transform] -> `baretriangle`
- `rests` [consume] + `guardedbike` [transform] -> `baretriangle`
- `tools` [consume] + `baretriangle` [transform] -> `bullet`
- `tank` [consume] + `baretube` [transform] -> `bullet`
- `saddle` [consume] + `barerails` [transform] -> `bullet`
- `rests` [consume] + `barebar` [transform] -> `bullet`

## `bench23` Running cutaway

"Any village blacksmith in India could get a Bullet running again."

**Goals**
- Royal Enfield Bullet 350 -- `bullet`
