/* Entertainment: character meet and greets, parades and limited-time events at Elemental Jacksonville.
   Showtimes and lines are worked out in engine.js (section 8b). Pictures are images/ent/<id>.svg, drawn by tools/ent_art.py.
   meets  norm = a normal day, full = the holiday season and the busiest days, when the performers keep trading off.
          sets: [fewest, most] visits of len hours · span: [from, to] all day, where "open", "close" or "close-1" follow the park.
          base = the line in minutes on a day that's a 5 on the Crowd Calendar, cap = as long as it ever gets.
   events season = when it runs (see SEASONS in engine.js), days: all | weekend | busy, t = start (24-hour), len = minutes. */
(function(){
const D=window.EA_DATA;
D.meets=[
  {id:"jack",name:"Jack the Lumberjack",font:"Rye",park:"lands",area:"earth",land:"Tundra Forest",where:"The chopping yard, Tundra Forest",col:"#8a4b22",outdoor:true,
   norm:{sets:[3,4],len:1},full:{span:[9.5,"close-1"]},base:20,cap:45,
   tag:"An original since the early days",
   desc:["Jack is one of the park's original characters: a giant of a man in furs, braids and a Viking helmet who swears he's just a simple lumberjack.",
     "He doesn't stand still for photos. Expect him to split a log mid-sentence, size up your axe swing and hand the smallest kid in line a wood chip for luck."]},
  {id:"queen",name:"The Queen of Eldermore",font:"Cinzel Decorative:700",park:"lands",area:"earth",land:"Europe · Eldermore",where:"Castle courtyard, Eldermore",col:"#4c3a8f",outdoor:true,
   norm:{sets:[2,3],len:1},full:{span:[10,"close-2"]},base:25,cap:50,
   tag:"Royal audience",
   desc:["The ruler of Eldermore receives visitors in the castle courtyard, with her guards on either side and a lantern-lit throne behind her.",
     "She takes her time with every family, asks what magic you've learned so far, and remembers a bow. She isn't out for long on a normal day, so check the times."]},
  {id:"leonardo",name:"Leonardo & Friends",font:"IM Fell English SC",park:"lands",area:"earth",land:"Europe · 1940s Paris",where:"The Salon, beside the Eiffel Tower",col:"#8c2f39",popular:true,indoor:true,
   norm:{span:[10,"close-2"]},full:{span:[9.5,"close-1"]},base:35,cap:75,
   tag:"Leonardo da Vinci, with Mozart and Shakespeare",
   desc:["Inside a grand Paris salon by the Eiffel Tower, history's most famous guests are in town for the evening. Leonardo da Vinci hosts most of the day, and Mozart and Shakespeare take turns dropping in.",
     "Leonardo sketches while he talks, Mozart hums whatever you ask for, and Shakespeare has an insult ready if you want one. The whole line is indoors, past the salon's mirrors, paintings and half-finished flying machines.",
     "It's the most popular meet and greet at Elemental Lands."]},
  {id:"mr-america",name:"Mr. America",font:"Ultra",park:"lands",area:"earth",land:"America · Liberty Square",where:"The White House lawn, Liberty Square",col:"#1f3f8f",outdoor:true,
   norm:{sets:[1,2],len:.75},full:{sets:[4,5],len:1.25},fullSeason:"stars",inParade:"stars-stripes",base:20,cap:40,
   tag:"Usually out walking",
   desc:["You'll see Mr. America coming long before he gets to you. He's about eight feet of stars and stripes under a very tall hat, and he knows every street in Liberty Square.",
     "He spends most of the day walking around, shaking hands and marching with the drummers, and only stops for a proper meet and greet once or twice. On holidays he stays put a lot longer."]},
  {id:"washington",name:"George Washington & His Men",font:"Playfair Display SC:700",park:"lands",area:"earth",land:"America · Liberty Square",where:"The Portrait Hall, Liberty Square",col:"#6b4a1f",indoor:true,virtual:true,
   norm:{span:["ee","close"]},full:{span:["ee","close"]},base:5,cap:25,
   tag:"A painting that talks back",
   desc:["Step up to a wall-sized painting of the general and a few of his men, and he looks down and says hello. Then he comments on your shoes.",
     "The whole painting is alive. They answer your questions, argue with each other and ask a few of their own, and no two conversations are the same. It's open whenever the park is, and most of the time you can walk right up."]},
  {id:"captain",name:"The Captain of Blackwater Bay",font:"Pirata One",park:"lands",area:"water",land:"Blackwater Bay",where:"The main dock, Blackwater Bay",col:"#12414f",outdoor:true,
   norm:{span:[10,"close-2"],gaps:1},full:{span:[9.5,"close"]},base:15,cap:40,
   tag:"Sometimes with the crew",
   desc:["The Captain keeps an eye on the bay from the end of the main dock, and will happily explain why everything you're carrying belongs to the ship.",
     "Some of the crew usually hang around too. Kids can sign on as deckhands, and nobody has ever been made to walk the plank. Officially."]},
  {id:"fathom",name:"Fathom, the Station Robot",font:"Russo One",park:"lands",area:"water",land:"Abyssal Point",where:"Research deck, Abyssal Point",col:"#0b6f86",indoor:true,robot:true,
   norm:{sets:[4,5],len:1.25},full:{span:[9.5,"close-1"]},base:25,cap:55,
   tag:"A real robot, not a costume",
   desc:["Fathom is a full-size humanoid robot, and the strangest part is how normal it feels. It turns to face you, talks with its hands, leans in to hear the quiet kids and answers in real time.",
     "There's a live performer behind the voice, and the station's engineers stand right beside it, ready to explain how it works or argue with it.",
     "It's some of the most advanced technology in the park, so now and then it goes in for repairs for a few days."]}
];
/* Characters who just wander: no line, no schedule */
// Elements Unite gets a picture too
{const u=D.shows.find(x=>x.id==="elements-unite");if(u)u.img="images/ent/elements-unite.svg"}
D.roam=[
  {park:"lands",area:"earth",name:"Liberty Square",text:"Mr. America, drummers and founding-era locals"},
  {park:"lands",area:"earth",name:"Wonder Gardens",text:"Garden characters who play along with the kids all day"},
  {park:"lands",area:"fire",name:"Element Fire",text:"Ashfall City locals and street fire performers"}
];
D.events=[
  {id:"holiday-parade",kind:"parade",name:"Elemental Holiday Parade",font:"Mountains of Christmas:700",park:"lands",area:"earth",land:"Element Earth",where:"Great North to the White House, around the fountain plaza",
   season:"holidays",days:"all",t:17.5,extra:14,len:30,col:"#b3202c",draw:.2,when:"Mid-November to early January",
   desc:["Floats from every land, giant balloons, marching toy soldiers and a full brass band. It starts in the Great North and circles the fountain plaza on its way to the White House.",
     "Santa rides on the last float. When he gets to the White House lawn he lights the big tree, and it snows on Liberty Square.",
     "It runs once a day, and twice on the busiest days. People start saving spots about 30 minutes ahead, and the fountain plaza has the most room."]},
  {id:"nye-lands",kind:"party",name:"Midnight on the Lawn",font:"Limelight",park:"lands",area:"earth",land:"America · Liberty Square",where:"The White House lawn and the fountain plaza",
   season:"nye",days:"all",t:22.5,len:90,col:"#1d2a6b",draw:.4,when:"New Year's Eve only",
   desc:["After Elements Unite, the White House lawn turns into a street party: DJs on the steps, dancers on stilts, party hats for everybody and a giant clock lit up across the front of the building.",
     "The whole park counts down together, and the confetti goes off at midnight. It's the one night a year the park stays open until 12."]},
  {id:"carnaval",kind:"parade",name:"Carnaval de Fiesta Plaza",font:"Chango",park:"lands",area:"earth",land:"America · Fiesta Plaza",where:"Fiesta Plaza to the fountain plaza",
   season:"carnaval",days:"weekend",t:19.25,len:25,col:"#0f8a6d",draw:.14,when:"Friday to Sunday, early February to Easter",
   desc:["Feathered dancers, samba drums and glowing floats roll out of Fiesta Plaza after dark, throwing beads to anyone with their hands up.",
     "Stick around afterward. The bands walk back to Fiesta Plaza and keep playing."]},
  {id:"stars-stripes",kind:"parade",name:"Stars & Stripes Parade",font:"Ultra",park:"lands",area:"earth",land:"America · Liberty Square",where:"Liberty Square and the White House",
   season:"stars",days:"all",t:18.5,len:20,col:"#1f3f8f",draw:.12,when:"Memorial Day weekend and July 2 to 5",
   desc:["Mr. America leads the way, with marching bands, stilt walkers, rolling Liberty Bells and more flags than anyone has counted.",
     "On the Fourth of July it moves to the afternoon, so there's time to get to the parade and fireworks at ESPN Stadium."]},
  {id:"pumpkin",kind:"parade",name:"The Pumpkin Parade",font:"Creepster",park:"lands",area:"earth",land:"Wonder Gardens",where:"Wonder Gardens to the fountain plaza",
   season:"halloween",days:"weekend",t:16,len:20,col:"#c2560c",draw:.12,when:"Weekends in October, daily the last week",
   desc:["Halloween for the little ones: grinning pumpkin floats, friendly ghosts and a dancing scarecrow band, with candy handed out along the way.",
     "Kids in costume can walk the last stretch behind the final float. It's over well before dark, and nothing jumps out at anybody."]},
  {id:"smiles",kind:"parade",name:"Parade of Smiles",font:"Chango",park:"beta",area:"puppets",land:"Puppet’s Paradise",where:"Main street, Puppet’s Paradise",
   season:"holidays",alsoBusy:7.2,days:"all",t:15.5,len:20,col:"#c23d7a",draw:.16,when:"Daily for the holidays, and on busy days all year",
   desc:["The celebration from the end of Puppet Parade River Run, out on the real street: marching bands, giant puppets and performers who stop to dance with the crowd.",
     "For the holidays every puppet gets a scarf and the band switches to Christmas songs."]},
  {id:"emerald-tree",kind:"event",name:"Emerald Tree Lighting",font:"Limelight",park:"beta",area:"emerald",land:"Wicked’s Emerald City",where:"The gates of Emerald City",
   season:"holidays",days:"all",t:"sunset",len:10,col:"#0f7a45",draw:.1,when:"Nightly, mid-November to early January",
   desc:["Right after sunset, the guards at the gate count down and a five-story tree turns emerald green, one ring of lights at a time, until the whole city glows with it.",
     "It only takes about 10 minutes, and the lights stay on until the park closes."]},
  {id:"nye-beta",kind:"party",name:"Grid Countdown",font:"Orbitron:800",park:"beta",area:"grid",land:"Tron’s Grid District",where:"Grid District",
   season:"nye",days:"all",t:22,len:120,col:"#0f86b8",draw:.4,when:"New Year's Eve only",
   desc:["Two hours of music and light in the Grid District, with the whole street synced to the beat and DJs playing from above the crowd.",
     "The countdown runs across every building, and at midnight the Grid goes completely dark for one second before everything comes back on at once."]}
];
})();
