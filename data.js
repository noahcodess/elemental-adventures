/* Elemental Adventures App — resort data.
   Descriptions are copied from the Elemental Adventures Notion pages.
   font = the Google Font used for that attraction's title ("Family:weight"). */
window.EA_DATA = {
// Population model tuning (fitted so average waits match the old minute-based model): pop.appeal on each ride is how much guests want it; wander is how often they browse instead of lining up
popTune: { wander: 0.48 },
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
  },
  la: {
    id: "la", name: "Elemental L.A. Resort", short: "L.A.", place: "Los Angeles, California", tz: "America/Los_Angeles", weather: "socal", accuKey: "2626754",
    parks: [
      { id: "universe", name: "Elemental Universe", earlyEntry: true,
        areas: [
          { id: "celestial", name: "Celestial City", color: "celestial", noEarlyEntry: true },
          { id: "galaxys-edge", name: "Galaxy’s Edge", color: "galaxy" },
          { id: "hawkins", name: "Hawkins Square", color: "hawkins" },
          { id: "minecraft", name: "Minecraft Universe", color: "minecraft" },
          { id: "eldermore", name: "Eldermore", color: "eldermore" }
        ] }
    ]
  }
},

rides: [
/* ───────────── ELEMENT EARTH ───────────── */
{ id: "cave-dweller", pop: { appeal: 750.65 }, worth: [52, 7], rph: [2100, 1750], name: "Cave Dweller", font: "Michroma", park: "lands", area: "earth", land: "Tundra Forest",
  type: "Launched steel roller coaster", system: "Bolliger & Mabillard launched coaster system",
  kind: "thrill", opened: "Late 2006", img: "images/cave-dweller.jpg", ee: true, outdoor: true, family: false, flagship: true,
  wind: 22, rainMax: 1, minTemp: 45, w5: 35, w8: 55, min: 10, max: 90, eeWd: 20, eeWe: 30, height: "48 in", duration: "3 min", thr: 5, fam: 2,
  desc: [
    "Cave Dweller opened with Elemental Lands in 2006 and remains one of the resort’s most iconic attractions. The science fiction-themed coaster takes guests through a hidden laboratory deep within a forest mountain range, where researchers attempt to retrieve a sample from the mysterious “Cave Dweller” creature.",
    "The coaster features one of the world’s largest drop tracks at approximately 64 feet, nearly double the height of most existing drop track systems. Following the drop sequence, the ride launches into a high-speed layout featuring inversions, rapid turns, and close encounters with the creature throughout the forest.",
    "The attraction has undergone three major renovations since opening."
  ],
  delay: { perWeek: 7, scenarios: [
    { name: "Drop Track Computer Check", est: 20, w: 6, text: "The 64-foot drop track weighs every vehicle and times its descent. The system flagged a reading it didn't like, so engineers are recalibrating the drop sequence before the next train can enter the drop chamber." },
    { name: "Launch Cooling Period", est: 15, w: 2, months: [4,5,6,7,8], text: "The launch motors reached their temperature limit in the summer heat. The system needs about 15 minutes to cool before launches resume." }
  ] } },

{ id: "mountain-ranger-rescue", pop: { appeal: 403.13 }, worth: [85, 10], rph: [1400, 1000], name: "Mountain Ranger Rescue", font: "Saira Stencil One", park: "lands", area: "earth", land: "Tundra Forest",
  type: "Family trackless expedition ride", system: "Trackless magnetic-guided ride system",
  kind: "family", opened: "Early 2023", img: "images/mountain-ranger-rescue.jpg", ee: true, outdoor: true, family: true,
  wind: 50, puddle: 30, w5: 47, w8: 73, min: 25, max: 100, summerMin: 30, eeWd: 30, eeWe: 47, height: "Any height", duration: "6 min", thr: 2, fam: 5,
  desc: [
    "Mountain Ranger Rescue is a family-oriented wilderness expedition attraction located within Tundra Forest. Guests board all-terrain ranger vehicles and travel through dense forest environments, research camps, waterfalls, caves, and creature observation zones connected to the mythology of the Cave Dweller.",
    "The attraction was developed following the success of Wonder Gardens and was designed to balance family capacity within Element Earth. Despite its short ride duration, Mountain Ranger Rescue regularly experiences high wait times due to its popularity with younger guests and even pulls in older guests as well due to its highly immersive outdoor scenery.",
    "The experience combines practical environments, environmental effects, sound design, and trackless ride technology to simulate an unpredictable journey through the forests and mountains of Tundra Forest."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Track Sensor Safety Hold", est: 30, w: 6, text: "Twelve vehicles share the trackless route, spaced by thousands of sensors. One sensor reported a spacing problem, so the ride computer held every vehicle until a mechanic clears it." },
    { name: "Thermal Protection Hold", est: 25, w: 3, months: [2,3,4,5,6,7,8,9], text: "With every vehicle running at once, the drive units build up heat. Thermal sensors triggered a cool-down to protect the system long term." }
  ] } },

{ id: "hagrids", rphBand: {"min": 1840, "lo": 1840, "hi": 1885}, pop: { appeal: 809.11 }, worth: [150, 15], eticket: true, rph: [1900, 1860], name: "Hagrid’s Motorcycle Run", font: "Uncial Antiqua", park: "lands", area: "earth", land: "Europe · Eldermore",
  type: "Story coaster", system: "Multi-launch coaster system",
  kind: "thrill", opened: "Early 2021", ee: true, outdoor: true, family: false, flagship: true,
  wind: 35, minTemp: 40, w5: 70, w8: 112, top: 136, min: 35, max: 165, summerMin: 50, eeWd: 55, eeWe: 70, height: "48 in", duration: "4.5 min", thr: 3.5, fam: 4.5,
  desc: [
    "Located within the Europe section of Element Earth, Hagrid’s Motorcycle Run is widely considered one of the world’s most immersive roller coasters. The attraction takes guests through a hidden magical world connected to the streets of 1940s Paris.",
    "The story follows Hagrid, an eccentric wizard known for experimenting with magical creatures. Throughout the attraction, riders encounter dangerous creatures and environments while racing through forests, ruins, caverns, and magical structures aboard enchanted motorcycles.",
    "The attraction features multiple launches, switch tracks, and a 22-foot drop track, one of the largest in operation worldwide.",
    "Hagrid’s Motorcycle Run was the only ride in Europe until Flyin’ Through Europe opened in December 2026, and it frequently maintains wait times exceeding 150 minutes on busy weekends despite its high hourly capacity."
  ],
  delay: { perWeek: 6, scenarios: [
    { name: "Switch Track Alignment", est: 30, w: 5, text: "With multiple launches, switch tracks and a drop track, every section has to confirm it is locked before a train can move. One switch reported out of position and is being reset." }
  ] } },

{ id: "flyin-europe", theaters: {"n": 3, "perDay": 1.6, "est": [15, 40], "scenarios": [{"name": "Flight seat sync", "text": "Every flight seat has to report ready before the film can start. One row lost sync with the show system and that theater is being reset."}, {"name": "Dome projection check", "text": "One of the dome projectors dropped out of alignment, so that theater is paused until the image lines back up."}, {"name": "Effects check", "text": "The wind, mist and scent effects are being checked after a sensor fault in one theater."}, {"name": "Restraint check", "text": "A rider restraint didn't confirm it was locked, so that theater is paused while the team checks it."}]}, pop: { appeal: 519.48 }, worth: [130, 14], eticket: true, rph: [1800, 1250], rphRamp: {"to": 1700, "from": "2026-12-09", "until": "2027-04-25"}, img: "images/flyin-europe.jpg", imgTitle: true, name: "Flyin’ Through Europe", font: "Cinzel:700", minTemp: 0, park: "lands", area: "earth", land: "Europe · Downtown",
  type: "Flying theater", system: "Motorbike-style flight seats in front of a giant dome screen, in three identical theaters",
  kind: "thrill", opened: "December 9, 2026", openDate: "2026-12-09", ee: true, outdoor: false, family: true, flagship: true, isNew: true,
  w5: 55, w8: 90, min: 30, max: 150, eeWd: 35, eeWe: 50, height: "44 in", duration: "About 5.5 min", thr: 4, fam: 4.5,
  desc: [
    "Flyin’ Through Europe opened in downtown Europe on December 9, 2026. Guests climb onto motorbike-style flight seats in front of a massive dome screen and soar across the continent, from the Alps and the Norwegian fjords to the canals of Venice and the rooftops of Paris.",
    "Three identical theaters run side by side. The flight is about a minute longer than most rides of its kind, which costs a little capacity, but it means more of Europe on every tour. Riders feel everything: the seats breathe, lean and dive while wind, mist and scents sweep through the dome.",
    "It's still finding its rhythm: loading is slower than it will be, so it carries well under its 1,800-an-hour limit for now and should get close by spring break 2027. One theater pausing for a reset is the most common hiccup in the resort right now, but the other two keep running, so the line just moves a little slower. The whole ride almost never goes down."
  ],
  delay: {"perMonth": 0.5, "scenarios": [{"name": "Load System Fault", "est": 30, "w": 3, "text": "The shared load area and queue system that feed all three theaters reported a fault, so every theater is paused until it's cleared."}, {"name": "Power Issue", "est": 40, "w": 1, "text": "A power problem is affecting the whole building. All three theaters are stopped while engineers restore and test it."}]}},

{ id: "presidential-protection", pop: { appeal: 689.56 }, worth: [80, 10], eticket: true, rph: [2400, 2050], name: "Presidential Protection", font: "Playfair Display SC:700", park: "lands", area: "earth", land: "America · Liberty Square",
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

{ id: "rainbow-run", pop: { appeal: 341.25 }, worth: [105, 10], familyMust: true, kids: true, rph: [1200, 1000], name: "Rainbow Run", font: "Chewy", park: "lands", area: "earth", land: "Wonder Gardens",
  type: "Family launch coaster", system: "Outdoor family launch coaster",
  kind: "family", opened: "Early 2021", img: "images/rainbow-run.jpg", ee: true, outdoor: true, family: true,
  wind: 35, rainMax: 2, minTemp: 40, w5: 44, w8: 68, min: 15, max: 80, summerMin: 20, eeWd: 30, eeWe: 52, height: "40 in", duration: "2.5 min", thr: 3, fam: 5,
  desc: [
    "A colorful outdoor family launch coaster featuring winding turns, playful scenery, and high-capacity operations designed for younger riders and families."
  ],
  delay: { perMonth: 1, scenarios: [
    { name: "Restraint Computer Reset", est: 30, w: 1, text: "The restraint verification system flagged an error and stopped the ride. Maintenance has to fully reset the computer before guests can board again." }
  ] } },

{ id: "skyspinner", windNote: "Skyspinner is mostly enclosed and runs in almost any wind, but gusts went over the 60 mph limit for its open sides. It reopens once the wind has stayed under 60 mph for 15 minutes.", freeze: {"below": 32, "hours": 6, "thaw": 2}, pop: { appeal: 246.22 }, worth: [32, 6], kids: true, nightScenic: true, rph: [900, 850], rphBand: { min: 750, lo: 800, hi: 900 }, img: "images/skyspinner-carousel.jpg", name: "Skyspinner Carousel", font: "Sansita Swashed:700", park: "lands", area: "earth", land: "Wonder Gardens",
  type: "Carousel", system: "Large-scale family carousel",
  kind: "family", opened: "Mid 2026", ee: true, outdoor: false, family: true,
  wind: 60, w5: 10, w8: 18, min: 5, max: 45, eeWd: 5, eeWe: 10, height: "Any height", duration: "3 min", thr: 1, fam: 5,
  desc: [
    "Skyspinner Carousel is a large-scale family carousel located at the center of Wonder Gardens. It spins inside a big round glass pavilion with every pane tinted a different color. Around it are rings of hydrangeas and roses, palms, oversized landscaping features, and vibrant lighting packages that blend seamlessly with the whimsical atmosphere of the land.",
    "Guests board a variety of brightly colored mythical creatures, including fantasy birds, dragons, sea creatures, and other imaginative animals inspired by the themes of Wonder Gardens. Throughout the ride, animated lighting effects, music, and kinetic garden elements create a constantly moving environment filled with color and energy.",
    "Although the attraction does not feature a major storyline, Skyspinner Carousel was designed to serve as a visual centerpiece for Wonder Gardens and quickly became one of the most photographed locations within Element Earth. Its massive size, high capacity, and elaborate decorative details help make it one of the largest carousel attractions ever constructed by Elemental Adventures.",
    "Since opening in 2026, the attraction has been praised for its atmosphere and visual design, particularly during nighttime operations when the surrounding gardens and carousel illuminate with thousands of colorful lights."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Routine Inspection", est: 15, w: 1, text: "A quick inspection of the platform and ride figures." }
  ] } },

/* ───────────── ELEMENT WATER ───────────── */
{ id: "blackwater-expedition", minTemp: 45, pop: { appeal: 307.20 }, worth: [70, 10], sunsetRush: true, rph: [1900, 1650], img: "images/blackwater-expedition.jpg", name: "Blackwater Expedition", font: "Pirata One", park: "lands", area: "water", land: "Blackwater Bay",
  type: "Story-based water dark ride", system: "Guided water boat ride system",
  kind: "family", opened: "Early 2024", ee: false, outdoor: true, water: true, wet: "mild", family: true,
  wind: 40, ltHold: 45, ltLead: 15, w5: 9, w8: 19, min: 5, max: 45, height: "Any height", duration: "8 min", thr: 2, fam: 5,
  desc: [
    "Blackwater Expedition is a pirate-themed boat ride located within Blackwater Bay. It moves slowly for the most part, with two brief drops into the lagoon. The attraction takes guests through cursed ports, hidden caverns, pirate villages, storm environments, and large-scale practical sets connected to the mythology of the bay.",
    "The experience focuses heavily on environmental storytelling, practical scenery, atmospheric lighting, sound design, and large animatronic pirate sequences rather than thrill elements. The attraction acts as the emotional centerpiece of Blackwater Bay and is considered one of the resort’s most visually detailed family attractions.",
    "Large portions of the ride travel outdoors through highly landscaped waterways before transitioning into enclosed show scenes hidden within the rockwork and pirate structures surrounding the bay."
  ],
  delay: { perWeek: 1, scenarios: [
    { name: "Underwater Mechanism Check", est: 30, w: 1, text: "Part of the boat guidance system sits underwater, so even small checks take a while." }
  ] } },

{ id: "copper-climb", pop: { appeal: 523.81 }, worth: [110, 12], eticket: true, rph: [1300, 1050], name: "Copper Climb", font: "Big Shoulders Stencil Display:800", park: "lands", area: "water", land: "Copper Harbor",
  type: "Multi-launch steel roller coaster", system: "Intamin multi-launch coaster system",
  kind: "thrill", opened: "Early 2024", ee: true, outdoor: true, family: false, flagship: true,
  wind: 25, rainMax: 1, minTemp: 45, w5: 60, w8: 90, min: 30, max: 140, summerMin: 35, eeWd: 40, eeWe: 60, height: "52 in", duration: "3.5 min", thr: 5, fam: 2,
  desc: [
    "Copper Climb is a large-scale launch coaster located within the industrial waterfront district of Copper Harbor and is widely considered the flagship attraction of Element Water. The coaster is themed to a massive experimental energy facility built along the harbor shoreline.",
    "The attraction begins inside a towering industrial factory structure before launching riders through tight rock formations, elevated harbor track, near-water maneuvers, and multiple high-speed launch sequences. One of the ride’s signature elements is a large vertical elevator track system that transports riders upward before transitioning directly into a launch segment.",
    "Copper Climb is frequently praised for its pacing, nighttime lighting package, and highly immersive industrial theming. Many guests and enthusiasts consider it the best attraction at the entire Elemental Jacksonville Resort."
  ],
  delay: { perWeek: 5, scenarios: [
    { name: "Launch System Check", est: 22, w: 1, text: "One of the high-speed launches reported a fault and is being checked before trains run again." }
  ] } },

{ id: "age-of-industry", pop: { appeal: 534.89 }, worth: [45, 7], rph: [2000, 1850], name: "Age of Industry: A Ride Through Time", font: "Limelight", park: "lands", area: "water", land: "Copper Harbor",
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

{ id: "hydro-protocol", pop: { appeal: 956.53 }, worth: [110, 12], eticket: true, rph: [2250, 2050], name: "Hydro Protocol: Mission Recovery", font: "Orbitron:700", park: "lands", area: "water", land: "Abyssal Point",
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

{ id: "desert-runoff", pop: { appeal: 419.22 }, worth: [60, 8], rph: [1700, 1500], img: "images/desert-runoff.jpg", name: "Desert Runoff", font: "Smokum", park: "lands", area: "water", land: "Tempest Ridge",
  type: "Mine train coaster", system: "Powered mine-train coaster system",
  kind: "family", opened: "Early 2024", ee: false, outdoor: true, family: true,
  wind: 42, minTemp: 40, w5: 25, w8: 38, min: 10, max: 60, height: "40 in", duration: "4 min", thr: 3, fam: 5,
  desc: [
    "Desert Runoff is a large-scale mine-train attraction located within the dry canyon environments of Tempest Ridge. The family-oriented coaster transports guests through desert rock formations, abandoned mining camps, canyon tunnels, weather stations, and elevated cliffside environments connected to the discovery of mysterious glowing stones hidden beneath the desert.",
    "According to the attraction’s storyline, the mining company operating in Tempest Ridge recently discovered unusual “magic stones” deep within the canyon mines. Scientists believe the stones may contain a powerful energy source, though many of the local cowboys remain skeptical and confused by the research efforts.",
    "Guests are recruited as temporary transport workers after the mine’s regular crews become overwhelmed and overworked. Riders board experimental mining trains tasked with delivering collected stones from the deepest sections of the canyon back to the surface research facility.",
    "The attraction was designed to act as a family-friendly adventure coaster within Element Water and is especially praised for its environmental storytelling, practical canyon scenery, and atmospheric nighttime lighting package."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Track Inspection", est: 15, w: 1, text: "A quick track walk is underway." }
  ] } },

{ id: "tempest-rapids", pop: { appeal: 507.19 }, worth: [60, 8], rph: [2000, 1850], name: "Tempest River Rapids", font: "Bungee", park: "lands", area: "water", land: "Tempest Ridge",
  type: "River rapids attraction", system: "River rapids ride system",
  kind: "family", opened: "Early 2024", img: "images/tempest-rapids.jpg", ee: true, outdoor: true, water: true, wet: true, family: false, seasonal: "water",
  wind: 40, minTemp: 50, ltHold: 45, ltLead: 15, w5: 33, w8: 50, min: 5, max: 70, eeWd: 10, eeWe: 15, eeSummer: 10, height: "42 in", duration: "6 min", thr: 3.5, fam: 4,
  desc: [
    "Tempest River Rapids is a large-scale raft ride attraction themed to dangerous floodwaters moving through unstable desert canyons. Guests board circular expedition rafts and travel through rushing rapids, collapsing structures, canyon waterfalls, and storm environments. Most of the ride is indoors, inside the canyon, with a few outdoor stretches.",
    "Tempest River Rapids is considered one of the most physically intense water rides at the resort and is known for soaking riders during peak operating conditions."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Raft or Pump System", est: 30, w: 1, text: "A pump or raft conveyor needs attention before the river can run again." }
  ] } },

/* ───────────── ELEMENT FIRE ───────────── */
{ id: "ember-grand", pop: { appeal: 728.93 }, worth: [140, 14], eticket: true, rph: [1700, 1450], name: "Ember Grand Hotel: Fall of the Forgotten", font: "Cinzel Decorative:700", park: "lands", area: "fire", land: "Ashfall City",
  type: "Drop tower / dark ride hybrid", system: "Elevator dark ride system with integrated Scoop Ride technology",
  kind: "thrill", opened: "Late 2024", ee: false, outdoor: false, family: false, flagship: true, nightDrop: true, windNote: "The hotel’s open-window drop is sealed with sliding storm glass during lightning, but the ride stops in very high winds to protect the glass.",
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

{ id: "vault-recovery", pop: { appeal: 656.57 }, worth: [80, 10], rph: [1850, 1650], name: "Operation Vault Recovery", font: "Black Ops One", park: "lands", area: "fire", land: "Ashfall City",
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

{ id: "project-phoenix", pop: { appeal: 384.67 }, worth: [65, 9], rph: [1800, 1450], name: "The Adventures of Project Phoenix", font: "Righteous", park: "lands", area: "fire", land: "Ashfall City",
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

{ id: "spin-test-x", pop: { appeal: 312.81 }, worth: [60, 8], rph: [1300, 1050], name: "Spin Test X", font: "Audiowide", park: "lands", area: "fire", land: "Ignition Labs",
  type: "Launched spinning roller coaster", system: "Free-spinning launch coaster system",
  kind: "thrill", opened: "Late 2024", ee: false, outdoor: true, family: false,
  wind: 30, rainMax: 1, minTemp: 40, w5: 45, w8: 60, min: 20, max: 90, height: "48 in", duration: "2.5 min", thr: 4, fam: 3.5,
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
{ id: "chronicle-of-elements", pop: { appeal: 20 }, worth: [42, 7], rph: [1800, 1500], name: "Chronicle of Elements", font: "Marcellus SC", park: "beta", area: "campus", land: "Archives Sphere",
  type: "Rotating dark ride", system: "Motion-base rotating dark ride system",
  kind: "family", opened: "Early 2012", ee: false, outdoor: false, family: true,
  w5: 20, w8: 35, min: 5, max: 50, height: "Any height", duration: "9 min", thr: 1, fam: 4,
  desc: [
    "Located inside the Archives Sphere, Chronicle of Elements is a slow-moving historical dark ride focused on the origins and development of Elemental Adventures. The attraction transports guests through large-scale environments depicting the company’s earliest years, including its abandoned original park concepts, early ride prototypes, manufacturing operations, and the eventual creation of Elemental Lands.",
    "The attraction originally began development in 1998 as part of the company’s cancelled first theme park project. Much of the ride’s original infrastructure, layout, and queue environment still remain in operation today, including several ancient temple-inspired sections designed during the attraction’s earliest development phase.",
    "Guests board rotating ride vehicles that travel through a mixture of practical sets, projection environments, historical recreations, and large-scale industrial scenes. While the attraction received multiple upgrades following the opening of Elemental BETA in 2012, the ride is often regarded as technologically outdated compared to newer Elemental attractions.",
    "Despite remaining one of Elemental BETA’s most historically significant attractions, Chronicle of Elements has been the subject of persistent closure rumors since 2020. Much of the speculation stems from the attraction’s aging infrastructure, inconsistent maintenance quality, and increasingly outdated presentation systems compared to newer Elemental attractions. Guests have frequently criticized unreliable effects, aging animatronics, lighting inconsistencies, and operational issues that have become more noticeable in recent years.",
    "More people have been making time for it lately, partly out of curiosity and partly in case it really does close, so its line is a little longer than it used to be. The increasingly high maintenance costs associated with the aging rotating ride system have further fueled speculation that Elemental Adventures may eventually replace or fully modernize the experience. As of 2026, however, the company has made no official announcements regarding the attraction’s future, and Chronicle of Elements continues operating daily as one of the park’s original legacy experiences."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Aging Effects Reset", est: 25, w: 1, text: "Several older effects need a manual reset." }
  ] } },

{ id: "thunder-mesa", pop: { appeal: 25.32 }, worth: [75, 10], rph: [2050, 1800], name: "Thunder Mesa Rally", font: "Holtwood One SC", park: "beta", area: "radiator", land: "Radiator Valley",
  type: "Family thrill mountain coaster", system: "Steel mountain coaster with a reversing track switch",
  kind: "thrill", opened: "Early 2012", ee: false, outdoor: true, family: true,
  wind: 42, minTemp: 40, w5: 35, w8: 60, min: 10, max: 90, height: "44 in", duration: "3 min", thr: 3.5, fam: 3.5,
  desc: [
    "Thunder Mesa Rally is a large-scale mountain coaster located deep within the canyon environments of Radiator Valley. Guests board rugged mining transport trains and climb into the unstable cliffs of Thunder Mesa, home to an abandoned excavation site that the old mining crews left in a hurry.",
    "Trains climb a long lift hill up the face of the mesa before racing along cliffside track and through canyon tunnels. Near the summit the train stops short at a torn-up section of track, then plunges backward into the dark heart of the mountain. After a sudden stop, riders head forward again and drop 80 feet down the mesa at nearly 50 mph before winding back through the canyon to the station.",
    "Thunder Mesa Rally opened with the park in 2012 and runs on newer safety and control systems than most coasters of its age. Its theming is now considered visually dated next to newer Elemental coasters, but it remains one of BETA's most popular rides with families and longtime guests, and is frequently praised for its backward plunge and nighttime atmosphere."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Launch Reset", est: 20, w: 1, text: "The launch system is being reset." }
  ] } },

{ id: "radiator-racers", pop: { appeal: 18.75 }, worth: [130, 14], rph: [1500, 1200], name: "Radiator Racers", font: "Racing Sans One", park: "beta", area: "radiator", land: "Radiator Valley",
  type: "High-speed scenic racing dark ride", system: "Slot-guided racing ride system",
  kind: "thrill", opened: "Late 2015", ee: false, outdoor: true, family: true, flagship: true,
  wind: 32, rainMax: 1, rainClear: 30, w5: 60, w8: 95, min: 25, max: 130, height: "40 in", duration: "4.5 min", thr: 3.5, fam: 4.5,
  desc: [
    "Radiator Racers is a large-scale dark ride attraction combining scenic storytelling sequences with high-speed outdoor racing elements. Guests board six-seat stylized canyon racing cars before traveling through desert highways, neon-lit town environments, rock caverns, and detailed canyon scenery.",
    "Radiator Racers was also used internally by Elemental Adventures as a large-scale technology test for future attraction systems. The attraction’s ride vehicles operate using a hidden track guidance system concealed beneath a fake roadway surface, allowing the experience to simulate free-moving vehicle motion while still maintaining precise ride control and safety systems.",
    "The company considered the technology a major success following the attraction’s opening in 2015. Since then, Elemental Adventures has continued refining the ride system for future projects and has licensed variations of the technology to select clients, including several attractions at Elemental Universe in Los Angeles.",
    "Following the indoor dark ride portion, vehicles accelerate into a side-by-side outdoor race sequence reaching speeds of approximately 40 mph through the cliffs of Radiator Valley.",
    "Because each car only seats six, the ride leans on a long chain of block zones that lets many cars run the course at once. Even so, capacity struggles to keep up with demand.",
    "The attraction is widely considered one of the best rides in Elemental BETA and consistently maintains some of the park’s highest wait times. Guests frequently praise the attraction’s large-scale rockwork, smooth ride system, and immersive desert environments."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Race Sync Fault", est: 20, w: 1, text: "The two racing cars have to launch in perfect sync. A timing fault is being cleared." }
  ] } },

{ id: "elphaba-glinda-flight", pop: { appeal: 18.97 }, worth: [100, 11], rph: [1700, 1500], name: "Elphaba & Glinda’s Flight", font: "Berkshire Swash", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Track-based robotic-arm dark ride", system: "Banking-track robotic arm system",
  kind: "family", opened: "May 18, 2025", ee: false, outdoor: false, family: true,
  w5: 45, w8: 70, min: 15, max: 100, height: "40 in", duration: "4 min", thr: 2.5, fam: 5,
  desc: [
    "Located inside the iconic Wicked Tower, Elphaba & Glinda’s Flight is a large-scale dark ride that follows Elphaba and Glinda’s journey through the castle and surrounding lands of Oz. Guests travel through towering chambers, magical laboratories, castle courtyards, clock towers, and hidden passageways while encountering characters and creatures from throughout the Wicked storyline.",
    "Each four-seat robotic arm rides on a flexible track that can bank and twist, so instead of flying past the castle, riders swerve through it, dodging physical scenery and passing inches from sets and animatronics. It uses the same banking-track technology as The Astrarium of Queen Elyria at Elemental Universe, but the arm here is far more flexible and sells the effect much better.",
    "The ride was built for immersion, not raw capacity, since Emerald City Railway carries most of the land's crowds. Arms are spaced out so each one gets its scenes to itself, and the ride runs close to its limit of about 1,700 riders an hour, usually around 1,500.",
    "Guests widely call it one of the most immersive rides at the resort. The main complaint is length: at about four minutes it runs twice as long as the Astrarium, but most riders still wish it were longer."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Robotic Arm Check", est: 20, w: 1, text: "A robotic arm is being checked." }
  ] } },

{ id: "defying-gravity", pop: { appeal: 19.29 }, worth: [150, 15], rph: [1300, 1050], name: "Defying Gravity: Spellbound", font: "Federant", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Launch coaster / dark ride hybrid", system: "Multi-launch rotating coaster system",
  kind: "thrill", opened: "May 18, 2025", ee: false, outdoor: true, family: false, flagship: true,
  wind: 27, rainMax: 1, minTemp: 45, w5: 75, w8: 120, min: 35, max: 160, height: "48 in", duration: "4 min", thr: 4.5, fam: 3,
  desc: [
    "Defying Gravity: Spellbound is a hybrid dark ride and launched roller coaster attraction located within Wicked's Emerald City. Unlike most dark ride attractions that utilize large multi-row ride vehicles, Defying Gravity: Spellbound uses sleek coaster-style vehicles that appear similar to those found on a traditional launched coaster. Every car in the train has its own motor and motion base, so each one moves through the dark ride scenes as its own small ride vehicle, rotating and pitching riders, before the cars lock together in record time for the launch. Elemental Adventures developed the technology over several years as part of one of the company's largest research and development projects to date. Elemental BETA was chosen as its debut as part of the park's long standing role as a testing ground for experimental attractions.",
    "Guests begin their journey inside the Wizard's dungeons, boarding continuously moving ride vehicles that rotate and pitch through a series of dark ride scenes. After escaping the castle's underground corridors, riders enter a massive tower chamber where a highly advanced Elphaba animatronic defeats approaching guards and sends guests soaring out of the castle with a 55 mph vertical launch.",
    "The attraction continues through a series of aerial maneuvers around Wicked's Emerald City before slowing within a mysterious red mist. Here, riders witness a confrontation between Glinda and a pursuing villain using large moving animatronics mounted on hidden track systems. Following the battle, Glinda shatters a magical barrier, triggering a final 40 mph rolling launch through the rooftops and towers of the city before returning to the station.",
    "That same system makes it the least reliable ride Elemental has ever run. The motors sit inches below riders’ legs, so any sensor fault stops everything until it clears. It goes down about twice a day on average, usually for just a few minutes, and a day with no stops at all is rare. It is better than it was when it opened in May 2025, and Elemental is still easing the system in."
  ],
  glitch: { perDay: 2, est: [4, 12], scenarios: [
    { name: "Motor Fault Reset", text: "One of the cars’ motors reported a fault. These usually clear in a few minutes." },
    { name: "Lock-In Sensor", text: "A car didn’t confirm its lock before the launch. Crews are clearing it." },
    { name: "Motion Base Check", text: "A car’s motion base is being reset. This is a quick stop." } ] },
  delay: { perWeek: 4, scenarios: [
    { name: "Vehicle Lock Check", est: 25, w: 1, text: "The rotating vehicles must lock in place before each launch. A lock sensor is being checked." }
  ] } },

{ id: "emerald-railway", pop: { appeal: 44.05 }, worth: [35, 6], rph: [4000, 3500], name: "Emerald City Railway", font: "Poiret One", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Scenic railway", system: "Dual-station guided train system",
  kind: "family", opened: "May 18, 2025", ee: false, outdoor: true, family: true,
  wind: 45, w5: 10, w8: 20, min: 5, max: 30, height: "Any height", duration: "9 min", thr: 1, fam: 5,
  desc: [
    "Emerald City Railway is a scenic train ride through Wicked's Emerald City. Guests enter a huge, ornate dual station built like a grand Emerald City rail terminal, get assigned a train, and take a seat in mostly open-air carriages.",
    "The trip starts inside, rolling through a series of large indoor show sets with practical effects, animated figures, and scenes from the Wicked universe, then heads outside for a loop around the gardens, marketplaces, and castle grounds of the land. It isn't transportation: the train returns to the station it left. The carriages have no air conditioning, so it can be a warm ride in summer.",
    "Nearly everyone who visits the land rides it, but with two stations and trains loading constantly it carries more people an hour than anything else in BETA, so the line rarely gets long."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Track Check", est: 15, w: 1, text: "A routine track check." }
  ] } },

{ id: "bubble-flight", pop: { appeal: 9.89 }, worth: [35, 6], rph: [1300, 1100], name: "Glinda’s Bubble Flight", font: "Pacifico", park: "beta", area: "emerald", land: "Wicked’s Emerald City",
  type: "Elevated family spinner", system: "Elevated rotating ride system",
  kind: "family", opened: "May 18, 2025", ee: false, outdoor: true, family: true,
  wind: 25, rainMax: 1, w5: 15, w8: 30, min: 5, max: 40, height: "Any height", duration: "1.5 min", thr: 1, fam: 5,
  desc: [
    "Glinda's Bubble Flight is a family attraction themed to Glinda's iconic magical bubbles. Guests board colorful bubble vehicles and soar above the gardens of Emerald City while controlling their own ride height throughout the experience.",
    "Two identical spinners run side by side on a raised platform, but each one only holds a small number of bubbles, so the line moves slower than it looks. Decorative fountains, music, lighting effects, and themed landscaping surround the attraction, creating a whimsical atmosphere inspired by Glinda's arrival in Oz.",
    "Although primarily designed for younger guests and families, Glinda's Bubble Flight remains a popular attraction due to its location, visuals, and views of Wicked Tower."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Routine Inspection", est: 15, w: 1, text: "A quick inspection." }
  ] } },

{ id: "puppet-parade", pop: { appeal: 17.53 }, worth: [80, 10], rph: [1600, 1450], name: "Puppet Parade River Run", font: "Luckiest Guy", park: "beta", area: "puppets", land: "Puppet’s Paradise",
  type: "Indoor/outdoor musical flume ride", system: "Advanced audio-animatronic log flume system",
  kind: "family", opened: "Mid 2020", ee: false, outdoor: true, water: true, family: true, seasonal: "water",
  wind: 40, minTemp: 45, w5: 40, w8: 75, min: 5, max: 100, height: "40 in", duration: "11 min", thr: 3, fam: 5,
  desc: [
    "Puppet Parade River Run is a family water attraction located within Puppets Paradise, one of Elemental BETA’s fictional districts. The attraction follows a group of energetic puppets as they prepare for the annual “Parade of Smiles,” a massive celebration held deep within the hidden valleys of Puppet’s Paradise.",
    "The experience begins with guests entering a lively puppet workshop where the puppets introduce visitors to a newly created shrinking device built to allow humans to experience the world from a puppet’s perspective. Shortly after departure, riders unexpectedly descend a steep 25-foot drop that launches the boats directly into the experimental machine. Guests then emerge “smaller than a puppet,” suddenly surrounded by massive scenery, oversized furniture, giant lanterns, towering puppet homes, and enormous animatronic figures that now appear far larger than life.",
    "As riders journey deeper into the district, they travel through multiple regions of Puppet’s Paradise, including musical market streets, celebration gardens, and performance halls filled with highly expressive animatronics. Throughout the attraction, the puppets repeatedly warn riders about the dangers of the experimental “grower machine,” explaining that returning guests to normal size has never been fully tested. The finale takes place during the massive Parade of Smiles celebration, where hundreds of lights, moving props, music systems, and animated puppets surround riders before they are launched down a towering 50-foot final drop. During the descent, the machine successfully restores guests to normal size just moments before the boats splash down into the center of Puppets Paradise.",
    "Despite being considered one of Elemental BETA’s more family-oriented attractions, Puppet Parade River Run remains one of the park’s most popular experiences due to its large-scale practical sets, emotional soundtrack, ambitious animatronics, and unexpectedly elaborate storyline."
  ],
  delay: { perWeek: 2, scenarios: [
    { name: "Flume Pump Check", est: 25, w: 1, text: "A flume pump is being checked." }
  ] } },

{ id: "skykite-flyers", pop: { appeal: 12.66 }, worth: [70, 9], rph: [1300, 1150], name: "SkyKite Flyers", font: "Fredoka:700", park: "beta", area: "puppets", land: "Puppet’s Paradise",
  type: "Suspended family dark ride", system: "Overhead suspended rail with lifting kite vehicles",
  kind: "family", opened: "Mid 2020", ee: false, outdoor: false, family: true,
  w5: 25, w8: 40, min: 10, max: 55, height: "36 in", duration: "3 min", thr: 2, fam: 5,
  desc: [
    "SkyKite Flyers is a family dark ride located within Puppet’s Paradise. Guests board small flying kites hung beneath an overhead track and fly through a world built entirely by the land’s puppet residents.",
    "The sets are built at puppet scale, so instead of soaring high above everything, riders weave close past oversized toy workshops, lantern fields, spinning windmills, fabric canopies, and festival streets, narrowly missing props along the way. Each kite can rise and dip on its own as it flies, adding to the feeling of being airborne.",
    "It isn't a big-budget ride, but guests find it charming. The kites only seat a few riders each, which keeps capacity low, but crews dispatch them quickly, so the line moves better than you'd expect."
  ],
  delay: { perMonth: 3, scenarios: [
    { name: "Rail Check", est: 15, w: 1, text: "A quick rail check." }
  ] } },

{ id: "blueprints", pop: { appeal: 41.39 }, worth: [60, 8], rph: [3600, 3200], name: "Blueprints: The Elemental Campus Experience", font: "Architects Daughter", park: "beta", area: "campus", land: "Elemental Campus",
  type: "Studio tour", system: "Tour trams with a central routing and show-timing computer",
  kind: "family", opened: "Early 2012", reopened: "Late 2024", ee: false, outdoor: true, family: true,
  wind: 45, w5: 20, w8: 35, min: 5, max: 50, height: "Any height", duration: "45 min", thr: 1, fam: 4.5,
  reride: true,
  desc: [
    "Originally opening alongside Elemental BETA in 2012 as a simple campus bus tour, the attraction allowed guests to travel directly through the streets of Elemental Campus, the company’s headquarters and creative center. While initially popular, increasing construction activity, growing campus operations, and privacy concerns gradually reduced operating schedules throughout the late 2010s before the attraction officially closed in 2018.",
    "Following several years of redesigns, construction delays caused by COVID-19, and extensive planning to minimize disruptions to campus operations, the attraction officially reopened in late 2024 as Blueprints: The Elemental Campus Experience, a significantly expanded and more immersive version of the original tour.",
    "Elemental Campus is a district of brick buildings in classic American architecture where everyone at Elemental Adventures works, and where some employees live. Guests board open-air tour trams that drive the campus’s real streets, past offices, workshops, design studios, and testing facilities, so seeing a tram roll by is part of a normal workday there. A few areas stay off-limits.",
    "Along the way, trams pull into large show buildings for staged scenes, from full-scale disasters to effects and ride demos, that explore how Elemental Adventures creates its attractions. Several indoor sequences feature animatronics, special effects, prototype ride systems, and behind-the-scenes recreations of the creative process used to develop future projects.",
    "One of the attraction’s most celebrated scenes features the first-ever Adrian Vallée animatronic, which guides guests through the early stages of attraction development while demonstrating how concepts evolve from simple sketches into fully realized experiences. Additional scenes showcase animatronic testing, ride programming, special effects development, and attraction engineering.",
    "What sets it apart is the routing. A central computer tells each driver where to go and times every tram so it reaches each show building right as the tram ahead finishes. If a scene is running long, the system quietly sends the next tram around one more block. That lets Blueprints send out trams far more often than a normal studio tour, giving it a very high hourly capacity, and the line rarely gets long even though demand is very high. Plenty of guests ride it twice.",
    "Each tram has a driver at the wheel and narration synchronized with the route. As of 2026, guests can receive one of seven different tour hosts, each delivering the same tour with their own unique personality and style. A limited-time holiday version featuring a Santa narrator operated during Winter 2025 before being retired in early 2026.",
    "At Elemental Nexus 2026, the company announced plans to convert the attraction into one of the world’s first fully autonomous theme park transportation experiences. Using advanced sensor technology, roadway guidance systems, vehicle-to-vehicle communication, and AI-assisted synchronization software, the upgraded vehicles will be capable of operating without drivers while maintaining extremely smooth ride quality and precise timing throughout show scenes. Testing began in 2026, and Elemental has not announced when driverless trams will carry guests.",
    "Since reopening, Blueprints: The Elemental Campus Experience has become one of Elemental BETA’s most unique attractions. While not a thrill ride, guests frequently praise its behind-the-scenes access, immersive storytelling, technological innovation, and rare opportunity to experience the creative heart of Elemental Adventures itself."
  ],
  delay: { perMonth: 2, scenarios: [
    { name: "Vehicle Sync Check", est: 15, w: 1, text: "The tour vehicles are being resynced with the show scenes." }
  ] } },

{ id: "tron-lightcycle", pop: { appeal: 28.36 }, worth: [110, 12], rph: [1680, 1500], name: "TRON: Light Cycle Run", font: "Tektur:700", park: "beta", area: "grid", land: "Tron’s Grid District",
  type: "High-speed launched roller coaster", system: "Dual-launch steel coaster system",
  kind: "thrill", opened: "Early 2019", ee: false, outdoor: true, family: false, flagship: true,
  wind: 35, rainMax: 2, minTemp: 45, w5: 55, w8: 90, min: 25, max: 120, height: "48 in", duration: "2 min", thr: 4.5, fam: 2.5,
  desc: [
    "TRON: Light Cycle Run is a high-speed roller coaster attraction located within the futuristic Grid District section of Elemental BETA. Based on the TRON film franchise, the attraction places guests inside a digital racing simulation where riders compete aboard futuristic light cycles through the computerized world of the Grid.",
    "Guests board individual light cycle vehicles in a forward-leaning motorcycle riding position before launching into a high-speed outdoor race sequence illuminated by synchronized lighting effects and digital scenery. After the opening outdoor race, the layout dives back into the show building for a long indoor section and a second high-speed launch. Extra block zones keep trains moving, so the longer ride doesn't cost capacity.",
    "The attraction is regarded as one of the resort’s fastest and most technologically advanced roller coasters and is frequently praised for its smooth launches, immersive lighting systems, and futuristic atmosphere. Despite the relatively small size of the surrounding Grid District, the coaster dominates nearly the entire land and serves as one of Elemental BETA’s signature attractions."
  ],
  delay: { perWeek: 3, scenarios: [
    { name: "Launch System Check", est: 20, w: 1, text: "One of the launches reported a fault." }
  ] } },

{ id: "tron-server-breach", pop: { appeal: 35.09 }, worth: [130, 14], rph: [1800, 1600], name: "TRON: Server Breach", font: "Share Tech Mono", park: "beta", area: "grid", land: "Tron’s Grid District",
  type: "Interactive trackless dark ride", system: "Trackless interactive shooting ride system",
  kind: "thrill", opened: "Early 2019", ee: false, outdoor: false, family: true,
  w5: 60, w8: 95, min: 25, max: 150, height: "40 in", duration: "About 18 min with pre-show", thr: 2.5, fam: 4,
  desc: [
    "TRON: Server Breach is an interactive dark ride attraction located within Grid District. The experience combines competitive gameplay elements, projection environments, practical sets, and trackless ride technology as guests race through a corrupted digital tournament controlled by rogue AI systems.",
    "Guests board real, futuristic four-passenger Light-Runners (seating two in the front and two in the back to prevent target screen confusion). Dispatched in groups of four, these allied vehicles work together as a team, continuously swerving in and out of each other's paths. As they navigate practical sets of glitched servers in real life, riders use their onboard targeting devices to shoot corrupted code, battle rogue AI programs, and fire upon physical animatronic enemies to restore the network.",
    "The full experience runs about 18 minutes, from the briefing where a rogue program takes over the tournament, through the boarding scene, to the battle itself. Teams of four vehicles leave every few seconds, slightly faster than most trackless rides of its size, so it carries about 1,600 guests an hour.",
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
    type: "Indoor circus production", length: 40, seats: 4500, draw: .07, doors: 15, opened: "2021", first: 10, gap: 50, counts: [7, 8, 9, 10, 11],
    delayP: .015, darkP: .006,
    delays: ["Rigging safety check before the aerial act", "Rotating stage reset"],
    dark: "Rigging inspection day",
    desc: [
      "Le Cirque Fantastique is a large scale indoor circus production in the Paris district featuring aerial stunts, acrobatics, rotating stage effects, and live orchestral music. The 40-minute show is considered one of the resort’s top entertainment offerings and is frequently compared to Icebound by guests debating the park’s best live production.",
      "Due to the theater’s massive capacity, the show rarely experiences major wait issues despite its popularity. Different performers rotate through the company, so the acts change from show to show."
    ] },
  { id: "icebound", img: "images/icebound.jpg", imgTitle: true, name: "Icebound", font: "Yellowtail", park: "lands", area: "earth", land: "America · Great North",
    type: "Theatrical ice skating show", length: 60, seats: 6500, draw: .12, doors: 30, opened: "2017", first: 11, gap: 80, counts: [4, 5, 5, 6, 6],
    delayP: .045, darkP: .012,
    delays: ["Ice resurfacing is running long", "Rink cooling check", "Projection mapping reset"],
    dark: "Rink maintenance day",
    desc: [
      "Icebound is a large-scale theatrical ice skating show centered around a hockey storyline, performed in the Canada-inspired Great North district. The production combines live skating performances, projection mapping, practical effects, and theatrical storytelling. It is considered one of the resort’s highest-rated entertainment offerings.",
      "Icebound is performed inside the Great North Arena, an indoor ice arena roughly 60 to 70 percent the size of a professional hockey arena. Forced perspective makes it feel close to full size, but it seats far fewer guests than a 20,000-seat hockey venue because it has only a lower bowl, no upper level, and just a few concession stands. The exterior is themed to colorful Canadian wooden architecture, and the interior blends that same style with a real arena feel.",
      "The roughly 60-minute show follows intense hockey games and the relationships between rival coaches. Its signature effect is the hockey boards, which roll down like windows all the way around the rink whenever the story moves away from the game. Because of the arena’s size, doors open 30 minutes before each performance instead of the usual 15."
    ] },
  { id: "elements-unite", nightly: true, name: "Elements Unite", font: "Playfair Display SC:700", park: "lands", area: "earth", land: "Earth · Water · Fire",
    type: "Nighttime spectacular in three places at once", length: 15, seats: 50000, draw: .5, doors: 45, opened: "Late 2024", first: 18, gap: 60, counts: [1, 1, 1, 1, 1],
    delayP: .02, darkP: 0, delays: ["Wind check on the launch barges"], dark: "",
    zones: [
      { id: "earth", name: "Lights Over America", font: "Playfair Display SC:700", where: "The White House · Liberty Square", opened: "2017", seats: 24000, draw: "Most popular",
        text: "Fireworks over the White House, lights and projections across its front, and its fountains dancing to a score of American music.",
        spots: ["The fountain lawn right in front of the White House", "Liberty Square, a little closer to the building", "The Capitol steps, raised and off to the side"] },
      { id: "water", name: "Tidelight", font: "Pirata One", where: "The Big Lagoon · Element Water", opened: "Late 2024", seats: 16000, draw: "Second most popular",
        text: "More than fifty fountains rise out of the dark water, with a tall one in the middle, two rings around it, a line running down the river and a half circle around the Pressure Point theater, while fireworks burst low overhead. The whole lagoon is the stage.",
        spots: ["The Blackwater Bay docks", "The raft river plaza in Tempest Ridge", "The Copper Harbor waterfront", "The bridges across the lagoon"] },
      { id: "fire", name: "Ashfall Ablaze", font: "Bungee", where: "Ashfall City · Element Fire", opened: "Late 2024", seats: 10000, draw: "Least crowded, most underrated",
        text: "Flames race down the streets and across the rooftops of Ashfall City, with a light show on the Ember Grand Hotel and fireworks overhead.",
        spots: ["The plaza under the Ember Grand Hotel", "Anywhere along the city's main streets", "The Ignition Labs overlook"] }
    ],
    desc: [
      "Every night at closing time, and never later than 10 PM even when the park is open past that, three shows start at the exact same second: Lights Over America at the White House, Tidelight on the Big Lagoon and Ashfall Ablaze in Ashfall City. They've run together since late 2024, once all three elements were open.",
      "Each one has its own music and effects, but they share the same sky: from any of the three you can see the other two's fireworks going up in the distance. Every zone has plenty of good spots, so wherever you end up you'll see the show.",
      "About 30 to 50 minutes before the show, people leave the lines to grab a spot, so rides get quieter. The show is canceled for lightning, heavy rain or strong wind at showtime, called about 30 minutes before."
    ] },
  { id: "firestarters", img: "images/firestarters.jpg", name: "Firestarters", font: "Bungee", park: "lands", area: "fire", land: "Ashfall City",
    type: "Live fire talent show", length: 30, seats: 750, draw: .022, doors: 15, opened: "Late 2024", first: 10.5, gap: 45, counts: [7, 8, 9, 10, 11],
    delayP: .07, darkP: .015,
    delays: ["Furnace pressure check", "Fire pipes cooling down", "Burner relight", "Fire marshal walk-through", "Flame effect sensor reset"],
    dark: "Furnace and fire-pipe maintenance day",
    desc: [
      "Firestarters is a 30-minute live talent show in Ashfall City where every act plays with fire: fire dancers, fire breathers, jugglers, poi spinners and a few surprises from Ashfall's own locals. A host runs it like a hometown talent night, and the crowd cheers each act on.",
      "In Ashfall City everything runs on fire, so the theater runs on a stronger one. A giant furnace hangs right above the 750-seat audience, and its flames travel through glowing pipes that wrap all the way around the theater, feeding the effects for every act. When an act hits its big moment, the whole room lights up and you can feel the heat.",
      "The show opened with Ashfall City in late 2024. Because the furnace and fire pipes need constant checks, it has a long history of running late and gets delayed more than any other show at Elemental Lands. With only 750 seats, it fills up on busy days, so get there early."
    ] },
  { id: "pressure-point", img: "images/pressure-point.jpg", name: "Pressure Point: Live from Abyssal Station", font: "Russo One", park: "lands", area: "water", land: "Abyssal Point",
    type: "Immersive multi-stage show", length: 40, seats: 1800, draw: .035, doors: 15, opened: "Mid 2025", first: 10, gap: 45, counts: [7, 8, 9, 10, 11],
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
      "It's a pools resort first, very wide and spread out, built like a grand old Jamaican great house: tall white columns, deep verandas, arches along the ground floor, mahogany shutters, and teal roofs with dormers and little cupolas. The difference is the glass, with big glass doors and windows where the old houses were open to the air. The wings wrap around a winding lagoon pool with palm islands, and below it a long, straight infinity pool sits on two levels with daybeds right in the water. Tall, thick jungle grows behind it and all along the east side, with landscaped paths through to the parking garage. The white-sand beach has painted huts selling juice and patties and a roped-off swimming area, well away from the boat dock past its far end.",
      "Azure Palms is widely recognized as the entertainment-focused hotel of Elemental Jacksonville Resort and contains some of the resort’s most active nightlife, dining, and live music offerings. Amenities include multiple large-scale pool complexes, tropical bars, waterfront restaurants, indoor lounges, live entertainment venues, luxury spa facilities, and elevated club-level accommodations.",
      "The resort is especially known for its nighttime atmosphere, with ambient lighting, live Caribbean-inspired music, outdoor fire features, and lagoon reflections creating what many guests consider one of the strongest resort atmospheres in Florida."
    ] },
  { id: "ironworks", name: "Ironworks Factory Resort", font: "Stardos Stencil:700", tier: "Moderate", rooms: "About 1,500", opened: "Late 2006",
    perk: "Direct transportation to Elemental Lands",
    desc: [
      "Ironworks Factory Resort is an industrial-themed moderate hotel inspired by large-scale manufacturing facilities, mechanical engineering, and early industrial architecture. The hotel features exposed steel structures, oversized pipes, smokestacks, moving machinery effects, warm lighting packages, and factory-inspired environmental storytelling throughout the property.",
      "It's full steampunk, and the whole hotel is one long, smooth building that winds around like spaghetti, up and over rocky ground with a canal running through it. You drive in under the north wing to a loop by the lobby, with buses on one side and rideshare on the other, then on under the hotel to the big main lot. The canal works like a street for boats, with one stop by the lobby and the big dock out on the lagoon. Up on the terrace there are two pools: one shaped like a giant cog and a long, calmer one.",
      "The resort became especially popular among longtime guests due to its strong environmental atmosphere and direct transportation connectivity to Elemental Lands. Ironworks Factory Resort remains one of the most recognizable original resort hotels still operating at Elemental Jacksonville Resort."
    ] },
  { id: "stonegate", name: "Omni Stonegate Resort", font: "Cormorant SC:700", tier: "Moderate", rooms: "About 750", opened: "Early 2020",
    perk: "Frequent buses to the front entrance of Element Earth",
    desc: [
      "Omni Stonegate Resort is a large-scale resort hotel located near the eastern expansion corridor of Element Earth. Developed in partnership with Omni Hotels & Resorts, it feels like it was built inside a ravine: two long, low walls of rough gray stone curve around a winding pool, with a glass lobby under a bronze dome in the middle. It’s modern, wide instead of tall so you can’t see it from the park, and kept dim on purpose, with few windows and warm lights tucked under the rocks.",
      "The resort is widely recognized for its balanced approach between atmosphere, location, and operational quality, with many guests describing it as one of the most consistently reliable hotels at Elemental Jacksonville Resort despite not being considered the resort’s flagship luxury property."
    ] },
  { id: "celestial", gate: "water", scene: "celestial", name: "Celestia Gardens Resort", font: "Cinzel:700", tier: "Deluxe", rooms: "About 750", opened: "Mid 2019",
    perk: "Walk across the river bridge to Element Water and Element Fire",
    desc: [
      "Celestia Gardens Resort is the celestial-themed hotel that opened with Celestial Park in the summer of 2019, on the park's outer corner closest to Elemental Lands. Its towers of pale stone, brass star maps and glass domes look out over the park's lawns and fountains, and the lobby ceiling slowly turns through the night sky.",
      "It sits right across the river from Element Water and Element Fire: guests cross a footbridge and they're at the back entrance of both, though they have to walk through them to reach Element Earth. That's why most of its rope droppers hit Element Water first.",
      "It's a smaller, more grounded take on the celestial style Elemental later used at Omni's Celestia Grand in L.A., and Elemental has kept its gardens looking brand new since the day it opened."
    ] },
  { id: "mariner", occAdj: -.03, name: "The Mariner", font: "Cinzel:700", tier: "Moderate", rooms: "About 800", opened: "Mid 2025",
    perk: "Right on Elemental Harbor",
    desc: [
      "The Mariner is the Harbor's hotel: a tall, slim, modern tower of white balconies and blue glass with the curved lines of a ship, right next to the Harbor's entrance. It isn't a real ship, but brass railings, porthole windows and a lobby styled after a ship's grand atrium carry the theme all the way up to the rooms. Behind it there's a big lagoon pool with a swim-up bar, two water slides, a splash pad, hot tubs, cabanas, fire pits and a basketball court.",
      "Opened alongside the Harbor in 2025, it has about 800 rooms, the Compass Rose Rooftop lounge on its top deck and the best views of the Harbor Lights fountain show. It's the go-to hotel for adults and night owls who want the Harbor's restaurants and late-night parties a short walk from bed."
    ] },
  { id: "lunar", occAdj: .03, name: "Lunar Dunes Resort", font: "Exo 2:700", tier: "Value", rooms: "About 3,500", opened: "Late 2023",
    perk: "Water taxis to the rear entrances of Element Water and Element Fire",
    desc: [
      "Lunar Dunes Resort is an absolutely massive futuristic value resort hotel themed to off-world exploration, dry planetary landscapes, and modern space colonization environments. The resort features large-scale outer lodging villages known as the Casitas, Ranchos, and Cabanas, connected through open-air pathways, rocky courtyards, atmospheric lighting systems, and large indoor hub buildings.",
      "It's the biggest hotel in the resort by far. Low, curved white buildings circle the Crater Pool in rings, always in pairs with an outdoor garden walk between them. Ground floor rooms open right onto the walk, and every building has a grand entrance with lifts. The Cabanas are the inner ring, the Ranchos are the outer layers, and the Casitas are the buildings around the south pool. There are two lobbies: the small round one at the south end, where most people arrive, and the Lagoon Lobby by the boats and the garage. Below the round lobby, more buildings frame the Eclipse Pool, for three big pools in all. The walks and courtyards feel like dry Southern California, with sand, tall skinny palms and little bushes in neat rows, and past the edge of the resort it's all forest. Parking is a seven-level garage shared with Azure Palms, plus an open lot.",
      "Although classified as a value-level resort, Lunar Dunes has received widespread praise for its atmosphere, scale, and overall quality relative to its price point, with many guests comparing its environmental design to significantly more expensive hotels."
    ] },
  { id: "gearline", name: "Gearline Hotel", font: "Syncopate:700", tier: "Value", rooms: "About 500", opened: "Early 2014",
    perk: "Walking path to the front gate of Elemental BETA",
    desc: [
      "Gearline Hotel is a uniquely designed resort property located directly beside Elemental BETA and connected to the park through a dedicated walking path. The hotel is most recognizable for its massive gear-shaped structure and full-glass exterior façade, making it one of the resort’s most visually distinctive hotels.",
      "Since 2023, Gearline Hotel has also served as the home of Elemental Explorers Camp, a multi-day summer camp program for guests ages 8–14 that has become one of the resort’s most in-demand experiences."
    ] },
  { id: "espn", name: "Elemental ESPN Sports Resort", font: "Graduate", img: "images/espn-resort.jpg", tier: "Value", rooms: "About 1,000", opened: "July 10, 2026",
    perk: "Next to ESPN Stadium",
    desc: [
      "Elemental ESPN Sports Resort is a large value-category resort developed through a partnership with ESPN. Guest rooms and public areas feature themes, memorabilia, artwork, and displays inspired by athletes from a variety of professional sports, along with interactive recreation spaces and sports-themed dining venues.",
      "Between the hotel and the stadium there’s a lot to play: basketball, tennis, pickleball, sand volleyball, batting cages, mini golf, a skate park, play lawns and a flag football field just for kids. Behind the hotel there’s a pool shaped like a football inside a running track.",
      "Right next door is ESPN Stadium, a futuristic 50,000-seat venue. It’s a short walk from the hotel, on a private path lined with palms. Its traffic has its own road and its own parking, with walking bridges over to the gates, so hotel guests never sit in it. There’s something on most weekends: big games, monster trucks, parades, concerts, tournaments, and Field Day, Elemental’s own league. Hotel guests get 30% off event tickets."
    ] }
],

/* Lands inside each park area. match = the start of a ride/show/restaurant "land" value. */
lands: [
  { id: "entrance", park: "lands", area: "earth", name: "Main Entrance", match: ["Main Entrance"], scene: "earth", opened: "Late 2006",
    desc: "One big curve of cream stone and green copper right inside the gates. The shops and cafés all connect in a ring around the plaza, under a glass gallery and six domed towers, with a spinning globe in the middle and an iron arch leading to the fountain." },
  { id: "tundra", park: "lands", area: "earth", name: "Tundra Forest", match: ["Tundra Forest"], scene: "earth", opened: "Late 2006",
    desc: "A massive northern timber forest of pines, wooden walkways, waterfalls and snow-dusted mountains, home to Cave Dweller." },
  { id: "europe", park: "lands", area: "earth", name: "Europe", match: ["Europe"], scene: "earth", opened: "2021",
    desc: "1940s Paris and its Eiffel Tower lead through a hidden tunnel into Eldermore, a magical village of lanterns and stone paths wrapped up in a giant castle." },
  { id: "america", park: "lands", area: "earth", name: "America", match: ["America"], scene: "earth", opened: "2017", img: "images/presidential-protection.jpg",
    desc: "Liberty Square's White House and Capitol, the Canadian lodges of Great North, and the music and food of Fiesta Plaza." },
  { id: "wonder", park: "lands", area: "earth", name: "Wonder Gardens", match: ["Wonder Gardens"], scene: "earth", opened: "2021",
    desc: "A colorful family district of flower gardens and oversized whimsy, one of the busiest family areas in the park." },
  { id: "blackwater", park: "lands", area: "water", name: "Blackwater Bay", match: ["Blackwater Bay"], scene: "water", opened: "Early 2024",
    desc: "Element Water's entrance: a dark, natural lagoon with docked ships, plank halls, wooden bridges and coral, glowing with lanterns and fog at night." },
  { id: "copper", park: "lands", area: "water", name: "Copper Harbor", match: ["Copper Harbor"], scene: "water", opened: "Early 2024",
    desc: "A loud, steampunk shipping city of factories, cranes and energy towers across the lagoon, home to Copper Climb." },
  { id: "tempest", park: "lands", area: "water", name: "Tempest Ridge", match: ["Tempest Ridge"], scene: "radiator", opened: "Early 2024",
    desc: "A frontier mining town in orange desert canyons where water, survival and storms collide." },
  { id: "abyssal", park: "lands", area: "water", name: "Abyssal Point", match: ["Abyssal Point"], scene: "grid", opened: "Early 2024",
    desc: "A futuristic ocean and space research station that runs on water, with walkways of light around the lagoon, home to Hydro Protocol and Pressure Point." },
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
  { id: "casa-del-sol", hot: 1.65, img: "images/casa-del-sol.jpg", theme: { bg: "#fff3e3", ink: "#3b1d0e", accent: "#c2410c" }, seats: 420, turn: 40, util: .92, service: "qr", name: "Casa del Sol", font: "Sancreek", park: "lands", area: "earth", land: "America · Fiesta Plaza",
    kind: "quick", cuisine: "Latin American", price: "$$", opened: "Mid 2017", open: 11, close: null, scene: "radiator",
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
  { id: "maple-ridge", hot: 1.75, img: "images/maple-ridge.jpg", theme: { bg: "#fbf5ec", ink: "#3a2414", accent: "#b91c1c" }, seats: 280, turn: 50, util: 1.0, service: "qr", name: "Maple Ridge Pancake House", font: "Yellowtail", park: "lands", area: "earth", land: "America · Great North",
    kind: "table", cuisine: "Canadian breakfast", price: "$$", opened: "Mid 2017", open: 8, close: 20, scene: "earth",
    desc: [
      "A cozy log lodge in Great North serving breakfast all day, from early entry until 8 PM. The flagship Maple Ridge Stack, three tall, fluffy buttermilk pancakes with whipped maple butter and real Canadian maple syrup, is known as some of the best pancakes on earth.",
      "The menu also features peameal bacon, breakfast poutine, Montreal-style bagels and butter tarts."
    ],
    menu: [
      { group: "Pancakes", items: [["The Maple Ridge Stack", "Three fluffy buttermilk pancakes, whipped maple butter, Canadian maple syrup", 14.99, "sig"], ["Blueberry Lake Pancakes", "Wild blueberries, lemon cream", 16.49], ["Maple Bacon Pancakes", "Candied bacon folded in and on top", 16.99], ["Chocolate Chip Pancakes", "", 15.49], ["Kids' Mini Stack", "With fruit and milk or juice", 9.49]] },
      { group: "Breakfast Plates", items: [["Great North Breakfast", "Two eggs, peameal bacon, maple sausage, potatoes, one pancake", 18.99], ["Breakfast Poutine", "Fries, cheese curds, gravy, sausage, fried egg", 16.49], ["Montreal Bagel & Lox", "Wood-fired bagel, smoked salmon, cream cheese, capers", 15.99], ["Maple French Toast", "Thick-cut brioche, maple custard", 15.49]] },
      { group: "All-Day Canadian Classics", items: [["Montreal Smoked Meat Sandwich", "Hand-sliced smoked brisket piled on rye, yellow mustard, fries and a pickle", 17.49, "sig"], ["Peameal Bacon Sandwich", "Toronto-style cornmeal-crusted back bacon on a kaiser roll", 14.49], ["Classic Poutine", "Fries, squeaky cheese curds, rich gravy", 11.99], ["Tourtière", "Québec meat pie, a slice with fruit ketchup and a side salad", 15.99], ["Habitant Pea Soup", "Québec yellow split pea soup with a buttered roll", 8.99]] },
      { group: "Treats & Drinks", items: [["Nanaimo Bar", "Coconut crumb base, custard, chocolate", 5.99], ["Butter Tarts", "Two, classic Canadian", 6.99], ["Hot Chocolate", "", 5.49], ["Fresh Brewed Coffee", "", 3.99], ["Orange Juice", "", 4.79]] }
    ] },
  { id: "the-capitol", hot: 1.4, img: "images/the-capitol.jpg", theme: { bg: "#f4f6fb", ink: "#0f1d3d", accent: "#b91c1c" }, seats: 800, turn: 55, util: .55, bigHall: true, holPull: { us: 1.75, july4: 2.2 }, holCap: { us: 60, july4: 70 }, service: "qr", name: "The Capitol", font: "Playfair Display SC:700", park: "lands", area: "earth", land: "America · Liberty Square",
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
  { id: "timberline", hot: 1.6, img: "images/timberline-grill.jpg", seats: 380, turn: 35, util: .95, service: "qr", theme: { bg: "#1f1a17", ink: "#f5efe8", accent: "#f97316" }, name: "Timberline Grill", font: "Saira Stencil One", park: "lands", area: "earth", land: "Tundra Forest",
    kind: "quick", cuisine: "Asian open-flame grill", price: "$$", opened: "Late 2006", open: 11, close: null, scene: "earth",
    desc: [
      "A timber-framed mountain lodge in Tundra Forest built around a huge open-flame grill, cooking Asian-style: Japanese robata skewers, Korean barbecue, teriyaki, ramen, bao and rice bowls, all fired over the same wood flames.",
      "One of the park's original restaurants, it helped build the reputation for great food Elemental Lands has had since its first years. Grab a table by the fire or out on the deck by the waterfall and scan to order."
    ],
    menu: [
      { group: "Robata Skewers", items: [["Chicken Yakitori", "Two skewers, sweet soy tare, scallion", 9.99], ["Wagyu Beef Skewers", "Two skewers, garlic soy, shishito pepper", 14.99, "sig"], ["Pork Belly Skewers", "Two skewers, miso glaze", 10.99], ["Shrimp & Pineapple Skewers", "Two skewers, chili lime", 11.99], ["Shishito Peppers", "Blistered, sea salt, yuzu", 7.49], ["Skewer Sampler", "One of each skewer, white rice", 24.99]] },
      { group: "Korean Barbecue", items: [["Bulgogi Plate", "Thin-sliced marinated beef, rice, kimchi, pickled vegetables", 19.99, "sig"], ["Galbi Short Ribs", "Flame-grilled bone-in short ribs, rice, banchan", 26.99], ["Spicy Pork Plate", "Gochujang-marinated pork, rice, lettuce wraps", 18.49], ["Korean Fried Chicken", "Sweet and spicy glaze, sesame, pickled radish", 16.99]] },
      { group: "Bowls & Noodles", items: [["Teriyaki Chicken Bowl", "Grilled chicken thigh, rice, broccoli, teriyaki", 15.49], ["Salmon Teriyaki Bowl", "Fire-grilled salmon, rice, edamame, teriyaki", 18.99], ["Lodge Ramen", "Rich pork broth, grilled chashu, soft egg, scallion, nori", 16.49], ["Spicy Miso Ramen", "Miso broth, ground pork, chili oil, corn", 16.49], ["Yaki Udon", "Stir-fried udon, vegetables, choice of chicken or beef", 15.99], ["Tofu Rice Bowl", "Grilled tofu, rice, sesame vegetables, ginger dressing", 13.99]] },
      { group: "Bao & Small Plates", items: [["Pork Belly Bao", "Two steamed buns, hoisin, cucumber, peanuts", 11.49], ["Crispy Chicken Bao", "Two buns, spicy mayo, slaw", 10.99], ["Pork Gyoza", "Six, pan-fried, soy dipping sauce", 8.99], ["Edamame", "Sea salt or garlic chili", 5.99], ["Vegetable Spring Rolls", "Sweet chili sauce", 6.99]] },
      { group: "Kids", items: [["Kids' Chicken Teriyaki", "Rice, fruit, drink", 9.49], ["Kids' Noodles", "Buttered noodles, fruit, drink", 8.49]] },
      { group: "Sweets & Drinks", items: [["Mochi Ice Cream", "Three: mango, strawberry, green tea", 6.99], ["Grilled Pineapple", "Coconut ice cream, toasted coconut", 6.99], ["Thai Iced Tea", "", 5.49], ["Yuzu Lemonade", "", 5.49], ["Fountain Drink", "", 4.29]] }
    ] },
  {"id": "starbucks-earth", "col": "#00704a", "theme": {"bg": "#f2f8f5", "ink": "#13261e", "accent": "#00704a"}, "seats": 120, "turn": 10, "util": 1, "hot": 1.2, "service": "counter", "name": "Starbucks", "font": "Josefin Sans:700", "park": "lands", "area": "earth", "land": "Main Entrance", "kind": "quick", "cuisine": "Coffee", "price": "$", "opened": "Late 2026", "open": 8, "close": null, "scene": "earth", "desc": ["The first Starbucks in either park, right on the entrance plaza with a green iron porch beside the big arch. It opens with early entry, and mobile ordering works here too."], "menu": [{"group": "Espresso", "items": [["Caffè Latte", "Grande", 6.25], ["Caramel Macchiato", "Grande", 6.75, "sig"], ["Peppermint Mocha", "Grande, seasonal", 7.05]]}, {"group": "Cold", "items": [["Cold Brew", "Grande", 5.75], ["Caramel Frappuccino", "Grande", 7.05], ["Strawberry Açaí Refresher", "Grande", 6.25]]}, {"group": "Bakery", "items": [["Butter Croissant", "", 4.25], ["Cake Pop", "", 3.95], ["Bacon & Gruyère Egg Bites", "", 6.25]]}], "curve": "brunch"},
  {"id": "bright-idea-cafe", "col": "#c2701c", "theme": {"bg": "#fff8ec", "ink": "#33200a", "accent": "#c2701c"}, "seats": 220, "turn": 25, "util": 1, "hot": 1.0, "service": "qr", "name": "Bright Idea Café", "font": "Playfair Display SC:700", "park": "lands", "area": "earth", "land": "Main Entrance", "kind": "quick", "cuisine": "Breakfast & sandwiches", "price": "$$", "opened": "Late 2026", "open": 8, "close": null, "scene": "earth", "desc": ["An inventor's café in the curve of the entrance plaza. Workbench tables, blueprints on the walls, and outdoor tables that look over the whole plaza. Breakfast before rope drop, then sandwiches, soups and pie."], "menu": [{"group": "Breakfast", "items": [["Sunrise Sandwich", "Egg, cheddar and bacon on brioche", 10.99], ["Blueprint Pancakes", "Blueberry, with maple syrup", 11.99, "sig"], ["Oatmeal", "Brown sugar and berries", 6.99]]}, {"group": "Lunch & Dinner", "items": [["Turkey Club", "Bacon, avocado, sourdough", 13.99], ["Grilled Cheese & Tomato Soup", "Three cheeses", 12.99, "sig"], ["Chicken Caesar Wrap", "", 12.49], ["Kids' Grilled Cheese", "With fruit", 7.99]]}, {"group": "Sweets & Drinks", "items": [["Light Bulb Lemonade", "Glows, in a souvenir bulb", 9.99, "sig"], ["Apple Pie", "Warm, with vanilla ice cream", 7.49], ["Fresh Coffee", "", 3.99]]}], "curve": "brunch"},
  {"id": "founders-lemonade", "col": "#ca8a04", "theme": {"bg": "#fffbeb", "ink": "#3b2f05", "accent": "#ca8a04"}, "seats": 90, "turn": 8, "util": 1, "hot": 0.95, "service": "counter", "name": "Founders’ Frozen Lemonade", "font": "Playfair Display SC:700", "park": "lands", "area": "earth", "land": "America · Liberty Square", "kind": "snack", "cuisine": "Frozen lemonade & pretzels", "price": "$", "opened": "Mid 2017", "open": 9, "close": null, "scene": "earth", "desc": ["A sunny yellow house with white columns, a big patio and a giant lemon on the roof, on the corner of Liberty Square closest to the White House. It sells the park's most-photographed drink, a tall frozen lemonade in a souvenir Liberty Square cup, plus warm salted pretzels and a slice of apple pie on hot days and cold."], "menu": [{"group": "Menu", "items": [["Frozen Lemonade", "Classic or strawberry swirl", 6.49, "sig"], ["Souvenir Cup Refill", "With the Liberty Square cup", 4.49], ["Warm Pretzel", "Salted, with cheese or mustard", 7.49], ["Apple Pie Slice", "", 5.99], ["Bottled Water", "", 3.79]]}], "cold": true, "curve": "snack"},
  {"id": "muskoka-dock", "col": "#1d4ed8", "theme": {"bg": "#eff6ff", "ink": "#0b1b3d", "accent": "#b91c1c"}, "seats": 340, "turn": 25, "util": 1, "hot": 0.95, "service": "counter", "name": "Muskoka Dock Grill", "font": "Yellowtail", "park": "lands", "area": "earth", "land": "America · Great North", "kind": "quick", "cuisine": "Canadian pickup window", "price": "$$", "opened": "Mid 2017", "open": 10.5, "close": null, "scene": "earth", "desc": ["A boathouse pickup window on the edge of Great North's lake, built for grabbing food fast: order at the window or in the app, pick it up when your name is called, and eat in the rows of Muskoka chairs and picnic tables out on the dock.", "The menu is Canadian comfort food you can carry: Halifax donairs, smoked-meat sandwiches, pierogies, bannock tacos and poutine, with Nanaimo bars for the walk."], "menu": [{"group": "From the Window", "items": [["Halifax Donair", "Spiced beef, sweet garlic sauce, tomato, onion, pita", 13.99, "sig"], ["Smoked Meat on Rye", "Montreal-style, mustard, pickle", 15.49], ["Bannock Tacos", "Fry bread, chili beef or chicken", 13.49], ["Pierogies", "Six, potato cheddar, sour cream, onions", 11.49], ["Classic Poutine", "", 10.99]]}, {"group": "Sweets & Drinks", "items": [["Nanaimo Bar", "", 5.49], ["Butter Tart", "", 4.99], ["Maple Lemonade", "", 5.29], ["Hot Apple Cider", "", 4.79]]}]},
  {"id": "brasa", "col": "#c2410c", "theme": {"bg": "#fff7ed", "ink": "#3b1606", "accent": "#ea580c"}, "seats": 380, "turn": 35, "util": 1, "hot": 1.0, "service": "qr", "name": "Brasa Pollería", "font": "Kaushan Script", "park": "lands", "area": "earth", "land": "America · Fiesta Plaza", "kind": "quick", "cuisine": "Peruvian rotisserie chicken", "price": "$$", "opened": "Mid 2017", "open": 11, "close": null, "scene": "radiator", "desc": ["A tiled Peruvian chicken house across the market street from El Mercado's stalls, with whole chickens turning over charcoal behind the counter. Plates come with yuca fries, rice and beans, and the green ají sauce people buy bottles of on the way out."], "menu": [{"group": "Pollo a la Brasa", "items": [["Quarter Chicken", "Two sides, green ají", 14.99], ["Half Chicken", "Two sides, green ají", 19.49, "sig"], ["Family Feast", "Whole chicken, four sides, for 3 to 4", 46.99]]}, {"group": "Plates & Sandwiches", "items": [["Lomo Saltado", "Stir-fried beef, fries, rice", 17.49], ["Chicken Chicharrón", "Crispy chicken, salsa criolla", 14.49], ["Pan con Chicharrón", "Pork, sweet potato, salsa criolla on a roll", 13.49]]}, {"group": "Sides & Drinks", "items": [["Yuca Fries", "", 5.99], ["Maduros", "Sweet plantains", 5.49], ["Chicha Morada", "Purple corn punch", 4.99], ["Inca-style Golden Soda", "", 4.49]]}]},
  {"id": "paleteria", "col": "#db2777", "theme": {"bg": "#fdf2f8", "ink": "#3d0a24", "accent": "#db2777"}, "seats": 70, "turn": 8, "util": 1, "hot": 1.05, "service": "counter", "name": "La Paletería", "font": "Pacifico", "park": "lands", "area": "earth", "land": "America · Fiesta Plaza", "kind": "snack", "cuisine": "Paletas & aguas frescas", "price": "$", "opened": "Mid 2017", "open": 10, "close": null, "scene": "radiator", "desc": ["A pink-and-turquoise ice pop stand right on the plaza's dance floor, making paletas from fresh fruit every morning: mango with chile, strawberries and cream, lime, tamarind and Mexican chocolate. On a hot afternoon the mangonadas sell out."], "menu": [{"group": "Menu", "items": [["Paleta", "Fruit or cream, ask what's fresh today", 4.99], ["Mango Chile Paleta", "", 5.29, "sig"], ["Mangonada", "Mango sorbet, chamoy, Tajín, tamarind straw", 7.99, "sig"], ["Agua Fresca", "Horchata, jamaica or watermelon", 4.99], ["Elote en Vaso", "Street corn in a cup", 5.99]]}], "cold": true, "curve": "snack"},
  {"id": "dulceria-estrella", "col": "#7c3aed", "theme": {"bg": "#f5f3ff", "ink": "#1e0a3d", "accent": "#7c3aed"}, "seats": 80, "turn": 10, "util": 1, "hot": 1.0, "service": "counter", "name": "Dulcería Estrella", "font": "Sancreek", "park": "lands", "area": "earth", "land": "America · Fiesta Plaza", "kind": "snack", "cuisine": "Latin bakery & sweets", "price": "$", "opened": "Mid 2017", "open": 9, "close": null, "scene": "radiator", "desc": ["A tiny panadería and candy shop with glass cases of pan dulce from across Latin America: conchas, Cuban pastelitos, Colombian buñuelos and fresh churros filled with cajeta, plus café de olla and Cuban coffee for the walk."], "menu": [{"group": "Menu", "items": [["Filled Churro", "Cajeta, chocolate or guava", 6.49, "sig"], ["Concha", "Vanilla or chocolate", 3.99], ["Guava & Cheese Pastelito", "", 4.29], ["Buñuelos", "Three", 5.49], ["Café de Olla", "Cinnamon, piloncillo", 4.79], ["Cafecito", "Cuban espresso", 3.49]]}], "curve": "snack"},
  {"id": "ranger-outpost", "col": "#166534", "theme": {"bg": "#f0fdf4", "ink": "#0d2b17", "accent": "#15803d"}, "seats": 90, "turn": 10, "util": 1, "hot": 0.95, "service": "counter", "name": "Ranger Outpost Provisions", "font": "Saira Stencil One", "park": "lands", "area": "earth", "land": "Tundra Forest", "kind": "snack", "cuisine": "Trail snacks", "price": "$", "opened": "Spring 2015", "open": 9, "close": null, "scene": "earth", "desc": ["A ranger supply hut under the pines, on the trail between the fountain and Mountain Ranger Rescue. Smoked turkey legs, campfire s'mores, trail mix and hot cocoa, eaten at picnic tables out front.", "It opened in spring 2015, replacing Pinecone Pantry, the tiny walk-up stand that had been there since 2006, once Tundra Forest's crowds had clearly outgrown it."], "menu": [{"group": "Menu", "items": [["Smoked Turkey Leg", "", 14.49, "sig"], ["Campfire S'mores", "Torched to order", 6.99], ["Trail Mix", "House blend", 5.49], ["Beef Jerky", "Teriyaki or peppered", 7.99], ["Hot Cocoa", "", 4.99], ["Huckleberry Lemonade", "", 5.49]]}], "curve": "snack"},
  {"id": "la-tour", "col": "#1e293b", "theme": {"bg": "#f8f5ef", "ink": "#1b1712", "accent": "#a16207"}, "seats": 120, "turn": 85, "util": 1, "hot": 1.0, "service": "host", "name": "La Tour Brasserie", "font": "Playfair Display SC:700", "park": "lands", "area": "earth", "land": "Europe · Paris", "kind": "table", "cuisine": "French brasserie", "price": "$$$", "opened": "2021", "open": 11.5, "close": null, "scene": "earth", "desc": ["A small, upscale restaurant halfway up the Eiffel Tower in 1940s Paris, all brass, mirrors and white tablecloths, with windows looking down on the Paris streets on one side and the lanterns of Eldermore on the other. With only about 120 seats and a host at the door, it's one of the most intimate places to eat in Elemental Lands.", "It serves French brasserie classics: steak frites, coq au vin, duck confit, onion soup gratinée and chocolate soufflé. Reviews have been mixed since it opened, which is why it's closing this winter for a kitchen and menu overhaul."], "menu": [{"group": "Entrées", "items": [["French Onion Soup", "Gruyère crust", 12], ["Escargots", "Garlic parsley butter", 16], ["Salade Niçoise", "Seared tuna, egg, olives", 19]]}, {"group": "Plats", "items": [["Steak Frites", "Hanger steak, peppercorn sauce, frites", 38, "sig"], ["Coq au Vin", "Braised chicken, mushrooms, pearl onions", 33], ["Duck Confit", "Lentils, cherry jus", 36], ["Moules Frites", "Mussels in white wine and garlic", 29], ["Croque Madame", "Lunch only", 19]]}, {"group": "Desserts", "items": [["Chocolate Soufflé", "Allow 20 minutes", 15, "sig"], ["Crème Brûlée", "", 11], ["Tarte Tatin", "Crème fraîche", 12]]}], "refurb": {"from": "2027-01-12", "reopen": "2027-02-25", "what": "A deep clean, a rebuilt kitchen and a new menu, plus refreshed décor and a slightly reworked dining room layout."}},
  {"id": "cafe-montmartre", "col": "#9f1239", "theme": {"bg": "#fff1f2", "ink": "#2b0a12", "accent": "#be123c"}, "seats": 340, "turn": 30, "util": 1, "hot": 1.1, "service": "qr", "name": "Café Montmartre", "font": "Great Vibes", "park": "lands", "area": "earth", "land": "Europe · Paris", "kind": "quick", "cuisine": "Parisian café", "price": "$$", "opened": "2021", "open": 8, "close": null, "scene": "earth", "desc": ["A sidewalk café on the main street of Paris with striped awnings, accordion music and pastry cases running the length of the room. Mornings are croissants, pain au chocolat and café crème before rope drop; later it's crêpes, quiche, baguette sandwiches and macarons."], "menu": [{"group": "Pastries", "items": [["Butter Croissant", "", 4.49], ["Pain au Chocolat", "", 4.99, "sig"], ["Almond Croissant", "", 5.49], ["Macarons", "Box of six", 13.99]]}, {"group": "Crêpes & Sandwiches", "items": [["Nutella & Banana Crêpe", "", 10.99, "sig"], ["Ham & Gruyère Galette", "Buckwheat crêpe, egg", 13.49], ["Jambon-Beurre", "Ham and butter on a baguette", 11.49], ["Quiche Lorraine", "With a side salad", 12.49]]}, {"group": "Coffee", "items": [["Café Crème", "", 5.29], ["Chocolat Chaud", "Thick Parisian hot chocolate", 5.99], ["Citron Pressé", "", 4.99]]}], "curve": "brunch"},
  {"id": "lantern-cauldron", "col": "#3730a3", "theme": {"bg": "#1c1a2e", "ink": "#f1ecff", "accent": "#f59e0b"}, "seats": 480, "turn": 35, "util": 1, "hot": 1.3, "service": "qr", "name": "The Lantern & Cauldron", "font": "MedievalSharp", "park": "lands", "area": "earth", "land": "Europe · Eldermore", "kind": "quick", "cuisine": "Eldermore tavern", "price": "$$", "opened": "2021", "open": 10.5, "close": null, "scene": "earth", "desc": ["A crooked stone tavern on Eldermore's main lane, lit by hundreds of hanging lanterns, with a bubbling cauldron in the fireplace and dragon-wing chandeliers overhead. Wizards' fare, hearty and huge: shepherd's pie, roast chicken and ribs, fish and chips, and stew in a bread bowl.", "Its frothy Goldenbrew, a sweet cream-soda drink found only in Eldermore, is one of the most-bought drinks in the park. It's one of the newer dining spots guests talk about the most."], "menu": [{"group": "Tavern Plates", "items": [["Shepherd's Pie", "", 16.49], ["Cauldron Stew Bread Bowl", "Beef and root vegetable stew", 15.99, "sig"], ["Fish & Chips", "Mushy peas, tartar", 17.49], ["Great Feast for Two", "Roast chicken, ribs, potatoes, corn, salad", 44.99]]}, {"group": "Drinks", "items": [["Goldenbrew", "Frothy sweet cream soda, cold or frozen", 8.49, "sig"], ["Goldenbrew in a Souvenir Mug", "", 16.99], ["Sparkling Cider", "", 5.49]]}, {"group": "Sweets", "items": [["Sticky Toffee Pudding", "", 8.49], ["Treacle Tart", "", 7.99]]}]},
  {"id": "sweetroot", "col": "#be185d", "theme": {"bg": "#fdf2f8", "ink": "#330a1f", "accent": "#be185d"}, "seats": 90, "turn": 10, "util": 1, "hot": 1.1, "service": "counter", "name": "Sweetroot Confectionery", "font": "Uncial Antiqua", "park": "lands", "area": "earth", "land": "Europe · Eldermore", "kind": "snack", "cuisine": "Magical sweets", "price": "$", "opened": "2021", "open": 9, "close": null, "scene": "earth", "desc": ["A candy shop wedged under Eldermore's clock tower, with jars climbing to the ceiling and sweets that hop, fizz and change color. Fudge is made in the window, and the spellbound cotton candy is spun into the shape of a dragon."], "menu": [{"group": "Menu", "items": [["Dragon Cotton Candy", "", 8.99, "sig"], ["Fresh Fudge", "Quarter pound", 7.99], ["Fizzing Fruit Drops", "", 5.99], ["Chocolate Dragon Egg", "Cracks open to a surprise inside", 9.99], ["Honey Cake", "", 5.49]]}], "curve": "snack"},
  {"id": "teacup-garden", "col": "#16a34a", "theme": {"bg": "#f0fdf4", "ink": "#0f2e19", "accent": "#db2777"}, "seats": 500, "turn": 35, "util": 1, "hot": 1.0, "service": "qr", "name": "The Teacup Garden Café", "font": "Fredoka:700", "park": "lands", "area": "earth", "land": "Wonder Gardens", "kind": "quick", "cuisine": "Family favorites", "price": "$$", "opened": "2021", "open": 10.5, "close": null, "scene": "earth", "desc": ["A huge indoor garden under a glass greenhouse roof in the middle of Wonder Gardens, made for kids: tables sit inside giant flower pots and oversized teacups, butterflies (animated) drift along the ceiling, and a little garden maze runs between the seating areas.", "The menu is easy family food, from mac and cheese and chicken tenders to flower-shaped sandwiches and fruit cups, with real grown-up options too. Stroller parking is right outside."], "menu": [{"group": "Plates", "items": [["Garden Mac & Cheese", "Topped with crispy breadcrumbs", 11.99, "sig"], ["Chicken Tenders", "Fries or fruit", 13.49], ["Turkey & Brie Flower Sandwich", "", 12.99], ["Margherita Flatbread", "", 12.49], ["Harvest Salad", "Chicken, berries, candied pecans", 13.99]]}, {"group": "Kids", "items": [["Kids' Flower PB&J", "Fruit, drink", 8.49], ["Kids' Mac", "Fruit, drink", 8.49]]}, {"group": "Sweets", "items": [["Teacup Cupcake", "", 5.99], ["Rainbow Cake Pop", "", 4.99]]}]},
  {"id": "petal-pops", "col": "#ec4899", "theme": {"bg": "#fdf2f8", "ink": "#3b0a24", "accent": "#ec4899"}, "seats": 150, "turn": 12, "util": 1, "hot": 1.15, "service": "counter", "name": "Petal Pops", "font": "Chewy", "park": "lands", "area": "earth", "land": "Wonder Gardens", "kind": "snack", "cuisine": "Desserts", "price": "$", "opened": "2021", "open": 9.5, "close": null, "scene": "earth", "desc": ["A candy-colored dessert parlor shaped like a giant tulip, and the sweetest stop in Wonder Gardens. Soft serve in flower cones, sundaes, cupcakes, cake pops, cookie sandwiches and rainbow crêpes, all piled with sprinkles and edible flowers."], "menu": [{"group": "Ice Cream", "items": [["Flower Cone Soft Serve", "Vanilla, strawberry or swirl", 5.99, "sig"], ["Rainbow Sundae", "", 8.49], ["Butterfly Pop", "Strawberry lemonade", 4.99]]}, {"group": "Bakes", "items": [["Petal Cupcake", "", 5.99], ["Cake Pop Bouquet", "Three", 7.99], ["Cookie Sandwich", "Two cookies, soft serve inside", 7.49], ["Rainbow Crêpe", "Strawberries, cream, sprinkles", 9.49]]}, {"group": "Drinks", "items": [["Strawberry Lemonade Float", "", 6.99], ["Pink Hot Chocolate", "", 5.49]]}], "cold": true, "curve": "snack"},
  {"id": "sprout-house", "col": "#65a30d", "theme": {"bg": "#f7fee7", "ink": "#1a2e05", "accent": "#65a30d"}, "seats": 300, "turn": 45, "util": 1, "hot": 1.0, "service": "host", "name": "Sprout House Kitchen", "font": "Fredoka:700", "park": "lands", "area": "earth", "land": "Wonder Gardens", "kind": "table", "cuisine": "Kids' sit-down", "price": "$$", "opened": "2021", "open": 11, "close": null, "scene": "earth", "desc": ["A full sit-down restaurant made just for kids, in a storybook cottage at the edge of Wonder Gardens. Kid-sized tables and chairs, crayons on every table, and a server who comes to you. The menu is built for picky eaters: plain pasta, chicken nuggets, mini pizzas, grilled cheese, buttered noodles, and everything with the sauce on the side.", "Parents get a short menu of their own, and the build-your-own plates let kids choose exactly what touches what."], "menu": [{"group": "For Kids", "items": [["Chicken Nuggets", "Fries, apple slices or carrots", 9.99, "sig"], ["Plain or Buttered Pasta", "Sauce on the side", 8.49], ["Mini Cheese Pizza", "", 9.49], ["Grilled Cheese", "Crusts on or off", 8.49], ["Build Your Own Plate", "Pick three: nuggets, mac, fruit, veggies, rolls, cheese cubes", 10.99, "sig"]]}, {"group": "For Grown-Ups", "items": [["Grilled Chicken Caesar", "", 15.49], ["Turkey Club", "", 14.99], ["Tomato Basil Pasta", "", 15.99]]}, {"group": "Treats & Drinks", "items": [["Dirt Cup", "Chocolate pudding, cookie crumbs, gummy worms", 5.99], ["Milk or Juice Box", "", 3.49]]}]},
  {"id": "pineapple-plank", "col": "#ca8a04", "theme": {"bg": "#fefce8", "ink": "#2b2205", "accent": "#ca8a04"}, "seats": 90, "turn": 8, "util": 1, "hot": 1.1, "service": "counter", "name": "The Pineapple Plank", "font": "Pirata One", "park": "lands", "area": "water", "land": "Blackwater Bay", "kind": "snack", "cuisine": "Tropical treats", "price": "$", "opened": "Early 2024", "open": 9, "close": null, "scene": "water", "desc": ["A plank shop in the middle of the Blackwater village, and you can't miss it, because the roof is a giant pineapple. The counter serves pineapple soft serve, coconut shaved ice and fresh-cut fruit in pineapple boats."], "menu": [{"group": "Menu", "items": [["Pineapple Soft Serve", "Cup or cone", 6.49, "sig"], ["Pineapple Float", "Pineapple juice and soft serve", 7.49], ["Coconut Shaved Ice", "", 5.99], ["Fruit Boat", "Fresh-cut fruit in half a pineapple", 9.49]]}], "cold": true, "curve": "snack"},
  {"id": "rusty-hook", "col": "#9f1239", "theme": {"bg": "#170d0b", "ink": "#f6e7d3", "accent": "#e0793a"}, "seats": 260, "turn": 45, "util": 1, "hot": 1.2, "service": "counter", "name": "The Rusty Hook", "font": "Pirata One", "park": "lands", "area": "water", "land": "Blackwater Bay", "kind": "quick", "cuisine": "Pirate tavern", "price": "$$", "opened": "Early 2024", "open": 10.5, "close": null, "scene": "water", "desc": ["The biggest building in the Blackwater village, a half-timbered tavern with a rusty hook the size of a door hanging over the corner. Order at the bar, then grab a long table inside or a barrel out on the street.", "The food is what a crew would want after months at sea: fried fish, pork off the spit, and stew with bread to mop it up."], "menu": [{"group": "Off the fire", "items": [["The Rusty Hook Platter", "Fried fish, shrimp and crab hush puppies with fries", 21.99, "sig"], ["Spit-Roasted Pork", "Citrus glaze, black beans and rice", 18.49], ["Captain's Stew", "Beef, potatoes and carrots in a bread bowl", 15.99], ["Gangplank Burger", "Cheddar, bacon, rum-style barbecue sauce, fries", 16.99]]}, {"group": "Small plates", "items": [["Cannonballs", "Fried mac and cheese balls with smoky cheese sauce", 9.99], ["Bucket of Shrimp", "Peel and eat, with cocktail sauce", 14.49], ["Ship's Biscuits", "Warm cheddar biscuits with honey butter", 6.49]]}, {"group": "Little deckhands", "items": [["Fish and Fries", "", 9.49], ["Mini Burger", "With fries or fruit", 9.49]]}, {"group": "Drinks", "items": [["Blackwater Lemonade", "Black as the bay, with blackberry and lime", 5.99, "sig"], ["Barrel-Aged Root Beer", "In a take-home tankard", 11.99], ["Tavern Ale", "21 and over", 10.99], ["Fountain Drink", "", 4.79]]}]},
  {"id": "steam-shack", "col": "#78350f", "theme": {"bg": "#140d08", "ink": "#f5e6d3", "accent": "#f59e0b"}, "seats": 750, "turn": 50, "util": 1, "hot": 1.4, "service": "qr", "name": "The Steam Shack", "font": "Limelight", "park": "lands", "area": "water", "land": "Copper Harbor", "kind": "table", "cuisine": "Everything, mostly Italian", "price": "$$", "opened": "Early 2024", "open": 11, "close": null, "scene": "water", "desc": ["Element Water's main restaurant, set inside a cathedral-sized steam engine hall in Copper Harbor. Giant pistons move overhead, brass pipes hiss above the booths, and the whole room runs on low amber lamplight, so it feels calm and a little secret even when it's packed. With 750 seats over two floors it's the biggest restaurant in Water, and the theming is some of the best in the park.", "The menu is huge and has something for everyone, but its heart is Italian: handmade pastas, wood-fired flatbreads and steam-roasted chicken, plus burgers, steaks, and a long list of lighter bowls and salads. Some of it sounds odd (pasta cooked to order in a pressure kettle at the table), but people come back for it."], "menu": [{"group": "Pasta", "items": [["Kettle Carbonara", "Pressure-steamed at the table, guanciale, egg yolk, pecorino", 21.99, "sig"], ["Short Rib Pappardelle", "", 24.49], ["Lemon Ricotta Ravioli", "", 19.99], ["Rigatoni Bolognese", "", 19.49]]}, {"group": "Flatbreads & Mains", "items": [["Smoked Margherita Flatbread", "", 15.99], ["Steam-Roasted Half Chicken", "Herbs, potatoes, salsa verde", 23.99], ["Chicken Parmesan", "", 22.49], ["Copper Burger", "Fontina, pancetta, garlic aioli, fries", 17.99], ["Flat Iron Steak", "Rosemary potatoes", 29.99]]}, {"group": "Lighter", "items": [["Farro Power Bowl", "Roasted vegetables, chickpeas, lemon tahini", 15.49], ["Chopped Italian Salad", "", 14.49], ["Grilled Salmon", "Broccolini, quinoa", 24.99]]}, {"group": "Desserts & Drinks", "items": [["Tiramisu", "", 9.99], ["Steam-Pressed Lava Cake", "", 10.49], ["Blood Orange Spritz (non-alcoholic)", "", 6.99]]}]},
  {"id": "copper-chippy", "col": "#b45309", "theme": {"bg": "#fffbeb", "ink": "#2b1606", "accent": "#b45309"}, "seats": 90, "turn": 8, "util": 1, "hot": 1.05, "service": "counter", "name": "Copper Chippy", "font": "Limelight", "park": "lands", "area": "water", "land": "Copper Harbor", "kind": "snack", "cuisine": "British chips", "price": "$", "opened": "Early 2024", "open": 10.5, "close": null, "scene": "water", "desc": ["A small pickup window built into the side of The Steam Shack that does one thing: proper British chips, thick-cut and double-fried, served in paper cones with malt vinegar. Take them to the shared seating on The Steam Shack's harbor terrace."], "menu": [{"group": "Menu", "items": [["Chippy Chips", "Salt and malt vinegar", 6.49, "sig"], ["Curry Sauce Chips", "", 7.49], ["Cheesy Chips", "", 7.99], ["Chips & Gravy", "", 7.49], ["Chip Butty", "Chips in a buttered roll", 7.99], ["Mushy Peas", "", 3.99]]}]},
  {"id": "prickly-pear", "col": "#be185d", "theme": {"bg": "#fdf2f8", "ink": "#2a0a18", "accent": "#db2777"}, "seats": 110, "turn": 8, "util": 1, "hot": 1.0, "service": "counter", "name": "Prickly Pear Sweets", "font": "Smokum", "park": "lands", "area": "water", "land": "Tempest Ridge", "kind": "snack", "cuisine": "Desert sweets", "price": "$", "opened": "Early 2024", "open": 10, "close": null, "scene": "radiator", "desc": ["An old frontier candy and soda shop on Tempest Ridge's main street, all swinging doors and glass jars. Prickly pear soft serve, warm fry bread with honey butter, cinnamon-roasted pecans, saltwater taffy and root beer floats made with the shop's own sarsaparilla."], "menu": [{"group": "Menu", "items": [["Prickly Pear Swirl", "Soft serve, cone or cup", 6.49, "sig"], ["Honey Fry Bread", "Honey butter, cinnamon sugar", 7.99], ["Root Beer Float", "House sarsaparilla", 6.99], ["Cinnamon Pecans", "", 6.49], ["Saltwater Taffy", "Quarter pound", 5.99]]}], "cold": true, "curve": "snack"},
  {"id": "station-nine", "col": "#0e7490", "theme": {"bg": "#06141a", "ink": "#e0f7fa", "accent": "#22d3ee"}, "seats": 480, "turn": 45, "util": 1, "hot": 1.05, "service": "qr", "name": "Station Nine Galley", "font": "Orbitron:700", "park": "lands", "area": "water", "land": "Abyssal Point", "kind": "table", "cuisine": "Ocean-station kitchen", "price": "$$", "opened": "Early 2024", "open": 10.5, "close": null, "scene": "grid", "desc": ["The crew mess of Abyssal Station, a sit-down restaurant where tables look out through porthole walls at glowing animated water. It's the big all-options place on this side of the lagoon: poke and grain bowls, dumplings and noodles, but also burgers, sushi rolls, salads and full plates, so everyone in a group finds something.", "The glowing lemonade, which lights up under the station's blacklights, is a must for kids."], "menu": [{"group": "Bowls", "items": [["Ahi Poke Bowl", "Rice, edamame, seaweed, spicy mayo", 17.99, "sig"], ["Teriyaki Salmon Bowl", "", 17.49], ["Crispy Tofu Bowl", "", 14.49]]}, {"group": "Dumplings, Noodles & Rolls", "items": [["Pork Dumplings", "Eight, chili crisp", 10.99], ["Sesame Noodles", "Chicken or tofu", 13.99], ["Deep Trench Roll", "Tempura shrimp, avocado, eel sauce", 15.49]]}, {"group": "Plates", "items": [["Station Burger", "Smash patty, miso mayo, fries", 16.49], ["Grilled Mahi", "Coconut rice, mango salsa", 23.49], ["Orbital Chicken Plate", "Glazed chicken, rice, greens", 18.49], ["Kelp Caesar", "", 13.99]]}, {"group": "Drinks", "items": [["Bioluminescent Lemonade", "Glows under blacklight", 6.99, "sig"], ["Yuzu Sparkler", "", 5.49]]}]},
  {"id": "nebula-floats", "col": "#6d28d9", "theme": {"bg": "#0f0a1f", "ink": "#ede9fe", "accent": "#a855f7"}, "seats": 70, "turn": 8, "util": 1, "hot": 1.0, "service": "counter", "name": "Nebula Floats", "font": "Audiowide", "park": "lands", "area": "water", "land": "Abyssal Point", "kind": "snack", "cuisine": "Space treats", "price": "$", "opened": "Early 2024", "open": 10, "close": null, "scene": "grid", "desc": ["A research pod selling the things astronauts would buy if they could: liquid-nitrogen ice cream frozen to order in clouds of fog, freeze-dried candy and color-changing floats."], "menu": [{"group": "Menu", "items": [["Nitro Ice Cream", "Frozen to order", 8.49, "sig"], ["Galaxy Float", "Color-changing soda and soft serve", 7.49], ["Freeze-Dried Candy", "", 6.99], ["Astronaut Sandwich", "Freeze-dried ice cream sandwich", 5.49]]}], "cold": true, "curve": "snack"},
  {"id": "forno-ashfall", "col": "#7f1d1d", "theme": {"bg": "#1c0f0c", "ink": "#f8e8dc", "accent": "#f97316"}, "seats": 520, "turn": 30, "util": 1, "hot": 1.2, "service": "counter", "name": "Forno Ashfall", "font": "Cinzel:700", "park": "lands", "area": "fire", "land": "Ashfall City", "kind": "quick", "cuisine": "Build-your-own pizza", "price": "$$", "opened": "Late 2024", "open": 11, "close": null, "scene": "fire", "desc": ["A fast-fire pizza shop inside an old Ashfall bakery whose giant brick ovens survived the fire. Walk down the line and build your own pizza, or pick a house favorite, and it's blistered in the wood-fired oven in about three minutes. Unlimited toppings, one price.", "It's one of the most popular places to eat in the newer parts of the park, and the ovens' glow is the warmest light in the city at night."], "menu": [{"group": "Pizzas", "items": [["Build Your Own", "Any sauce, cheese and unlimited toppings", 14.49, "sig"], ["Ashfall Diavola", "Spicy salami, chili honey, charred peppers", 14.49], ["Margherita", "", 13.49], ["White Truffle Mushroom", "", 14.49], ["Burnt Ends", "Smoked brisket, red onion, barbecue drizzle", 14.49]]}, {"group": "Salads & Sides", "items": [["Build Your Own Salad", "", 10.99], ["Garlic Knots", "", 5.99]]}, {"group": "Sweets & Drinks", "items": [["S'mores Pie", "", 6.49], ["Blood Orange Soda", "", 4.99]]}]},
  {"id": "kessler-hall", "col": "#7c2d12", "theme": {"bg": "#1a0f0a", "ink": "#f8e8dc", "accent": "#ea580c"}, "seats": 600, "turn": 35, "util": 1, "hot": 1.1, "service": "qr", "name": "Kessler’s Rotisserie Hall", "font": "Cinzel:700", "park": "lands", "area": "fire", "land": "Ashfall City", "kind": "quick", "cuisine": "Central European rotisserie", "price": "$$", "opened": "Late 2024", "open": 11, "close": null, "scene": "fire", "desc": ["Ashfall City's old railway station hall, restored as a giant rotisserie house. Chickens and pork knuckles turn on spits along one wall, and the long communal tables under the cracked iron-and-glass roof fill up fast at dinner. Schnitzel, bratwurst, spaetzle and huge soft pretzels.", "It gives Element Fire a real sit-and-eat meal, and its spit-roasted chicken has quickly become a favorite."], "menu": [{"group": "From the Spits", "items": [["Rotisserie Half Chicken", "Potato salad, red cabbage", 19.99, "sig"], ["Crispy Pork Knuckle", "Sauerkraut, mustard", 23.99]]}, {"group": "Plates", "items": [["Pork Schnitzel", "Lemon, spaetzle", 19.49], ["Bratwurst Plate", "Two sausages, onions, fries", 16.49], ["Käsespätzle", "Cheesy spaetzle, crispy onions", 14.99], ["Station Salad", "Roast chicken, apples, greens", 14.49]]}, {"group": "Pretzels & Sweets", "items": [["Giant Pretzel", "Beer cheese and mustard", 13.99], ["Apple Strudel", "Vanilla sauce", 8.49]]}]},
  {"id": "hearthstone", "col": "#b45309", "theme": {"bg": "#fffbeb", "ink": "#2b1606", "accent": "#b45309"}, "seats": 90, "turn": 10, "util": 1, "hot": 1.0, "service": "counter", "name": "Hearthstone Bakehouse", "font": "Cinzel:700", "park": "lands", "area": "fire", "land": "Ashfall City", "kind": "snack", "cuisine": "Bakery", "price": "$", "opened": "Late 2024", "open": 8.5, "close": null, "scene": "fire", "desc": ["A corner bakery in the restored part of Ashfall City, baking through the night in the same ovens the old city used. Ember rolls dusted with red sugar, cinnamon knots, savory hand pies and coffee, the go-to breakfast before Ember Grand."], "menu": [{"group": "Menu", "items": [["Ember Roll", "Cinnamon roll with cinnamon-chili sugar", 6.49, "sig"], ["Cinnamon Knots", "Three", 5.99], ["Sausage Hand Pie", "", 7.49], ["Spinach & Feta Hand Pie", "", 6.99], ["Smoked Hot Chocolate", "", 5.49], ["Espresso", "", 3.79]]}], "curve": "brunch"},
  {"id": "test-kitchen-7", "col": "#15803d", "theme": {"bg": "#0b1a10", "ink": "#dcfce7", "accent": "#22c55e"}, "seats": 220, "turn": 8, "util": 1, "hot": 1.2, "service": "counter", "name": "Test Kitchen 7", "font": "Black Ops One", "park": "lands", "area": "fire", "land": "Ignition Labs", "kind": "snack", "cuisine": "Experimental snacks & drinks", "price": "$", "opened": "Late 2024", "open": 10.5, "close": null, "scene": "fire", "desc": ["A working lab kitchen at the edge of Ignition Labs, dark and glowing, where the snacks come with warning labels. The famous Coal Bites are jalapeño poppers in a jet-black crust that look exactly like lumps of coal, and there's smoking cereal puffs, the Volcano Wing challenge and drinks that bubble on their own in lab beakers, including a few lab cocktails for adults.", "There's no seating, but the counter is built for speed and turns out food in a couple of minutes even with a crowd. It's become a reason to walk all the way back to Ignition Labs on its own."], "menu": [{"group": "Snacks", "items": [["Coal Bites", "Jalapeño poppers in a black crust, ember dipping sauce", 9.49, "sig"], ["Volcano Wings", "Six. The hottest wings at the resort", 12.99], ["Smoking Cereal Puffs", "Frozen in liquid nitrogen", 7.49], ["Lab Fries", "Three dipping sauces", 7.99]]}, {"group": "Drinks", "items": [["Beaker Fizz", "Self-bubbling fruit soda", 6.99, "sig"], ["Reactor Slush", "Glowing citrus slush", 6.49], ["Lab Cocktail", "Ask what's in today's beaker. 21+", 14.0]]}]},
  {"id": "eclipse", "col": "#1e1b4b", "theme": {"bg": "#0b0a1f", "ink": "#ece8ff", "accent": "#c9a227"}, "seats": 340, "turn": 80, "util": 1, "service": "host", "name": "Eclipse", "font": "Cinzel:700", "park": "celestial", "area": "celestial", "land": "Celestial Park", "kind": "table", "cuisine": "Surf and turf", "price": "$$$$", "opened": "Early 2019", "open": 11, "close": null, "scene": "celestial", "desc": ["Celestial Park's showpiece restaurant, a two-level glass observatory hall right on the Orrery Fountain. Floor-to-ceiling windows look straight out at the fountains, brass planets and moons turn slowly overhead, and the Aurora Bar glows in the middle of the room. It serves lunch and dinner: surf and turf, a raw bar, fresh fish and steaks, plated like small works of art.", "A host seats you and reservations are strongly recommended, but it's bigger than most fine-dining rooms, so walk-ins usually get a table on weekdays. The window tables at sunset, with the fountains lighting up, are the ones everyone asks for. Opens at 11 AM every day (11:30 on a handful of the quietest days of the year)."], "menu": [{"group": "Raw Bar", "items": [["Shrimp Cocktail", "Poached jumbo shrimp, citrus watermelon cocktail sauce", 20], ["Oysters on the Half Shell", "Half dozen, mignonette, lemon", 22], ["Nebula Tuna Crudo", "Ahi, black garlic, citrus shimmer", 21]]}, {"group": "To Start", "items": [["Baked Oysters", "Garlic butter, parmesan, herb crumb", 19], ["Moon Rock Burrata", "Heirloom tomato, basil oil, charcoal crisp", 18], ["Lobster Bisque", "", 14]]}, {"group": "Lunch", "items": [["Grouper Sandwich", "Blackened, slaw, brioche, fries", 24], ["Half-Pound Lobster Roll", "Warm butter or chilled, fries", 48, "sig"], ["Eclipse Burger", "Dry-aged, gruyère, onion jam", 23]]}, {"group": "Mains", "items": [["Chilean Sea Bass", "Lemongrass broth, jasmine rice", 46, "sig"], ["Seared Scallops", "Sweet corn, pancetta, brown butter", 42], ["Eclipse Filet", "8 oz, black truffle jus, dark-and-light potato", 58], ["Surf and Turf", "6 oz filet, half lobster tail, drawn butter", 72], ["Saturn Salmon", "Miso glaze, ringed with charred citrus", 38], ["Stardust Chicken", "Roasted, herbs, celestial spice", 32]]}, {"group": "Dessert", "items": [["The Black Hole", "Dark chocolate sphere, warm caramel poured at the table", 16, "sig"], ["Shooting Star Sundae", "", 14], ["Supernova Sorbet", "", 11]]}], "openQuiet": 11.5, "role": "fine"},
  {"id": "grill-market", "col": "#7c2d12", "theme": {"bg": "#fff7ed", "ink": "#2a1405", "accent": "#c2410c"}, "seats": 180, "turn": 20, "util": 1, "service": "counter", "name": "Starfield Grill Market", "font": "Cinzel:700", "park": "celestial", "area": "celestial", "land": "Celestial Park", "kind": "quick", "cuisine": "Market and grill", "price": "$$", "opened": "Early 2019", "open": 9, "close": null, "scene": "celestial", "desc": ["A big covered market at the edge of the grill lawns, built like an old-world food hall with a butcher counter, an ice case and a hot counter. Grab everything for a cookout raw (steaks, burgers, sausages, seafood, marinated skewers, buns, sides, charcoal and drinks) and take it to the Starfield Grills, or skip the work and get it cooked: brisket, ribs, rotisserie chicken, smash burgers and stacked sandwiches off the hot line.", "The menu is huge and locals know it's a little overpriced, but it's good and it's right there. Opens at 9 AM every day, and at 8 AM on most busy days."], "menu": [{"group": "Butcher Counter (raw, for the grills)", "items": [["Ribeye", "Two 12 oz steaks", 42, "sig"], ["NY Strip", "Two 12 oz steaks", 38], ["Burger Pack", "Six patties, buns, cheese", 29], ["Sausage Pack", "Bratwurst or Italian, six", 19], ["Chicken Thighs", "Marinated, two pounds", 18], ["Steak Skewers", "Marinated, eight", 28], ["Chicken Skewers", "Marinated, eight", 24], ["Shrimp Skewers", "Garlic butter, eight", 26], ["Salmon Fillets", "Two", 27], ["Hot Dog Pack", "Eight, with buns", 14]]}, {"group": "Hot Counter (cooked)", "items": [["Smoked Brisket Plate", "Half pound, two sides", 24, "sig"], ["Half Rack of Ribs", "Two sides", 26], ["Rotisserie Chicken", "Whole, or half with two sides", 22], ["Starfield Smash Burger", "Double, cheese, fries", 17], ["Brisket Sandwich", "Slaw, pickles", 16], ["Pulled Pork Sandwich", "", 14], ["Grilled Chicken Sandwich", "", 14], ["Kids Hot Dog Meal", "", 9]]}, {"group": "Sides", "items": [["Mac and Cheese", "", 7], ["Corn on the Cob", "Four", 8], ["Potato Salad", "Quart", 11], ["Coleslaw", "Quart", 9], ["Baked Beans", "", 7]]}, {"group": "Supplies & Drinks", "items": [["Charcoal", "Bag", 12], ["Grill Kit", "Tongs, foil, lighter, plates", 15], ["Cooler of Drinks", "Twelve waters or sodas", 22], ["Sweet Tea or Lemonade", "Gallon", 9]]}], "openBusy": 8, "role": "market"},
  {"id": "comet-creamery", "col": "#4338ca", "theme": {"bg": "#eef2ff", "ink": "#1e1b4b", "accent": "#6366f1"}, "seats": 140, "turn": 25, "util": 1, "service": "counter", "name": "Comet Coffee & Creamery", "font": "Cinzel:700", "park": "celestial", "area": "celestial", "land": "Celestial Park", "kind": "quick", "cuisine": "Café, coffee and ice cream", "price": "$", "opened": "Early 2019", "open": 6, "close": null, "scene": "celestial", "curve": "brunch", "desc": ["A glass-front café by the Orrery Fountain that opens the moment the park does, with indoor tables and a patio on the water. Mornings are coffee, pastries and breakfast sandwiches for the early walkers and joggers; lunch is paninis, salads and bowls; afternoons are ice cream, floats and shakes.", "It closes two hours before the park in winter and one hour before in summer."], "menu": [{"group": "Coffee", "items": [["Starlight Latte", "Vanilla and honey", 5.99, "sig"], ["Cold Brew", "", 4.99], ["Cappuccino", "", 4.99], ["Chai Latte", "", 5.49], ["Hot Chocolate", "", 4.49]]}, {"group": "Breakfast", "items": [["Bacon, Egg & Cheese Croissant", "", 8.99], ["Sunrise Burrito", "Eggs, chorizo, potato, salsa", 9.49], ["Avocado Toast", "", 8.49], ["Yogurt Parfait", "", 6.49], ["Butter Croissant", "", 4.29], ["Blueberry Muffin", "", 3.99]]}, {"group": "Lunch", "items": [["Turkey Pesto Panini", "", 11.99], ["Caprese Panini", "", 10.99], ["Chicken Caesar Wrap", "", 11.49], ["Harvest Grain Bowl", "", 12.49], ["Tomato Soup", "", 5.99]]}, {"group": "Ice Cream & Treats", "items": [["Galaxy Swirl Soft Serve", "Blackberry and vanilla", 5.99, "sig"], ["Comet Shake", "", 7.99], ["Root Beer Float", "", 6.49], ["Sundae", "", 7.49]]}], "closeEarly": [2, 1], "role": "cafe"},
  {"id": "pizza-star", "col": "#1d4ed8", "theme": {"bg": "#0f172a", "ink": "#e0e7ff", "accent": "#facc15"}, "seats": 350, "turn": 35, "util": 1, "service": "counter", "role": "pizza", "name": "Pizza Star", "font": "Cinzel:700", "park": "celestial", "area": "celestial", "land": "Celestial Park", "kind": "quick", "cuisine": "Pizza", "price": "$", "opened": "Early 2019", "open": 10.5, "close": null, "scene": "celestial", "desc": ["An old Victorian theater turned into a cosmic pizzeria, with a grinning star over the stage, red velvet booths, and pizzas made fresh in front of you. Every pie is 12 inches and easily feeds two, and nothing on the menu is over $20, so it's the go-to for families.", "Order at the counter or ahead on the app and grab any open table inside or on the patio. Open from 10:30 AM until the park closes."], "menu": [{"group": "12\" Pizzas (serve two)", "items": [["Pizza Stellare", "Roasted garlic béchamel, ricotta, pancetta, garlic confit, purple ube crust", 18.99, "sig"], ["Hawaiian Halo", "Porchetta, pineapple, citrus mostarda", 18.99], ["Rocket Ranch", "BBQ chicken, red onion, crushed potato chips", 18.99], ["Moon Mushroom", "Roasted garlic béchamel, mushrooms, truffle aioli", 18.99], ["Volcano", "Spicy soppressata, chili honey, basil", 18.99], ["Harvest Star", "Plant-based, roasted vegetables", 17.99], ["Pepperoni", "", 16.99], ["Margherita", "", 15.99]]}, {"group": "Baked Pasta & Salads", "items": [["Rigatoni Supernova", "Baked rigatoni, meat sauce, molten mozzarella", 16.99], ["Caesar Salad", "", 11.99], ["Antipasto Salad", "", 12.99]]}, {"group": "Dessert", "items": [["Chocolate Marshmallow Pie", "", 7.99], ["Lemon Cake", "", 7.49]]}]},
  /* ── Elemental Harbor (park: "harbor") ── the resort's CityWalk, ship themed */
  { id: "captains-table", hot: 1.3, lux: true, curve: "fine", park: "harbor", area: "harbor", land: "Elemental Harbor · Captain’s Point", name: "The Captain’s Table", font: "Cinzel:700", col: "#0b2545",
    theme: { bg: "#0b2545", ink: "#f3ead8", accent: "#c9a227" }, service: "host", kind: "table", cuisine: "Steak & seafood", price: "$$$$", opened: "2025", open: 17, close: [23, 23], seats: 420, turn: 95, util: .95,
    desc: [
      "The Harbor's flagship restaurant, and easily its strangest building. Whole ships hang upside down, stand on end and pass through glowing portals, and inside it feels like you're the one who's upside down. Guests are seated by a host.",
      "Dry-aged steaks, whole Maine lobster and a towering raw bar make it the most upscale table at Elemental Jacksonville. Dress is smart casual."
    ],
    menu: [
      { group: "Raw Bar", items: [["East Coast Oysters", "Half dozen, mignonette, horseradish, lemon", 24], ["West Coast Oysters", "Half dozen, cucumber mignonette", 26], ["Jumbo Shrimp Cocktail", "Four shrimp, house cocktail sauce", 26], ["Grand Seafood Tower", "Maine lobster, Alaskan king crab, shrimp, oysters, ceviche; for two to four", 145, "sig"], ["Osetra Caviar Service", "1 oz, blinis, crème fraîche, chives", 165]] },
      { group: "Starters", items: [["Lobster Bisque", "Cognac cream, chive oil", 18], ["Captain's Crab Cake", "Jumbo lump crab, Old Bay remoulade", 26], ["Tuna Tartare", "Avocado, citrus soy, crisp wonton", 26], ["Wedge Salad", "Applewood bacon, Maytag blue cheese, heirloom tomato", 16], ["Caesar Salad", "Prepared tableside", 17]] },
      { group: "From the Galley", items: [["Filet Mignon", "8 oz, center cut, red wine demi", 58], ["Dry-Aged Ribeye", "18 oz, aged 45 days", 74], ["Tomahawk for Two", "40 oz, carved tableside", 165], ["Whole Maine Lobster", "2 lb, drawn butter, lemon", 69], ["Chilean Sea Bass", "Miso glaze, baby bok choy", 52], ["Surf & Turf", "8 oz filet and a cold-water lobster tail", 92], ["Seared Scallops", "Sweet corn purée, brown butter", 48]] },
      { group: "Sides", items: [["Truffle Mashed Potatoes", "Yukon gold, black truffle butter", 14], ["Creamed Spinach", "Parmesan cream, nutmeg", 12], ["Lobster Mac & Cheese", "Cavatappi, gruyère, Maine lobster", 22], ["Charred Broccolini", "Garlic, chili", 12], ["Hand-Cut Fries", "Parmesan, herbs", 11]] },
      { group: "Dessert", items: [["Baked Alaska", "Flamed tableside", 19], ["Crème Brûlée", "Tahitian vanilla", 14], ["Chocolate Lava Cake", "Salted caramel ice cream", 15], ["Key Lime Pie", "Toasted meringue", 13]] }
    ] },
  { id: "nobu", hot: 1.15, curve: "fine", park: "harbor", area: "harbor", land: "Elemental Harbor · Lighthouse Point", name: "Nobu Elemental Harbor", font: "Shippori Mincho:700", col: "#141414", brand: true,
    theme: { bg: "#111113", ink: "#f2efe8", accent: "#b08d57" }, service: "host", kind: "table", cuisine: "Japanese", price: "$$$$", opened: "2025", open: 17, close: [23, 24], seats: 220, turn: 90, util: .97,
    desc: ["Nobu's Harbor location sits at the foot of the lighthouse with a glass dining room over the water, so every table watches the Harbor Lights fountain show. Guests are seated by a host."],
    menu: [
      { group: "Cold", items: [["Yellowtail Jalapeño", "Ponzu, cilantro", 32, "sig"], ["Tiradito", "Whitefish, cilantro, rocoto", 29], ["Toro Tartare", "Caviar, wasabi soy", 44], ["Fluke Sashimi New Style", "Hot sesame and olive oil", 28], ["Seaweed Salad", "Wakame, sesame, rice vinegar", 14]] },
      { group: "Hot", items: [["Black Cod Miso", "Nobu's signature", 48, "sig"], ["Rock Shrimp Tempura", "Creamy spicy or butter ponzu", 29], ["Wagyu Tacos", "Two", 26], ["Chicken Teriyaki", "Free-range chicken, house teriyaki, rice", 34], ["Wagyu Beef Toban Yaki", "A5 wagyu seared on a hot clay plate, wild mushrooms", 68]] },
      { group: "Sushi & Rolls", items: [["Nigiri Selection", "Chef's choice of eight", 58], ["Spicy Tuna Roll", "Bigeye tuna, chili mayo, scallion", 18], ["Toro Scallion Roll", "Fatty tuna, fresh scallion", 32], ["Yellowtail Scallion Roll", "Hamachi, scallion, sesame", 16], ["Vegetable Spring Roll", "Seasonal vegetables, ponzu", 14]] },
      { group: "Omakase & Dessert", items: [["Nobu Omakase", "Chef's tasting menu, per guest", 185], ["Bento Box", "Chocolate fondant, green tea ice cream", 16], ["Mochi Trio", "Matcha, mango and strawberry", 12]] }
    ] },
  { id: "hard-rock-cafe", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Hard Rock Cafe", font: "Oswald:600", col: "#1b1b1b", brand: true,
    theme: { bg: "#151515", ink: "#f4f4f4", accent: "#d4a017" }, service: "qr", kind: "table", cuisine: "American", price: "$$", opened: "2025", open: 11, close: [23, 24], seats: 650, turn: 55, util: .92,
    desc: ["Three floors of rock memorabilia built into the hull of an old steel freighter, with a stage for live bands every night. Grab a table, scan to order."],
    menu: [
      { group: "Starters", items: [["Classic Nachos", "Cheese, jalapeños, pico, sour cream", 18.95], ["Wings", "Buffalo or barbecue, ten", 19.95], ["Onion Ring Tower", "Beer-battered rings, chipotle ranch", 14.95], ["Tupelo Chicken Tenders", "Honey mustard, barbecue sauce", 17.95], ["Moxie Mac Bites", "Fried mac and cheese, marinara", 13.95]] },
      { group: "Burgers", items: [["Original Legendary Burger", "Cheddar, bacon, onion ring, lettuce, tomato", 21.95, "sig"], ["Smokehouse Burger", "Pulled pork, barbecue sauce, cheddar", 23.45], ["Big Cheeseburger", "Double patty, American, pickles", 20.95], ["Moving Mushroom Swiss", "Sautéed mushrooms, Swiss, garlic aioli", 21.45], ["Veggie Burger", "House black bean patty, avocado, pickled onion", 18.95]] },
      { group: "Mains", items: [["Twisted Mac & Cheese", "Chicken, peppers, parmesan", 21.95], ["Smokehouse Ribs", "Full rack, fries, slaw", 31.95], ["Grilled Salmon", "Rice, vegetables", 26.95], ["Fajitas", "Chicken or steak, sizzling", 27.95], ["Hickory-Smoked Chicken Sandwich", "Smoked chicken, bacon, cheddar, barbecue mayo", 18.95]] },
      { group: "Sweets & Drinks", items: [["Hot Fudge Brownie", "Warm brownie, vanilla ice cream, hot fudge, whipped cream", 12.95], ["New York Cheesecake", "Strawberry sauce", 11.95], ["Milkshake", "Chocolate, vanilla or strawberry", 9.95], ["Hurricane", "21+", 15.95], ["Rock Star Lemonade", "Fresh lemonade with strawberry or mango", 6.95]] }
    ] },
  { id: "cheesecake-factory", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "The Cheesecake Factory", font: "Playfair Display:700", col: "#6b3e26", brand: true,
    theme: { bg: "#fbf3e6", ink: "#3b2414", accent: "#8a5a2b" }, service: "qr", kind: "table", cuisine: "American", price: "$$", opened: "2025", open: 11, close: [23, 24], seats: 320, turn: 60, util: .9,
    desc: ["A two-level dining room with a wraparound deck over the water and the famous giant menu. Grab a table, scan to order."],
    menu: [
      { group: "Small Plates & Snacks", items: [["Avocado Egg Rolls", "Avocado, sun-dried tomato, cilantro, tamarind-cashew dip", 15.95, "sig"], ["Fried Mac & Cheese", "Crisp mac and cheese balls, marinara", 13.95], ["Crispy Brussels Sprouts", "Bacon, lemon, parmesan", 11.95], ["Buffalo Blasts", "Spicy chicken and cheese bites, blue cheese", 15.95], ["Factory Nachos", "Cheese, black beans, jalapeños, guacamole, sour cream", 16.95]] },
      { group: "Pasta", items: [["Pasta Carbonara", "Bacon, peas, garlic, parmesan cream", 23.95], ["Louisiana Chicken Pasta", "Parmesan-crusted chicken, peppers, mushrooms, spicy cream", 24.95], ["Shrimp with Angel Hair", "Garlic, tomato, basil, lemon butter", 26.95], ["Four Cheese Pasta", "Penne, ricotta, mozzarella, parmesan, romano", 19.95]] },
      { group: "Favorites", items: [["Chicken Madeira", "Mushrooms, asparagus, mashed potatoes", 26.95, "sig"], ["Shrimp Scampi", "Garlic white wine butter, linguine", 27.95], ["Fish Tacos", "Crisp fish, cabbage, chipotle cream, rice and beans", 21.95], ["Orange Chicken", "Crispy chicken, sweet orange glaze, white rice", 23.45], ["Factory Burrito Grande", "Chicken, cheese, peppers, black beans, salsa", 21.95], ["Steak Diane", "Medallions, mushroom wine sauce, mashed potatoes", 32.95]] },
      { group: "Salads & Burgers", items: [["Chinese Chicken Salad", "Crispy wontons, peanuts, sesame dressing", 19.95], ["Cobb Salad", "Chicken, bacon, egg, avocado, blue cheese", 20.45], ["Classic Burger", "Lettuce, tomato, onion, pickles, fries", 19.95]] },
      { group: "Cheesecake", items: [["Original Cheesecake", "Sour cream topping, graham crust", 10.95], ["Ultimate Red Velvet", "Layers of red velvet cake and cheesecake", 12.95], ["Fresh Strawberry", "Original cheesecake topped with glazed strawberries", 11.95], ["Godiva Chocolate", "Flourless Godiva chocolate cake and cheesecake", 12.95], ["Salted Caramel", "Caramel swirl, salted caramel mousse", 12.45]] }
    ] },
  { id: "anchor-ember", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Anchor & Ember", font: "Rye", col: "#9a3412",
    theme: { bg: "#fff4ea", ink: "#3a1c0e", accent: "#c2410c" }, service: "qr", kind: "table", cuisine: "Wood-fired pizza & Italian", price: "$$", opened: "2025", open: 17, close: [23, 24], seats: 340, turn: 45, util: .9,
    desc: ["An Elemental original in a converted dockside boathouse, built around two wood-fired ovens. Grab a table on the dock, scan to order."],
    menu: [
      { group: "Antipasti", items: [["Garlic Knots", "Parmesan, marinara", 8.99], ["Burrata", "Heirloom tomato, basil, olive oil", 15.99], ["Calamari Fritti", "Lemon aioli", 14.99], ["Meatballs al Forno", "Three, ricotta", 13.99]] },
      { group: "Wood-Fired Pizza", items: [["Margherita", "San Marzano, fior di latte, basil", 17.49], ["The Anchor", "Pepperoni, hot honey, ricotta", 19.49, "sig"], ["Harbor White", "Garlic cream, clams, lemon", 21.49], ["Funghi", "Wild mushrooms, truffle", 19.99], ["Diavola", "Spicy salami, chili oil", 19.49], ["Prosciutto & Arugula", "Prosciutto di Parma, arugula, shaved parmesan", 21.99]] },
      { group: "Pasta", items: [["Rigatoni Vodka", "Tomato cream, parmesan, basil", 19.99], ["Lobster Ravioli", "Brown butter, sage, cherry tomato", 27.49], ["Cacio e Pepe", "Spaghetti, pecorino, cracked pepper", 17.99], ["Bolognese", "Pappardelle", 21.49]] },
      { group: "Dolci & Drinks", items: [["Tiramisu", "Espresso-soaked ladyfingers, mascarpone, cocoa", 9.99], ["Nutella Calzone", "For two", 12.99], ["Cannoli", "Two", 8.99], ["Italian Soda", "Raspberry, peach or blood orange", 4.99]] }
    ] },
  { id: "shake-shack", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Shake Shack", font: "Bebas Neue", col: "#1f7a3f", brand: true,
    theme: { bg: "#f6fbf4", ink: "#1b2a1f", accent: "#1f7a3f" }, service: "counter", kind: "quick", cuisine: "Burgers", price: "$", opened: "2025", open: 17, close: [23, 24], seats: 70, turn: 15, util: 1.1,
    desc: ["Order at the counter or the kiosks and grab a seat on the harbor-side patio."],
    menu: [
      { group: "Burgers", items: [["ShackBurger", "Cheeseburger, lettuce, tomato, ShackSauce", 8.99, "sig"], ["Double ShackBurger", "Two patties, cheese, lettuce, tomato, ShackSauce", 13.29], ["SmokeShack", "Bacon, chopped cherry peppers", 10.49], ["'Shroom Burger", "Crisp portobello, cheese", 10.49], ["Hamburger", "Single patty, lettuce, tomato, pickles, onion", 7.79]] },
      { group: "Chicken & Dogs", items: [["Chicken Shack", "Crispy chicken, pickles, buttermilk herb mayo", 9.99], ["Chicken Bites", "Six", 7.29], ["Shack-cago Dog", "Relish, onion, cucumber, pickle, peppers, celery salt", 7.49]] },
      { group: "Fries", items: [["Crinkle Cut Fries", "Classic crinkle cut, sea salt", 4.79], ["Cheese Fries", "Crinkle fries, cheddar and American cheese sauce", 5.79], ["Bacon Cheese Fries", "Cheese fries, chopped applewood bacon", 7.29]] },
      { group: "Shakes & Drinks", items: [["Chocolate Shake", "Hand-spun frozen custard", 6.99], ["Harbor Sea Salt Caramel Shake", "Harbor exclusive", 7.49], ["Concrete", "Frozen custard with mix-ins", 7.29], ["Fresh Lemonade", "Made fresh daily", 4.29]] }
    ] },
  { id: "starbucks", curve: "coffee", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Gate", name: "Starbucks", font: "Josefin Sans:700", col: "#00704a", brand: true,
    theme: { bg: "#f2f8f5", ink: "#13261e", accent: "#00704a" }, service: "counter", kind: "quick", cuisine: "Coffee", price: "$", opened: "2025", open: 11, close: [22, 22], seats: 80, turn: 6, util: .75,
    desc: ["Right at the Harbor Gate, the first stop on the way in from the parking lot. Mobile ordering works here too."],
    menu: [
      { group: "Espresso", items: [["Caffè Latte", "Grande", 5.95], ["Caramel Macchiato", "Grande", 6.45], ["Peppermint Mocha", "Grande, seasonal", 6.75, "sig"]] },
      { group: "Cold", items: [["Cold Brew", "Grande", 5.45], ["Caramel Frappuccino", "Grande", 6.75], ["Strawberry Açaí Refresher", "Grande", 5.95]] },
      { group: "Bakery", items: [["Butter Croissant", "", 3.95], ["Cake Pop", "", 3.75], ["Bacon & Gruyère Egg Bites", "", 5.95]] }
    ] },
  { id: "auntie-annes", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Auntie Anne’s", font: "Pacifico", col: "#1c4d9c", brand: true,
    theme: { bg: "#f3f7fd", ink: "#13254a", accent: "#1c4d9c" }, service: "counter", kind: "quick", cuisine: "Pretzels", price: "$", opened: "2025", open: 11, close: [23, 23], seats: 60, turn: 5, util: .9,
    desc: ["Hand-rolled pretzels baked fresh all day, right on the boardwalk."],
    menu: [
      { group: "Pretzels", items: [["Original Pretzel", "Hand-rolled, buttered, salted", 5.49, "sig"], ["Cinnamon Sugar Pretzel", "Buttered and rolled in cinnamon sugar", 5.99], ["Pepperoni Pretzel", "Wrapped around pepperoni slices", 6.99], ["Jalapeño Pretzel", "Topped with jalapeño slices", 5.99], ["Pretzel Dog", "All-beef hot dog wrapped in pretzel dough", 6.49]] },
      { group: "Nuggets & Bites", items: [["Original Pretzel Nuggets", "Bite-size, salted, buttered", 6.49], ["Cinnamon Sugar Nuggets", "Bite-size, cinnamon sugar", 6.49], ["Mini Pretzel Dogs", "Ten mini dogs", 7.49]] },
      { group: "Dips", items: [["Cheese Dip", "Warm cheddar cheese sauce", 1.29], ["Sweet Glaze Dip", "Vanilla icing", 1.29], ["Marinara", "Warm tomato dipping sauce", 1.29]] },
      { group: "Drinks", items: [["Lemonade", "Fresh, in a souvenir cup", 4.29], ["Frozen Mixed Lemonade", "Strawberry or blue raspberry", 5.49]] }
    ] },
  { id: "ben-jerrys", curve: "sweets", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Ben & Jerry’s", font: "Chewy", col: "#2b6cb0", brand: true,
    theme: { bg: "#f2f7fd", ink: "#1a2b44", accent: "#2b6cb0" }, service: "counter", kind: "quick", cuisine: "Ice cream", price: "$", opened: "2025", open: 11, close: [23, 23], seats: 70, turn: 5, util: .9,
    desc: ["Scoops, sundaes and shakes on the boardwalk. Lines grow on hot nights."],
    menu: [
      { group: "Scoops", items: [["One Scoop", "Cherry Garcia, Phish Food, Half Baked, Chunky Monkey and more", 5.99], ["Two Scoops", "Mix any two flavors", 7.99], ["Waffle Cone", "Add", 1.5]] },
      { group: "Sundaes & Shakes", items: [["Vermonster", "20 scoops, for the table", 39.99, "sig"], ["Brownie Sundae", "Warm brownie, two scoops, hot fudge, whipped cream", 9.99], ["Banana Split", "Three scoops, banana, toppings", 10.49], ["Milkshake", "Any flavor", 8.49]] },
      { group: "Pints", items: [["Take-Home Pint", "Any flavor in the freezer", 9.49]] }
    ] },
  { id: "compass-rose", hot: 1.05, curve: "bar", park: "harbor", area: "harbor", land: "Elemental Harbor · The Mariner", name: "Compass Rose Rooftop", font: "Josefin Sans:600", col: "#1e3a5f",
    theme: { bg: "#13233b", ink: "#eef2f7", accent: "#d6b36a" }, service: "host", kind: "bar", cuisine: "Rooftop bar & small plates", price: "$$$", opened: "2025", open: 16, close: [26, 26], seats: 240, turn: 70, util: .88,
    desc: ["A rooftop lounge on the top deck of The Mariner with the best view of the Harbor Lights show and Elemental Lands on the horizon. Hosts seat you at the rail when space opens. 21+ after 9 PM, open until 2 AM."],
    menu: [
      { group: "Signature Cocktails", items: [["Compass Rose Spritz", "Aperol, prosecco, blood orange", 16, "sig"], ["Harbor Old Fashioned", "Bourbon, smoked maple", 17], ["Lighthouse Martini", "Gin or vodka, lemon twist", 18], ["North Star Margarita", "Tequila, prickly pear", 16], ["Sunset Paloma", "Tequila, grapefruit, lime, soda", 15]] },
      { group: "Wine & Champagne", items: [["Champagne", "Glass", 22], ["Rosé", "Glass", 15], ["Sauvignon Blanc", "Glass", 14], ["Bottle of Champagne", "Veuve Clicquot", 120]] },
      { group: "Small Plates", items: [["Truffle Fries", "Parmesan, white truffle oil", 12], ["Tuna Crudo", "Citrus, chili, olive oil", 19], ["Wagyu Sliders", "Three", 21], ["Shrimp Tacos", "Two", 17], ["Charcuterie Board", "Cured meats, cheeses, honeycomb, crostini", 26]] },
      { group: "Zero-Proof", items: [["Garden Spritz", "Cucumber, elderflower, soda", 9], ["Citrus Tonic", "Grapefruit, rosemary, tonic", 8]] }
    ] },
  { id: "krakens-cove", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Kraken’s Cove", font: "Pirata One", col: "#0f5e6e",
    theme: { bg: "#06303a", ink: "#eafcff", accent: "#ff8a3d" }, service: "qr", kind: "table", cuisine: "Family & teen hangout", price: "$$", opened: "2025", open: 11, close: [23, 24], seats: 380, turn: 50, util: .9,
    desc: ["An Elemental original built for kids and teens, in the flooded hold of a ship that a giant kraken has wrapped itself around. Tentacles move through the dining room, a storm rolls in every 30 minutes, and every table has a screen for trivia and treasure hunts against the rest of the room.",
      "Big shareable pizzas, loaded fries, burgers and towering milkshakes, plus a teen lounge in the back with arcade games and booths. Find a seat and scan to order."],
    menu: [
      { group: "Share Plates", items: [["Kraken Fries", "Loaded with cheese sauce, bacon and ranch, enough for four", 16, "sig"], ["Treasure Chest Nachos", "Chips, queso, chicken, salsa, guac", 17], ["Mozzarella Sticks", "Marinara", 12], ["Boneless Wings", "Buffalo, BBQ or honey garlic", 15]] },
      { group: "Big Eats", items: [["Captain's Cheeseburger", "Double patty, cheddar, pickles, special sauce, fries", 18], ["Shipwreck Pizza", "16-inch, pepperoni, sausage, peppers, onions", 26], ["Cheese Pizza", "16-inch", 22], ["Crispy Chicken Sandwich", "Pickles, honey mustard, fries", 16], ["Mac & Cheese Bowl", "Topped with crushed cheese crackers", 14]] },
      { group: "Kids", items: [["Chicken Tenders", "With fries or fruit", 11], ["Mini Burgers", "Two sliders and fries", 11], ["Kids Pizza", "Personal cheese pizza", 10]] },
      { group: "Shakes & Drinks", items: [["Ink Shake", "Black cookies-and-cream shake with a candy tentacle", 12, "sig"], ["Treasure Shake", "Strawberry, gold sprinkles, cotton candy", 12], ["Ocean Slushie", "Blue raspberry, glows under the lights", 8], ["Fountain Soda", "Free refills", 5]] }
    ] },
  { id: "bubba-gump", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Bubba Gump Shrimp Co.", font: "Oswald:600", col: "#1d5f8a", brand: true, close: [23, 24],
    theme: { bg: "#f1f7fb", ink: "#12283a", accent: "#1d5f8a" }, service: "qr", kind: "table", cuisine: "Seafood", price: "$$", opened: "2025", open: 11, seats: 380, turn: 55, util: .9,
    desc: ["Shrimp every way you can think of, in a shrimp-boat dock house with a deck right on the lagoon. Grab a table, scan to order."],
    menu: [
      { group: "Shrimp", items: [["Shrimper's Net Catch", "Peel-and-eat shrimp, Cajun spice", 22.99, "sig"], ["Bubba's Far Out Dip", "Spinach, shrimp, cheese", 16.99], ["Coconut Shrimp", "Mango sauce", 21.99], ["Shrimp Po' Boy", "Fried shrimp, lettuce, tomato, remoulade", 19.49], ["Scampi Shrimp", "Garlic butter, white wine, linguine", 23.99]] },
      { group: "Mains", items: [["Shrimp Mac & Cheese", "Cavatappi, three cheeses, sautéed shrimp", 22.99], ["Fish & Chips", "Beer-battered cod, fries, tartar sauce", 21.49], ["Dixie Fried Chicken", "Buttermilk fried, mashed potatoes, gravy", 20.99], ["Mama Blue's Shrimp & Chicken", "Grilled shrimp and chicken, rice, Cajun butter", 24.49], ["Bourbon Street Mahi", "Blackened mahi, bourbon glaze, rice", 26.99]] },
      { group: "Sweets & Drinks", items: [["Strawberry Shortcake", "Fresh strawberries, whipped cream", 10.99], ["Chocolate Chip Cookie Sundae", "Warm skillet cookie, vanilla ice cream", 10.99], ["Lemonade", "Souvenir cup", 7.99]] }
    ] },
  { id: "margaritaville", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Jimmy Buffett’s Margaritaville", font: "Kaushan Script", col: "#0e8f8a", brand: true, close: [24, 26],
    theme: { bg: "#effaf8", ink: "#103a38", accent: "#0e8f8a" }, service: "qr", kind: "table", cuisine: "Island American", price: "$$", opened: "2025", open: 11, seats: 720, turn: 60, util: .9,
    desc: ["A three-level island party with a volcano that erupts margaritas, live music every night and dancing late. Grab a table, scan to order. Stays open until 2 AM on Fridays and Saturdays."],
    menu: [
      { group: "Island Eats", items: [["Cheeseburger in Paradise", "American cheese, lettuce, tomato, Heinz 57", 19.99, "sig"], ["Jerk Chicken Bowl", "Jerk chicken, rice and beans, mango salsa", 21.49], ["Fish Tacos", "Crisp fish, cabbage, chipotle cream, rice and beans", 19.99], ["Volcano Nachos", "Chips, queso, jalapeños, pico, sour cream", 18.49], ["Coconut Shrimp", "Coconut crust, sweet chili mango sauce", 19.49], ["Key West Chicken Sandwich", "Grilled chicken, key lime mayo, avocado", 18.49]] },
      { group: "Drinks", items: [["Who's to Blame Margarita", "21+", 15.99], ["Frozen Rum Runner", "21+", 14.99], ["Landshark Lager", "21+", 9.49], ["Virgin Piña Colada", "Pineapple, coconut, no rum", 8.99]] },
      { group: "Dessert", items: [["Key Lime Pie", "Graham crust, toasted meringue", 9.99], ["Chocolate Volcano", "Molten chocolate cake, vanilla ice cream", 10.49]] }
    ] },
  { id: "fogo", hot: 1.0, curve: "fine", park: "harbor", area: "harbor", land: "Elemental Harbor · Lighthouse Point", name: "Fogo de Chão", font: "Cinzel:700", col: "#7a1f1f", brand: true, close: [22, 23],
    theme: { bg: "#1f1111", ink: "#f6ece4", accent: "#d9a35b" }, service: "host", kind: "table", cuisine: "Brazilian steakhouse", price: "$$$$", opened: "2025", open: 12, seats: 500, turn: 95, util: .93,
    desc: ["A Brazilian churrascaria where gaucho chefs carve fire-roasted meats tableside until you flip your card to red. Guests are seated by a host."],
    menu: [
      { group: "Full Churrasco", items: [["Full Churrasco Experience", "Unlimited tableside meats and the Market Table, per guest", 64.95, "sig"], ["Lunch Churrasco", "Weekdays until 3 PM", 44.95], ["Market Table Only", "Salads, cheeses, cured meats, feijoada", 34.95]] },
      { group: "Featured Cuts", items: [["Picanha", "Prime part of the top sirloin", 0], ["Fraldinha", "Bottom sirloin", 0], ["Cordeiro", "Lamb chops", 0], ["Frango", "Bacon-wrapped chicken", 0]] },
      { group: "Add-ons", items: [["Wagyu Ribeye", "Carved tableside", 39], ["Seafood Tower", "Lobster, shrimp, crab, oysters", 79], ["Lobster Tail", "Cold-water tail, drawn butter", 29]] },
      { group: "Dessert & Drinks", items: [["Papaya Cream", "Fresh papaya blended with vanilla ice cream, cassis", 11], ["Tres Leches", "Three-milk sponge cake", 12], ["Caipirinha", "21+", 15]] }
    ] },
  { id: "saltwater", hot: 0.95, curve: "fine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Saltwater Oyster House", font: "Playfair Display:700", col: "#244c5a", close: [23, 23],
    theme: { bg: "#f2f6f7", ink: "#12262d", accent: "#244c5a" }, service: "host", kind: "table", cuisine: "Oysters & seafood", price: "$$$", opened: "2025", open: 15, seats: 180, turn: 75, util: .93,
    desc: ["An Elemental original in a white-tiled fish market at the end of the docks. Oysters from both coasts, whole fish and an ice-cold martini bar. Seated by a host."],
    menu: [
      { group: "Raw Bar", items: [["Oyster Dozen", "Chef's mix of six varieties", 39, "sig"], ["Shrimp Cocktail", "Jumbo shrimp, cocktail sauce", 21], ["Crudo of the Day", "Chef's pick from the morning catch", 24], ["Littleneck Clams", "Half dozen", 18]] },
      { group: "Starters", items: [["New England Clam Chowder", "Cream, potato, bacon, oyster crackers", 12], ["Fried Ipswich Clams", "Whole-belly clams, tartar sauce", 19], ["Crab Louie", "Dungeness crab, egg, avocado, Louie dressing", 24]] },
      { group: "Mains", items: [["Whole Grilled Branzino", "Lemon, herbs", 44], ["Lobster Roll", "Hot with butter or cold with mayo", 36], ["Seafood Linguine", "Shrimp, clams, mussels, white wine", 34], ["Fish & Chips", "Beer-battered cod", 27]] },
      { group: "Martini Bar", items: [["Classic Martini", "21+", 17], ["Dirty Martini", "21+", 17], ["Espresso Martini", "21+", 18]] }
    ] },
  { id: "mcdonalds", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Gate", name: "McDonald’s", font: "Oswald:600", col: "#da291c", brand: true, close: [27, 27],
    theme: { bg: "#da291c", ink: "#fff8e1", accent: "#ffc72c" }, service: "counter", kind: "quick", cuisine: "Fast food", price: "$", opened: "2025", open: 11, seats: 400, draw: 260, turn: 8, util: 1, maxWait: 20,
    desc: ["A huge two-story McDonald’s by the Harbor Gate with rows of kiosks, two kitchens, a walk-up window, a harbor-view upstairs and a patio. It moves more people an hour than anywhere else at the Harbor. It stays open until the Harbor closes, so it’s where the late crowd ends up after midnight."],
    menu: [
      { group: "Burgers", items: [["Big Mac", "Two patties, special sauce, lettuce, cheese", 7], ["Quarter Pounder with Cheese", "Fresh beef, onions, pickles", 7.5], ["Double Cheeseburger", "", 4]] },
      { group: "Chicken", items: [["10 pc Chicken McNuggets", "With two sauces", 6.5], ["McCrispy", "Crispy chicken sandwich", 6.5]] },
      { group: "Sides & Sweets", items: [["Large Fries", "", 4.5], ["McFlurry", "Oreo or M&M’s", 5], ["Apple Pie", "", 2]] },
      { group: "Drinks", items: [["Soft Drink", "Any size", 2.5], ["Iced Coffee", "", 3.5]] }
    ] },
  { id: "cantina", curve: "dine", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Cantina del Puerto", font: "Rye", col: "#b45309", close: [24, 26],
    theme: { bg: "#fff6ea", ink: "#3b1f08", accent: "#b45309" }, service: "qr", kind: "table", cuisine: "Coastal Mexican", price: "$$", opened: "2025", open: 16, seats: 300, turn: 50, util: .9,
    desc: ["An Elemental original port cantina with a mezcal bar, mariachi on weekends and the Harbor's busiest patio after dark. Scan to order. Open until 2 AM on Fridays and Saturdays."],
    menu: [
      { group: "Tacos", items: [["Baja Shrimp Tacos", "Beer-battered shrimp, cabbage, chipotle crema", 17.49, "sig"], ["Carnitas Tacos", "Slow-cooked pork, onion, cilantro, salsa verde", 15.99], ["Grilled Fish Tacos", "Mahi, cabbage, chipotle crema", 16.99], ["Birria Tacos", "Consommé", 17.99]] },
      { group: "Plates", items: [["Ceviche Tostadas", "Lime-cured shrimp, avocado, chile", 15.99], ["Carne Asada Platter", "Grilled steak, rice, beans, tortillas", 26.99], ["Queso Fundido", "Melted Oaxaca cheese, chorizo, tortillas", 12.99], ["Enchiladas Verdes", "Chicken, tomatillo salsa, crema", 18.99], ["Chips & Guacamole", "Made to order", 11.99]] },
      { group: "Drinks", items: [["Mezcal Margarita", "21+", 15], ["Michelada", "21+", 12], ["Horchata", "Rice, cinnamon, vanilla", 5.49], ["Jamaica Agua Fresca", "Hibiscus, lime", 5.49]] }
    ] },
  { id: "galley", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Market", name: "The Galley Food Hall", font: "Bebas Neue", col: "#374151", close: [23, 24],
    theme: { bg: "#f6f5f2", ink: "#1f2328", accent: "#b45309" }, service: "counter", kind: "quick", cuisine: "Food hall", price: "$", opened: "2025", open: 16, seats: 520, turn: 12, util: .85,
    desc: ["Ten stalls under one roof in an old ship-repair shed: ramen, poke, Greek, Korean barbecue, Indian, rotisserie chicken and more. Order at any counter and grab a seat at the long tables."],
    menu: [
      { group: "Anchor Ramen", items: [["Tonkotsu Ramen", "Pork broth, chashu, soft egg, scallion", 16.99, "sig"], ["Spicy Miso Ramen", "Miso broth, ground pork, chili oil, corn", 16.99]] },
      { group: "Tide Poke", items: [["Salmon Poke Bowl", "Salmon, rice, avocado, edamame, ponzu", 16.49], ["Ahi Poke Bowl", "Ahi tuna, rice, cucumber, spicy mayo", 17.49]] },
      { group: "Aegean Grill", items: [["Chicken Gyro Plate", "Rice, salad, pita, tzatziki", 15.99], ["Falafel Wrap", "Hummus, tahini, pickled vegetables", 13.49]] },
      { group: "Seoul Port", items: [["Korean BBQ Bowl", "Bulgogi beef, rice, kimchi, egg", 16.99], ["Korean Fried Chicken", "Sweet and spicy glaze, pickled radish", 15.49]] },
      { group: "Spice Route", items: [["Butter Chicken", "Tomato cream sauce, basmati rice, naan", 16.49], ["Chana Masala", "Chickpea curry, rice, naan", 13.99]] },
      { group: "Rotisserie Row", items: [["Half Rotisserie Chicken", "Herb-roasted, two sides", 17.49], ["Rotisserie Chicken Sandwich", "Pulled chicken, garlic aioli, arugula", 14.49]] },
      { group: "Sweets", items: [["Churro Bites", "Cinnamon sugar, chocolate sauce", 6.99], ["Gelato", "Two flavors", 6.49]] }
    ] },
  { id: "raising-canes", curve: "counter", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Gate", name: "Raising Cane’s", font: "Oswald:600", col: "#c8102e", brand: true, close: [24, 26],
    theme: { bg: "#fff5f5", ink: "#3a0b13", accent: "#c8102e" }, service: "counter", kind: "quick", cuisine: "Chicken fingers", price: "$", opened: "2025", open: 11, seats: 120, turn: 12, util: .85,
    desc: ["Chicken fingers, Cane's sauce and Texas toast. Open late for the after-party crowd."],
    menu: [
      { group: "Combos", items: [["The Box Combo", "4 fingers, fries, slaw, Texas toast, Cane's sauce, drink", 13.29, "sig"], ["3 Finger Combo", "Three fingers, fries, Texas toast, Cane's sauce, drink", 11.49], ["Caniac Combo", "6 fingers, fries, slaw, toast, 2 sauces, large drink", 16.49], ["Kids Combo", "Two fingers, fries, Cane's sauce, kids drink", 7.49]] },
      { group: "Extras", items: [["Chicken Finger", "Single", 2.49], ["Cane's Sauce", "Extra", 0.79], ["Fresh-Squeezed Lemonade", "Squeezed in house daily", 3.99]] }
    ] },
  { id: "voodoo", curve: "sweets", park: "harbor", area: "harbor", land: "Elemental Harbor · The Docks", name: "Voodoo Doughnut", font: "Permanent Marker", col: "#d6336c", brand: true, close: [26, 26],
    theme: { bg: "#fff1f6", ink: "#3d0d1f", accent: "#d6336c" }, service: "counter", kind: "quick", cuisine: "Doughnuts", price: "$", opened: "2025", open: 11, seats: 70, turn: 6, util: .85,
    desc: ["Weird and wonderful doughnuts, open right up until the Harbor closes at 2 AM."],
    menu: [
      { group: "Doughnuts", items: [["Voodoo Doll", "Raspberry filling, chocolate, pretzel stake", 4.75, "sig"], ["Bacon Maple Bar", "Maple frosting, two strips of bacon", 4.95], ["Captain My Captain", "Harbor exclusive, Cap'n Crunch", 4.95], ["Old Dirty Bastard", "Chocolate, Oreos, peanut butter", 4.95], ["Grape Ape", "Vanilla frosting, grape powder", 4.25], ["Classic Glazed", "Raised and glazed", 2.75]] },
      { group: "Boxes", items: [["Half Dozen", "Mixed", 16], ["Dozen", "Mixed", 28]] }
    ] },
  { id: "cinnabon", curve: "sweets", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "Cinnabon", font: "Pacifico", col: "#5b2c83", brand: true, close: [23, 23],
    theme: { bg: "#f7f2fb", ink: "#2a1340", accent: "#5b2c83" }, service: "counter", kind: "quick", cuisine: "Cinnamon rolls", price: "$", opened: "2025", open: 11, seats: 60, turn: 5, util: .85,
    desc: ["Warm cinnamon rolls and BonBites next to the fountain lagoon."],
    menu: [
      { group: "Rolls", items: [["Classic Roll", "Cinnamon roll with cream cheese frosting", 5.99, "sig"], ["Caramel PecanBon", "Caramel frosting, roasted pecans", 6.99], ["Chocobon", "Chocolate sauce over a classic roll", 6.49], ["MiniBon", "A smaller classic roll", 4.49]] },
      { group: "Bites", items: [["BonBites", "Four", 5.49], ["Center of the Roll", "Just the gooey middle", 6.99]] },
      { group: "Drinks", items: [["Chillatta", "Frozen blended coffee drink", 5.99], ["Cold Brew", "Slow-steeped, over ice", 4.49], ["Coffee", "Fresh brewed", 3.49]] }
    ] },
  { id: "crumbl", curve: "sweets", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Market", name: "Crumbl", font: "Chewy", col: "#ef5da8", brand: true, close: [23, 24],
    theme: { bg: "#fff3f9", ink: "#3d1027", accent: "#d63f8c" }, service: "counter", kind: "quick", cuisine: "Cookies", price: "$", opened: "2025", open: 11, seats: 50, turn: 4, util: .85,
    desc: ["Warm and chilled cookies in Crumbl's pink boxes. The Harbor keeps one set four-cookie lineup, including a Harbor-only sea salt caramel cookie."],
    menu: [
      { group: "The Weekly Lineup", items: [["Milk Chocolate Chip", "Warm, with milk chocolate chips", 4.99, "sig"], ["Pink Sugar", "Chilled almond sugar cookie with pink frosting", 4.99], ["Harbor Sea Salt Caramel", "Only at the Harbor", 5.49], ["Cookies & Cream", "Chilled, crushed Oreo frosting", 4.99]] },
      { group: "Boxes", items: [["4-Pack", "Any four from this week's lineup", 18.99], ["6-Pack", "Any six", 26.99], ["Party Box", "12 cookies", 49.99]] },
      { group: "Drinks", items: [["Ice-Cold Milk", "Whole or chocolate", 2.99]] }
    ] },
  { id: "tidepool-tea", curve: "sweets", park: "harbor", area: "harbor", land: "Elemental Harbor · Harbor Market", name: "Tidepool Tea Co.", font: "Fredoka:700", col: "#0f766e", close: [23, 24],
    theme: { bg: "#effbf9", ink: "#0d2f2b", accent: "#0f766e" }, service: "counter", kind: "quick", cuisine: "Boba & tea", price: "$", opened: "2025", open: 11, seats: 50, turn: 5, util: .85,
    desc: ["An Elemental original boba bar with drinks layered to look like tidepools."],
    menu: [
      { group: "Milk Teas", items: [["Tidepool Brown Sugar Milk Tea", "Layered to look like a tidepool", 7.49, "sig"], ["Classic Black Milk Tea", "Assam black tea, milk", 5.99], ["Taro Milk Tea", "Creamy taro, jasmine tea", 6.49], ["Ube Latte", "Purple yam, milk, a little sweet", 7.29]] },
      { group: "Fruit Teas", items: [["Mango Passion Fruit Tea", "Green tea, mango, passion fruit", 6.99], ["Strawberry Lychee Tea", "Jasmine tea, strawberry, lychee", 6.99]] },
      { group: "Toppings", items: [["Boba", "Brown sugar tapioca pearls", 0.75], ["Lychee Jelly", "Sweet lychee cubes", 0.75], ["Cheese Foam", "Salty-sweet cream cap", 1.25]] }
    ] },
  { id: "brass-anchor", curve: "bar", park: "harbor", area: "harbor", land: "Elemental Harbor · The Promenade", name: "The Brass Anchor", font: "Cinzel:700", col: "#8a6d1c", close: [26, 26],
    theme: { bg: "#1b1509", ink: "#f6eedc", accent: "#d9b44a" }, service: "qr", kind: "bar", cuisine: "Dueling piano bar", price: "$$", opened: "2025", open: 17, seats: 260, turn: 80, util: .88,
    desc: ["Two grand pianos, nonstop requests and the loudest sing-alongs at the resort. 21+ after 9 PM. Open until 2 AM."],
    menu: [
      { group: "Drinks", items: [["Anchor Hurricane", "21+", 15, "sig"], ["Draft Beer", "21+", 9], ["Bucket of Five", "21+", 32], ["Long Island Iced Tea", "21+", 15], ["Request Ticket", "Tip the pianists to play your song", 5]] },
      { group: "Bites", items: [["Soft Pretzel", "Beer cheese", 11], ["Wings", "Buffalo or garlic parmesan, ten", 15], ["Loaded Tots", "Cheese, bacon, sour cream, scallion", 12], ["Sliders", "Three", 14]] }
    ] },
  { id: "mainsail", curve: "club", park: "harbor", area: "harbor", land: "Elemental Harbor · Lighthouse Point", name: "Mainsail", font: "Bebas Neue", col: "#4c1d95", close: [26, 26],
    theme: { bg: "#140a26", ink: "#efe9ff", accent: "#c084fc" }, service: "host", kind: "bar", cuisine: "Nightclub", price: "$$$", opened: "2025", open: 21, seats: 900, turn: 150, util: .9,
    desc: ["The Harbor's nightclub, built inside a giant sail-shaped hall on the water with world-famous DJs on weekends. 21+, cover charge after 10 PM, doors close at 2 AM."],
    menu: [
      { group: "Bottle Service", items: [["Champagne Bottle", "Moët & Chandon", 225, "sig"], ["Premium Vodka Bottle", "Grey Goose with mixers", 350], ["Tequila Bottle", "Don Julio 1942 with mixers", 375]] },
      { group: "Bar", items: [["Cocktails", "House cocktails", 18], ["Beer", "Domestic and import", 10], ["Energy Drink", "Red Bull or sugar-free", 8], ["Water", "Bottled", 5]] },
      { group: "Entry", items: [["Cover", "Fri and Sat after 10 PM", 30], ["Table Reservation", "Minimum spend applies", 500]] }
    ] }

],

/* Elemental Harbor shops: mostly big-name brands, plus a few Elemental stores */
shops: [
  { id: "cargo-hold", cap: 1100, name: "The Cargo Hold", font: "Bungee", col: "#1d3b53", cat: "Elemental", elemental: true, sig: true, desc: "The biggest shop at Elemental Harbor and the resort's ultimate park store, filling a three-level converted cargo terminal. Every land in Elemental Lands and BETA has its own section, with ride merch, character plush, ears and hats, apparel, collectible pins, drinkware and home goods, plus park-day essentials like ponchos, sunscreen, cooling towels, phone chargers and autograph books. Buy something in the parks and you can have it sent here to pick up on your way out." },
  { id: "emporium", cap: 600, name: "Elemental Harbor Emporium", font: "Cinzel:700", col: "#0b2545", cat: "Elemental", elemental: true, desc: "Elemental's flagship apparel store, two decks inside an old customs house: the full Elemental clothing line, designer collaborations, Harbor exclusives and limited releases." },
  { id: "chart-house", cap: 80, name: "The Chart House Gallery", font: "Playfair Display:700", col: "#334155", cat: "Elemental", elemental: true, desc: "Limited-edition art prints, concept art and signed pieces from Elemental's designers, plus custom framing." },
  { id: "lighthouse-gifts", cap: 90, name: "Lighthouse Gifts", font: "Cinzel:700", col: "#b23a3a", cat: "Gifts", elemental: true, desc: "Inside the base of the lighthouse: lighthouse lamps, keychains, ornaments and Harbor Lights night-light souvenirs." },
  { id: "message-bottle", cap: 60, name: "Message in a Bottle", font: "Kaushan Script", col: "#0f766e", cat: "Gifts", desc: "Fill a bottle with colored sand and a handwritten note, or get any souvenir engraved while you wait." },
  { id: "sea-glass", cap: 70, name: "The Sea Glass Shop", font: "Josefin Sans:600", col: "#2c7a8c", cat: "Gifts", desc: "Handmade sea glass jewelry, Florida artisan pieces, candles and coastal home goods." },
  { id: "louis-vuitton", cap: 60, name: "Louis Vuitton", font: "Cormorant SC:700", col: "#5b4636", cat: "Luxury", desc: "Leather goods, travel trunks and ready-to-wear." },
  { id: "rolex", cap: 35, name: "Rolex", font: "Cormorant SC:700", col: "#0d4d2f", cat: "Luxury", desc: "Official Rolex boutique." },
  { id: "tiffany", cap: 60, name: "Tiffany & Co.", font: "Cormorant SC:700", col: "#0abab5", cat: "Luxury", desc: "Jewelry, watches and gifts." },
  { id: "apple", cap: 300, close: 22, name: "Apple", font: "Josefin Sans:600", col: "#3a3a3c", cat: "Tech & Toys", desc: "iPhone, Mac, accessories and the Genius Bar." },
  { id: "lego", cap: 250, name: "LEGO Store", font: "Bebas Neue", col: "#d01012", cat: "Tech & Toys", desc: "Sets, the Pick a Brick wall and a giant LEGO tall ship in the window." },
  { id: "build-a-bear", cap: 120, close: 22, name: "Build-A-Bear Workshop", font: "Chewy", col: "#c2185b", cat: "Tech & Toys", desc: "Make your own bear, with a Harbor sailor outfit you can only get here." },
  { id: "vineyard-vines", cap: 90, name: "vineyard vines", font: "Josefin Sans:600", col: "#1f4e8c", cat: "Fashion", desc: "Coastal clothing that fits right in at the Harbor." },
  { id: "hollister", cap: 220, name: "Hollister", font: "Josefin Sans:700", col: "#7a1f2b", cat: "Fashion", desc: "Southern California surf style: tees, hoodies, jeans and swimwear, with a beachy dark-wood store and its own playlist." },
  { id: "sperry", cap: 70, name: "Sperry", font: "Oswald:600", col: "#6b4423", cat: "Fashion", desc: "Boat shoes and deck shoes." },
  { id: "lululemon", cap: 110, name: "lululemon", font: "Josefin Sans:600", col: "#b71c1c", cat: "Fashion", desc: "Athletic wear and accessories." },
  { id: "nike", cap: 200, name: "Nike", font: "Oswald:600", col: "#111111", cat: "Fashion", desc: "Shoes, apparel and gear." },
  { id: "ray-ban", cap: 50, close: 22, name: "Ray-Ban", font: "Kaushan Script", col: "#8b1a1a", cat: "Fashion", desc: "Sunglasses for Florida sun." },
  { id: "pandora", cap: 60, name: "Pandora", font: "Cormorant SC:700", col: "#7a5c61", cat: "Fashion", desc: "Charms, bracelets and rings, with Elemental Harbor charms." },
  { id: "sephora", cap: 180, name: "Sephora", font: "Josefin Sans:700", col: "#111111", cat: "Beauty & Sweets", desc: "Makeup, skincare and fragrance." },
  { id: "itsugar", cap: 260, name: "IT’SUGAR", font: "Chewy", col: "#e91e63", cat: "Beauty & Sweets", desc: "Three floors of candy, giant gummies and sweets." }
],
harbor: {
  opened: "2025", where: "Just north of Elemental Lands, across the lagoon from Element Water",
  about: "Elemental Harbor is the resort's CityWalk: a brand new, futuristic take on a classic harbor. You come in through a glass pavilion with a ship's anchor on the roof, and the whole circle opens up in front of you: dock-style stands stepping down to the water, a working lighthouse, and a full-size tall ship in the lagoon that changes colors during the Harbor Lights show. Boats from the other resorts tie up beside the lighthouse, and buses and rideshares stop right outside the entrance. The ship is just for show, so nobody goes on board. It's free to visit, no park ticket needed. Nothing opens before 11 AM. It closes at 1 AM on quieter nights, 2 AM on busy ones and 3 AM on a few huge nights a year, like New Year's Eve and the Fourth of July. When it gets close to its limit of about 12,000 people, security holds new arrivals at the gates. After sunset there's a light show over the lagoon every 30 minutes until midnight.",
  show: { name: "Harbor Lights", length: 12, text: "Fountains, lights and music across the lagoon, every 30 minutes after sunset." },
  // Elemental's own LED trampoline park, added in mid-2026 to give the Harbor more to do and take pressure off the parks
  // Elemental's own giant indoor adventure park, added in mid-2026 to give the Harbor more to do and take pressure off the parks
  launchZone: { id: "launch-zone", name: "Elemental Launch Zone", font: "Orbitron:800", opened: "Mid 2026", cap: 1400, every: 30, open: 11, close: 24,
    passes: [
      ["Day Pass", "Weekdays before 4 PM: 2-hour sessions, or stay all afternoon", "$59 · 2 hours or $89 · until 4 PM"],
      ["Prime Time", "After 4 PM, weekends and holidays: 90-minute sessions only", "$69"],
      ["Late Launch", "9 PM to midnight, 16 and up, music and the full light show", "$55"],
      ["Birthday Party", "Up to 12 guests, a private party deck, food and a host", "From $749"]
    ],
    desc: ["Elemental's own giant indoor adventure park: LED trampoline fields that light up under your feet, enclosed tube slides and drop slides, a three-story obstacle course, wall-run lanes, ninja courses, dodgeball, climbing walls and a huge foam pit, all synced to music and light shows. Think Xtreme Action Park, built bigger.",
      "Up to 1,400 people can be inside at once. Entry is by timed session, starting every 30 minutes, and which passes are on sale depends on the time of day: longer sessions on quiet weekday afternoons, shorter ones at prime time. It's open 11 AM to midnight every day, hosts a lot of birthday parties, and on rainy afternoons and busy nights sessions can sell out for a few hours, so you book the next one with room instead of standing in a line."] }
},

/* Elemental L.A. Resort (from the Notion pages). First slice: resort home, Elemental Universe and its
   worlds, attractions, hotels and districts. Live waits come in a later slice; "typical" waits are from Notion. */
la: {
  name: "Elemental L.A. Resort", place: "Los Angeles, California", opened: "Early 2026",
  about: "Elemental's second resort and its first outside Florida: Elemental Universe, five hotels, two entertainment districts and Celestial City, all tied together by walkways, trams and aerial lifts so you never leave the resort's transportation network.",
  park: { name: "Elemental Universe", about: "Four themed universes, each in its own corner around Celestial City. You enter every universe through its own portal, and a fingerprint scan links to your ticket so you can hop back in all day. The layout spreads crowds out well, though walks between worlds can take about five minutes." },
  worlds: [
    { id: "celestial", name: "Celestial City", font: "Cinzel:700", col: "#4c2a9a", col2: "#0e1b4d", hub: true, desc: "The open-entry heart of the resort and the park: celestial architecture, grand plazas, gardens and fountains, with restaurants, shops, indoor skydiving and family activity centers. Portals to every universe start here." },
    { id: "galaxys-edge", name: "Star Wars: Galaxy’s Edge", font: "Oswald:600", col: "#8a4b2a", col2: "#2b1a12", desc: "Black Spire Outpost on the planet Batuu, with Blackspire Resort built right into the back of the land." },
    { id: "hawkins", name: "Hawkins Square", font: "Bebas Neue", col: "#a4161a", col2: "#1a0b0c", desc: "The town of Hawkins from Stranger Things, from the Clock Tower to Hawkins Lab, with the Upside Down never far away." },
    { id: "minecraft", name: "Minecraft Universe: The Overworld", font: "Press Start 2P", col: "#3f8f3a", col2: "#1f3d1c", desc: "Forests, caves, villages and Redstone machines built at full scale. One of the park's most popular lands, with very high capacity." },
    { id: "eldermore", name: "Eldermore", font: "Uncial Antiqua", col: "#2c3e7a", col2: "#141c3a", desc: "A magical kingdom of lantern-lit stone streets, Eldermore Castle and its academy, home to the L.A. Hagrid’s Motorcycle Run." }
  ],
  rides: [
    { id: "rise", kind: "thrill", family: true, flagship: true, outdoor: false, ee: true, w5: 80, w8: 110, min: 40, max: 170, eeWd: 50, eeWe: 65, height: "40 in", duration: "About 18 min with pre-shows", delay: { perWeek: 6, scenarios: [ { name: "Effects Reset", est: 25, w: 4, text: "One of the large show scenes didn't reset in time, so vehicles are holding while the crew resets it." }, { name: "Trackless Vehicle Check", est: 20, w: 3, text: "A transport vehicle stopped off its path and every vehicle has to be recovered to the station." }, { name: "Drop Tower Inspection", est: 30, w: 1, text: "The 28-foot drop sequence is being inspected after a sensor fault." } ] }, opened: "Early 2026", world: "galaxys-edge", name: "Star Wars: Rise of the Resistance", type: "Trackless dark ride", system: "Trackless vehicles with motion, an elevator drop and rotating transports", typical: 100, flagship: true,
      desc: ["The flagship of Elemental Universe. Recruited by the Resistance, you're captured by the First Order and have to escape one of the largest military facilities in the galaxy, through hangars, detention blocks and walker bays.", "Its signature moment is a surprise 28-foot drop. Waits topped 200 minutes during previews; with full capacity it averages about 100."] },
    { id: "smugglers", kind: "thrill", family: false, flagship: true, outdoor: true, wind: 40, rainMax: 1, minTemp: 45, ee: true, w5: 55, w8: 80, min: 25, max: 130, eeWd: 30, eeWe: 40, height: "52 in", duration: "2.5 min", delay: { perWeek: 4, scenarios: [ { name: "Station Block Hold", est: 20, w: 4, text: "With several stations loading at once, a train held in a block and the system has to clear it before dispatching again." }, { name: "Launch Check", est: 25, w: 2, text: "One of the LSM launches is being checked." } ] }, opened: "Early 2026", world: "galaxys-edge", name: "Smuggler’s Flight", type: "Multi-launch coaster", system: "Elemental LSM launch coaster system", typical: 75, flagship: true,
      desc: ["Fly smuggling ships off Batuu through canyons and hidden hangars, with multiple launches, a 130-foot spike and a switch-track boarding station.", "Over a main pathway, two trains meet so one appears to fly upside down beneath the other, one of the most photographed moments in the park."] },
    { id: "spice-runner", kind: "family", family: true, outdoor: true, rainMax: 1, ee: false, w5: 20, w8: 35, min: 5, max: 60, height: "Any height", duration: "2 min", delay: { perMonth: 3, scenarios: [ { name: "Pod Check", est: 15, w: 1, text: "A cargo pod is being checked." } ] }, opened: "Early 2026", world: "galaxys-edge", name: "Spice Runner Spin", type: "Spinning family ride", system: "Interactive teacup-style spinner", typical: 25,
      desc: ["Cargo pods spin through a busy Batuu supply depot full of crates, fuel lines and sirens. A simple ride with some of the best theming in the land."] },
    { id: "vecna", kind: "thrill", family: false, flagship: true, outdoor: true, wind: 40, rainMax: 1, minTemp: 45, ee: true, w5: 65, w8: 95, min: 30, max: 150, eeWd: 35, eeWe: 45, height: "48 in", duration: "4 min", delay: { perWeek: 5, scenarios: [ { name: "Demogorgon Fire Effect", est: 25, w: 3, text: "The fire effect on the Demogorgon animatronic has to pass a safety check before the scene can run again." }, { name: "Launch Track Transfer", est: 20, w: 3, text: "A vehicle didn't lock onto the outdoor launch track, so the transfer is being reset." } ] }, opened: "Early 2026", world: "hawkins", name: "Vecna’s Strange Rift", type: "Dark ride and launch coaster", system: "Scoop-style ride system with an outdoor 55 mph launch", typical: 85, flagship: true,
      desc: ["Inside the Hawkins Clock Tower a rift to the Upside Down is growing. The ride starts as a dark ride full of Stranger Things characters, including a nine-foot Demogorgon that Nancy sets on fire.", "Then the vehicle locks onto an outdoor coaster track and launches to about 55 mph before diving back inside for the finale."] },
    { id: "minecart", kind: "thrill", family: true, flagship: true, outdoor: false, ee: true, w5: 50, w8: 75, min: 20, max: 125, eeWd: 25, eeWe: 35, height: "40 in", duration: "3 min", delay: { perWeek: 4, scenarios: [ { name: "TNT Effects Check", est: 20, w: 3, text: "One of the TNT heat and smoke effects tripped a sensor and is being checked." }, { name: "Jump-Track Alignment", est: 25, w: 2, text: "The jump-track illusion section has to confirm it's locked before minecarts can pass." } ] }, opened: "Early 2026", world: "minecraft", name: "Steve’s Minecart Madness", type: "Launched family thrill coaster", system: "Minecart coaster with Redstone launches and jump-track illusions", typical: 70, flagship: true,
      desc: ["Race through caves, mineshafts and lava chambers as TNT goes off around you, with Redstone torches firing the launches up to about 40 mph.", "Four-seat minecarts keep capacity low, so it routinely tops 90 minutes at peak times."] },
    { id: "mob-adventure", kind: "family", family: true, outdoor: false, ee: true, w5: 35, w8: 50, min: 10, max: 80, eeWd: 15, eeWe: 20, height: "Any height", duration: "6 min", delay: { perWeek: 2, scenarios: [ { name: "Vehicle Recovery", est: 15, w: 1, text: "A mob vehicle stopped in a scene and is being moved back to the barn." } ] }, opened: "Early 2026", world: "minecraft", name: "Minecraft Mob Adventure", type: "Trackless family dark ride", system: "Dual-loading trackless ride system", typical: 40,
      desc: ["Ride a sheep, cow, pig or chicken through forests, villages, rivers and caves inside a giant barn. No big story, just the feeling of living in the Overworld.", "Usually 30 to 50 minutes, sometimes over an hour at peak."] },
    { id: "creeper", kind: "family", family: true, outdoor: true, ee: true, wind: 35, rainMax: 2, minTemp: 40, w5: 35, w8: 55, min: 10, max: 90, eeWd: 15, eeWe: 25, height: "40 in", duration: "2 min", delay: { perWeek: 2, scenarios: [ { name: "Launch Check", est: 15, w: 1, text: "One of the family launches is being checked." } ] }, opened: "Early 2026", world: "minecraft", name: "Creeper Countdown", type: "Family launch coaster", system: "Multi-launch family coaster", typical: 45,
      desc: ["Bright green Creeper cars race through the Overworld with onboard audio timed to every launch. Listen for the hiss and tick right before the first launch."] },
    { id: "hagrids-la", kind: "thrill", family: false, flagship: true, outdoor: true, ee: true, wind: 35, minTemp: 40, w5: 85, w8: 105, min: 40, max: 160, eeWd: 50, eeWe: 65, height: "48 in", duration: "4.5 min", delay: { perWeek: 6, scenarios: [ { name: "Switch Track Alignment", est: 30, w: 1, text: "One switch reported out of position and is being reset." } ] }, opened: "Early 2026", world: "eldermore", name: "Hagrid’s Motorcycle Run", type: "Story coaster", system: "Multi-launch coaster system", typical: 120, flagship: true,
      desc: ["An exact copy of the Jacksonville coaster, with launches, switch tracks and the 22-foot drop track. The forest is a little thinner in the dry California climate, and the queue added extra indoor rooms.", "Regularly over 120 minutes."] },
    { id: "astrarium", kind: "family", family: true, outdoor: false, ee: true, w5: 40, w8: 60, min: 15, max: 100, eeWd: 20, eeWe: 30, height: "40 in", duration: "Just under 2 min", delay: { perWeek: 3, scenarios: [ { name: "Robot Arm Check", est: 20, w: 1, text: "A robotic arm is running a self-check before it can rejoin the ride." } ] }, opened: "Early 2026", world: "eldermore", name: "The Astrarium of Queen Elyria", type: "Robotic-arm dark ride", system: "KUKA robotic arm system", typical: 55,
      desc: ["Queen Elyria shows you the impossible wonders of her kingdom's wizards: upside-down forests, twisting staircases and rooms bigger inside than out. No villain, just illusions.", "Just under two minutes long, and often compared to a live magic show."] },
    { id: "flight-trials", kind: "thrill", family: true, outdoor: true, wind: 30, rainMax: 0, ee: false, w5: 25, w8: 40, min: 10, max: 70, height: "42 in", duration: "2.5 min", delay: { perMonth: 4, scenarios: [ { name: "Arm Check", est: 15, w: 1, text: "One of the three flight arms is being checked." } ] }, opened: "Early 2026", world: "eldermore", name: "Eldermore Academy Flight Trials", type: "Interactive flying ride", system: "Triple-arm aerial flight system", typical: 30,
      desc: ["Learn to fly at the academy. You pick how intense your flight is, up to 85 feet over the castle with views all the way to Celestial City. Three arms keep capacity high."] },
    { id: "cosmo", kind: "carousel", family: true, outdoor: true, rainMax: 1, ee: false, w5: 8, w8: 15, min: 5, max: 30, height: "Any height", duration: "3 min", delay: { perMonth: 2, scenarios: [ { name: "Inspection", est: 15, w: 1, text: "A quick inspection of the platform." } ] }, opened: "Early 2026", world: "celestial", name: "Cosmo Carousel", type: "Two-story carousel", system: "Two-story carousel system", typical: 10,
      desc: ["The symbol of Celestial City: a two-story carousel of Cosmos, magical celestial creatures said to roam the skies. Huge capacity, so rarely much of a wait, though it gets busy at night under the lights."] }
  ],
  hotels: [
    { id: "celestia", name: "Omni’s Celestia Grand Resort", tier: "Deluxe", rooms: "About 800", perk: "Steps into Celestial City", desc: "The luxury centerpiece of the resort: a tall celestial tower on the edge of Celestial City with terraces, fountains and views over the whole park." },
    { id: "blackspire", name: "Blackspire Resort", tier: "Deluxe", rooms: "About 500", perk: "Private entrance to Galaxy’s Edge", desc: "Themed entirely to Batuu, from the arrival road to the rooms. One of the most immersive hotels ever built, and one of the more affordable deluxes." },
    { id: "overworld", name: "Overworld Lodge", tier: "Moderate", rooms: "About 500", perk: "Own entrance to Minecraft Universe", desc: "A giant block-built lodge with caves, mines, villages and even the Nether inside. The park's most popular family hotel." },
    { id: "academy", name: "Eldermore Academy Resort", tier: "Moderate", rooms: "About 1,000", perk: "Pathway into Eldermore", desc: "You check in as a new student. Staff stay in character, professors and creatures roam the halls, and some rooms look straight into Eldermore." },
    { id: "stellar", name: "Stellar Dunes Resort", tier: "Value", rooms: "About 2,000", perk: "Next to Stellar Landing", desc: "A smaller sister to Lunar Dunes in Florida: off-world desert outposts, glowing accents and big value." }
  ],
  shows: [
    { id: "hawkins-tapes", world: "hawkins", name: "Stranger Things: The Hawkins Tapes", type: "Two-stage animatronic show", length: 30, seats: 900, draw: .012, doors: 10, opened: "Early 2026", first: 10, gap: 25, counts: [9,9,9,9,9], stages: 2,
      delayP: .09, downP: .2, darkP: .003, delays: ["Effects check ran long", "Moving set reset", "An animatronic needed a reset", "Projection sync check", "Fog and fire effects check"], dark: "Show systems maintenance",
      stageDown: ["The animatronics failed their between-show check", "A moving set didn't reset", "Effects systems are being repaired"],
      desc: [
        "A 30-minute show inside the Hawkins Square movie house that retells the whole Stranger Things story, without spoilers. Two identical theaters run side by side, so a show starts about every 25 minutes. There are no live actors at all: every character is a full-size animatronic, and entire sets roll in, rise and collapse around the audience.",
        "Worn VHS tapes and old home video stitch the story together between huge effects scenes. It's loud, it's intense, and by the final minutes most of the room is in tears. After each show a janitor runs through the room while crews check the animatronics and effects, which takes 15 to 20 minutes before that theater runs again. With two 900-seat theaters it fills slowly, and only on the busiest afternoons. On quiet days just one theater runs, and some mornings the second one doesn't open until the afternoon."
      ] },
    { id: "big-build", world: "minecraft", name: "The Big Build with Steve & Alex", type: "Live kids’ show with a pre-show", length: 25, seats: 800, draw: .035, doors: 15, opened: "Early 2026", first: 10.25, gap: 40, counts: [7, 8, 8, 9, 9], family: true,
      delayP: .015, darkP: .004, delays: ["Pre-show room running long"], dark: "Stage maintenance",
      desc: [
        "A 25-minute live show with real performers, made for kids, starting in a crafting-table pre-show room where every kid picks a block for the build. Then everyone heads into the main theater, where Steve, Alex and a crew of mobs build a whole world with the audience's help, with lots of singing, shouting and a giant cardboard Creeper finale.",
        "Made by kids, for kids: the story was written with help from young Minecraft players. Grown-ups are welcome too."
      ] }
  ],
  /* Characters: popular ones meet all day; others come out for a few sets of about 90 minutes */
  meets: [
    { id: "chewie", world: "galaxys-edge", name: "Chewbacca", where: "Outside the Docking Bay hangar", rotation: [10, 18], popular: true, base: 28 },
    { id: "rey", world: "galaxys-edge", name: "Rey and BB-8", where: "Resistance outpost", sets: 3, len: 1.5, base: 18 },
    { id: "kylo", world: "galaxys-edge", name: "Kylo Ren", where: "First Order checkpoint", sets: 2, len: 1, base: 20 },
    { id: "troopers", world: "galaxys-edge", name: "Stormtrooper Patrol", where: "Black Spire Outpost market", sets: 3, len: 1, base: 5 },
    { id: "dustin-steve", world: "hawkins", name: "Dustin and Steve", where: "Scoops Ahoy", fixed: [[11, 13], [14.5, 16.5], [17.25, 18.5]], popular: true, base: 24 },
    { id: "eddie", world: "hawkins", name: "Eddie Munson", where: "Outside the Hellfire Club", sets: 2, len: 1.5, base: 15 },
    { id: "vecna", world: "hawkins", name: "Vecna", where: "The Creel House", sets: 4, len: 1, base: 24, note: "Full prosthetic makeup with live effects" },
    { id: "steve-alex", world: "minecraft", name: "Steve and Alex", where: "Outside the crafting barn", rotation: [10, 18], popular: true, base: 22 },
    { id: "creeper-meet", world: "minecraft", name: "A Creeper", where: "Village square", animatronic: true, base: 8 },
    { id: "villager", world: "minecraft", name: "The Villager", where: "Village trading post", animatronic: true, base: 6 },
    { id: "elyria", world: "eldermore", name: "Queen Elyria", where: "Eldermore Castle courtyard", sets: [2, 3], len: 1, offP: .15, base: 18 },
    { id: "instructor", world: "eldermore", name: "Academy Flight Instructor", where: "Flight Trials yard", sets: 3, len: 1.25, offP: .04, base: 6 },
    { id: "cosmos", world: "celestial", name: "The Cosmos", where: "By Cosmo Carousel", allDay: [9.5, 20], base: 8 }
  ],
  monorail: { name: "The Orbit Line", desc: "A monorail that ties the whole resort together. Local trains circle the full loop and stop at every station: Celestial City, a stop outside each universe's portal, all five hotels, Stellar Landing and the parking areas. A second, faster track runs two express services, one that only stops at the hotels and one that only stops at the portals. Trains run from 7 AM until an hour after the park closes.",
    stops: [
      { id: "celestial", kind: "hub", name: "Celestial City Central", note: "Celestia Grand Resort · every line" },
      { id: "galaxys-edge", kind: "portal", name: "Galaxy’s Edge Portal", note: "" },
      { id: "blackspire", kind: "hotel", name: "Blackspire Resort", note: "" },
      { id: "hawkins", kind: "portal", name: "Hawkins Square Portal", note: "" },
      { id: "lot-a", kind: "parking", name: "Starport Parking", note: "Lots A to D" },
      { id: "minecraft", kind: "portal", name: "Minecraft Universe Portal", note: "" },
      { id: "overworld", kind: "hotel", name: "Overworld Lodge", note: "" },
      { id: "eldermore", kind: "portal", name: "Eldermore Portal", note: "" },
      { id: "academy", kind: "hotel", name: "Eldermore Academy Resort", note: "" },
      { id: "lot-e", kind: "parking", name: "Comet Parking", note: "Lots E to H and RV parking" },
      { id: "stellar", kind: "hotel", name: "Stellar Landing", note: "Stellar Dunes Resort · district" },
      { id: "transit", kind: "parking", name: "Main Gate Transit Center", note: "Parking garage, buses and rideshare" }
    ], hop: [2.5, 2, 2, 2.5, 2, 2, 2.5, 2, 3, 2.5, 3, 3],
    express: [
      { id: "hotel", name: "Hotel Express", stops: ["celestial", "blackspire", "overworld", "academy", "stellar"] },
      { id: "portal", name: "Portal Express", stops: ["celestial", "galaxys-edge", "hawkins", "minecraft", "eldermore"] }
    ] },
  todo: {
    celestial: [
      { name: "Celestial Skydive", what: "Indoor skydiving in a glass wind tunnel. Book a flight time when you arrive.", base: 30 },
      { name: "Starlight Play Dome", what: "A family activity center with climbing nets, a soft-play galaxy and interactive star maps.", base: 0 }
    ]
  },
  dining: [
{ id: "black-spire-market", where: "galaxys-edge", name: "Black Spire Market", font: "Oswald:600", service: "counter", kind: "quick", cuisine: "Batuu street food", price: "$", open: 9, seats: 260, turn: 6, util: 0.72, scene: "market", theme: {"bg":"#f1e4cf","ink":"#2b1a12","accent":"#b5541e"}, desc: ["A covered outpost market under the spires, built from old cargo crates, canvas awnings and salvaged starship parts. Four stalls serve the classic Batuu street foods, and you can walk between them and eat anywhere in the market.","The Milk Stand is the one everyone comes for: frozen blue milk and green milk, blended to order and poured into souvenir-ready cups. It's the most photographed snack in the whole park."], menu: [
      { group: "Milk Stand", items: [["Blue Milk", "Frozen, creamy and fruity, with a hint of tropical spice", 8.49, "sig"], ["Green Milk", "Frozen citrus and floral, a little tart", 8.49, "sig"], ["Milk Flight", "Small blue and green side by side", 10.99], ["Souvenir Milk Canteen", "Refillable, either milk", 24.99]] },
      { group: "Spit-Fire Roasters", items: [["Roast Beast Wrap", "Grilled pork sausage and roasted meat in pita, peppercorn sauce, slaw", 14.49], ["Plant-Based Wrap", "Grilled plant-based sausage, roasted veggies, slaw", 13.99], ["Outpost Skewer", "Grilled chicken and peppers, spiced glaze", 12.99], ["Spice Fries", "Crisp fries, smoked spice blend", 5.99]] },
      { group: "Kettle Cart", items: [["Batuu Kettle Corn", "Sweet, salty and a little spicy", 7.49], ["Sweet Purple Kettle Corn", "Colored with berry dust", 7.99], ["Popcorn Bucket", "Refillable droid-shaped bucket", 29.99]] },
      { group: "Ration Packs", items: [["Endor Jerky Pack", "Smoked beef jerky in a ration tin", 9.49], ["Bantha Bites", "Fruit and nut snack mix", 6.49], ["Fizzing Blue Soda", "Raspberry lemonade with popping candy", 5.99]] }
    ] },
{ id: "hangar-9", where: "galaxys-edge", name: "Hangar 9 Galley", font: "Oswald:600", service: "qr", kind: "quick", cuisine: "Galactic comfort food", price: "$$", open: 10.5, seats: 620, turn: 32, util: 0.6, scene: "hangar", theme: {"bg":"#eef0f2","ink":"#1d2630","accent":"#c2551f"}, desc: ["A working repair hangar with a full-size freighter parked overhead. Grab any open table, scan the code and a droid-runner brings your tray. It's the biggest restaurant in Galaxy's Edge, so there's almost always a seat."], menu: [
      { group: "Mains", items: [["Smoked Ribs & Bantha Mac", "Half rack, barbecue glaze, mac and cheese, slaw", 22.99, "sig"], ["Fried Endorian Chicken", "Buttermilk fried, mashed potatoes, gravy", 19.49], ["Hangar Burger", "Double patty, smoked cheddar, onion jam", 17.99], ["Shrimp & Noodle Bowl", "Spicy shrimp, noodles, vegetables, peanut sauce", 20.49], ["Felucian Garden Bowl", "Grains, roasted vegetables, hummus, herbs", 16.49]] },
      { group: "Kids", items: [["Youngling Chicken Bites", "Fruit, milk or juice", 9.99], ["Youngling Mac", "Mac and cheese, fruit", 8.99]] },
      { group: "Sweets & Drinks", items: [["Galactic Lava Cake", "Molten chocolate, blue whipped cream", 8.49], ["Ice Planet Cheesecake", "White chocolate, blue raspberry", 8.49], ["Coolant Lemonade", "Frozen, berry and lemon", 6.49], ["Fountain Drink", "", 4.29]] }
    ] },
{ id: "outpost-cantina", where: "galaxys-edge", name: "Outpost Cantina", font: "Oswald:600", service: "host", kind: "table", cuisine: "Bar & bites", price: "$$$", open: 11, hot: 1.05, seats: 150, turn: 55, util: 0.85, scene: "cantina", theme: {"bg":"#1f1612","ink":"#f0e2c8","accent":"#e0893a"}, desc: ["A smoky little bar tucked into the rock walls of Black Spire Outpost, with a droid DJ spinning in the corner. A host seats every party and stays are limited to about 45 minutes.","It's small and very popular, so on busy nights it can go reservations only. Kids are welcome until 8 PM."], menu: [
      { group: "Cocktails", items: [["Fuzzy Tauntaun", "Peach vodka and a numbing citrus foam", 17, "sig"], ["Jedi Mind Trick", "Gin, blue curaçao, lime", 17], ["Dark Side Smoke", "Bourbon, blackberry, smoked glass", 18], ["Bespin Fizz", "Rum, white grape, cloud foam", 17]] },
      { group: "Zero-Proof", items: [["Blue Bantha Float", "Blue cream soda, vanilla", 9], ["Moogan Tea", "Passion fruit, black tea, lemon", 8]] },
      { group: "Bites", items: [["Batuu Bits", "Crispy bites with spicy dipping sauce", 12], ["Smuggler's Wings", "Spiced glaze, cooling dip", 14], ["Outpost Flatbread", "Roasted peppers, cheese, herbs", 13], ["Cantina Board", "Cured meats, cheese, pickles, crisps", 19]] }
    ] },
{ id: "spire-dining", where: "blackspire", name: "Spire Dining Hall", font: "Oswald:600", service: "host", kind: "table", cuisine: "Batuu feast", price: "$$$", open: 7, close: 22, ownHours: true, hot: 1, seats: 340, turn: 70, util: 0.8, curve: "brunch", scene: "hall", theme: {"bg":"#17202b","ink":"#ece3d1","accent":"#d0a24c"}, desc: ["Blackspire Resort's main restaurant, a high-ceilinged dining hall carved into the hotel's rock spire with windows looking straight into Galaxy's Edge. A host seats you, and characters from the outpost stop by tables at breakfast and dinner.","Breakfast is a big family-style platter; dinner is a family-style Batuu feast for the table. Hotel guests get first pick of times, but anyone can eat here."], menu: [
      { group: "Breakfast Feast (until 11 AM)", items: [["Outpost Sunrise Platter", "Eggs, bacon, sausage, potatoes, blue-milk pancakes, fruit, per guest", 34, "sig"], ["Youngling Breakfast", "Per child 3 to 9", 19]] },
      { group: "Lunch", items: [["Spire Burger", "Wagyu, smoked cheddar, crispy onion", 21], ["Roasted Chicken Salad", "Greens, citrus, toasted seeds", 19], ["Bantha Grilled Cheese", "Short rib, three cheeses, tomato soup", 20]] },
      { group: "Dinner Feast", items: [["Batuu Family Feast", "Roasted meats, smoked fish, salads, breads and sides for the table, per guest", 58, "sig"], ["Youngling Feast", "Per child 3 to 9", 28], ["Plant-Based Feast", "Per guest", 54]] },
      { group: "Dessert & Drinks", items: [["Blue Milk Panna Cotta", "", 11], ["Kyber Crystal Cake", "Chocolate, raspberry, glowing sugar crystal", 13], ["Hot Chai", "", 5]] }
    ] },
{ id: "bennys-burgers", where: "hawkins", name: "Benny's Burgers", font: "Bebas Neue", service: "qr", kind: "quick", cuisine: "Diner", price: "$$", open: 10.5, seats: 360, turn: 30, util: 0.78, scene: "diner", theme: {"bg":"#fff6e5","ink":"#2a1513","accent":"#c1272d"}, desc: ["A 1980s small-town diner with checkered floors, vinyl booths and a jukebox stuck on the decade's biggest hits. Grab a booth, scan the code on the napkin holder and your food comes out on a tray."], menu: [
      { group: "Burgers", items: [["Benny's Classic", "Quarter-pound, American cheese, lettuce, tomato, pickles", 15.49, "sig"], ["Double Hawkins", "Two patties, bacon, cheddar, special sauce", 18.49], ["Mushroom Swiss", "Sautéed mushrooms, Swiss, onions", 16.49], ["Veggie Burger", "Black bean patty, avocado", 14.99]] },
      { group: "Diner Plates", items: [["Chicken Fried Steak", "Mashed potatoes, gravy, green beans", 19.99], ["Hawkins Club", "Turkey, ham, bacon, triple-decker", 15.99], ["Waffle Fries Basket", "", 6.49], ["Onion Rings", "", 6.99]] },
      { group: "Kids", items: [["Kid's Cheeseburger", "Fries or fruit, drink", 9.99], ["Kid's Grilled Cheese", "Fries or fruit, drink", 8.99]] },
      { group: "Shakes & Drinks", items: [["Chocolate Shake", "", 7.99], ["Strawberry Shake", "", 7.99], ["New Coke-Style Cola", "A nod to 1985", 4.49], ["Cherry Lime Rickey", "", 5.49]] }
    ] },
{ id: "scoops-ahoy", where: "hawkins", name: "Scoops Ahoy", font: "Bebas Neue", service: "counter", kind: "quick", cuisine: "Ice cream", price: "$", open: 10.5, seats: 120, turn: 5, util: 0.6, scene: "scoops", theme: {"bg":"#e8f6ff","ink":"#0b2747","accent":"#d9322b"}, desc: ["The mall ice cream shop, sailor hats and all, rebuilt down to the striped counters. Servers in sailor uniforms scoop and sing."], menu: [
      { group: "Scoops", items: [["One Scoop", "Vanilla, chocolate, strawberry, mint chip, cookies and cream and more", 5.49], ["Two Scoops", "", 7.49], ["Waffle Cone", "Add", 1.49]] },
      { group: "Sundaes", items: [["USS Butterscotch", "Butterscotch, whipped cream, cherry", 9.99, "sig"], ["Banana Split", "Three scoops", 10.49], ["Hot Fudge Sundae", "", 8.99]] },
      { group: "Floats & Shakes", items: [["Root Beer Float", "", 6.99], ["Upside Down Shake", "Chocolate and cherry, served in a tipped cup", 8.99]] }
    ] },
{ id: "surfer-boy-pizza", where: "hawkins", name: "Surfer Boy Pizza", font: "Bebas Neue", service: "qr", kind: "quick", cuisine: "Pizza", price: "$$", open: 10.5, seats: 280, turn: 28, util: 0.68, scene: "pizza", theme: {"bg":"#fffbe6","ink":"#1e1e2a","accent":"#ef7c1a"}, desc: ["The California surf pizza place, with a van parked out front and boards hanging from the ceiling. Find a table and scan to order whole pies or slices."], menu: [
      { group: "Pizza", items: [["Cheese Slice", "", 6.99], ["Pepperoni Slice", "", 7.49], ["Surfer Supreme Pie", "Pepperoni, sausage, peppers, onions, olives", 29.99, "sig"], ["Hawaiian Pie", "Ham and pineapple", 27.99], ["Veggie Pie", "Mushrooms, peppers, onion, tomato", 26.99]] },
      { group: "Sides", items: [["Garlic Knots", "Parmesan, marinara", 7.49], ["Caesar Salad", "", 9.99], ["Mozzarella Sticks", "", 8.49]] },
      { group: "Drinks", items: [["Fountain Drink", "", 4.29], ["Lemonade", "", 4.99]] }
    ] },
{ id: "crafting-table", where: "minecraft", name: "Crafting Table Kitchen", font: "Press Start 2P", service: "qr", kind: "quick", cuisine: "Family comfort food", price: "$$", open: 10.5, seats: 650, turn: 30, util: 0.66, scene: "blocks", theme: {"bg":"#eef7e7","ink":"#1f2b14","accent":"#3f8f3a"}, desc: ["A huge block-built village hall with a giant crafting table in the middle of the room. Everything on the menu is named after a Minecraft recipe, and the bread really is shaped like a loaf of blocks."], menu: [
      { group: "Recipes", items: [["Cooked Porkchop Plate", "Grilled pork chop, potatoes, apple slaw", 19.49, "sig"], ["Steve's Steak Bowl", "Steak, rice, roasted carrots, gravy", 20.99], ["Chicken Drumstick Bucket", "Four drumsticks, fries", 17.49], ["Mushroom Stew", "In a bread bowl", 14.99], ["Baked Potato Bar", "Loaded with cheese, bacon, sour cream", 12.49]] },
      { group: "Kids", items: [["Kid's Chicken Nuggets", "Block-shaped, fruit, drink", 9.49], ["Kid's Mac", "Fruit, drink", 8.99]] },
      { group: "Sweets & Drinks", items: [["Pixel Cake Slice", "Vanilla cake with a block-pattern top", 7.99], ["Cookie", "Giant chocolate chip", 4.99], ["Potion of Swiftness", "Blue raspberry lemonade", 5.99]] }
    ] },
{ id: "golden-apple", where: "minecraft", name: "Golden Apple Treats", font: "Press Start 2P", service: "counter", kind: "quick", cuisine: "Snacks & sweets", price: "$", open: 10, seats: 90, turn: 5, util: 0.55, scene: "blocks", theme: {"bg":"#fff8dc","ink":"#3a2a00","accent":"#d4a017"}, desc: ["A little gold-trimmed stand known for its caramel golden apples and the most-photographed snack in the land, the Creeper cupcake."], menu: [
      { group: "Treats", items: [["Golden Caramel Apple", "Gold-dusted caramel apple", 8.99, "sig"], ["Creeper Cupcake", "Green velvet with a fondant Creeper face", 6.99], ["TNT Rice Crispy", "Red and white block", 5.99], ["Glow Berry Cotton Candy", "", 5.49]] },
      { group: "Drinks", items: [["Frozen Apple Slush", "", 5.99], ["Milk", "", 2.99]] }
    ] },
{ id: "lantern-crown", where: "eldermore", name: "The Lantern & Crown Tavern", font: "Uncial Antiqua", service: "qr", kind: "quick", cuisine: "Hearty tavern fare", price: "$$", open: 10.5, seats: 520, turn: 35, util: 0.7, scene: "tavern", theme: {"bg":"#f4ecdc","ink":"#24180c","accent":"#7c3a12"}, desc: ["A great timber tavern lit by hundreds of hanging lanterns, with long wooden tables and a fireplace you can stand inside. Scan the parchment at your table and your food comes out on pewter plates."], menu: [
      { group: "From the Hearth", items: [["Kingdom Roast Platter", "Roast chicken, ribs, potatoes, corn", 24.99, "sig"], ["Shepherd's Pie", "Lamb and beef, mashed potato crust", 18.49], ["Fish & Chips", "Ale-battered, mushy peas", 19.49], ["Lantern Stew", "Beef and root vegetables, bread", 16.99], ["Ploughman's Plate", "Cheeses, ham, pickles, crusty bread", 15.49]] },
      { group: "Kids", items: [["Squire's Chicken Strips", "Fruit, drink", 9.49], ["Squire's Mac", "Fruit, drink", 8.99]] },
      { group: "Sweets & Drinks", items: [["Sticky Toffee Pudding", "Warm, with cream", 8.99], ["Elyria's Starlight Cream", "Frozen vanilla-butterscotch drink", 8.49, "sig"], ["Hot Cider", "", 5.49]] }
    ] },
{ id: "tea-garden", where: "eldermore", name: "Elyria's Tea Garden", font: "Uncial Antiqua", service: "host", kind: "table", cuisine: "Afternoon tea", price: "$$$", open: 11, close: 18, seats: 120, turn: 75, util: 0.75, scene: "garden", theme: {"bg":"#f2f5ee","ink":"#1e2b1a","accent":"#a3793b"}, desc: ["A glass conservatory in the queen's private garden, full of floating lanterns and enchanted flowers. A host seats you for a proper three-tier afternoon tea. Queen Elyria sometimes walks through the garden in the afternoon."], menu: [
      { group: "Afternoon Tea", items: [["Queen's Afternoon Tea", "Finger sandwiches, scones with clotted cream, pastries, a pot of tea, per guest", 42, "sig"], ["Young Royal's Tea", "For kids 3 to 9", 24]] },
      { group: "Light Plates", items: [["Cucumber & Herb Sandwiches", "", 11], ["Garden Quiche", "", 14], ["Scone Basket", "Jam, clotted cream", 10]] },
      { group: "Teas", items: [["Starlight Earl Grey", "", 6], ["Moonflower Herbal", "", 6], ["Royal Breakfast", "", 6]] }
    ] },
{ id: "stardust-hall", where: "celestial", name: "Stardust Food Hall", font: "Cinzel:700", service: "qr", kind: "quick", cuisine: "Food hall", price: "$$", open: 10, close: [22,23], ownHours: true, seats: 900, turn: 30, util: 0.8, bigHall: true, scene: "hall", theme: {"bg":"#f1edfb","ink":"#1b1340","accent":"#6b3fd1"}, desc: ["A huge glass food hall under a ceiling of drifting constellations, right in the middle of Celestial City. Six kitchens share one dining room: sit anywhere, scan the code and order from any of them on one tab. Because Celestial City is free to enter, it stays open after the park closes."], menu: [
      { group: "Comet Tacos", items: [["Birria Tacos", "Three, consommé", 15.99], ["Al Pastor Tacos", "Three, pineapple", 14.49]] },
      { group: "Orbit Ramen", items: [["Shoyu Ramen", "Chashu, egg, scallion", 16.49], ["Spicy Miso Ramen", "", 16.99]] },
      { group: "Supernova Burgers", items: [["Stardust Burger", "Smash burger, cheese, sauce", 14.99, "sig"], ["Crispy Chicken Sandwich", "", 13.99]] },
      { group: "Galaxy Greens", items: [["Harvest Bowl", "Grains, roasted vegetables, feta", 14.49], ["Cobb Salad", "", 15.49]] },
      { group: "Moonstone Pizza", items: [["Margherita Pizza", "Personal", 13.99], ["Pepperoni Pizza", "Personal", 14.49]] },
      { group: "Sweets & Drinks", items: [["Galaxy Cheesecake", "Swirled purple and blue", 7.99], ["Nebula Lemonade", "Color-changing", 6.49], ["Draft Beer", "21+", 11]] }
    ] },
{ id: "cosmo-creamery", where: "celestial", name: "Cosmo Creamery", font: "Cinzel:700", service: "counter", kind: "quick", cuisine: "Ice cream & shakes", price: "$", open: 10, close: [22,23], ownHours: true, seats: 110, turn: 5, util: 0.6, scene: "scoops", theme: {"bg":"#fff0fb","ink":"#3b0f3a","accent":"#d63fa3"}, desc: ["Soft-serve and shakes beside Cosmo Carousel, with every flavor named after a Cosmo. The swirled galaxy cone is the one you see in everyone's photos."], menu: [
      { group: "Soft-Serve", items: [["Galaxy Swirl Cone", "Blueberry and vanilla, star sprinkles", 6.99, "sig"], ["Cosmo Cup", "Any flavor, two toppings", 6.49], ["Dipped Cone", "Chocolate or purple shell", 7.49]] },
      { group: "Shakes & Sundaes", items: [["Stardust Shake", "Vanilla, cotton candy, popping candy", 8.99], ["Meteor Sundae", "Brownie, two scoops, fudge", 9.49]] },
      { group: "Drinks", items: [["Bottled Water", "", 3.99]] }
    ] },
{ id: "nebula-coffee", where: "celestial", name: "Nebula Coffee Co.", font: "Cinzel:700", service: "counter", kind: "quick", cuisine: "Coffee & bakery", price: "$", open: 7, close: [21,22], ownHours: true, curve: "brunch", seats: 80, turn: 5, util: 0.75, scene: "coffee", theme: {"bg":"#f6efe6","ink":"#2a1b10","accent":"#6b3fd1"}, desc: ["The first thing open every morning in Celestial City, a little glass coffee bar under the carousel's lights. Pastries are baked overnight in the Celestia Grand kitchens."], menu: [
      { group: "Coffee", items: [["Nebula Latte", "Lavender and vanilla, galaxy foam", 6.99, "sig"], ["Cold Brew", "", 5.49], ["Cappuccino", "", 5.49], ["Hot Chocolate", "", 4.99]] },
      { group: "Bakery", items: [["Butter Croissant", "", 4.49], ["Star Bun", "Cinnamon roll shaped like a star", 5.99], ["Breakfast Sandwich", "Egg, cheese, bacon, brioche", 8.99], ["Fruit Cup", "", 5.49]] }
    ] },
{ id: "zenith", where: "celestia", name: "The Zenith", font: "Cinzel:700", service: "host", kind: "table", cuisine: "California fine dining", price: "$$$$", open: 17, close: [22,23], ownHours: true, hot: 1.15, seats: 180, turn: 105, util: 0.95, scene: "tower", theme: {"bg":"#0d1230","ink":"#efe9da","accent":"#c9a227"}, desc: ["The rooftop restaurant on the top floor of Omni's Celestia Grand, with glass walls looking over every universe in the park. A host seats you, and window tables are timed for sunset.","It's the hardest table at Elemental L.A. On busy nights and holidays it often goes reservations only. Dress is smart casual."], menu: [
      { group: "To Start", items: [["Oysters", "Half dozen, yuzu mignonette", 26], ["Hamachi Crudo", "Citrus, chili, avocado", 24], ["Burrata", "Heirloom tomato, basil oil", 19]] },
      { group: "Mains", items: [["Dry-Aged New York Strip", "14 oz, bordelaise", 68, "sig"], ["Miso Black Cod", "Bok choy, ginger", 52], ["Lobster Risotto", "Maine lobster, saffron", 58], ["Roasted Half Chicken", "Herbs, jus, potatoes", 38]] },
      { group: "Tasting Menu", items: [["Zenith Tasting", "Seven courses, per guest", 165]] },
      { group: "Dessert", items: [["Celestial Soufflé", "Chocolate or Grand Marnier", 18], ["Lemon Tart", "Torched meringue", 14]] }
    ] },
{ id: "outpost-grill", where: "stellar", name: "Outpost Grill", font: "Oswald:600", service: "qr", kind: "quick", cuisine: "Grill", price: "$$", open: 10.5, close: [22,23], ownHours: true, seats: 300, turn: 30, util: 0.6, scene: "desert", theme: {"bg":"#fbf0e4","ink":"#2c1a0d","accent":"#d0661d"}, desc: ["A desert research outpost turned grill house, next to the Orbit Line station. Scan to order and eat under the shade sails or inside the cool domed hall."], menu: [
      { group: "Grill", items: [["Dune Burger", "Chili-rubbed, pepper jack", 16.49, "sig"], ["Grilled Chicken Plate", "Rice, beans, salsa", 17.49], ["Smoked Brisket Sandwich", "", 17.99], ["Carne Asada Fries", "", 15.49]] },
      { group: "Kids", items: [["Kid's Burger", "Fries, drink", 9.49]] },
      { group: "Drinks", items: [["Prickly Pear Lemonade", "", 5.99], ["Fountain Drink", "", 4.29]] }
    ] },
{ id: "dune-brew", where: "stellar", name: "Dune Brew Coffee", font: "Oswald:600", service: "counter", kind: "quick", cuisine: "Coffee", price: "$", open: 6.5, close: [21,22], ownHours: true, curve: "brunch", seats: 60, turn: 5, util: 0.65, scene: "coffee", theme: {"bg":"#f6ecdf","ink":"#2c1a0d","accent":"#a8541a"}, desc: ["Coffee and grab-and-go breakfast for Stellar Dunes guests heading to the train."], menu: [
      { group: "Coffee", items: [["Sandstorm Latte", "Cinnamon, brown sugar", 6.49, "sig"], ["Iced Coffee", "", 4.99], ["Chai Latte", "", 5.49]] },
      { group: "Grab & Go", items: [["Breakfast Burrito", "Egg, potato, cheese, chorizo", 9.49], ["Blueberry Muffin", "", 4.29], ["Overnight Oats", "", 6.49]] }
    ] }
  ],
  shops: [
{ id: "droid-workshop", where: "galaxys-edge", name: "Spire Droid Workshop", font: "Oswald:600", col: "#8a4b2a", cat: "Experiences", desc: "Build your own astromech droid from scrap parts at a workbench. Each droid is a real working remote-control toy. Book a time slot when you arrive." },
{ id: "batuu-outfitters", where: "galaxys-edge", name: "Batuu Outfitters", font: "Oswald:600", col: "#6b4a2e", cat: "Gifts", desc: "Robes, scarves, satchels and outpost gear for dressing like a local, plus Galaxy's Edge souvenirs and blue milk mugs." },
{ id: "palace-arcade", where: "hawkins", name: "The Palace Arcade", font: "Bebas Neue", col: "#a4161a", cat: "Games", desc: "A real working 1980s arcade full of classic cabinets. Play with tokens and trade tickets for prizes and Hawkins merch." },
{ id: "starcourt-gifts", where: "hawkins", name: "Starcourt Gifts", font: "Bebas Neue", col: "#c1272d", cat: "Gifts", desc: "The mall gift shop: Hellfire Club shirts, Scoops Ahoy hats, walkie-talkies, VHS-style keepsakes and Hawkins souvenirs." },
{ id: "trading-post", where: "minecraft", name: "Villager Trading Post", font: "Press Start 2P", col: "#3f8f3a", cat: "Gifts", desc: "A village market of plush mobs, foam swords and pickaxes, block-shaped snacks and Minecraft Universe souvenirs." },
{ id: "build-a-block", where: "minecraft", name: "Build-a-Block Workshop", font: "Press Start 2P", col: "#2f6e2b", cat: "Experiences", desc: "Pick your mob, stuff it and give it a name. Every plush comes with its own block-shaped carrying box." },
{ id: "wand-lantern", where: "eldermore", name: "Wand & Lantern Shop", font: "Uncial Antiqua", col: "#2c3e7a", cat: "Experiences", desc: "A dusty shop of glowing lanterns and handmade wands. A shopkeeper matches each guest to a wand in a short little show." },
{ id: "academy-supply", where: "eldermore", name: "Academy Supply Co.", font: "Uncial Antiqua", col: "#3b4f8f", cat: "Gifts", desc: "Robes, scarves and crests for every Eldermore Academy house, plus books, quills and Eldermore souvenirs." },
{ id: "universe-emporium", where: "celestial", name: "Elemental Universe Emporium", font: "Cinzel:700", col: "#4c2a9a", cat: "Elemental", elemental: true, sig: true, desc: "The park's biggest store: merch from every universe under one celestial dome, Elemental L.A. apparel, ride collectibles and park exclusives." },
{ id: "cosmos-gifts", where: "celestial", name: "Cosmos Gifts", font: "Cinzel:700", col: "#6b3fd1", cat: "Gifts", elemental: true, desc: "Plush Cosmos of every kind, star globes, night lights and Cosmo Carousel keepsakes." },
{ id: "celestial-sundries", where: "celestial", name: "Celestial Sundries", font: "Cinzel:700", col: "#2a3a7a", cat: "Essentials", desc: "Sunscreen, ponchos, phone chargers, strollers to rent and lockers. Open late, after the park closes." },
{ id: "landing-bay", where: "stellar", name: "Landing Bay Supply", font: "Oswald:600", col: "#b5541e", cat: "Gifts", elemental: true, desc: "Snacks, drinks, essentials and Elemental L.A. souvenirs next to the Stellar Landing Orbit Line station." }
  ],
  districts: [
    { id: "celestial-city", name: "Celestial City", desc: "The central hub of the park and the resort, free to enter, with restaurants, shops, indoor skydiving, family activity centers and seasonal events." },
    { id: "stellar-landing", name: "Stellar Landing", desc: "A smaller space-exploration district beside Stellar Dunes Resort with extra dining, shops and transportation connections." }
  ]
},

/* Entertainment and resort districts (from the Jacksonville resort page) */
districts: [
  { id: "harbor", name: "Elemental Harbor", font: "Josefin Sans:600", opened: "2025", scene: "water",
    tagline: "Dining, shops and nightlife",
    desc: ["Elemental Harbor is the resort's CityWalk: a huge waterfront district of restaurants, bars, gift shops, nightlife and fountain shows, with futuristic architecture inspired by luxury coastal cities. It's free to walk around, no park ticket needed.", "The Mariner hotel sits right on the lagoon. Full dining and shop listings are coming soon."] },
  { id: "vallee", name: "Vallée Reserve Elemental Jacksonville", font: "Cormorant SC:700", opened: "2013", scene: "earth", tagline: "Luxury golf and the Range",
    cap: 4000, course: { open: 7, golfers: 360 }, range: { open: 10, close: 24, daily: 5600, bays: 180 },
    prices: [["The Course", "18 holes with cart", "$295 to $425"], ["The Range bays", "Per bay per hour, up to 6 players", "$95 to $160"], ["The Lounge", "Steaks, sushi and a full bar on the deck", "$$$$"]],
    desc: ["A luxury golf club and a high-end take on Topgolf. The championship course opens at 7 AM and the last tee time is 30 minutes before sunset. The Range, three decks of climate-controlled hitting bays with food and drink brought to your bay, opens at 10 AM and runs until midnight.",
      "It's very expensive, so it mostly draws the richest resort guests and a lot of people who aren't staying at the resort at all. It holds a lot of people, which helps spread out the evening crowds when Elemental Harbor gets full. It holds about 4,000 people across the course, the Range and the Lounge. Originally opened in 2013 and rebranded in 2019 with the creation of the Vallée Reserve brand."] },
  { id: "horror", name: "Elemental Horror Nights", font: "Permanent Marker", opened: "Annual", scene: "fire", seasonal: "horror",
    desc: ["An annual after-hours Halloween event held during September and October, with scare zones, specialty food, live entertainment, and no fewer than ten haunted houses each year. It is one of the resort's most popular seasonal offerings and draws visitors from around the world.", "Separate ticket required. Element Fire closes at 5 PM on event nights."] }
],

/* Weather closures Elemental has announced (real ones only). Each: {date:"YYYY-MM-DD", closed:true | closeAt:15 | openAt:13,
   kind:"hurricane", why:"Closing early for the hurricane", parksOnly:false}. Hurricanes, tropical storms and floods are never invented. */
closures: [],

celestialPark: {"name": "Celestial Park", "opened": "Early 2019", "cap": 12000, "about": "A celestial-themed park, as in a park: about 30 acres of open lawns, fountains everywhere, moonlit gardens and hundreds of palm trees, closer to Central Park than to a theme park. Elemental built it in early 2019 to test the celestial style, and it went over so well that it became the look for Elemental L.A., which started construction soon after. It's one of the only places Elemental bought fully grown trees instead of planting its own, so it felt lush from day one, and the landscaping is kept immaculate. It holds about 12,000 people at once. Entry is $10 a person (it was $25 when it opened and has held at $10 since 2024), and locals love the annual pass. There are almost no big-brand shops: people come to walk, picnic, grill, shoot hoops and watch the fountains. It's quiet on a typical weeknight and packed on holidays, and most people come for sunset. Resort guests come too, especially on an arrival or free day, taking the bus over for sunset and a good dinner.", "where": "Beside Celestia Gardens Resort, across the river from Element Water and Element Fire", "hours": "Opens 30 minutes before sunrise and closes in the evening: 7 AM to 8 PM in winter (standard time), 6 AM to 9 PM the rest of the year", "things": [{"id": "grills", "name": "Starfield Grills", "art": "grill", "text": "Free charcoal and gas grills along the lawns. Bring food from home, or buy it raw (or already cooked) at the Grill Market."}, {"id": "fountain", "name": "The Orrery Fountain", "art": "fountain", "text": "A giant turning star map in water. After dark it moves with the constellations."}, {"id": "lawns", "name": "Moonlight Lawns", "art": "lawn", "text": "Wide open fields for picnics and frisbee, and the best seats for sunset."}, {"id": "courts", "name": "Starlight Courts", "art": "court", "text": "Lit basketball courts with pickup games most evenings. First come, first served."}, {"id": "garden", "name": "The Eclipse Garden", "art": "garden", "text": "A quiet walled garden of palms, night-blooming flowers and stone benches."}], "acres": "About 30 acres"},

/* Gift shops inside the parks. exit = stays open 30 minutes after the park closes */
parkShops: [
  {"id": "all-elements", "park": "lands", "area": "earth", "land": "Main Entrance", "name": "All Elements", "font": "Playfair Display SC:700", "col": "#1e3a8a", "cat": "Gifts", "cap": 650, "exit": true, "desc": "The biggest gift shop in Element Earth, in the curved hall on the right side of the entrance plaza, all stone, iron and glass. It opened in 2009 as the park's do-everything store. Ride merch from across Elemental Lands, plush, ears and hats, apparel, pins and park photos, with room for a big crowd. It stays open half an hour after the park closes.", "opened": "2009"},
  {"id": "liberty-mercantile", "park": "lands", "area": "earth", "land": "America · Liberty Square", "name": "Liberty Mercantile", "font": "Playfair Display SC:700", "col": "#1e3a8a", "cat": "Gifts", "cap": 220, "opened": "Late 2026", "desc": "Liberty Square's own gift shop, a red brick storefront with blue awnings, a gold star and its name up on the roof, halfway down the avenue. Presidential Protection merch, flags, model landmarks, old-fashioned candy and Liberty Square cups."},
  {"id": "el-mercado", "park": "lands", "area": "earth", "land": "America · Fiesta Plaza", "name": "El Mercado", "font": "Sancreek", "col": "#c2410c", "cat": "Market", "cap": 300, "opened": "Mid 2017", "desc": "An open-air market under strings of papel picado, and the first thing you walk into at Fiesta Plaza, set up like a farmers' market with stalls instead of shelves. Woven bags and baskets, hand-painted pottery, blankets, hot sauces, Mexican candy and Fiesta Plaza souvenirs."},
  {"id": "galerie-paris", "park": "lands", "area": "earth", "land": "Europe · Paris", "name": "Galerie de Paris", "font": "Great Vibes", "col": "#9f1239", "cat": "Gifts", "cap": 240, "opened": "2021", "desc": "A 1940s Paris department-store arcade at the foot of the Eiffel Tower, with perfume and soaps, berets and scarves, Eiffel Tower souvenirs, Flyin' Through Europe merch and Le Cirque Fantastique keepsakes."},
  {"id": "eldermore-curios", "park": "lands", "area": "earth", "land": "Europe · Eldermore", "name": "Curios of Eldermore", "font": "Uncial Antiqua", "col": "#312e81", "cat": "Gifts", "cap": 260, "desc": "A crooked shop of shelves that climb out of sight, where interactive wands choose their owner and work at spell spots all over Eldermore. Also robes, Hagrid's Motorcycle Run merch, dragon eggs, lanterns and spellbooks.", "opened": "2021"},
  {"id": "blackwater-outfitters", "park": "lands", "area": "water", "land": "Blackwater Bay", "name": "Blackwater Outfitters", "font": "Pirata One", "col": "#0f172a", "cat": "Park store", "cap": 380, "sig": true, "exit": true, "desc": "Element Water's main store, inside a pirate warehouse at the gate. Pirate hats and swords, ponchos and towels for the water rides, Element Water apparel and merch from every ride in Water. Open half an hour after Water closes.", "opened": "Early 2024"},
  {"id": "copper-supply", "park": "lands", "area": "water", "land": "Copper Harbor", "name": "Copper Harbor Supply Co.", "font": "Limelight", "col": "#9a3412", "cat": "Gifts", "cap": 200, "desc": "A factory supply store at the exit of Copper Climb with the coaster's merch, steampunk goggles and gear jewelry, Age of Industry collectibles and working brass gadgets.", "opened": "Early 2024"},
  {"id": "abyssal-supply", "park": "lands", "area": "water", "land": "Abyssal Point", "name": "Abyssal Station Supply", "font": "Orbitron:700", "col": "#0e7490", "cat": "Gifts", "cap": 200, "opened": "Early 2024", "desc": "The research station's supply depot, glowing blue at the exit of Hydro Protocol, with ride merch, glow-in-the-dark gear, light-up water bottles, space-crew patches and Pressure Point souvenirs."},
  {"id": "ember-gift-shop", "park": "lands", "area": "fire", "land": "Ashfall City", "name": "The Ember Grand Gift Shop", "font": "Cinzel Decorative:700", "col": "#7f1d1d", "cat": "Gifts", "cap": 240, "exit": true, "desc": "The old hotel gift shop on the Ember Grand's ground floor, frozen in time like the rest of the building, where you exit the ride. Bellhop caps, room keys, \"I survived the Ember Grand\" shirts, ride photos and Element Fire apparel.", "opened": "Late 2024"},
  {"id": "cinder-co", "park": "lands", "area": "fire", "land": "Ashfall City", "name": "Cinder & Co.", "font": "Cinzel:700", "col": "#9a3412", "cat": "Gifts", "cap": 220, "opened": "Late 2024", "desc": "A restored ironmonger's shop on Ashfall City's main street, selling Element Fire apparel, smoke-scented candles, ember lanterns, Firestarters merch and pins from the city's restoration."},
  {"id": "beta-test-store", "park": "beta", "area": "campus", "land": "Elemental Campus", "name": "The BETA Test Store", "font": "Audiowide", "col": "#334155", "cat": "Park store", "cap": 450, "sig": true, "exit": true, "desc": "Elemental BETA's main store, built like a prototype warehouse by the front gate. Merch from every BETA land, \"I survived the beta test\" shirts, Elemental Campus apparel and limited-run prototype pins that change every few weeks. Open half an hour after the park closes.", "opened": "Early 2012"},
  {"id": "emerald-emporium", "park": "beta", "area": "emerald", "land": "Wicked’s Emerald City", "name": "Emerald City Emporium", "font": "Berkshire Swash", "col": "#15803d", "cat": "Gifts", "cap": 320, "desc": "A glittering green department store in the heart of Emerald City, with Elphaba and Glinda costumes, wands and hats, Defying Gravity merch, bubble wands and everything in emerald.", "opened": "May 18, 2025"},
  {"id": "puppet-workshop", "park": "beta", "area": "puppets", "land": "Puppet’s Paradise", "name": "The Puppet Workshop", "font": "Luckiest Guy", "col": "#db2777", "cat": "Gifts", "cap": 160, "desc": "Build your own puppet at a long workbench, pick its eyes, hair and outfit, and take it home in a little traveling box. Also Puppet Parade River Run plush and toys.", "opened": "Mid 2020"},
  {"id": "grid-terminal", "park": "beta", "area": "grid", "land": "Tron’s Grid District", "name": "Grid Merch Terminal", "font": "Tektur:700", "col": "#0369a1", "cat": "Gifts", "cap": 180, "desc": "A glowing terminal at the exit of TRON: Light Cycle Run with light-up jackets, identity discs, light cycle models and ride photos.", "opened": "Early 2019"},
  {"id": "celestial-gifts", "park": "celestial", "area": "celestial", "land": "Front Gate", "name": "Celestial Gifts", "font": "Cinzel:700", "col": "#3b2a8a", "cat": "Gifts", "cap": 1500, "exit": true, "sig": true, "opened": "Early 2019", "desc": "A huge glass-roofed store right at the gate, far bigger than a park this size needs: Celestial Park apparel and blankets, picnic gear, grill tools, star maps and telescopes, plush, mugs, candles and home goods, plus merch from both theme parks. It can hold an enormous crowd, so it almost never feels full, and it stays open half an hour after the park closes."}
],

comingSoon: [

]
};
