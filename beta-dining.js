/* Places to eat at Elemental BETA. Same fields as the restaurants in data.js.
   seats and turn (minutes a table is used) set how many people a place can feed; hot = how popular it is next to the others. */
(function(){
const D=window.EA_DATA,B=(id,name,font,area,land,kind,o)=>D.dining.push(Object.assign({id,name,font,park:"beta",area,land,kind,scene:area,util:1,close:null},o));
const T=(bg,ink,accent)=>({bg,ink,accent});
/* ── Radiator Valley ── */
B("sparkplug","The Sparkplug Diner","Monoton","radiator","Radiator Valley","quick",{col:"#b91c1c",theme:T("#fff6ec","#3b150c","#c2281c"),seats:620,turn:35,hot:1.45,service:"qr",cuisine:"Roadside diner",price:"$$",opened:"Early 2012",open:10.5,
  desc:["A chrome-and-neon diner built into an old service station, with red vinyl booths, a jukebox at every table and a counter that looks straight into the kitchen.",
    "It's been BETA's most popular place to eat since the park opened. Come around sunset if you can: the sign out front is one of the first to light up in the valley."],
  menu:[{group:"Burgers & Sandwiches",items:[["The Sparkplug","Double smash burger, American cheese, grilled onions, diner sauce, fries",15.99,"sig"],["Green Chile Cheeseburger","Roasted Hatch chiles, pepper jack, fries",16.49],["Fried Chicken Sandwich","Buttermilk chicken, pickles, slaw, fries",15.49],["Patty Melt","Griddled rye, Swiss, caramelized onions, fries",15.49],["Veggie Burger","Black bean patty, avocado, chipotle mayo, fries",14.99]]},
    {group:"Blue Plates",items:[["Meatloaf Dinner","Mashed potatoes, gravy, green beans",17.49],["Fried Chicken Plate","Three pieces, mashed potatoes, a biscuit",18.49],["Kids' Mini Burgers","Two, with fries or fruit",9.49]]},
    {group:"Shakes & Pie",items:[["Hand-Spun Milkshake","Vanilla, chocolate, strawberry or cherry",7.99],["Hubcap Apple Pie","Warm, with vanilla ice cream",7.49],["Root Beer Float","",6.49]]},
    {group:"Drinks",items:[["Cherry Cola","",4.79],["Fresh Coffee","",3.79]]}]});
B("dust-devil","Dust Devil Chili Co.","Smokum","radiator","Radiator Valley","quick",{col:"#c2410c",theme:T("#fdf1e2","#41200b","#c2560c"),seats:380,turn:28,hot:1.05,service:"counter",cuisine:"Southwest chili",price:"$$",opened:"Late 2015",open:11,
  desc:["A dusty red barn off the main road that does one thing: chili, five ways, from a mild white chicken to one that comes with a waiver taped to the counter.",
    "The shaded patio out back has the best view of the race track, so people eat slowly."],
  menu:[{group:"Chili Bowls",items:[["Valley Red","Slow-cooked beef, dried chiles, cornbread",13.99,"sig"],["White Chicken Chili","Green chiles, white beans, lime crema",13.49],["Three-Bean Chili","Vegan, with roasted corn",12.49],["The Dust Devil","Very, very hot. Sign the sheet first",14.99]]},
    {group:"Loaded",items:[["Chili Cheese Dog","All-beef, onions, fries",13.49],["Loaded Chili Fries","Cheddar, jalapeños, sour cream",12.49],["Baked Potato","Chili, cheese, scallions",11.99]]},
    {group:"Sides & Drinks",items:[["Skillet Cornbread","Honey butter",5.99],["Prickly Pear Lemonade","",5.49],["Iced Tea","",4.49]]}]});
B("cooldown","Cooldown Creamery","Chewy","radiator","Radiator Valley","snack",{col:"#0891b2",theme:T("#eefaff","#0b3340","#0891b2"),seats:110,turn:8,hot:1.05,service:"counter",cuisine:"Soft serve & floats",price:"$",opened:"Early 2012",open:10,cold:true,curve:"snack",
  desc:["Soft serve and floats from a silver trailer in the shade of the mesa. The Overheater comes in a little oil can you get to keep."],
  menu:[{group:"Menu",items:[["The Overheater","Orange and vanilla swirl, popping candy, souvenir oil can",9.99,"sig"],["Soft Serve Cone","Vanilla, chocolate or twist",5.99],["Classic Float","Root beer, orange or cherry",6.49],["Frozen Lemonade","",5.49],["Bottled Water","",3.79]]}]});
/* ── Emerald City ── */
B("emerald-hall","The Emerald Dining Hall","Limelight","emerald","Wicked’s Emerald City","table",{col:"#0f7a45",theme:T("#eefaf1","#0a2f1d","#0f8a4f"),seats:460,turn:70,hot:1.35,service:"host",cuisine:"Grand Ozian dining",price:"$$$",opened:"May 18, 2025",open:11.5,
  desc:["BETA's one true sit-down restaurant: a green glass ballroom at the foot of the tower, with gold palms, a ceiling that slowly changes color and a string quartet most evenings.",
    "Every table gets a pair of green-tinted glasses, and the kitchen plays along. Some dishes only look right with them on."],
  menu:[{group:"To Start",items:[["Poppy Seed Rolls","Whipped herb butter",9],["Emerald Pea Soup","Mint, crème fraîche",12],["Green Goddess Salad","Little gem, avocado, pistachio",14]]},
    {group:"Main Courses",items:[["Tower Short Rib","Braised twelve hours, green peppercorn sauce, potato purée",42,"sig"],["Herb-Crusted Salmon","Asparagus, lemon butter",37],["Roast Half Chicken","Salsa verde, crispy potatoes",32],["Spinach Ravioli","Ricotta, brown butter, sage",27],["Junior Scholar's Plate","Chicken or pasta, with fruit",15]]},
    {group:"Desserts",items:[["The Popular Pavlova","Pink meringue, raspberries, rose cream",14],["Pistachio Soufflé","Dark chocolate sauce",15]]},
    {group:"Drinks",items:[["Emerald Fizz","Lime, cucumber, tonic, edible glitter",9],["Sparkling Wine","By the glass",16]]}]});
B("oz-market","The Grand Market of Oz","Cinzel Decorative:700","emerald","Wicked’s Emerald City","quick",{col:"#15803d",theme:T("#f1fbef","#12331a","#2f8f3f"),seats:880,turn:30,hot:1.3,service:"qr",cuisine:"Food hall",price:"$$",opened:"May 18, 2025",open:10,
  desc:["A two-story food hall under a green iron roof, with a different kitchen for every corner of Oz and long shared tables down the middle. It feeds more people than any other place in BETA.",
    "Order from as many counters as you want on one code, and it all comes to your table together."],
  menu:[{group:"Munchkin Country",items:[["Corn Fritters","Honey, chive cream",9.49],["Chicken Pot Pie","Flaky crust, peas and carrots",14.99,"sig"],["Mini Grilled Cheese Trio","With tomato soup",12.49]]},
    {group:"Winkie Country",items:[["Golden Curry Bowl","Chicken or chickpea, turmeric rice",14.99],["Roasted Squash Flatbread","Goat cheese, hot honey",13.49]]},
    {group:"Quadling Country",items:[["Red Pepper Pasta","Slow-roasted tomato, basil, parmesan",14.49],["Smoked Sausage Plate","Red cabbage, potatoes, mustard",15.49]]},
    {group:"Gillikin Country",items:[["Purple Potato Gnocchi","Mushrooms, cream",15.49],["Blackberry Cobbler","",7.99]]},
    {group:"Drinks",items:[["Green Apple Cider","Hot or iced",5.49],["Fountain Drink","",4.49]]}]});
B("poppyfield","Poppyfield Bakery","Great Vibes","emerald","Wicked’s Emerald City","snack",{col:"#be123c",theme:T("#fff1f3","#43101c","#be123c"),seats:130,turn:12,hot:1.1,service:"counter",cuisine:"Bakery & coffee",price:"$",opened:"May 18, 2025",open:9,curve:"brunch",
  desc:["A warm little bakery just inside the gates, covered in painted poppies. It opens with the park, so it's the first smell most people get of Emerald City."],
  menu:[{group:"Baked Today",items:[["Poppy Seed Bun","Lemon glaze, still warm",5.99,"sig"],["Ham & Gruyère Croissant","",7.99],["Pink Velvet Cupcake","Strawberry cream cheese",6.49],["Green Velvet Cupcake","Mint chocolate",6.49],["Broomstick Pretzel","Cinnamon sugar or salt",6.99]]},
    {group:"Drinks",items:[["Latte","",5.79],["Hot Chocolate","",5.29],["Fresh Orange Juice","",4.99]]}]});
B("green-elixir","The Green Elixir","Limelight","emerald","Wicked’s Emerald City","snack",{col:"#16a34a",theme:T("#effdf3","#0b2f19","#16a34a"),seats:130,turn:7,hot:1.2,service:"counter",cuisine:"Glowing drinks",price:"$",opened:"May 18, 2025",open:10,cold:true,curve:"snack",
  desc:["A copper cart full of bubbling glass bottles. The house drink glows, changes color when you stir it and nobody working there will tell you what's in it."],
  menu:[{group:"Elixirs",items:[["The Green Elixir","Green apple, melon, sour candy, a glow at the bottom",8.99,"sig"],["The Pink One","Strawberry, vanilla foam, sugar pearls",8.99],["Frozen Elixir","Blended with lime ice",8.49],["Souvenir Bottle","Refills all day",16.99]]},{group:"Bites",items:[["Emerald Popcorn","Green caramel",6.99],["Bottled Water","",3.79]]}]});
/* ── Puppet's Paradise ── */
B("stitched-spoon","The Stitched Spoon","Fredoka:700","puppets","Puppet’s Paradise","quick",{col:"#c23d7a",theme:T("#fff3f8","#431630","#c23d7a"),seats:640,turn:33,hot:1.2,service:"qr",cuisine:"Family comfort food",price:"$$",opened:"Mid 2020",open:10.5,
  desc:["Everything in here is built at puppet scale, so the spoons are as tall as a kid and the ceiling lamps are buttons. The puppets who run the kitchen pop out of the walls to argue about the recipe.",
    "The food is simple and good, and it's the easiest place in the park to eat with little ones."],
  menu:[{group:"Mains",items:[["Patchwork Mac & Cheese","Four cheeses, toasted breadcrumb squares",12.99,"sig"],["Chicken Tenders","With fries and three dips",13.99],["Spaghetti & Meatballs","Garlic bread",13.99],["Turkey & Cheddar Melt","Tomato soup",13.49],["Rainbow Veggie Bowl","Rice, roasted vegetables, sesame dressing",12.99]]},
    {group:"For Small Puppets",items:[["Button Pizza","Cheese or pepperoni, with fruit",8.99],["Mini Mac","With apple slices",7.99]]},
    {group:"Sweets & Drinks",items:[["Giant Yarn Ball Donut","Spun-sugar frosting, big enough for two",9.49],["Fruit Punch","",4.49],["Milk","",2.99]]}]});
B("button-bow","Button & Bow Sweets","Chewy","puppets","Puppet’s Paradise","snack",{col:"#7c3aed",theme:T("#f7f1ff","#2b1250","#7c3aed"),seats:120,turn:9,hot:1.05,service:"counter",cuisine:"Cookies & candy",price:"$",opened:"Mid 2020",open:9.5,curve:"snack",
  desc:["A tiny candy shop where the cookies are shaped like buttons and a puppet stamps your bag. Decorate your own is messy and worth it."],
  menu:[{group:"Menu",items:[["Button Cookie","Sugar cookie, ribbon laces",4.99,"sig"],["Decorate Your Own","Two cookies, icing, sprinkles",9.99],["Cotton Candy Stuffing","Pink, blue or both",6.49],["Fudge Square","",5.49],["Chocolate Milk","",3.99]]}]});
/* ── Grid District ── */
B("power-cell","Power Cell","Orbitron:700","grid","Tron’s Grid District","quick",{col:"#0f86b8",theme:T("#ecf8ff","#062536","#0b7fb0"),seats:560,turn:28,hot:1.25,service:"counter",cuisine:"Bowls & black-bun burgers",price:"$$",opened:"Early 2019",open:10.5,
  desc:["A black glass canteen with tables that light up when your food is ready. Order at the wall, take a seat, and follow the line on the floor when it turns orange.",
    "It's fast, it's filling and it's the go-to between rides on a busy night."],
  menu:[{group:"Bowls",items:[["Voltage Ramen","Spicy miso broth, pork, soft egg, scallions",15.99,"sig"],["Crispy Chicken Rice Bowl","Soy glaze, pickled cucumber",14.99],["Tofu Circuit Bowl","Sesame noodles, edamame, chili crisp",13.99]]},
    {group:"Black-Bun Burgers",items:[["The Overclock","Double beef, blue cheese, crispy onions",16.49],["The Standard","Beef, cheddar, lettuce, tomato",14.49],["Kids' Core Burger","With fruit",9.49]]},
    {group:"Sides & Drinks",items:[["Grid Fries","Waffle cut, blue salt",5.99],["Dumplings","Five, pork or veggie",8.99],["Blue Current","Blue raspberry, lemon, glowing ice cube",6.99]]}]});
B("byte-bar","Byte Bar","Audiowide","grid","Tron’s Grid District","snack",{col:"#0369a1",theme:T("#eef6ff","#08233d","#0369a1"),seats:120,turn:7,hot:1.05,service:"counter",cuisine:"Snacks & energy drinks",price:"$",opened:"Early 2019",open:10,curve:"snack",
  desc:["A walk-up window lit entirely in blue. Everything comes in perfect cubes, including the churros."],
  menu:[{group:"Menu",items:[["Churro Cubes","Cinnamon sugar, chocolate dip",7.49,"sig"],["Pretzel Bytes","Beer cheese",7.99],["Glow Slush","Blue or orange, pick a team",6.99],["Iced Coffee","",5.49],["Bottled Water","",3.79]]}]});
/* ── Archives & Campus ── */
B("commissary","The Campus Commissary","Marcellus SC","campus","Elemental Campus","quick",{col:"#334155",theme:T("#f5f7fa","#1b2533","#92400e"),seats:680,turn:30,hot:1.15,service:"qr",cuisine:"Cafeteria classics",price:"$$",opened:"Late 2024",open:9,
  desc:["The real employee cafeteria at Elemental Campus, opened to guests when the tour came back in 2024. Ride designers and accountants eat at the next table, and there's usually a model of something on the way in that nobody will explain.",
    "The menu changes every day. The chalkboard tells you which team picked it."],
  menu:[{group:"Breakfast",items:[["Two-Egg Plate","Bacon or sausage, potatoes, toast",12.99],["Breakfast Burrito","Egg, cheese, chorizo, salsa",11.99]]},
    {group:"The Hot Line",items:[["Today's Team Pick","Whatever the chalkboard says",14.49,"sig"],["Carved Turkey Plate","Stuffing, gravy, cranberry",16.49],["Baked Ziti","Garlic bread",13.49]]},
    {group:"Grill & Greens",items:[["Commissary Burger","Fries",13.99],["Build-Your-Own Salad","Any six toppings",12.99],["Tomato Soup & Grilled Cheese","",12.49]]},
    {group:"Dessert & Drinks",items:[["Sheet Cake Square","It's always somebody's birthday",4.99],["Coffee","Free refills",3.49]]}]});
B("batch-zero","Batch Zero Coffee Lab","Major Mono Display","campus","Elemental Campus","snack",{col:"#92400e",theme:T("#fbf4ec","#2f1a0c","#92400e"),seats:120,turn:10,hot:1.1,service:"counter",cuisine:"Experimental coffee & donuts",price:"$",opened:"Late 2024",open:9,curve:"brunch",
  desc:["This is where Elemental tries out every new drink and pastry before the other parks get it. You vote on the cup when you're done, and the losers are gone by next week."],
  menu:[{group:"On Trial",items:[["Batch of the Week","Ask what it is. They'll tell you, but not why",6.49,"sig"],["Smoked Maple Cold Brew","",5.99],["Brown Butter Latte","",6.29]]},{group:"Passed the Test",items:[["Glazed Potato Donut","",3.99],["Everything Bagel Donut","Savory, with cream cheese",4.99],["House Coffee","",3.79]]}]});
})();
