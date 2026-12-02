# ![Light, sea and living earth emerging in a mosaic](creation-art/icon.png) Creation — Rho Ophiuchi (Webb)

background: ![Creation](candidates/rho-ophiuchi-webb-background.webp)
dialogs: ![Pale blue watercolor paper](creation-art/assets/dialogs.webp)

Create the world, and every living creature that moves upon it.

## Create the heavens and the earth

background: ![The primordial waters](candidates/rho-ophiuchi-webb-background.webp)

In the beginning, the Earth was without form, and void.

*Let there be a vault in the heavens*

**Goals**
- Let there be a vault in the heavens -- Void
- next: Let the dry ground appear -- `primordial-world`
- next: Let there be light upon the earth -- Light
- next: Let there be a moon to rule the night -- Moon
- next: Let the Moon steady the shattered Earth -- Steadied world
- Let the skies be filled with stars -- Stars

**Hotspots**
- (three hotspots are a lot but okay here because the surrounding waters, opened sky and world are distinct parts of one creation scene)
- Waters of the deep (center 365px, 707px)
  - icon: ![The primordial waters](creation-art/assets/hotspots/c01-waters-opening.png)
  - icon after creating Void: ![The primordial waters](playable-art/opening-layout/c01-waters-expanded.png)
  - create: Stars (center 663px, 236.32px)
  - create: Asteroids (center 117px, 607.68px)
- Void (center 390px, 844px)
  - icon: ![The open void](playable-art/rho-ophiuchi-deep-void-overlay.webp)
  - hitbox: (center 365px, 707px) (size 292.8px, 306px)
  - create: Sun (center 365px, 707px)
- `primordial-world` (center 542px, 745px)
  - icon: ![Proto-Earth before the impact](creation-art/assets/hotspots/c01-world.png)
  - icon after creating Moon: ![Molten world displaced by the impact](playable-art/opening-layout/c01-impact-world.png)
  - hitbox: (center 570.7px, 758.17px) (size 183px, 204px)
  - create: Moon (center 648.7px, 660.26px)
  - place: Light (center 430.3px, 834.13px)
- Steadied world (center 542px, 745px)
  - icon: ![The steadied molten world](creation-art/assets/hotspots/c01-steady-world.png)
  - hitbox: (center 570.7px, 758.17px) (size 183px, 204px)
  - place: Moon (center 648.7px, 660.26px)
  - place: Light (center 430.3px, 834.13px)

**Items**
- Earth
  - icon: ![Earth](creation-art/assets/icons/earth.webp) (circular)
- Air
  - icon: ![Air](creation-art/assets/icons/air.webp) (circular)
- Fire
  - icon: ![Fire](creation-art/assets/icons/fire.webp) (circular)
- Waters of the deep
  - icon: ![Water](creation-art/assets/icons/water.webp) (circular)
- Void
  - icon: ![Void](creation-art/assets/icons/air.webp) (circular)
  *Let the dry ground appear*

  ---
- `primordial-world` Proto-Earth
  - icon: ![Proto-Earth](creation-art/assets/icons/large-rocky-world.webp) (circular)
  *Let there be light upon the earth*
  ---

  **Proto-Earth**

  Rocky planets grew through collisions and the gathering of smaller bodies, a process called accretion. Impacts released heat, while radioactive materials supplied heat from within. Earth's early surface changed repeatedly as rock melted and cooled.

  Heavy iron sank toward the centre, helping form the core, while less dense material remained above it. Oceans and continents developed on a planet whose interior was already separated into layers.
- Sun
  - icon: ![Sun](creation-art/assets/icons/large-first-star.webp) (circular)
  *And there was light*

  *The greater light to rule the day*

  ---

  **Sun**

  *Formed about 4.6 billion years ago.*

  The Sun supplies the light and warmth that drive evaporation, weather and much of the living world's food production.

  Inside the Sun, extreme pressure and temperature allow hydrogen nuclei to join and form helium. This nuclear fusion releases energy. A star can shine without air, fuel logs or the chemical burning of an ordinary fire. [NASA: the Sun's formation and energy](https://science.nasa.gov/sun/facts/).
- Asteroids
  - icon: ![Asteroids](creation-art/assets/icons/planetesimals.webp) (circular)

  ---

  **Asteroids**

  Asteroids are rocky remnants of the early Solar System. Most orbit in a belt between Mars and Jupiter. Unlike Earth's repeatedly remade surface, some asteroids preserve material from the Solar System's formation.

  An asteroid's collision with a planet can excavate a crater and throw material into the atmosphere. Impact effects depend on its size, speed, composition and angle of approach. [NASA: asteroids](https://science.nasa.gov/solar-system/asteroids/).
- Moon
  - icon: ![Moon](creation-art/assets/icons/moon.webp) (circular)
  A massive asteroid strikes, wrecking and tilting the Earth. Debris in orbit forms the Moon.

  *The lesser light to rule the night*

  ---

  **Moon**

  *Formed about 4.5 billion years ago.*

  The leading explanation for the Moon's origin is a giant impact between the young Earth and another body, possibly about the size of Mars. Material thrown into orbit then gathered into the Moon. Lunar rocks and computer simulations help researchers investigate the details.

  The Moon shines by reflecting sunlight. Its gravity helps produce tides and moderate changes in Earth's tilt. [NASA: evidence for the Moon's formation](https://science.nasa.gov/moon/formation/).
- Steadied world
  - icon: ![Steadied world](creation-art/assets/icons/large-rocky-world.webp) (circular)
  The Moon's gravity helps steady the Earth's tilt.

  ---

  **Steadied world**

  Earth rotates around an axis: an imaginary line through its poles. That axis is tilted relative to its orbit. The Moon's gravity helps limit how widely the tilt changes over long periods, though it does not lock the angle forever.
- Stars
  - icon: ![Stars](creation-art/assets/icons/starfield.webp) (circular)

  ---

  **Stars**

  Stars produce their own light. Their great distances make most of them appear as points, while our nearby Sun lights the day. A sky full of stars is therefore a view toward other suns.

  Stars form when gravity gathers gas into dense, hot centres where nuclear fusion can begin. [NASA: stars and their life cycles](https://science.nasa.gov/universe/stars/).
- Light
  - icon: ![Light](creation-art/assets/icons/light.webp) (circular)
  ---

  **Light**

  Sunlight carries energy from the Sun to Earth. It warms water, powers photosynthesis and lets eyes detect their surroundings. The same light can be reflected, absorbed or scattered, depending on what it meets.

  Light takes time to travel: sunlight reaches Earth in about eight minutes. Looking at a distant star means seeing light that began its journey much longer ago.

**Combinations**
- Air [preserve] @ Waters of the deep [preserve] -> Void (tutorial)
- Earth @ Void [preserve] -> `primordial-world`
- Fire @ Void [preserve] -> Sun
- Earth @ Waters of the deep [preserve] -> Asteroids
- Asteroids [transform] @ `primordial-world` [preserve] -> Moon
- Fire @ Waters of the deep [preserve] -> Stars
- Sun [transform] + `primordial-world` [preserve] -> Light
- Sun [transform] + Steadied world [preserve] -> Light
- Moon [transform] + `primordial-world` [transform] -> Steadied world
