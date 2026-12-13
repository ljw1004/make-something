# Technical accuracy of the 1966 MGB

The [story](../../contrib/mechanic-mgb/mgb.md) follows a British home-market, right-hand-drive GHN3 roadster with the five-bearing 18GB engine. The [parts survey](README.md#parts-survey) sets the specification. The illustration is a representative early-1966 car. The lookup chassis number does not establish a particular engine serial or every accessory fitted to an individual car.

The best visual reference is the **[RAC recognition form 508, effective 1 January 1966][fia]**. It identifies the GHN3 roadster and 18GB engine. [Page 2][photos] puts the cockpit, suspension, hubs and gearbox on one sheet. [Page 3][engine] shows both sides of the engine, the carburettors and the bare manifolds. Use the standard specifications on pages 5–11 for this build. Competition options and later amendments are separate.

## How the car goes together

| Chapters | What to look for in the model and the combinations |
| --- | --- |
| 1–3 · Crank and valves | Fit the crank into the block’s lined seats, then close the five main caps. The [connecting rod](../../contrib/mechanic-mgb/assets/items/pinned-piston-and-rod.webp) comes to the bench with its own cap seated. The fit includes removing the cap and bolting it back around the crank pin. One supply fits the [four rings][spec] in each piston. The [tappets][tappets] slide in sections of their block guides below the head. |
| 4–5 · Oil and coolant | The [oil circuit](graphics/models/oil-circuit.sculta) runs from the pump to the rear block outlet, through the cooler, then the filter. The [camshaft is on the left and the filter on the right][tappets]. Oil travels both ways along the gallery from the filter entry to feed all five main bearings. See the [gallery description][oil] and [factory drawing][gallery]. The [three-blade fan][spec] shares the pump spindle. |
| 6–7, 34 · Petrol and exhaust | The [two SUs](../../contrib/mechanic-mgb/assets/items/ch07-unfed-carburettors.webp) have their float bowls at the outer ends. Installing the [tee][tee] splits the hose between them. The throttle shaft links the two butterflies. On the car, both manifolds are on the left. The two outer branches connect cylinders 1 and 4 to the front downpipe. The shared central port for 2 and 3 feeds the rear downpipe. Both [silencers and the exit][exhaust] stay on the left. Compare the [bare manifolds][engine]. |
| 8–9, 32, 34–38 · Electrics | On the [Lucas coil][lucas], the fine secondary surrounds the iron core and the thick primary surrounds the secondary. The points interrupt the primary current. The [side-entry 25D4 distributor][distributor] on the right makes two revolutions for four crank revolutions, firing 1–3–4–2 twice. The [two six-volt batteries][electrics] sit behind the seats, one each side of the tunnel, with positive earth. Fitting the wired dashboard installs the dynamo and replaces the short teaching belt with the [common drive][belt] around all three pulleys. |
| 10–13 · Clutch and transmission | A section of the [bellhousing][fork] supports the release fork and slave cylinder. Each selector fork travels with its own rail. First gear reduces the output speed. The splined shaft drives the [overdrive carrier][od] and the annulus teeth move with the output inside a stationary cutaway. |
| 12 · Which synchroniser | This build uses the [steel 22H249 ring][steel] with gear 22H230 for second and brass rings for third and fourth. The [overdrive parts list][baulk] places the change at 18GB/RU/H31003. This choice assumes an engine after that change. |
| 14–15, 19, 22–23 · Drive and wheels | The [sliding joint][prop] is at the gearbox end. The pinion and crown wheel turn consistently into the finale. Each half-shaft enters its side gear. The [rear hub][hub] carries the drum and projects through it to the wire wheel. Its splines carry torque. The [spinner arrows][nuts] show the direction to undo each side’s [opposite thread][threads]. |
| 17–18, 20, 22, 28, 34–38 · Driving position | The [rack ahead of the front axle][rack] turns the hubs towards the steering input. The wheel, two main dials and pedals line up with the right seat. From the driver’s left come clutch, brake and accelerator. The [handbrake][hand] is on the right of the tunnel. On the [early fascia][dash] the combined oil and temperature gauge sits to the left of the two large dials and the fuel gauge to their right. |
| 20–22, 35 · Brakes | The [disc][disc] turns with the hub. The upright carries the caliper, clear of the disc track. Fitting the disc includes taking the wheel and hub off and putting them back. The rear drum has its own hub support. A [four-way junction][pipes] takes one master-cylinder line and supplies both front brakes and the rear line. The flexible rear hose leads to the axle tee. |
| 24–27, 33 · Body | The shell moves as a unit. The little front [quarterlight][vent] can pivot while the larger pane slides. The wipers turn in the screen plane through the [roadster’s 106° sweep][wipers]. The [round wing mirror][mirror] was a dealer fitment. Its position over the right front wheel is representative. |
| 31, 37 · Heating | Hot coolant travels through the head valve and the heater matrix. A [separate return][heat] joins the lower radiator hose at the pump. The return remains open on the bench until the heater goes into the car. |

## Chapter 14 physical review

### 12 December 2026 · Revised differential

The [current model](graphics/later/ch14.py) uses a common pitch apex for each mating pair. The 16-tooth side gears run against flat thrust washers. The two 12-tooth gears run against curved washers in a spherical seat. Both washers come with their respective gears. The full diameter of the cross pin now enters both cage walls. The [open cage](../../contrib/mechanic-mgb/assets/items/ch14-cage-awaiting-its-cross-pin.webp) shows the gears before the pin goes in.

The crown wheel seats on the flange and clears the cage. Its 40 teeth mesh with the ten on the drive pinion. The nose casting clears the pinion head. The carrier supports the outer bearing races while the inner races turn with the cage. Each wheel shaft has clearance under the side gear’s internal splines. Compare the [stationary cage](../../contrib/mechanic-mgb/assets/items/ch14-rear-differential.webp) with the [driven axle](../../contrib/mechanic-mgb/assets/items/ch14-rear-axle.webp).

**Fit check.** Section the compiled solids through the cross pin and wheel shafts, then through the pinion and wheel shafts. Check each washer against its seat, each roller against both races and each shaft against the matching splines. Use the transforms from [the scene builder](graphics/later/scene.py) and intersect the separate moving parts with Manifold. Treat the teeth and splines as portions of their own blanks. Check the wheel-end hardware separately from the differential.

The revised fits passed the section and clearance checks. No interference was detected between the differential components at the 43 relative gear poses or 48 driven axle poses. The rollers came within 0.02 mm of both races at rest. The shaft cores cleared the internal spline tips by 0.35 mm. These measurements describe the illustration. The tooth flanks and bearing motion are simplified, and the tests sample poses without simulating load or wear.

### 11 December 2026 · Original model

The [comparison and contact sheet](art-review/2026.12.11_19.01.28/chapter-14.pdf) records the first correction to the blue marks, two sections and all eight fits. Correcting the depth exposed the problems below in the earlier geometry.

| Fit | Physical finding |
| --- | --- |
| Partly filled gear cage | The side gears point inwards on the correct axis. They float clear of their backing surfaces by at least 2.5 and 3.1 mm. Each needs a seat and thrust washer. These can come seated on the gears, keeping one object per gesture. |
| Unpinned bevel gears | The two small gears line up with the cross holes. All four contacts between the small gears and side gears intersect. Even with every tooth removed, the bodies overlap by about 2,070 mm³ per pair. The cones need new profiles and seating depths. The small gears also lack their curved backing seats and thrust washers. |
| Cross pin | The pin passes through the small gears. Its tips reach the nominal inner radius of the cage, and its full diameter ends 3 mm short of the wall on each side. The ends need to extend into the cage bores. The retaining dowel can be implicit in the same fit. |
| Crown wheel, drive pinion and bearings | The crown wheel meets the flat cage flange but intersects the cage body. At the drive end the crown blank, pinion body and nose casting occupy some of the same space. The bearing rollers have daylight on both sides and the outer races lack visible carrier seats. These fits need clearance around the moving gears and support at the bearings. |
| Wheel shafts | The shafts and side gears share axes and turn together. The internal spline tips project about 0.4 mm into the smooth shaft cores. The grooves need enough depth to clear them. |

The separate differential demonstrates cornering with the cage held still. The small gears spin on the cross pin as the side gears counterrotate. In the complete axle, the cage carries the pin around as well. The axes stay aligned through all 43 and 48 poses respectively. Correct relative motion can coexist with interfering solids.

Compare the [banjo axle parts drawing, items 13–22](https://mgaguru.com/mgtech/books/spl/spl_mgb_190-202.pdf#page=3) and [workshop manual H.4–H.5](https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=205). The real pinion and differential sit in a removable carrier. The axle bench combines this with the housing for the last three fits.

## What the drawings simplify

- **Keep the characteristic mechanisms.** The independent coils and lever dampers in 16, opposed front pistons in 20, [two pistons per rear cylinder][disc] in 21 and rear leaf springs in 23 match the [1966 running gear][running]. The unusual use of both inner cable pull and outer casing thrust in 22 is [correct for the handbrake][hand]. In 29–30 the [speedometer magnet and cup][speed] work across a gap and the [two pressure tubes][dual] really do share one instrument. Keep both orders of fitting the oil and temperature mechanisms to the case.
- **Preserve both assembly orders where the physical result agrees.** Either set of valves can go first. Either side of the petrol pump can connect first. The timing drive in 3 and gearbox in 11–12 are useful exploded views. In an actual build the [chain goes on with the sprockets][chain] and the [synchronisers go onto the mainshaft][shaft] before it is enclosed. The open sections show the final seating. Optional reading explains which pieces go onto the shaft together.
- **Keep the explanatory scale.** The 89 mm model stroke is close to 88.9 mm. The [valve events and twin springs][valves] suit this engine. Five output turns for four input turns in overdrive approximate the [factory 0.802 ratio][ratios] very well. Four propeller turns per wheel turn approximate 3.909. Enlarged oil films and points gaps, slower motion and fixed inspection windows help the lesson. The two gear ratios are rounded so the mechanism can run at a legible speed and return to its starting pose in one short loop.
- **Show the working side.** The oil bench exposes the filter side. The timing and cooling benches use a mirrored view so that the cam drive and hose windows stay in front. The block stays open towards the reader. A [section at the back of the block](graphics/README.md#playable-artwork-and-scale) brings the relief valve into view and turns its bore upright to expose the spring. The car establishes left and right. The cutaway through the bulkhead, the heater supports and the bends in the cables and pipes illustrate connections. Their dimensions are approximate.

## Fitted colour and depth

The previous renderer drew a second blue copy over the assembly in 18 pictures. It covered nearer metal in both chapter 14 gear fits and both axle casing fits. The same method affected the hub in 17, window and strikers in 25, belts in 28, heater in 31, bonnet catch in 33, ignition in 34, brakes and mounts in 35, and heater, tools and dashboard in 37. The [design brief](../../contrib/mechanic-mgb/design-brief.md#preserve-size-through-a-build) now requires normal occlusion throughout.

The later renderer now shades the visible faces in the ordinary depth pass. The hub bench looks through the existing opening, the heater bench looks up at the flap, and the open cockpit has a section through the scuttle. All 136 marked stills across 505 later still views, including alternative fits and returns, matched a fresh depth-tested render. Chapters 1–5 already use the whole assembly to mask the visible faces. The instrument layers and moving rewards carry no blue fitting overlay.

## Scope

Reviewed all 345 recipes and four instrument installations in [mgb.md](../../contrib/mechanic-mgb/mgb.md) against the [selected build](README.md#parts-survey). Three Astra 6.3 low reviewers divided the [original 38 chapter sheets](art-review/2026.12.11_16.03.54/chapter-sheets.pdf) into 1–13, 14–26 and 27–38, including alternate fits, returning views, motion samples and catalogue art. Follow-up checks used the delivered pictures, selected decoded loops, model placements and relative rotations. The model checks covered 128 piston and rod positions, 109 samples of steering and accelerator movement, and two complete firing sequences in each of the powertrain and final loops. All 660 item files appeared in the chapter sheets. All 3,293 frames decoded, including 60 loops. The portable art met the pickup dimensions. Story lint found zero errors. The dashboard stays on the bench for four gauge installations and transforms on wiring, which explains the mixed-fates warning. Visual inspection sampled the motion. Small hidden clearances and exact dimensions of individual fittings remain approximate.

[fia]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf
[photos]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=2
[engine]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=3
[running]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=7
[hand]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=251
[speed]: https://vintagetriumphregister.org/maintain/instruments/speedo_repair_2017.pdf#page=30
[dual]: https://www.mgb-stuff.org.uk/enginetext.htm#:~:text=With%20the%20dual%20gauge
[spec]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=8
[valves]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=9
[electrics]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=10
[ratios]: https://historicdb.fia.com/sites/default/files/car_attachment/1601070001/homologation_form_number_508_group_3.pdf#page=11
[distributor]: https://www.mgocspares.co.uk/parts/mg/mgb/electrics/ignition/distributor
[lucas]: https://www.da7c.co.uk/History%20Section/LUCAS%20ACHIVE/lucas%20coil%20course%203.pdf#page=8
[baulk]: https://barneymg.chicagolandmgclub.com/mgtech/books/spl/spl_mgb_91-126.pdf#page=14
[steel]: https://www.mgaguru.com/mgtech/gearbox/gt112.htm
[nuts]: https://www.mgocspares.co.uk/parts/mg/mgb/road-wheels/wheel-spinners
[threads]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=344
[vent]: https://cchl.co.uk/images/pdfs/To-B-or-not-to-B.pdf#page=140
[rack]: https://www.mgb-stuff.org.uk/suspensiontext.htm#:~:text=the%20MGB%20rack%20being%20ahead
[od]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=139
[hub]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=204
[prop]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=198
[oil]: https://www.mgb-stuff.org.uk/enginetext.htm#:~:text=The%20output%20from%20the%20pump
[gallery]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=37
[heat]: https://www.mgb-stuff.org.uk/heatertext.htm#:~:text=heated%20coolant%20comes%20out
[tee]: https://www.mgocspares.co.uk/parts/mg/mgb/fuel/fuel-lines-engine-bay
[exhaust]: https://www.mgocspares.co.uk/parts/mg/mgb/exhaust/systems
[belt]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=91
[pipes]: https://barneymg.chicagolandmgclub.com/mgtech/books/spl/spl_mgb_215-231.pdf#page=4
[mirror]: https://www.mgocspares.co.uk/parts/mg/mgb-gt-v8/brightwork/mirrors
[wipers]: https://www.mgb-stuff.org.uk/wipers.htm#:~:text=Roadsters%20were%20106%20degrees
[dash]: https://cchl.co.uk/images/pdfs/To-B-or-not-to-B.pdf#page=111
[tappets]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=38
[fork]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=130
[disc]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=256
[chain]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=49
[shaft]: https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=133
