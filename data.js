/* Elemental Adventures App — resort data.
   Descriptions are copied from the Elemental Adventures Notion pages.
   font = the Google Font used for that attraction's title ("Family:weight"). */
window.EA_DATA = {
resorts: {
  jacksonville: {
    id: "jacksonville", name: "Elemental Jacksonville Resort", short: "Jacksonville",
    place: "DeLand, Florida", tz: "America/New_York", weather: "florida",
    parks: [
      { id: "lands", name: "Elemental Lands", earlyEntry: true,
        areas: [
          { id: "earth", name: "Element Earth", color: "earth" },
          { id: "water", name: "Element Water", color: "water" },
          { id: "fire",  name: "Element Fire",  color: "fire", noEarlyEntry: true }
        ] },
      { id: "beta", name: "Elemental BETA", earlyEntry: false,
        areas: [
          { id: "radiator", name: "Radiator Valley", color: "radiator" },
          { id: "emerald", name: "Wicked's Emerald City", color: "emerald" },
          { id: "puppets", name: "Puppet's Paradise", color: "puppets" },
          { id: "grid", name: "Tron's Grid District", color: "grid" },
          { id: "campus", name: "Archives & Campus", color: "campus" }
        ] }
    ]
  }
},

rides: [
/* ───────────── ELEMENT EARTH ───────────── */
{ id: "cave-dweller", name: "Cave Dweller", font: "Michroma", minTemp: 40, park: "lands", area: "earth", land: "Tundra Forest",
  type: "Launched steel roller coaster", system: "Bolliger & Mabillard launched coaster system",
  kind: "thrill", opened: "Late 2006", img: "images/cave-dweller.jpg", ee: true, outdoor: true, family: false, flagship: true, rainMax: 2, wind: 40,
  w5: 35, w8: 55, min: 10, max: 90, eeWd: 20, eeWe: 30, height: "48 in", duration: "3 min", thr: 5, fam: 2,
  desc: [
    "Cave Dweller opened with Elemental Lands in 2006 and remains one of the resort’s most iconic attractions. The science fiction-themed coaster takes guests through a hidden laboratory deep within a forest mountain range, where researchers attempt to retrieve a sample from the mysterious “Cave Dweller” creature.",
    "The coaster features one of the world’s largest drop tracks at approximately 64 feet, nearly double the height of most existing drop track systems. Following the drop sequence, the ride launches into a high-speed layout featuring inversions, rapid turns, and close encounters with the creature throughout the forest.",
    "The attraction has undergone three major renovations since opening."
  ],
  delay: { perWeek: 7, scenarios: [
    { name: "Drop Track Computer Check", est: 20, w: 6, text: "The 64-foot drop track weighs every vehicle and times its descent. The system flagged a reading it didn't like, so engineers are recalibrating the drop sequence before the next train can enter the drop chamber." },
    { name: "Launch Cooling Period", est: 15, w: 2, months: [4,5,6,7,8], text: "The launch motors reached their temperature limit in the summer heat. The system needs about 15 minutes to cool before launches resume." }
  ] } },

{ id: "mountain-ranger-rescue", name: "Mountain Ranger Rescue", font: "Saira Stencil One", park: "lands", area: "earth", land: "Tundra Forest",
  type: "Family trackless expedition ride", system: "Trackless magnetic-guided ride system",
  kind: "family", opened: "Early 2023", img: "images/mountain-ranger-rescue.jpg", ee: true, outdoor: true, family: true, wind: 45,
  w5: 47, w8: 73, min: 25, max: 100, summerMin: 30, eeWd: 30, eeWe: 47, height: "Any height", duration: "6 min", thr: 2, fam: 5,
  desc: [
    "Mountain Ranger Rescue is a family-oriented wilderness expedition attraction located within Tundra Forest. Guests board all-terrain ranger vehicles and travel through dense forest environments, research camps, waterfalls, caves, and creature observation zones connected to the mythology of the Cave Dweller.",
    "The attraction was developed following the success of Wonder Gardens and was designed to balance family capacity within Element Earth. Despite its short ride duration, Mountain Ranger Rescue regularly experiences high wait times due to its popularity with younger guests and even pulls in older guests as well due to its highly immersive outdoor scenery.",
    "The experience combines practical environments, environmental effects, sound design, and trackless ride technology to simulate an unpredictable journey through the forests and mountains of Tundra Forest."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Track Sensor Safety Hold", est: 30, w: 6, text: "Twelve vehicles share the trackless route, spaced by thousands of sensors. One sensor reported a spacing problem, so the ride computer held every vehicle until a mechanic clears it." },
    { name: "Thermal Protection Hold", est: 25, w: 3, months: [2,3,4,5,6,7,8,9], text: "With every vehicle running at once, the drive units build up heat. Thermal sensors triggered a cool-down to protect the system long term." }
  ] } },

{ id: "hagrids", name: "Hagrid’s Motorcycle Run", font: "Uncial Antiqua", minTemp: 40, park: "lands", area: "earth", land: "Europe · Eldermore",
  type: "Story coaster", system: "Multi-launch coaster system",
  kind: "thrill", opened: "Early 2021", ee: true, outdoor: true, family: false, flagship: true, wind: 40,
  w5: 90, w8: 145, min: 45, max: 200, summerMin: 60, eeWd: 70, eeWe: 90, height: "48 in", duration: "4.5 min", thr: 3.5, fam: 4.5,
  desc: [
    "Located within the Europe section of Element Earth, Hagrid’s Motorcycle Run is widely considered one of the world’s most immersive roller coasters. The attraction takes guests through a hidden magical world connected to the streets of 1940s Paris.",
    "The story follows Hagrid, an eccentric wizard known for experimenting with magical creatures. Throughout the attraction, riders encounter dangerous creatures and environments while racing through forests, ruins, caverns, and magical structures aboard enchanted motorcycles.",
    "The attraction features multiple launches, switch tracks, and a 22-foot drop track, one of the largest in operation worldwide.",
    "Hagrid’s Motorcycle Run was the only ride in Europe until Flyin’ Through Europe opened in December 2026, and it frequently maintains wait times exceeding 150 minutes on busy weekends despite its high hourly capacity."
  ],
  delay: { perWeek: 6, scenarios: [
    { name: "Switch Track Alignment", est: 30, w: 5, text: "With multiple launches, switch tracks and a drop track, every section has to confirm it is locked before a train can move. One switch reported out of position and is being reset." }
  ] } },

{ id: "flyin-europe", name: "Flyin’ Through Europe", font: "Cinzel:700", minTemp: 0, park: "lands", area: "earth", land: "Europe · Downtown",
  type: "Flying theater", system: "Motorbike-style flight seats in front of a giant dome screen (the Flight of Passage system)",
  kind: "thrill", opened: "December 9, 2026", openDate: "2026-12-09", ee: true, outdoor: false, family: true, flagship: true, isNew: true,
  w5: 55, w8: 90, min: 30, max: 150, eeWd: 35, eeWe: 50, height: "44 in", duration: "About 5.5 min", thr: 4, fam: 4.5,
  desc: [
    "Flyin’ Through Europe opened in downtown Europe on December 9, 2026. Guests climb onto motorbike-style flight seats in front of a massive dome screen and soar across the continent, from the Alps and the Norwegian fjords to the canals of Venice and the rooftops of Paris.",
    "It uses the same ride system and capacity as Avatar Flight of Passage. The flight is about a minute longer, which costs a little capacity, but it means more of Europe on every tour. Riders feel everything: the seats breathe, lean and dive while wind, mist and scents sweep through the dome.",
    "Like most brand-new rides, it still has frequent technical stops while the crew works out the early bugs, even after months of testing."
  ],
  delay: { perWeek: 5, scenarios: [
    { name: "Flight Seat Sync", est: 20, w: 5, text: "Every flight seat has to report ready before the film can start. One row lost sync with the show system and the whole theater is being reset." },
    { name: "Dome Projection Check", est: 25, w: 3, text: "One of the dome projectors dropped out of alignment. The film can't run until the image lines back up across the whole screen." },
    { name: "Effects Check", est: 15, w: 3, text: "The wind, mist and scent effects are being checked after a sensor fault in one theater." },
    { name: "Restraint Check", est: 15, w: 2, text: "A rider restraint didn't confirm it was locked, so that theater is paused while the team checks it." }
  ] } },

{ id: "presidential-protection", name: "Presidential Protection", font: "Playfair Display SC:700", park: "lands", area: "earth", land: "America · Liberty Square",
  type: "Indoor launched dark ride coaster", system: "Linear induction launch dark ride coaster system",
  kind: "thrill", opened: "Mid 2017", img: "images/presidential-protection.jpg", ee: false, outdoor: false, family: false,
  w5: 27, w8: 42, min: 10, max: 58, height: "48 in", duration: "4 min", thr: 3, fam: 4.5,
  desc: [
    "Located inside the White House façade in Liberty Square, Presidential Protection is a hybrid dark ride and indoor roller coaster attraction in which guests are tasked with protecting the President during a large-scale national emergency.",
    "The attraction combines practical sets, animatronics, projection effects, and coaster sequences, including backward launches and high-speed indoor maneuvers."
  ],
  delay: { perWeek: 6, scenarios: [
    { name: "Switch Track Sync Hold", est: 15, w: 5, text: "Both trains must reach the shared switch track within a precise timing window. A timing gap was detected, so the ride stopped itself while engineers verify the merge." },
    { name: "Vehicle Safety Inspection", est: 20, w: 4, text: "An onboard sensor raised a minor flag. Elemental pulls vehicles for inspection at the slightest reading, even when the ride could technically keep running." }
  ] } },

{ id: "rainbow-run", name: "Rainbow Run", font: "Chewy", minTemp: 40, park: "lands", area: "earth", land: "Wonder Gardens",
  type: "Family launch coaster", system: "Outdoor family launch coaster",
  kind: "family", opened: "Early 2021", img: "images/rainbow-run.jpg", ee: true, outdoor: true, family: true, rainMax: 2, wind: 38,
  w5: 44, w8: 68, min: 15, max: 80, summerMin: 20, eeWd: 30, eeWe: 52, height: "40 in", duration: "2.5 min", thr: 3, fam: 5,
  desc: [
    "A colorful outdoor family launch coaster featuring winding turns, playful scenery, and high-capacity operations designed for younger riders and families."
  ],
  delay: { perMonth: 1, scenarios: [
    { name: "Restraint Computer Reset", est: 30, w: 1, text: "The restraint verification system flagged an error and stopped the ride. Maintenance has to fully reset the computer before guests can board again." }
  ] } },

{ id: "skyspinner", name: "Skyspinner Carousel", font: "Sansita Swashed:700", park: "lands", area: "earth", land: "Wonder Gardens",
  type: "Carousel", system: "Large-scale family carousel",
  kind: "family", opened: "Mid 2026", ee: true, outdoor: true, family: true, rainMax: 0, wind: 30,
  w5: 10, w8: 18, min: 5, max: 45, eeWd: 5, eeWe: 10, height: "Any height", duration: "3 min", thr: 1, fam: 5,
  desc: [
    "Skyspinner Carousel is a large-scale family carousel located at the center of Wonder Gardens. The attraction is surrounded by colorful flower gardens, decorative fountains, oversized landscaping features, and vibrant lighting packages that blend seamlessly with the whimsical atmosphere of the land.",
    "Guests board a variety of brightly colored mythical creatures, including fantasy birds, dragons, sea creatures, and other imaginative animals inspired by the themes of Wonder Gardens. Throughout the ride, animated lighting effects, music, and kinetic garden elements create a constantly moving environment filled with color and energy.",
    "Although the attraction does not feature a major storyline, Skyspinner Carousel was designed to serve as a visual centerpiece for Wonder Gardens and quickly became one of the most photographed locations within Element Earth. Its massive size, high capacity, and elaborate decorative details help make it one of the largest carousel attractions ever constructed by Elemental Adventures.",
    "Since opening in 2026, the attraction has been praised for its atmosphere and visual design, particularly during nighttime operations when the surrounding gardens and carousel illuminate with thousands of colorful lights."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Routine Inspection", est: 15, w: 1, text: "A quick inspection of the platform and ride figures." }
  ] } },

/* ───────────── ELEMENT WATER ───────────── */
{ id: "blackwater-expedition", name: "Blackwater Expedition", font: "Pirata One", park: "lands", area: "water", land: "Blackwater Bay",
  type: "Story-based water dark ride", system: "Guided water boat ride system",
  kind: "family", opened: "Early 2024", ee: false, outdoor: true, family: true, wind: 40,
  w5: 15, w8: 32, min: 5, max: 70, height: "Any height", duration: "8 min", thr: 2, fam: 5,
  desc: [
    "Blackwater Expedition is a slow-moving pirate-themed boat ride located within Blackwater Bay. The attraction takes guests through cursed ports, hidden caverns, pirate villages, storm environments, and large-scale practical sets connected to the mythology of the bay.",
    "The experience focuses heavily on environmental storytelling, practical scenery, atmospheric lighting, sound design, and large animatronic pirate sequences rather than thrill elements. The attraction acts as the emotional centerpiece of Blackwater Bay and is considered one of the resort’s most visually detailed family attractions.",
    "Large portions of the ride travel outdoors through highly landscaped waterways before transitioning into enclosed show scenes hidden within the rockwork and pirate structures surrounding the bay."
  ],
  delay: { perWeek: 1, scenarios: [
    { name: "Underwater Mechanism Check", est: 30, w: 1, text: "Part of the boat guidance system sits underwater, so even small checks take a while." }
  ] } },

{ id: "copper-climb", name: "Copper Climb", font: "Big Shoulders Stencil Display:800", minTemp: 45, park: "lands", area: "water", land: "Copper Harbor",
  type: "Multi-launch steel roller coaster", system: "Intamin multi-launch coaster system",
  kind: "thrill", opened: "Early 2024", ee: true, outdoor: true, family: false, flagship: true, rainMax: 1, wind: 38,
  w5: 60, w8: 90, min: 30, max: 140, summerMin: 35, eeWd: 40, eeWe: 60, height: "52 in", duration: "3.5 min", thr: 5, fam: 2,
  desc: [
    "Copper Climb is a large-scale launch coaster located within the industrial waterfront district of Copper Harbor and is widely considered the flagship attraction of Element Water. The coaster is themed to a massive experimental energy facility built along the harbor shoreline.",
    "The attraction begins inside a towering industrial factory structure before launching riders through tight rock formations, elevated harbor track, near-water maneuvers, and multiple high-speed launch sequences. One of the ride’s signature elements is a large vertical elevator track system that transports riders upward before transitioning directly into a launch segment.",
    "Copper Climb is frequently praised for its pacing, nighttime lighting package, and highly immersive industrial theming. Many guests and enthusiasts consider it the best attraction at the entire Elemental Jacksonville Resort."
  ],
  delay: { perWeek: 5, scenarios: [
    { name: "Launch System Check", est: 22, w: 1, text: "One of the high-speed launches reported a fault and is being checked before trains run again." }
  ] } },

{ id: "age-of-industry", name: "Age of Industry: A Ride Through Time", font: "Limelight", park: "lands", area: "water", land: "Copper Harbor",
  type: "Immersive motion-based dark ride", system: "Motion-base dark ride vehicle system",
  kind: "family", opened: "Early 2024", ee: false, outdoor: false, family: true,
  w5: 15, w8: 32, min: 5, max: 50, height: "Any height", duration: "7 min", thr: 2, fam: 5,
  desc: [
    "Age of Industry: A Ride Through Time is a large-scale dark ride attraction located within Copper Harbor that explores the evolution of human engineering, factories, transportation, and industrial innovation across multiple eras of history.",
    "Guests board enclosed four-person industrial transport vehicles similar to a train car and travel through highly detailed environments depicting early steam workshops, coal mines, expanding factory cities, experimental laboratories, and futuristic manufacturing facilities. The attraction combines large practical sets, animatronics, projection mapping, environmental effects, and synchronized motion simulation to create the illusion of movement through time. Throughout the attraction, guests experience environmental effects including heat, steam, vibrations, mechanical sound effects, and industrial scents designed to increase immersion. Many guests report a burning smell in multiple senses, but Elemental Adventures has confirmed this is intentional.",
    "Although originally developed as a supporting high-capacity family attraction for Element Water, Age of Industry unexpectedly became one of the land’s most praised immersive experiences due to its practical environments, atmospheric effects, and accessible ride experience for both families and older guests."
  ],
  delay: { perMonth: 3, scenarios: [
    { name: "Motion Base Calibration", est: 20, w: 1, text: "The vehicle motion bases are being recalibrated." }
  ] } },

{ id: "hydro-protocol", name: "Hydro Protocol: Mission Recovery", font: "Orbitron:700", park: "lands", area: "water", land: "Abyssal Point",
  type: "Indoor rotating dark ride coaster", system: "Omnicoaster rotating ride system",
  kind: "thrill", opened: "Early 2024", ee: true, outdoor: false, family: false, flagship: true,
  w5: 75, w8: 100, min: 40, max: 130, eeWd: 60, eeWe: 85, height: "48 in", duration: "5 min", thr: 4, fam: 4,
  desc: [
    "Hydro Protocol: Mission Recovery is a high-technology indoor attraction located within Abyssal Point. The experience places guests inside a futuristic spaceport where humanity’s primary fuel source, water, is rapidly disappearing due to enemy spacecraft repeatedly stealing supplies from nearby research fleets.",
    "After moving through a large-scale futuristic queue filled with moving spacecraft, glowing fuel systems, animated control rooms, and flowing water tubes used to simulate energy transfer, guests enter a pre-show in which scientists reveal that the station is running critically low on water reserves. Riders are then assigned to small pursuit spacecraft and launched into space to recover the stolen fuel before the station loses power completely.",
    "The attraction combines rotating ride vehicles, practical environments, projection effects, synchronized lighting systems, and large-scale media scenes to simulate high-speed movement through space battles, collapsing stations, asteroid fields, and enemy pursuit zones.",
    "While the storyline has received mixed reception from guests, Hydro Protocol is widely praised for its technology, immersion, queue experience, and ride system, and is considered Element Water’s flagship e-ticket attraction."
  ],
  delay: { perWeek: 6, scenarios: [
    { name: "Rotating Vehicle Fault", est: 35, w: 1, text: "A vehicle's rotation system reported a fault. When this ride goes down it usually takes a while." }
  ] } },

{ id: "desert-runoff", name: "Desert Runoff", font: "Smokum", minTemp: 40, park: "lands", area: "water", land: "Tempest Ridge",
  type: "Mine train coaster", system: "Powered mine-train coaster system",
  kind: "family", opened: "Early 2024", ee: false, outdoor: true, family: true,
  w5: 25, w8: 38, min: 10, max: 60, height: "40 in", duration: "4 min", thr: 3, fam: 5,
  desc: [
    "Desert Runoff is a large-scale mine-train attraction located within the dry canyon environments of Tempest Ridge. The family-oriented coaster transports guests through desert rock formations, abandoned mining camps, canyon tunnels, weather stations, and elevated cliffside environments connected to the discovery of mysterious glowing stones hidden beneath the desert.",
    "According to the attraction’s storyline, the mining company operating in Tempest Ridge recently discovered unusual “magic stones” deep within the canyon mines. Scientists believe the stones may contain a powerful energy source, though many of the local cowboys remain skeptical and confused by the research efforts.",
    "Guests are recruited as temporary transport workers after the mine’s regular crews become overwhelmed and overworked. Riders board experimental mining trains tasked with delivering collected stones from the deepest sections of the canyon back to the surface research facility.",
    "The attraction was designed to act as a family-friendly adventure coaster within Element Water and is especially praised for its environmental storytelling, practical canyon scenery, and atmospheric nighttime lighting package."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Track Inspection", est: 15, w: 1, text: "A quick track walk is underway." }
  ] } },

{ id: "tempest-rapids", name: "Tempest River Rapids", font: "Bungee", park: "lands", area: "water", land: "Tempest Ridge",
  type: "River rapids attraction", system: "River rapids ride system",
  kind: "family", opened: "Early 2024", img: "images/tempest-rapids.jpg", ee: true, outdoor: true, family: false, seasonal: "water", minTemp: 50, wind: 40,
  w5: 60, w8: 95, min: 5, max: 120, eeWd: 15, eeWe: 25, eeSummer: 15, height: "42 in", duration: "6 min", thr: 3.5, fam: 4,
  desc: [
    "Tempest River Rapids is a large-scale raft ride attraction themed to dangerous floodwaters moving through unstable desert canyons. Guests board circular expedition rafts and travel through rushing rapids, collapsing structures, canyon waterfalls, and storm environments, with some dark ride parts.",
    "Tempest River Rapids is considered one of the most physically intense water rides at the resort and is known for soaking riders during peak operating conditions."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Raft or Pump System", est: 30, w: 1, text: "A pump or raft conveyor needs attention before the river can run again." }
  ] } },

/* ───────────── ELEMENT FIRE ───────────── */
{ id: "ember-grand", name: "Ember Grand Hotel: Fall of the Forgotten", font: "Cinzel Decorative:700", park: "lands", area: "fire", land: "Ashfall City",
  type: "Drop tower / dark ride hybrid", system: "Elevator dark ride system with integrated Scoop Ride technology",
  kind: "thrill", opened: "Late 2024", ee: false, outdoor: false, family: false, flagship: true, nightDrop: true, wind: 45, windNote: "The hotel’s open-window drop is sealed with sliding storm glass during lightning, but the ride stops in very high winds to protect the glass.",
  w5: 80, w8: 120, min: 40, max: 150, height: "48 in", duration: "10 min", thr: 4, fam: 4,
  desc: [
    "Located inside the towering Ember Grand Hotel, Ember Grand Hotel: Fall of the Forgotten is a large-scale dark ride attraction that combines a high-thrill elevator sequence with one of the most technologically advanced dark ride systems ever developed by Elemental Adventures. The attraction serves as the signature experience of Ashfall City and is widely considered one of the most ambitious projects in the company's history.",
    "Guests enter the abandoned hotel and travel through multiple themed environments while investigating the mysterious forces that transformed Ashfall City. Following several pre-show experiences, riders board specialized Scoop Ride vehicles which lock into a massive elevator system hidden within the hotel's structure.",
    "The attraction begins with a series of elevator sequences featuring flickering lights, fire effects, sudden drops, and large-scale visual effects before transitioning into a lengthy dark ride experience. Once separated from the elevator system, the ride vehicles freely navigate through burning city streets, collapsing structures, supernatural encounters, and large-scale battle scenes as guests attempt to stop the forces responsible for the city's destruction.",
    "Throughout the attraction, Elemental Adventures utilizes a combination of practical environments, projection technology, physical sets, environmental effects, and advanced motion simulation to create the illusion of flight, vertical movement, and large-scale action sequences. Although screens are heavily utilized throughout the experience, the attraction is frequently praised for blending digital and physical elements so effectively that many guests struggle to distinguish where one begins and the other ends.",
    "With a ride time approaching ten minutes, the attraction remains one of the longest at Elemental Lands while maintaining relatively high hourly capacity. Since opening in 2024, the attraction has received widespread acclaim for its scale, storytelling, and technical achievements, with many guests citing it as the signature attraction of Element Fire."
  ],
  delay: { perWeek: 9, scenarios: [
    { name: "Elevator Sync Check", est: 15, w: 1, text: "The Scoop Ride vehicles and the elevator have to stay perfectly in sync. A short check is underway." }
  ] } },

{ id: "vault-recovery", name: "Operation Vault Recovery", font: "Black Ops One", park: "lands", area: "fire", land: "Ashfall City",
  type: "Interactive dark ride", system: "Robotic-arm dark ride system with onboard interactive blasters",
  kind: "thrill", opened: "Late 2024", ee: false, outdoor: false, family: true,
  w5: 55, w8: 90, min: 25, max: 120, height: "42 in", duration: "6 min", thr: 3, fam: 4.5,
  desc: [
    "Operation Vault Recovery is a large scale interactive dark ride located inside the abandoned central bank of Ashfall City. Guests are recruited as members of a specialized recovery team tasked with entering the bank's sealed underground vaults after reports emerge of valuable resources trapped beneath the building.",
    "Upon entering the facility, teams quickly discover that the vault has become overrun by hostile fire spirits and supernatural entities connected to the events surrounding Ashfall City. Riders board advanced recovery vehicles equipped with interactive energy blasters and travel through massive banking halls, collapsed vault chambers, underground tunnels, and heavily themed treasure rooms while attempting to clear a path deeper into the complex.",
    "Elemental Adventures has frequently highlighted Vault Recovery as one of the most technologically ambitious attractions the company has ever developed. Early pre-production concepts called for a fully trackless shooter dark ride, inspired by technology being developed simultaneously for the company's Tron attraction at Elemental BETA. However, concerns regarding long-term capacity and operational reliability ultimately led engineers toward the attraction's current robotic-arm ride system, which combines advanced vehicle articulation with precision tracking technology. Company leadership has often referenced its internal philosophy of designing attractions to operate 365 days per year, prioritizing long-term reliability alongside innovation, a principle that heavily influenced many of the attraction's final engineering decisions.",
    "Despite being designed with multiple loading stations, the attraction experienced significant capacity challenges during its opening months due to the complexity of distributing vehicles throughout the ride system. While operational improvements have reduced average wait times, Operation: Vault Recovery remains one of Element Fire's most popular attractions and frequently exceeds 120-minute waits during peak seasons."
  ],
  delay: { perWeek: 7, scenarios: [
    { name: "Robotic Arm Alignment", est: 30, w: 1, text: "One of the robotic arms needs to be realigned before vehicles are dispatched." }
  ] } },

{ id: "project-phoenix", name: "The Adventures of Project Phoenix", font: "Righteous", park: "lands", area: "fire", land: "Ashfall City",
  type: "Family motion simulator theater attraction", system: "Elevated motion theater simulator system",
  kind: "family", opened: "Late 2024", ee: false, outdoor: false, family: true,
  w5: 20, w8: 35, min: 5, max: 50, height: "40 in", duration: "8 min", thr: 2, fam: 5,
  desc: [
    "The Adventures of Project Phoenix is a family-oriented simulator attraction located within Ashfall City. Guests are recruited by scientists at a local research laboratory to participate in the testing of the experimental Project Phoenix Program, a new technology designed to safely navigate volcanic environments and extreme fire conditions.",
    "Following a brief pre-show inside the laboratory, guests enter a massive theater equipped with one of the largest screens in Elemental Lands. Riders then embark on a simulated test flight through erupting volcanoes, collapsing caverns, rivers of lava, and powerful firestorms as the experiment quickly begins to spiral out of control.",
    "The attraction utilizes a large-scale motion theater system featuring synchronized seat movements, vibration effects, environmental audio, heat effects, and high-resolution projection technology to create the illusion of flight. While designed primarily for families and younger guests, the attraction has received praise for its strong storytelling, colorful presentation, and impressive visual scale.",
    "The Adventures of Project Phoenix was added to provide a high-capacity family attraction within Element Fire and remains one of the land's most accessible experiences, regularly accommodating thousands of guests per hour while maintaining relatively short wait times compared to the area's larger attractions."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Theater System Check", est: 15, w: 1, text: "The motion theater is being checked." }
  ] } },

{ id: "spin-test-x", name: "Spin Test X", font: "Audiowide", minTemp: 40, park: "lands", area: "fire", land: "Ignition Labs",
  type: "Launched spinning roller coaster", system: "Free-spinning launch coaster system",
  kind: "thrill", opened: "Late 2024", ee: false, outdoor: true, family: false, rainMax: 1, wind: 40,
  w5: 45, w8: 60, min: 20, max: 90, height: "48 in", duration: "2.5 min", thr: 4, fam: 3.5,
  desc: [
    "Spin Test X is a launched spinning roller coaster located within Ignition Labs, a research and testing district situated at the far end of Element Fire. The attraction places guests aboard experimental test vehicles designed to evaluate a new generation of high-speed rotational technology.",
    "Unlike Elemental's other spinning coaster attractions, Prototype X utilizes a fully free-spinning ride system, causing each ride experience to vary depending on vehicle weight distribution and rider positioning. The attraction features two launches, reaches a top speed of approximately 45 mph, and combines rapid directional changes, spinning movements, airtime moments, and near-miss interactions with laboratory equipment throughout the course.",
    "While the attraction contains only a minimal storyline, riders travel through active research facilities, testing chambers, energy generators, and experimental laboratories as the prototype vehicle appears to malfunction during its test cycle. Integrated seat vibrations and onboard audio effects further enhance the sensation of speed and instability throughout the experience.",
    "Spin Test X was developed as a lower-budget addition to Element Fire compared to the area's larger attractions. Despite its smaller scale, the coaster has become popular among thrill-seekers due to its unpredictable ride experience, fast-paced layout, and highly re-rideable nature. The attraction is often compared to modern family thrill coasters, though its stronger launches and unrestricted spinning make it one of the more intense experiences within Element Fire."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Spin Bearing Check", est: 15, w: 1, text: "A free-spin bearing check is underway." }
  ] } },

/* ───────────── ELEMENTAL BETA ───────────── */
{ id: "chronicle-of-elements", name: "Chronicle of Elements", font: "Marcellus SC", park: "beta", area: "campus", land: "Archives Sphere",
  type: "Rotating dark ride", system: "Motion-base rotating dark ride system",
  kind: "family", opened: "Early 2012", ee: false, outdoor: false, family: true,
  w5: 15, w8: 25, min: 5, max: 40, height: "Any height", duration: "9 min", thr: 1, fam: 4,
  desc: [
    "Located inside the Archives Sphere, Chronicle of Elements is a slow-moving historical dark ride focused on the origins and development of Elemental Adventures. The attraction transports guests through large-scale environments depicting the company’s earliest years, including its abandoned original park concepts, early ride prototypes, manufacturing operations, and the eventual creation of Elemental Lands.",
    "The attraction originally began development in 1998 as part of the company’s cancelled first theme park project. Much of the ride’s original infrastructure, layout, and queue environment still remain in operation today, including several ancient temple-inspired sections designed during the attraction’s earliest development phase.",
    "Guests board rotating ride vehicles that travel through a mixture of practical sets, projection environments, historical recreations, and large-scale industrial scenes. While the attraction received multiple upgrades following the opening of Elemental BETA in 2012, the ride is often regarded as technologically outdated compared to newer Elemental attractions.",
    "Despite remaining one of Elemental BETA’s most historically significant attractions, Chronicle of Elements has been the subject of persistent closure rumors since 2020. Much of the speculation stems from the attraction’s aging infrastructure, inconsistent maintenance quality, and increasingly outdated presentation systems compared to newer Elemental attractions. Guests have frequently criticized unreliable effects, aging animatronics, lighting inconsistencies, and operational issues that have become more noticeable in recent years.",
    "The attraction’s low hourly capacity and the increasingly high maintenance costs associated with the aging rotating ride system have further fueled speculation that Elemental Adventures may eventually replace or fully modernize the experience. As of 2026, however, the company has made no official announcements regarding the attraction’s future, and Chronicle of Elements continues operating daily as one of the park’s original legacy experiences."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Aging Effects Reset", est: 25, w: 1, text: "Several older effects need a manual reset." }
  ] } },

{ id: "thunder-mesa", name: "Thunder Mesa Rally", font: "Holtwood One SC", minTemp: 40, park: "beta", area: "radiator", land: "Radiator Valley",
  type: "Multi-direction launch coaster", system: "Steel terrain coaster system",
  kind: "thrill", opened: "Early 2012", ee: false, outdoor: true, family: false,
  w5: 40, w8: 65, min: 15, max: 90, height: "44 in", duration: "3 min", thr: 4, fam: 3,
  desc: [
    "Thunder Mesa Rally is a large-scale desert mountain coaster located deep within the canyon environments of Radiator Valley. The attraction places guests aboard experimental mining transport vehicles traveling through unstable canyon terrain surrounding a mysterious abandoned excavation site.",
    "The experience features high-speed launches, backward sections, canyon tunnels, near-collision effects, and a large mountain structure dominating the land’s skyline. The attraction quickly became one of Elemental BETA’s signature thrill rides following the park’s public opening in 2012.",
    "Although the attraction is now considered visually dated compared to newer Elemental coasters, Thunder Mesa Rally remains highly popular among longtime guests and is frequently praised for its aggressive layout and nighttime atmosphere."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Launch Reset", est: 20, w: 1, text: "The launch system is being reset." }
  ] } },

{ id: "radiator-racers", name: "Radiator Racers", font: "Racing Sans One", park: "beta", area: "radiator", land: "Radiator Valley",
  type: "High-speed scenic racing dark ride", system: "Slot-guided racing ride system",
  kind: "thrill", opened: "Late 2015", ee: false, outdoor: true, family: true, flagship: true,
  w5: 60, w8: 95, min: 25, max: 130, height: "40 in", duration: "5 min", thr: 3.5, fam: 4.5,
  desc: [
    "Radiator Racers is a large-scale dark ride attraction combining scenic storytelling sequences with high-speed outdoor racing elements. Guests board stylized canyon racing vehicles before traveling through desert highways, neon-lit town environments, rock caverns, and detailed canyon scenery.",
    "Radiator Racers was also used internally by Elemental Adventures as a large-scale technology test for future attraction systems. The attraction’s ride vehicles operate using a hidden track guidance system concealed beneath a fake roadway surface, allowing the experience to simulate free-moving vehicle motion while still maintaining precise ride control and safety systems.",
    "The company considered the technology a major success following the attraction’s opening in 2015. Since then, Elemental Adventures has continued refining the ride system for future projects and has licensed variations of the technology to select clients, including several attractions at Elemental Universe in Los Angeles.",
    "Following the indoor dark ride portion, vehicles accelerate into a side-by-side outdoor race sequence reaching speeds of approximately 45 mph through the cliffs of Radiator Valley.",
    "The attraction is widely considered one of the best rides in Elemental BETA and consistently maintains some of the park’s highest wait times. Guests frequently praise the attraction’s large-scale rockwork, smooth ride system, and immersive desert environments."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Race Sync Fault", est: 20, w: 1, text: "The two racing cars have to launch in perfect sync. A timing fault is being cleared." }
  ] } },

{ id: "elphaba-glinda-flight", name: "Elphaba & Glinda’s Flight", font: "Berkshire Swash", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "KUKA robotic-arm dark ride", system: "Advanced multi-axis robotic ride system",
  kind: "family", opened: "May 18, 2025", ee: false, outdoor: false, family: true,
  w5: 35, w8: 58, min: 15, max: 80, height: "40 in", duration: "5 min", thr: 2.5, fam: 5,
  desc: [
    "Located inside the iconic Wicked Tower, Elphaba & Glinda’s Flight is a large-scale dark ride that follows Elphaba and Glinda’s journey through the castle and surrounding lands of Oz. Guests travel through towering chambers, magical laboratories, castle courtyards, clock towers, and hidden passageways while encountering characters and creatures from throughout the Wicked storyline.",
    "The attraction utilizes a next-generation robotic arm system capable of weaving between physical scenery, rotating riders around large practical sets, and performing movements rarely seen on traditional dark rides. Throughout the experience, guests soar around moving environments, near massive animatronics, and through rapidly changing scenes designed to create the sensation of flight."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Robotic Arm Check", est: 20, w: 1, text: "A robotic arm is being checked." }
  ] } },

{ id: "defying-gravity", name: "Defying Gravity: Spellbound", font: "Federant", minTemp: 40, park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Launch coaster / dark ride hybrid", system: "Multi-launch rotating coaster system",
  kind: "thrill", opened: "May 18, 2025", ee: false, outdoor: true, family: false, flagship: true,
  w5: 75, w8: 120, min: 35, max: 160, height: "48 in", duration: "4 min", thr: 4.5, fam: 3,
  desc: [
    "Defying Gravity: Spellbound is a hybrid dark ride and launched roller coaster attraction located within Wicked's Emerald City. Unlike most dark ride attractions that utilize large multi-row ride vehicles, Defying Gravity: Spellbound uses sleek coaster-style vehicles that appear similar to those found on a traditional launched coaster. Each vehicle is equipped with an advanced motion system capable of rotating and pitching riders through dark ride scenes before locking into place for high-speed coaster maneuvers. Elemental Adventures developed the technology over several years as part of one of the company's largest research and development projects to date. Elemental BETA was chosen as its debut as part of the park's long standing role as a testing ground for experimental attractions.",
    "Guests begin their journey inside the Wizard's dungeons, boarding continuously moving ride vehicles that rotate and pitch through a series of dark ride scenes. After escaping the castle's underground corridors, riders enter a massive tower chamber where a highly advanced Elphaba animatronic defeats approaching guards and sends guests soaring out of the castle with a 55 mph vertical launch.",
    "The attraction continues through a series of aerial maneuvers around Wicked's Emerald City before slowing within a mysterious red mist. Here, riders witness a confrontation between Glinda and a pursuing villain using large moving animatronics mounted on hidden track systems. Following the battle, Glinda shatters a magical barrier, triggering a final 40 mph rolling launch through the rooftops and towers of the city before returning to the station."
  ],
  delay: { perWeek: 4, scenarios: [
    { name: "Vehicle Lock Check", est: 25, w: 1, text: "The rotating vehicles must lock in place before each launch. A lock sensor is being checked." }
  ] } },

{ id: "emerald-railway", name: "Emerald City Railway", font: "Poiret One", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Family sightseeing attraction", system: "Guided rail transportation system",
  kind: "family", opened: "May 18, 2025", ee: false, outdoor: true, family: true,
  w5: 10, w8: 19, min: 5, max: 30, height: "Any height", duration: "12 min", thr: 1, fam: 5,
  desc: [
    "Emerald City Railway is a family-friendly attraction that provides guests with a scenic tour of Wicked's Emerald City and its surrounding environments. Riders board ornate Emerald City rail vehicles through an absolutely stunning dual loading station that looks like a train station, and travel through gardens, marketplaces, castle grounds, and several indoor show scenes inspired by locations from the Wicked universe.",
    "Designed as both an attraction and a sightseeing experience, the railway offers unique views of the district's architecture while also providing access to several story-driven scenes featuring practical effects, animated figures, and environmental storytelling.",
    "Due to its high capacity and relaxing nature, Emerald City Railway serves as one of the land's most accessible attractions for families and younger guests."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Track Check", est: 15, w: 1, text: "A routine track check." }
  ] } },

{ id: "bubble-flight", name: "Glinda’s Bubble Flight", font: "Pacifico", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Family aerial carousel", system: "Elevated rotating ride system",
  kind: "family", opened: "May 18, 2025", ee: false, outdoor: true, family: true, rainMax: 0, wind: 30,
  w5: 15, w8: 30, min: 5, max: 40, height: "Any height", duration: "2 min", thr: 1, fam: 5,
  desc: [
    "Glinda's Bubble Flight is a family attraction themed to Glinda's iconic magical bubbles. Guests board colorful bubble vehicles and soar above the gardens of Emerald City while controlling their own ride height throughout the experience.",
    "The attraction features two identical ride systems operating simultaneously to increase capacity, making it one of the highest-throughput attractions within the district. Decorative fountains, music, lighting effects, and themed landscaping surround the attraction, creating a whimsical atmosphere inspired by Glinda's arrival in Oz.",
    "Although primarily designed for younger guests and families, Glinda's Bubble Flight remains a popular attraction due to its location, visuals, and views of Wicked Tower."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Routine Inspection", est: 15, w: 1, text: "A quick inspection." }
  ] } },

{ id: "puppet-parade", name: "Puppet Parade River Run", font: "Luckiest Guy", park: "beta", area: "puppets", land: "Puppet’s Paradise",
  type: "Indoor/outdoor musical flume ride", system: "Advanced audio-animatronic log flume system",
  kind: "family", opened: "Mid 2020", ee: false, outdoor: true, family: true, seasonal: "water", minTemp: 50,
  w5: 45, w8: 85, min: 5, max: 100, height: "42 in", duration: "8 min", thr: 3, fam: 5,
  desc: [
    "Puppet Parade River Run is a family water attraction located within Puppets Paradise, one of Elemental BETA’s fictional districts. The attraction follows a group of energetic puppets as they prepare for the annual “Parade of Smiles,” a massive celebration held deep within the hidden valleys of Puppet’s Paradise.",
    "The experience begins with guests entering a lively puppet workshop where the puppets introduce visitors to a newly created shrinking device built to allow humans to experience the world from a puppet’s perspective. Shortly after departure, riders unexpectedly descend a steep 25-foot drop that launches the boats directly into the experimental machine. Guests then emerge “smaller than a puppet,” suddenly surrounded by massive scenery, oversized furniture, giant lanterns, towering puppet homes, and enormous animatronic figures that now appear far larger than life.",
    "As riders journey deeper into the district, they travel through multiple regions of Puppet’s Paradise, including musical market streets, celebration gardens, and performance halls filled with highly expressive animatronics. Throughout the attraction, the puppets repeatedly warn riders about the dangers of the experimental “grower machine,” explaining that returning guests to normal size has never been fully tested. The finale takes place during the massive Parade of Smiles celebration, where hundreds of lights, moving props, music systems, and animated puppets surround riders before they are launched down a towering 60-foot final drop. During the descent, the machine successfully restores guests to normal size just moments before the boats splash down into the center of Puppets Paradise.",
    "Despite being considered one of Elemental BETA’s more family-oriented attractions, Puppet Parade River Run remains one of the park’s most popular experiences due to its large-scale practical sets, emotional soundtrack, ambitious animatronics, and unexpectedly elaborate storyline."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Flume Pump Check", est: 25, w: 1, text: "A flume pump is being checked." }
  ] } },

{ id: "skykite-flyers", name: "SkyKite Flyers", font: "Fredoka:700", park: "beta", area: "puppets", land: "Puppet’s Paradise",
  type: "Suspended family dark ride", system: "Overhead suspended rail ride system",
  kind: "family", opened: "Mid 2020", ee: false, outdoor: false, family: true,
  w5: 25, w8: 40, min: 10, max: 55, height: "36 in", duration: "3 min", thr: 2, fam: 5,
  desc: [
    "SkyKite Flyers is a family-oriented suspended attraction located within Puppet’s Paradise. Guests board colorful flying kites suspended beneath an overhead track system before gliding through a whimsical world constructed entirely by the land’s puppet residents.",
    "The attraction places a heavy emphasis on vertical movement, smooth swooping transitions, and fast directional changes designed to simulate the feeling of flying through the skies above the puppet village. Throughout the experience, riders travel through oversized toy workshops, floating lantern fields, spinning windmills, giant fabric canopies, and colorful nighttime festival scenes.",
    "Although designed primarily for younger guests and families, SkyKite Flyers became widely praised for its fluid ride system, immersive environments, and unusually dynamic movement compared to traditional suspended dark rides. The attraction is often considered one of the most visually charming experiences within Elemental BETA."
  ],
  delay: { perMonth: 3, scenarios: [
    { name: "Rail Check", est: 15, w: 1, text: "A quick rail check." }
  ] } },

{ id: "blueprints", name: "Blueprints: The Elemental Campus Experience", font: "Architects Daughter", park: "beta", area: "campus", land: "Elemental Campus",
  type: "Elevated studio tour / behind-the-scenes attraction", system: "Guided electric tour vehicles with synchronized show-scene control systems",
  kind: "family", opened: "Early 2012", reopened: "Late 2024", ee: false, outdoor: true, family: true,
  w5: 10, w8: 20, min: 5, max: 30, height: "Any height", duration: "25 min", thr: 1, fam: 4.5,
  desc: [
    "Originally opening alongside Elemental BETA in 2012 as a simple campus bus tour, the attraction allowed guests to travel directly through the streets of Elemental Campus, the company’s headquarters and creative center. While initially popular, increasing construction activity, growing campus operations, and privacy concerns gradually reduced operating schedules throughout the late 2010s before the attraction officially closed in 2018.",
    "Following several years of redesigns, construction delays caused by COVID-19, and extensive planning to minimize disruptions to campus operations, the attraction officially reopened in late 2024 as Blueprints: The Elemental Campus Experience, a significantly expanded and more immersive version of the original tour.",
    "Guests now board modern electric vehicles and travel along a dedicated elevated route built above portions of Elemental Campus. Throughout the experience, riders pass over landscaped courtyards, creative workspaces, testing facilities, and design buildings while entering multiple show scenes that explore how Elemental Adventures creates its attractions. Several indoor sequences feature animatronics, special effects, prototype ride systems, and behind-the-scenes recreations of the creative process used to develop future projects.",
    "One of the attraction’s most celebrated scenes features the first-ever Adrian Vallée animatronic, which guides guests through the early stages of attraction development while demonstrating how concepts evolve from simple sketches into fully realized experiences. Additional scenes showcase animatronic testing, ride programming, special effects development, and attraction engineering.",
    "Unlike the original version, which relied on live tour guides, the modern attraction uses pre-recorded narration synchronized directly with each vehicle. As of 2026, guests can receive one of seven different tour hosts, each delivering the same tour with their own unique personality and style. A limited-time holiday version featuring a Santa narrator operated during Winter 2025 before being retired in early 2026.",
    "At Elemental Nexus 2026, the company announced plans to convert the attraction into one of the world’s first fully autonomous theme park transportation experiences. Using advanced sensor technology, roadway guidance systems, vehicle-to-vehicle communication, and AI-assisted synchronization software, the upgraded vehicles will be capable of operating without drivers while maintaining extremely smooth ride quality and precise timing throughout show scenes. Testing began in 2026, with the full rollout expected later that year.",
    "Since reopening, Blueprints: The Elemental Campus Experience has become one of Elemental BETA’s most unique attractions. While not a thrill ride, guests frequently praise its behind-the-scenes access, immersive storytelling, technological innovation, and rare opportunity to experience the creative heart of Elemental Adventures itself."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Vehicle Sync Check", est: 15, w: 1, text: "The tour vehicles are being resynced with the show scenes." }
  ] } },

{ id: "tron-lightcycle", name: "TRON: Light Cycle Run", font: "Tektur:700", minTemp: 45, park: "beta", area: "grid", land: "Tron’s Grid District",
  type: "High-speed launched roller coaster", system: "Dual-launch steel coaster system",
  kind: "thrill", opened: "Early 2019", ee: false, outdoor: true, family: false, flagship: true,
  w5: 55, w8: 90, min: 25, max: 120, height: "48 in", duration: "2 min", thr: 4.5, fam: 2.5,
  desc: [
    "TRON: Light Cycle Run is a high-speed roller coaster attraction located within the futuristic Grid District section of Elemental BETA. Based on the TRON film franchise, the attraction places guests inside a digital racing simulation where riders compete aboard futuristic light cycles through the computerized world of the Grid.",
    "Guests board individual light cycle vehicles in a forward-leaning motorcycle riding position before launching into a high-speed outdoor race sequence illuminated by synchronized lighting effects and digital scenery. Unlike similar versions of the attraction, Elemental BETA’s version features an extended layout including a second high-speed indoor launch sequence deep within the show building.",
    "The attraction is regarded as one of the resort’s fastest and most technologically advanced roller coasters and is frequently praised for its smooth launches, immersive lighting systems, and futuristic atmosphere. Despite the relatively small size of the surrounding Grid District, the coaster dominates nearly the entire land and serves as one of Elemental BETA’s signature attractions."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Launch System Check", est: 20, w: 1, text: "One of the launches reported a fault." }
  ] } },

{ id: "tron-server-breach", name: "TRON: Server Breach", font: "Share Tech Mono", park: "beta", area: "grid", land: "Tron’s Grid District",
  type: "Interactive trackless dark ride", system: "Trackless interactive shooting ride system",
  kind: "thrill", opened: "Early 2019", ee: false, outdoor: false, family: true,
  w5: 35, w8: 55, min: 15, max: 75, height: "40 in", duration: "5 min", thr: 2.5, fam: 4,
  desc: [
    "TRON: Server Breach is an interactive dark ride attraction located within Grid District. The experience combines competitive gameplay elements, projection environments, practical sets, and trackless ride technology as guests race through a corrupted digital tournament controlled by rogue AI systems.",
    "Guests board real, futuristic four-passenger Light-Runners (seating two in the front and two in the back to prevent target screen confusion). Dispatched in groups of four, these allied vehicles work together as a team, continuously swerving in and out of each other's paths. As they navigate practical sets of glitched servers in real life, riders use their onboard targeting devices to shoot corrupted code, battle rogue AI programs, and fire upon physical animatronic enemies to restore the network.",
    "The attraction was originally developed as an experimental test platform for future large-scale trackless ride systems being researched by Elemental Adventures in the late 2010s. Due to this, the attraction places a heavy emphasis on ride technology, synchronized motion programming between the four intertwined vehicles, and real-time gameplay interactions rather than large-scale storytelling.",
    "The attraction is also highly regarded for its ingenious dispatch sequence, where a solid projection screen utilizes pitch-black lighting misdirection and a high-speed lift to seemingly vanish into thin air, instantly thrusting riders into the massive physical sets. This flawless illusion perfectly sets the attraction's unpredictable, high-tech tone and remains a fan-favorite moment, with one reviewer noting, “I never even saw the wall move—one second we were staring at a screen, and the next, we were literally inside the Grid.”",
    "At opening, the trackless movement was exceptionally smooth, but the system fatigued very quickly. Within two years, the fluid motions devolved into noticeably robotic and rigid movements. While Elemental Adventures actively tried to fix this, and successfully eliminated the issue on future trackless rides developed with this technology, they have stated there is not much that can be done for this attraction unless the entire magnetic system is completely redone. As a result, the robotic movement remains a permanent problem, though not as bad as it could be. The ride is still highly regarded for its highly entertaining, chaotic, multi-vehicle gameplay."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Trackless Sync Fault", est: 20, w: 1, text: "The four vehicles in a team lost sync and must be reset." }
  ] } }
],

/* Shows. Showtimes are built each day by the app from the crowd level and park hours.
   counts = [quiet, normal, busy, peak, holiday max]; first = earliest possible start;
   gap = minimum minutes from one start to the next. */
shows: [
  { id: "le-cirque", img: "images/le-cirque.jpg", name: "Le Cirque Fantastique", font: "Sancreek", park: "lands", area: "earth", land: "Europe · 1940s Paris",
    type: "Indoor circus production", length: 40, seats: 4500, draw: .07, doors: 15, opened: "2021", first: 10, gap: 70, counts: [5,6,7,8,9],
    delayP: .015, darkP: .006,
    delays: ["Rigging safety check before the aerial act", "Rotating stage reset"],
    dark: "Rigging inspection day",
    desc: [
      "Le Cirque Fantastique is a large scale indoor circus production in the Paris district featuring aerial stunts, acrobatics, rotating stage effects, and live orchestral music. The 40-minute show is considered one of the resort’s top entertainment offerings and is frequently compared to Icebound by guests debating the park’s best live production.",
      "Due to the theater’s massive capacity, the show rarely experiences major wait issues despite its popularity. Different performers rotate through the company, so the acts change from show to show."
    ] },
  { id: "icebound", img: "images/icebound.jpg", imgTitle: true, name: "Icebound", font: "Yellowtail", park: "lands", area: "earth", land: "America · Great North",
    type: "Theatrical ice skating show", length: 60, seats: 6500, draw: .12, doors: 30, opened: "2017", first: 11, gap: 105, counts: [3,4,4,5,5],
    delayP: .045, darkP: .012,
    delays: ["Ice resurfacing is running long", "Rink cooling check", "Projection mapping reset"],
    dark: "Rink maintenance day",
    desc: [
      "Icebound is a large-scale theatrical ice skating show centered around a hockey storyline, performed in the Canada-inspired Great North district. The production combines live skating performances, projection mapping, practical effects, and theatrical storytelling. It is considered one of the resort’s highest-rated entertainment offerings.",
      "Icebound is performed inside the Great North Arena, an indoor ice arena roughly 60 to 70 percent the size of a professional hockey arena. Forced perspective makes it feel close to full size, but it seats far fewer guests than a 20,000-seat hockey venue because it has only a lower bowl, no upper level, and just a few concession stands. The exterior is themed to colorful Canadian wooden architecture, and the interior blends that same style with a real arena feel.",
      "The roughly 60-minute show follows intense hockey games and the relationships between rival coaches. Its signature effect is the hockey boards, which roll down like windows all the way around the rink whenever the story moves away from the game. Because of the arena’s size, doors open 30 minutes before each performance instead of the usual 15."
    ] },
  { id: "pressure-point", name: "Pressure Point: Live from Abyssal Station", font: "Russo One", park: "lands", area: "water", land: "Abyssal Point",
    type: "Immersive multi-stage show", length: 40, seats: 1800, draw: .035, doors: 15, opened: "Mid 2025", first: 10, gap: 50, counts: [5,6,7,8,9],
    delayP: .025, darkP: .006,
    delays: ["Pre-show descent chamber reset", "Effects system check", "Screen and lighting sync check"],
    dark: "Effects system service day",
    desc: [
      "Pressure Point: Live from Abyssal Station is a high-capacity, multi-stage show located inside the research complex of Abyssal Point. Designed almost like a walkthrough attraction, the experience begins in a standing pre-show before guests move into the main seated show area. The show places guests inside a live demonstration of the Abyssal Core, an experimental energy source pulled from the deepest trenches of the ocean that the station's scientists believe could one day replace water as the galaxy's primary fuel.",
      "The pre-show takes place inside a descent chamber styled like a cross between a submarine and a spaceship, matching the look of the rest of Abyssal Point. As a performer leads the group down a staircase into the station, the room itself moves and shifts with them, creating the feeling that the entire chamber is sinking deeper beneath the surface. Once inside the main show area, guests are surrounded by screens, moving set pieces, lighting systems, and special effects as the core destabilizes and the station crew races to contain it.",
      "The show is best known for its bass. Its sound system pushes so much low end that guests feel it as wind moving through the theater, while the overall volume is carefully tuned so the show stays loud without ever becoming overwhelming. Many guests consider this balance one of the most impressive pieces of engineering at the resort.",
      "Because the next audience can be moved into the pre-show while the previous one is still finishing the main show or exiting, Pressure Point is one of the highest-capacity shows at Elemental Lands. Elemental generally spreads performances across the day, but on busy days shows often run nearly back to back, with up to nine performances a day. Packed with moving parts and effects, it is considered one of the most technically advanced productions Elemental Adventures has ever staged."
    ] }
],

hotels: [
  { id: "azure", name: "Azure Palms Resort", font: "Yeseva One", img: "images/azure-palms.jpg", tier: "Deluxe", rooms: "About 1,500", opened: "Mid 2015",
    perk: "Water taxis to Elemental Lands, Element Water, Element Fire and Elemental Harbor",
    desc: [
      "Azure Palms Resort is a large tropical luxury resort hotel located along the central resort waterways between Ironworks Factory Resort and Lunar Dunes Resort. The property is themed to upscale Caribbean coastal destinations and features lush landscaping, white-sand environments, open-air architecture, waterfalls, tropical gardens, and waterfront pathways throughout the resort.",
      "Azure Palms is widely recognized as the entertainment-focused hotel of Elemental Jacksonville Resort and contains some of the resort’s most active nightlife, dining, and live music offerings. Amenities include multiple large-scale pool complexes, tropical bars, waterfront restaurants, indoor lounges, live entertainment venues, luxury spa facilities, and elevated club-level accommodations.",
      "The resort is especially known for its nighttime atmosphere, with ambient lighting, live Caribbean-inspired music, outdoor fire features, and lagoon reflections creating what many guests consider one of the strongest resort atmospheres in Florida."
    ] },
  { id: "ironworks", name: "Ironworks Factory Resort", font: "Stardos Stencil:700", tier: "Moderate", rooms: "About 1,500", opened: "Late 2006",
    perk: "Direct transportation to Elemental Lands",
    desc: [
      "Ironworks Factory Resort is an industrial-themed moderate hotel inspired by large-scale manufacturing facilities, mechanical engineering, and early industrial architecture. The hotel features exposed steel structures, oversized pipes, smokestacks, moving machinery effects, warm lighting packages, and factory-inspired environmental storytelling throughout the property.",
      "The resort became especially popular among longtime guests due to its strong environmental atmosphere and direct transportation connectivity to Elemental Lands. Ironworks Factory Resort remains one of the most recognizable original resort hotels still operating at Elemental Jacksonville Resort."
    ] },
  { id: "stonegate", name: "Omni Stonegate Resort", font: "Cormorant SC:700", tier: "Moderate", rooms: "About 750", opened: "Early 2020",
    perk: "Continuous trams to the front entrance of Element Earth",
    desc: [
      "Omni Stonegate Resort is a large-scale resort hotel located near the eastern expansion corridor of Element Earth. Developed in partnership with Omni Hotels & Resorts, the property combines contemporary architecture with layered stone, canyon, and desert-inspired environmental design intended to reflect the rocky landscapes surrounding the nearby Rocky Road district.",
      "The resort is widely recognized for its balanced approach between atmosphere, location, and operational quality, with many guests describing it as one of the most consistently reliable hotels at Elemental Jacksonville Resort despite not being considered the resort’s flagship luxury property."
    ] },
  { id: "aventura", occAdj: -.08, name: "Aventura Harbor Hotel", font: "Josefin Sans:600", tier: "Moderate", rooms: "About 600", opened: "Mid 2025",
    perk: "Directly beside Elemental Harbor",
    desc: [
      "Aventura Harbor Hotel is a modern high rise resort hotel located directly adjacent to Elemental Harbor. The property features sleek futuristic architecture, floor-to-ceiling glass walls, rooftop lounge spaces, modern dining locations, and panoramic views overlooking the Harbor lagoon system and nighttime fountain shows.",
      "Despite receiving praise for its appearance, cleanliness, and location, the resort has developed a mixed reputation among guests due to its pricing relative to included benefits. Nevertheless, Aventura Harbor Hotel remains popular among adult visitors due to its direct connection to Elemental Harbor and its modern aesthetic."
    ] },
  { id: "lunar", occAdj: .03, name: "Lunar Dunes Resort", font: "Exo 2:700", tier: "Value", rooms: "About 3,500", opened: "Late 2023",
    perk: "Water taxis to the rear entrances of Element Water and Element Fire",
    desc: [
      "Lunar Dunes Resort is an absolutely massive futuristic value resort hotel themed to off-world exploration, dry planetary landscapes, and modern space colonization environments. The resort features large-scale outer lodging villages known as the Casitas, Ranchos, and Cabanas, connected through open-air pathways, rocky courtyards, atmospheric lighting systems, and large indoor hub buildings.",
      "Although classified as a value-level resort, Lunar Dunes has received widespread praise for its atmosphere, scale, and overall quality relative to its price point, with many guests comparing its environmental design to significantly more expensive hotels."
    ] },
  { id: "gearline", name: "Gearline Hotel", font: "Syncopate:700", tier: "Value", rooms: "About 500", opened: "Early 2014",
    perk: "Walking path to the front gate of Elemental BETA",
    desc: [
      "Gearline Hotel is a uniquely designed resort property located directly beside Elemental BETA and connected to the park through a dedicated walking path. The hotel is most recognizable for its massive gear-shaped structure and full-glass exterior façade, making it one of the resort’s most visually distinctive hotels.",
      "Since 2023, Gearline Hotel has also served as the home of Elemental Explorers Camp, a multi-day summer camp program for guests ages 8–14 that has become one of the resort’s most in-demand experiences."
    ] },
  { id: "espn", name: "Elemental ESPN Sports Resort", font: "Graduate", tier: "Value", rooms: "About 1,000", opened: "July 10, 2026",
    perk: "Next to ESPN Stadium",
    desc: [
      "Elemental ESPN Sports Resort is a large value-category resort developed through a partnership with ESPN. Guest rooms and public areas feature themes, memorabilia, artwork, and displays inspired by athletes from a variety of professional sports, along with interactive recreation spaces and sports-themed dining venues.",
      "Adjacent to the resort is ESPN Stadium, a modern multi-purpose venue capable of hosting football, soccer, lacrosse, field hockey, track and field competitions, concerts, and other large-scale events."
    ] }
],

/* Lands inside each park area. match = the start of a ride/show/restaurant "land" value. */
lands: [
  { id: "tundra", park: "lands", area: "earth", name: "Tundra Forest", match: ["Tundra Forest"], scene: "earth", opened: "Late 2006",
    desc: "A massive northern timber forest of pines, wooden walkways, waterfalls and snow-dusted mountains, home to Cave Dweller." },
  { id: "europe", park: "lands", area: "earth", name: "Europe", match: ["Europe"], scene: "earth", opened: "2021",
    desc: "1940s Paris and its Eiffel Tower lead through a hidden portal into Eldermore, a magical village of lanterns and stone paths." },
  { id: "america", park: "lands", area: "earth", name: "America", match: ["America"], scene: "earth", opened: "2017", img: "images/presidential-protection.jpg",
    desc: "Liberty Square's White House and Capitol, the Canadian lodges of Great North, and the music and food of Fiesta Plaza." },
  { id: "wonder", park: "lands", area: "earth", name: "Wonder Gardens", match: ["Wonder Gardens"], scene: "earth", opened: "2021",
    desc: "A colorful family district of flower gardens and oversized whimsy, one of the busiest family areas in the park." },
  { id: "rocky", park: "lands", area: "earth", name: "Rocky Road", match: ["Rocky Road"], scene: "radiator", opened: "2024",
    desc: "Layered desert rockwork, winding canyon paths and elevated bridges built from the former Ravine. A quieter walk-through district for now." },
  { id: "blackwater", park: "lands", area: "water", name: "Blackwater Bay", match: ["Blackwater Bay"], scene: "water", opened: "Early 2024",
    desc: "Element Water's entrance: a pirate lagoon of docked ships, wooden bridges and coral reefs that glows with lanterns and fog at night." },
  { id: "copper", park: "lands", area: "water", name: "Copper Harbor", match: ["Copper Harbor"], scene: "water", opened: "Early 2024",
    desc: "A loud, steampunk shipping city of factories, cranes and energy towers across the lagoon, home to Copper Climb." },
  { id: "tempest", park: "lands", area: "water", name: "Tempest Ridge", match: ["Tempest Ridge"], scene: "radiator", opened: "Early 2024",
    desc: "A frontier mining town in orange desert canyons where water, survival and storms collide." },
  { id: "abyssal", park: "lands", area: "water", name: "Abyssal Point", match: ["Abyssal Point"], scene: "grid", opened: "Early 2024",
    desc: "A futuristic ocean and space research station of glowing pathways and animated water, home to Hydro Protocol and Pressure Point." },
  { id: "ashfall", park: "lands", area: "fire", name: "Ashfall City", match: ["Ashfall City"], scene: "fire", opened: "Late 2024",
    desc: "A fire-damaged European city being restored, crowned by the abandoned Ember Grand Hotel. Rooftops burst with colored flames after dark." },
  { id: "ignition", park: "lands", area: "fire", name: "Ignition Labs", match: ["Ignition Labs"], scene: "fire", opened: "Late 2024",
    desc: "An abandoned experimental research facility on the edge of the city, slowly being reclaimed by nature." },
  { id: "radiator", park: "beta", area: "radiator", name: "Radiator Valley", match: ["Radiator Valley"], scene: "radiator", opened: "Early 2012",
    desc: "A desert highway of red rock, neon signs and canyon roads, one of BETA's oldest and most loved districts." },
  { id: "emerald", park: "beta", area: "emerald", name: "Wicked’s Emerald City", match: ["Wicked"], scene: "emerald", opened: "May 18, 2025",
    desc: "The Emerald City, its countryside and the towering Emerald Tower, BETA's most detailed land." },
  { id: "puppets", park: "beta", area: "puppets", name: "Puppet’s Paradise", match: ["Puppet"], scene: "puppets", opened: "Mid 2020",
    desc: "A handcrafted world of puppet villages, workshops and lanterns where everything seems to move." },
  { id: "grid", park: "beta", area: "grid", name: "Tron’s Grid District", match: ["Tron"], scene: "grid", opened: "Early 2019",
    desc: "The glowing digital world of the Grid, dominated by TRON: Light Cycle Run." },
  { id: "campus", park: "beta", area: "campus", name: "Archives & Campus", match: ["Archives Sphere", "Elemental Campus"], scene: "campus", opened: "Early 2012",
    desc: "The Archives Sphere and the Elemental Campus, where the company's history and creative process are on display." }
],

/* Restaurants. Prices sit about $1–2 below comparable Disney and Universal restaurants.
   Like Universal: find your own table, scan the QR code, order, and it's brought to you. service: "qr" for that,
   "host" for the fancy places where an attendant seats you. seats + turn (minutes per table) drive the line.
   open/close in hours; close: null = park close. */
dining: [
  { id: "casa-del-sol", img: "images/casa-del-sol.jpg", theme: { bg: "#fff3e3", ink: "#3b1d0e", accent: "#c2410c" }, seats: 420, turn: 40, util: .92, service: "qr", name: "Casa del Sol", font: "Sancreek", park: "lands", area: "earth", land: "America · Fiesta Plaza",
    kind: "quick", cuisine: "Latin American", price: "$$", opened: "Mid 2017", open: 10.5, close: null, scene: "radiator",
    desc: [
      "The flagship taco restaurant of Fiesta Plaza, celebrating food from every Spanish-speaking country: Mexican al pastor and birria tacos, Argentine and Colombian empanadas, Venezuelan arepas, Cuban sandwiches, Peruvian lomo saltado and Spanish paella.",
      "Many guests call these the best tacos in any theme park, and the patio overlooking the plaza's live bands is one of the most popular places to eat in Elemental Lands."
    ],
    menu: [
      { group: "Tacos", items: [["Al Pastor Tacos", "Three tacos, spit-roasted pork, pineapple, onion, cilantro", 13.49, "sig"], ["Carne Asada Tacos", "Three tacos, grilled steak, salsa verde", 14.49], ["Birria Tacos", "Three crispy beef birria tacos with consommé for dipping", 15.99], ["Baja Fish Tacos", "Two tacos, beer-battered fish, cabbage slaw, chipotle crema", 14.49], ["Rajas Tacos", "Three tacos, roasted poblano, corn, queso fresco", 12.49]] },
      { group: "Empanadas", items: [["Argentine Beef Empanadas", "Two, with chimichurri", 9.99], ["Colombian Chicken Empanadas", "Two, crispy corn shell, ají picante", 9.49], ["Guava & Cheese Empanada", "Sweet and flaky", 5.49]] },
      { group: "From Across Latin America", items: [["Cuban Sandwich", "Roast pork, ham, Swiss, pickles, mustard, pressed Cuban bread", 14.99], ["Arepa Reina Pepiada", "Venezuelan arepa, avocado chicken salad", 12.99], ["Lomo Saltado", "Peruvian stir-fried beef, tomato, onion, fries, rice", 16.99], ["Paella Valenciana", "Saffron rice, chicken, chorizo, shrimp", 17.49]] },
      { group: "Sides & Sweets", items: [["Chips & Salsa Trio", "", 6.99], ["Elote", "Grilled street corn, cotija, chili", 6.49], ["Churros", "Cinnamon sugar, chocolate sauce", 7.49], ["Tres Leches Cake", "", 6.99]] },
      { group: "Drinks", items: [["Horchata", "", 5.49], ["Agua Fresca", "Watermelon or hibiscus", 4.99], ["Mexican Coca-Cola", "", 4.79]] }
    ] },
  { id: "maple-ridge", img: "images/maple-ridge.jpg", theme: { bg: "#fbf5ec", ink: "#3a2414", accent: "#b91c1c" }, seats: 280, turn: 50, util: 1.0, service: "qr", name: "Maple Ridge Pancake House", font: "Yellowtail", park: "lands", area: "earth", land: "America · Great North",
    kind: "table", cuisine: "Canadian breakfast", price: "$$", opened: "Mid 2017", open: 8, close: 15, scene: "earth",
    desc: [
      "A cozy log lodge in Great North serving breakfast from early entry through the afternoon. The flagship Maple Ridge Stack, three tall, fluffy buttermilk pancakes with whipped maple butter and real Canadian maple syrup, is known as some of the best pancakes on earth.",
      "The menu also features peameal bacon, breakfast poutine, Montreal-style bagels and butter tarts."
    ],
    menu: [
      { group: "Pancakes", items: [["The Maple Ridge Stack", "Three fluffy buttermilk pancakes, whipped maple butter, Canadian maple syrup", 14.99, "sig"], ["Blueberry Lake Pancakes", "Wild blueberries, lemon cream", 16.49], ["Maple Bacon Pancakes", "Candied bacon folded in and on top", 16.99], ["Chocolate Chip Pancakes", "", 15.49], ["Kids' Mini Stack", "With fruit and milk or juice", 9.49]] },
      { group: "Breakfast Plates", items: [["Great North Breakfast", "Two eggs, peameal bacon, maple sausage, potatoes, one pancake", 18.99], ["Breakfast Poutine", "Fries, cheese curds, gravy, sausage, fried egg", 16.49], ["Montreal Bagel & Lox", "Wood-fired bagel, smoked salmon, cream cheese, capers", 15.99], ["Maple French Toast", "Thick-cut brioche, maple custard", 15.49]] },
      { group: "Treats & Drinks", items: [["Butter Tarts", "Two, classic Canadian", 6.99], ["Hot Chocolate", "", 5.49], ["Fresh Brewed Coffee", "", 3.99], ["Orange Juice", "", 4.79]] }
    ] },
  { id: "the-capitol", img: "images/the-capitol.jpg", theme: { bg: "#f4f6fb", ink: "#0f1d3d", accent: "#b91c1c" }, seats: 520, turn: 55, util: .9, holPull: { us: 1.3, july4: 1.55 }, holCap: { us: 60, july4: 70 }, service: "qr", name: "The Capitol", font: "Playfair Display SC:700", park: "lands", area: "earth", land: "America · Liberty Square",
    kind: "table", cuisine: "American barbecue", price: "$$$", opened: "Mid 2017", open: 11.5, close: null, scene: "earth",
    desc: [
      "A grand barbecue hall inside the Capitol building in Liberty Square, with brick walls, white columns, chandeliers, long wooden tables and an open smokehouse kitchen.",
      "It serves slow-smoked Texas brisket, St. Louis ribs, Carolina pulled pork and prime rib, along with the famous Presidential Platter for two. Grab a table, scan to order and the food comes out fast. It's one of the priciest spots in Elemental Lands, and on American holidays the line outside can stretch past an hour, up to 70 minutes on the Fourth of July."
    ],
    menu: [
      { group: "Starters", items: [["Burnt Ends", "Brisket point, house sauce", 18], ["Smoked Wings", "Dry rub, Alabama white sauce", 17], ["Skillet Cornbread", "Honey butter", 11]] },
      { group: "From the Smokehouse", items: [["Texas Brisket", "Half pound, two sides", 36, "sig"], ["St. Louis Ribs", "Full rack, two sides (half rack $29)", 41], ["Carolina Pulled Pork", "Vinegar sauce, slaw, two sides", 29], ["Smoked Half Chicken", "Two sides", 31], ["Prime Rib", "14 oz, au jus, two sides", 46]] },
      { group: "For the Table", items: [["The Presidential Platter", "For two: brisket, ribs, pulled pork, chicken, sausage, four sides", 89]] },
      { group: "Sides & Desserts", items: [["Mac & Cheese, Baked Beans, Collard Greens or Coleslaw", "Each", 7], ["Pecan Pie", "Bourbon caramel", 11], ["Banana Pudding", "", 10]] },
      { group: "Drinks", items: [["Sweet Tea", "", 4.79], ["Fresh Lemonade", "", 5.49]] }
    ] },
  { id: "timberline", seats: 380, turn: 35, util: .95, service: "qr", theme: { bg: "#1f1a17", ink: "#f5efe8", accent: "#f97316" }, name: "Timberline Grill", font: "Saira Stencil One", park: "lands", area: "earth", land: "Tundra Forest",
    kind: "quick", cuisine: "American grill", price: "$$", opened: "Late 2006", open: 10.5, close: null, scene: "earth",
    desc: [
      "A timber-framed ranger lodge in Tundra Forest built around a huge open-flame grill. If it can go on a grill, it's on the menu: burgers, steaks, ribs, chicken, sausages, skewers, fish and grilled sides.",
      "One of the park's original restaurants, it helped build the reputation for great food Elemental Lands has had since its first years."
    ],
    menu: [
      { group: "Burgers", items: [["The Timberline Burger", "Half-pound flame-grilled patty, cheddar, lettuce, tomato, grilled onion, lodge sauce", 14.49, "sig"], ["Double Smash Burger", "Two smashed patties, American cheese, pickles, griddled onions", 15.49], ["Bacon Cheddar Burger", "Thick-cut bacon, sharp cheddar, smoky mayo", 15.99], ["Mushroom Swiss Burger", "Grilled mushrooms, Swiss, garlic aioli", 15.49], ["Campfire BBQ Burger", "Onion rings, barbecue sauce, pepper jack", 15.99], ["Black Bean Burger", "Grilled veggie patty, avocado, chipotle mayo", 13.49]] },
      { group: "Off the Grill", items: [["Ranger Ribeye", "12 oz ribeye, grilled corn, fries", 27.99], ["Baby Back Ribs", "Half rack, grilled over oak, slaw, fries", 23.49], ["Flame-Grilled Half Chicken", "Herb-marinated, grilled vegetables, roasted potatoes", 19.49], ["Cedar Plank Salmon", "Maple glaze, rice, grilled asparagus", 21.99], ["Grilled Pork Chop", "Bone-in, apple butter, mashed potatoes", 20.49], ["Bratwurst & Kielbasa", "Two grilled sausages, peppers, onions, mustard, pretzel roll", 15.99]] },
      { group: "Skewers & Sandwiches", items: [["Steak Skewers", "Two skewers, peppers, onions, chimichurri", 17.49], ["Chicken Skewers", "Two skewers, lemon herb, rice", 15.49], ["Shrimp Skewers", "Garlic butter, grilled pineapple", 17.99], ["Grilled Chicken Sandwich", "Bacon, Swiss, honey mustard", 14.49], ["Lodge Hot Dog", "Quarter-pound, grilled, chili and cheese optional", 10.99], ["Grilled Cheese & Tomato Soup", "", 11.49]] },
      { group: "Sides", items: [["Fries", "", 5.49], ["Sweet Potato Fries", "", 5.99], ["Grilled Street Corn", "", 5.99], ["Mac & Cheese", "", 6.49], ["Grilled Vegetables", "", 5.99], ["Coleslaw", "", 3.99]] },
      { group: "Kids", items: [["Kids' Burger", "Fries or apple slices, drink", 9.49], ["Kids' Chicken Skewer", "Rice, fruit, drink", 9.49], ["Kids' Hot Dog", "Fries or apple slices, drink", 8.49]] },
      { group: "Sweets & Drinks", items: [["S'mores Skillet", "Toasted marshmallow, chocolate, graham crackers", 7.99], ["Grilled Pineapple", "Cinnamon sugar, vanilla ice cream", 6.99], ["Fresh Lemonade", "", 4.99], ["Fountain Drink", "", 4.29]] }
    ] },
  /* ── Elemental Harbor (park: "harbor") ── the resort's CityWalk, ship themed */
  { id: "captains-table", curve: "fine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Clipper", name: "The Captain’s Table", font: "Cinzel:700", col: "#0b2545",
    theme: { bg: "#0b2545", ink: "#f3ead8", accent: "#c9a227" }, service: "host", kind: "table", cuisine: "Steak & seafood", price: "$$$$", opened: "2025", open: 17, close: 23, seats: 260, turn: 95, util: .85,
    desc: [
      "The Harbor's flagship restaurant sits inside a full-size replica of a 19th-century clipper ship docked in the middle of the lagoon. Guests are seated by a host and dine below deck among brass lanterns, polished teak and the ship's original-style rigging.",
      "Dry-aged steaks, whole Maine lobster and a towering raw bar make it the most upscale table at Elemental Jacksonville. Dress is smart casual."
    ],
    menu: [
      { group: "Raw Bar", items: [["East Coast Oysters", "Half dozen, mignonette, lemon", 24], ["Grand Seafood Tower", "Lobster, king crab, shrimp, oysters, for two to four", 145, "sig"], ["Tuna Tartare", "Avocado, citrus soy, crisp wonton", 26]] },
      { group: "Starters", items: [["Lobster Bisque", "Cognac cream, chive", 18], ["Captain's Crab Cake", "Jumbo lump crab, remoulade", 24], ["Wedge Salad", "Bacon, blue cheese, tomato", 16]] },
      { group: "From the Galley", items: [["Filet Mignon", "8 oz, red wine demi", 58], ["Dry-Aged Ribeye", "18 oz, aged 45 days", 74], ["Whole Maine Lobster", "Drawn butter, lemon", 69], ["Chilean Sea Bass", "Miso glaze, bok choy", 52], ["Surf & Turf", "Filet and lobster tail", 92]] },
      { group: "Sides", items: [["Truffle Mashed Potatoes", "", 14], ["Creamed Spinach", "", 12], ["Lobster Mac & Cheese", "", 22]] },
      { group: "Dessert", items: [["Baked Alaska", "Flamed at the table", 19], ["Crème Brûlée", "", 14]] }
    ] },
  { id: "nobu", curve: "fine", park: "harbor", area: "harbor", land: "Elemental Harbor · Lighthouse Point", name: "Nobu Elemental Harbor", font: "Shippori Mincho:700", col: "#141414", brand: true,
    theme: { bg: "#111113", ink: "#f2efe8", accent: "#b08d57" }, service: "host", kind: "table", cuisine: "Japanese", price: "$$$$", opened: "2025", open: 17, close: 24, seats: 220, turn: 90, util: .85,
    desc: ["Nobu's Harbor location sits at the foot of the lighthouse with a glass dining room over the water, so every table watches the Harbor Lights fountain show. Guests are seated by a host."],
    menu: [
      { group: "Cold", items: [["Yellowtail Jalapeño", "Ponzu, cilantro", 32, "sig"], ["Tiradito", "Whitefish, cilantro, rocoto", 29], ["Toro Tartare", "Caviar, wasabi soy", 44]] },
      { group: "Hot", items: [["Black Cod Miso", "", 48, "sig"], ["Rock Shrimp Tempura", "Creamy spicy sauce", 29], ["Wagyu Tacos", "Two", 26]] },
      { group: "Sushi", items: [["Nigiri Selection", "Chef's choice of eight", 58], ["Spicy Tuna Roll", "", 18], ["Toro Roll", "", 32]] },
      { group: "Omakase", items: [["Nobu Omakase", "Chef's tasting menu, per guest", 185]] }
    ] },
  { id: "hard-rock-cafe", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Hard Rock Cafe", font: "Oswald:600", col: "#1b1b1b", brand: true,
    theme: { bg: "#151515", ink: "#f4f4f4", accent: "#d4a017" }, service: "qr", kind: "table", cuisine: "American", price: "$$", opened: "2025", open: 11, close: 24, seats: 600, turn: 55, util: .92,
    desc: ["Three floors of rock memorabilia built into the hull of an old steel freighter, with a stage for live bands every night. Grab a table, scan to order."],
    menu: [
      { group: "Starters", items: [["Classic Nachos", "Cheese, jalapeños, pico, sour cream", 18.95], ["Wings", "Buffalo or barbecue, ten", 19.95], ["Onion Ring Tower", "", 14.95]] },
      { group: "Burgers", items: [["Original Legendary Burger", "Cheddar, bacon, onion ring, lettuce, tomato", 21.95, "sig"], ["Smokehouse Burger", "Pulled pork, barbecue sauce, cheddar", 23.45], ["Veggie Burger", "", 18.95]] },
      { group: "Mains", items: [["Twisted Mac & Cheese", "Chicken, peppers, parmesan", 21.95], ["Smokehouse Ribs", "Full rack, fries, slaw", 31.95], ["Grilled Salmon", "Rice, vegetables", 26.95]] },
      { group: "Sweets & Drinks", items: [["Hot Fudge Brownie", "", 12.95], ["Milkshake", "Chocolate, vanilla or strawberry", 9.95], ["Hurricane", "21+", 15.95]] }
    ] },
  { id: "cheesecake-factory", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "The Cheesecake Factory", font: "Playfair Display:700", col: "#6b3e26", brand: true,
    theme: { bg: "#fbf3e6", ink: "#3b2414", accent: "#8a5a2b" }, service: "qr", kind: "table", cuisine: "American", price: "$$", opened: "2025", open: 11, close: 24, seats: 520, turn: 60, util: .9,
    desc: ["A two-level dining room with a wraparound deck over the water and the famous giant menu. Grab a table, scan to order."],
    menu: [
      { group: "Small Plates", items: [["Avocado Egg Rolls", "", 15.95], ["Fried Mac & Cheese", "", 13.95], ["Crispy Brussels Sprouts", "", 11.95]] },
      { group: "Pasta", items: [["Pasta Carbonara", "", 23.95], ["Louisiana Chicken Pasta", "", 24.95]] },
      { group: "Favorites", items: [["Chicken Madeira", "Mushrooms, asparagus, mashed potatoes", 26.95, "sig"], ["Shrimp Scampi", "", 27.95], ["Fish Tacos", "", 21.95]] },
      { group: "Cheesecake", items: [["Original Cheesecake", "", 10.95], ["Ultimate Red Velvet", "", 12.95], ["Fresh Strawberry", "", 11.95]] }
    ] },
  { id: "anchor-ember", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Anchor & Ember", font: "Rye", col: "#9a3412",
    theme: { bg: "#fff4ea", ink: "#3a1c0e", accent: "#c2410c" }, service: "qr", kind: "table", cuisine: "Wood-fired pizza & Italian", price: "$$", opened: "2025", open: 11, close: 24, seats: 340, turn: 45, util: .9,
    desc: ["An Elemental original in a converted dockside boathouse, built around two wood-fired ovens. Grab a table on the dock, scan to order."],
    menu: [
      { group: "Pizza", items: [["Margherita", "San Marzano, fior di latte, basil", 17.49], ["The Anchor", "Pepperoni, hot honey, ricotta", 19.49, "sig"], ["Harbor White", "Garlic cream, clams, lemon", 21.49], ["Funghi", "Wild mushrooms, truffle", 19.99]] },
      { group: "Pasta", items: [["Rigatoni Vodka", "", 19.99], ["Lobster Ravioli", "", 27.49], ["Cacio e Pepe", "", 17.99]] },
      { group: "Dolci", items: [["Tiramisu", "", 9.99], ["Nutella Calzone", "For two", 12.99]] }
    ] },
  { id: "shake-shack", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Shake Shack", font: "Bebas Neue", col: "#1f7a3f", brand: true,
    theme: { bg: "#f6fbf4", ink: "#1b2a1f", accent: "#1f7a3f" }, service: "counter", kind: "quick", cuisine: "Burgers", price: "$", opened: "2025", open: 10.5, close: 24, seats: 150, turn: 15, util: .9,
    desc: ["Order at the counter or the kiosks and grab a seat on the harbor-side patio."],
    menu: [
      { group: "Burgers", items: [["ShackBurger", "", 8.99, "sig"], ["Double SmokeShack", "", 13.49], ["'Shroom Burger", "", 10.49]] },
      { group: "Chicken & Fries", items: [["Chicken Shack", "", 9.99], ["Crinkle Cut Fries", "", 4.79], ["Cheese Fries", "", 5.79]] },
      { group: "Shakes", items: [["Chocolate Shake", "", 6.99], ["Harbor Sea Salt Caramel", "Harbor exclusive", 7.49]] }
    ] },
  { id: "starbucks", curve: "coffee", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Gate", name: "Starbucks", font: "Josefin Sans:700", col: "#00704a", brand: true,
    theme: { bg: "#f2f8f5", ink: "#13261e", accent: "#00704a" }, service: "counter", kind: "quick", cuisine: "Coffee", price: "$", opened: "2025", open: 7, close: 23, seats: 80, turn: 6, util: .75,
    desc: ["Right at the Harbor Gate, the first stop on the way in from the parking lot. Mobile ordering works here too."],
    menu: [
      { group: "Espresso", items: [["Caffè Latte", "Grande", 5.95], ["Caramel Macchiato", "Grande", 6.45], ["Peppermint Mocha", "Grande, seasonal", 6.75, "sig"]] },
      { group: "Cold", items: [["Cold Brew", "Grande", 5.45], ["Caramel Frappuccino", "Grande", 6.75], ["Strawberry Açaí Refresher", "Grande", 5.95]] },
      { group: "Bakery", items: [["Butter Croissant", "", 3.95], ["Cake Pop", "", 3.75], ["Bacon & Gruyère Egg Bites", "", 5.95]] }
    ] },
  { id: "auntie-annes", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Auntie Anne’s", font: "Pacifico", col: "#1c4d9c", brand: true,
    theme: { bg: "#f3f7fd", ink: "#13254a", accent: "#1c4d9c" }, service: "counter", kind: "quick", cuisine: "Pretzels", price: "$", opened: "2025", open: 9, close: 24, seats: 60, turn: 5, util: .9,
    desc: ["Hand-rolled pretzels baked fresh all day, right on the boardwalk."],
    menu: [
      { group: "Pretzels", items: [["Original Pretzel", "", 5.49, "sig"], ["Cinnamon Sugar Pretzel", "", 5.99], ["Pepperoni Pretzel", "", 6.99]] },
      { group: "Nuggets & Dips", items: [["Pretzel Nuggets", "", 6.49], ["Cheese Dip", "", 1.29], ["Sweet Glaze Dip", "", 1.29]] },
      { group: "Drinks", items: [["Lemonade", "", 4.29], ["Frozen Mixed Lemonade", "", 5.49]] }
    ] },
  { id: "ben-jerrys", curve: "sweets", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Ben & Jerry’s", font: "Chewy", col: "#2b6cb0", brand: true,
    theme: { bg: "#f2f7fd", ink: "#1a2b44", accent: "#2b6cb0" }, service: "counter", kind: "quick", cuisine: "Ice cream", price: "$", opened: "2025", open: 11, close: 24, seats: 70, turn: 5, util: .9,
    desc: ["Scoops, sundaes and shakes on the boardwalk. Lines grow on hot nights."],
    menu: [
      { group: "Scoops", items: [["One Scoop", "Cherry Garcia, Phish Food, Half Baked and more", 5.99], ["Two Scoops", "", 7.99], ["Waffle Cone", "Add", 1.5]] },
      { group: "Sundaes & Shakes", items: [["Vermonster", "20 scoops, for the table", 39.99, "sig"], ["Brownie Sundae", "", 9.99], ["Milkshake", "", 8.49]] }
    ] },
  { id: "compass-rose", curve: "bar", park: "harbor", area: "harbor", land: "Elemental Harbor · Aventura Rooftop", name: "Compass Rose Rooftop", font: "Josefin Sans:600", col: "#1e3a5f",
    theme: { bg: "#13233b", ink: "#eef2f7", accent: "#d6b36a" }, service: "host", kind: "bar", cuisine: "Rooftop bar & small plates", price: "$$$", opened: "2025", open: 16, close: 26, seats: 240, turn: 70, util: .88,
    desc: ["A rooftop lounge above Aventura Harbor Hotel with the best view of the Harbor Lights show and Elemental Lands on the horizon. Hosts seat you at the rail when space opens. 21+ after 9 PM, open until 2 AM."],
    menu: [
      { group: "Cocktails", items: [["Compass Rose Spritz", "Aperol, prosecco, blood orange", 16, "sig"], ["Harbor Old Fashioned", "Bourbon, smoked maple", 17], ["Lighthouse Martini", "", 18]] },
      { group: "Wine & Champagne", items: [["Champagne", "Glass", 22], ["Rosé", "Glass", 15]] },
      { group: "Small Plates", items: [["Truffle Fries", "", 12], ["Tuna Crudo", "", 19], ["Wagyu Sliders", "Three", 21]] }
    ] },
  { id: "rum-room", curve: "bar", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "The Rum Room", font: "Kaushan Script", col: "#065f46",
    theme: { bg: "#0e2a22", ink: "#f2ece0", accent: "#f2a93b" }, service: "qr", kind: "bar", cuisine: "Tiki bar", price: "$$", opened: "2025", open: 15, close: 26, seats: 160, turn: 60, util: .88,
    desc: ["A shipwrecked tiki bar in the hold of a sunken galleon, with storms that roll through the room every half hour. Find a seat and scan to order. 21+ after 9 PM, open until 2 AM."],
    menu: [
      { group: "Tiki", items: [["Mai Tai", "", 15, "sig"], ["Painkiller", "", 14], ["Zombie", "Limit two", 16]] },
      { group: "Rum Flights", items: [["Caribbean Flight", "Three pours", 22]] },
      { group: "Bites", items: [["Coconut Shrimp", "", 14], ["Kalua Pork Sliders", "", 15], ["Spam Musubi", "", 9]] }
    ] }

],

/* Elemental Harbor shops: mostly big-name brands, plus a few Elemental stores */
shops: [
  { id: "emporium", name: "Elemental Harbor Emporium", font: "Cinzel:700", col: "#0b2545", cat: "Elemental", elemental: true, sig: true, desc: "The biggest Elemental store at the resort, two decks inside a converted cargo warehouse. Park merch, ride collectibles, Harbor exclusives and the full Elemental apparel line." },
  { id: "shipwright", name: "Shipwright Supply Co.", font: "Rye", col: "#7c4a1e", cat: "Elemental", elemental: true, desc: "Elemental's nautical line: captain hats, rope bracelets, harbor sweatshirts, ship-in-a-bottle kits and brass keepsakes." },
  { id: "chart-house", name: "The Chart House Gallery", font: "Playfair Display:700", col: "#334155", cat: "Elemental", elemental: true, desc: "Limited-edition art prints, concept art and signed pieces from Elemental's designers, plus custom framing." },
  { id: "louis-vuitton", name: "Louis Vuitton", font: "Cormorant SC:700", col: "#5b4636", cat: "Luxury", desc: "Leather goods, travel trunks and ready-to-wear." },
  { id: "gucci", name: "Gucci", font: "Cormorant SC:700", col: "#1f3d2b", cat: "Luxury", desc: "Fashion, handbags and accessories." },
  { id: "rolex", name: "Rolex", font: "Cormorant SC:700", col: "#0d4d2f", cat: "Luxury", desc: "Official Rolex boutique." },
  { id: "tiffany", name: "Tiffany & Co.", font: "Cormorant SC:700", col: "#0abab5", cat: "Luxury", desc: "Jewelry, watches and gifts." },
  { id: "apple", name: "Apple", font: "Josefin Sans:600", col: "#3a3a3c", cat: "Tech & Toys", desc: "iPhone, Mac, accessories and the Genius Bar." },
  { id: "lego", name: "LEGO Store", font: "Bebas Neue", col: "#d01012", cat: "Tech & Toys", desc: "Sets, the Pick a Brick wall and a giant LEGO tall ship in the window." },
  { id: "build-a-bear", name: "Build-A-Bear Workshop", font: "Chewy", col: "#c2185b", cat: "Tech & Toys", desc: "Make your own bear, with a Harbor sailor outfit you can only get here." },
  { id: "vineyard-vines", name: "vineyard vines", font: "Josefin Sans:600", col: "#1f4e8c", cat: "Fashion", desc: "Coastal clothing that fits right in at the Harbor." },
  { id: "sperry", name: "Sperry", font: "Oswald:600", col: "#6b4423", cat: "Fashion", desc: "Boat shoes and deck shoes." },
  { id: "lululemon", name: "lululemon", font: "Josefin Sans:600", col: "#b71c1c", cat: "Fashion", desc: "Athletic wear and accessories." },
  { id: "nike", name: "Nike", font: "Oswald:600", col: "#111111", cat: "Fashion", desc: "Shoes, apparel and gear." },
  { id: "ray-ban", name: "Ray-Ban", font: "Kaushan Script", col: "#8b1a1a", cat: "Fashion", desc: "Sunglasses for Florida sun." },
  { id: "pandora", name: "Pandora", font: "Cormorant SC:700", col: "#7a5c61", cat: "Fashion", desc: "Charms, bracelets and rings, with Elemental Harbor charms." },
  { id: "sephora", name: "Sephora", font: "Josefin Sans:700", col: "#111111", cat: "Beauty & Sweets", desc: "Makeup, skincare and fragrance." },
  { id: "itsugar", name: "IT’SUGAR", font: "Chewy", col: "#e91e63", cat: "Beauty & Sweets", desc: "Three floors of candy, giant gummies and sweets." }
],
harbor: {
  opened: "2025", where: "Just south of Elemental Lands, right outside the parking lot",
  about: "Elemental Harbor is the resort's CityWalk: a luxury waterfront district built like an old shipping port, with a full-size clipper ship, a working lighthouse, boardwalks and brass-railed docks around a lagoon. It's free to visit, no park ticket needed.",
  show: { name: "Harbor Lights", length: 12, text: "Fountains, lights and music across the lagoon, every 30 minutes after sunset." }
},

/* Entertainment and resort districts (from the Jacksonville resort page) */
districts: [
  { id: "harbor", name: "Elemental Harbor", font: "Josefin Sans:600", opened: "2025", scene: "water",
    tagline: "Dining, shops and nightlife",
    desc: ["Elemental Harbor is the resort's CityWalk: a huge waterfront district of restaurants, bars, gift shops, nightlife and fountain shows, with futuristic architecture inspired by luxury coastal cities. It's free to walk around, no park ticket needed.", "Aventura Harbor Hotel sits directly beside it. Full dining and shop listings are coming soon."] },
  { id: "vallee", name: "Vallée Reserve Elemental Jacksonville", font: "Cormorant SC:700", opened: "2013", scene: "earth", tagline: "Golf and luxury resort",
    desc: ["A golf and luxury resort destination, originally opened in 2013 and rebranded in 2019 with the creation of the Vallée Reserve brand."] },
  { id: "horror", name: "Elemental Horror Nights", font: "Permanent Marker", opened: "Annual", scene: "fire", seasonal: "horror",
    desc: ["An annual after-hours Halloween event held during September and October, with scare zones, specialty food, live entertainment, and no fewer than ten haunted houses each year. It is one of the resort's most popular seasonal offerings and draws visitors from around the world.", "Separate ticket required. Element Fire closes at 5 PM on event nights."] }
],

comingSoon: [
  { park: "lands", area: "earth", name: "Africa", when: "Early 2027", text: "A dry savanna and a lush jungle, a family coaster, a rotating glider coaster and real wildlife." }
]
};
