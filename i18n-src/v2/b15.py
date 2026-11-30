def S(hf, lf, he, le, sfr, lfr, sen, len_):
    return dict(hook_fr=hf, look_fr=lf, hook_en=he, look_en=le, sfr=sfr, lfr=lfr, sen=sen, len=len_)

V = {
"Les chevaux de Venise": S(
 "Napoléon y avait posé des chevaux pris à Venise.",
 "Levez les yeux vers le char et ses quatre chevaux, en haut de l'arc.",
 "Napoleon put horses taken from Venice on top of it.",
 "Look up at the chariot and its four horses on top of the arch.",
"""Vous êtes devant l'arc de triomphe du Carrousel, élevé en 1806-1808 pour célébrer les victoires de Napoléon en 1805. À son sommet, l'empereur fait installer les quatre chevaux antiques en bronze rapportés de la basilique Saint-Marc de Venise. Rendus en 1815, ils sont remplacés en 1828 par un quadrige du sculpteur Bosio. Levez les yeux vers le char.""",
"""Vous êtes devant l'arc de triomphe du Carrousel, entre le Louvre et les Tuileries. Il est plus petit et plus ancien que celui de l'Étoile.

Napoléon le fait élever entre 1806 et 1808 pour célébrer ses victoires de 1805, dont Austerlitz. Ses façades de marbre rose et blanc racontent ces campagnes.

Pour le couronner, l'empereur choisit un trophée : les quatre chevaux antiques en bronze doré de la basilique Saint-Marc de Venise, emportés par l'armée française en 1798. Après la chute de Napoléon, en 1815, l'Autriche les fait rendre à Venise. En 1828, le sculpteur François-Joseph Bosio les remplace par un quadrige neuf, mené par une figure de la Restauration.

Levez les yeux vers le char et ses quatre chevaux.""",
"""You're in front of the Arc de Triomphe du Carrousel, built in 1806-1808 to celebrate Napoleon's victories of 1805. On top the emperor placed the four ancient bronze horses brought from St Mark's Basilica in Venice. Returned in 1815, they were replaced in 1828 by a chariot group by the sculptor Bosio. Look up at the chariot.""",
"""You're in front of the Arc de Triomphe du Carrousel, between the Louvre and the Tuileries. It is smaller and older than the one at the Étoile.

Napoleon had it built between 1806 and 1808 to celebrate his victories of 1805, Austerlitz among them. Its pink and white marble faces tell the story of those campaigns.

To crown it, the emperor chose a trophy: the four ancient gilded bronze horses of St Mark's Basilica in Venice, carried off by the French army in 1798. After Napoleon's fall in 1815, Austria had them returned to Venice. In 1828 the sculptor François-Joseph Bosio replaced them with a new four-horse chariot, driven by a figure of the Restoration.

Look up at the chariot and its four horses."""),

"L’usine devenue jardin": S(
 "Un grand parc à la place d'une usine automobile.",
 "Regardez la grande pelouse, les serres de verre et le ballon captif.",
 "A big park where a car factory once stood.",
 "Look at the big lawn, the glass greenhouses and the tethered balloon.",
"""Vous êtes au parc André-Citroën, ouvert en 1992 au bord de la Seine. Ici s'élevait depuis 1915 l'usine d'André Citroën, d'où sortait notamment la Traction Avant. Quand l'usine quitte le quai de Javel, la Ville y crée ce parc de 14 hectares. Regardez la grande pelouse, les deux serres de verre et le ballon captif.""",
"""Vous êtes au parc André-Citroën, au bord de la Seine, dans le 15e arrondissement.

André Citroën est un ingénieur. Pendant la Première Guerre mondiale, il fabrique ici des obus. La guerre finie, il transforme son usine pour produire des automobiles en grande série, à l'américaine. Le quai de Javel devient le cœur de la marque, et en 1934 en sort la Traction Avant, l'une des voitures les plus célèbres de son temps.

Dans les années 1970, la production quitte Paris. La Ville rachète le terrain et organise un concours de paysagistes. Le parc ouvre en 1992 : une grande pelouse ouverte sur le fleuve, deux serres de verre, des jardins à thème. Un ballon captif emmène les visiteurs à 150 mètres de haut.

Regardez les serres et le ballon.""",
"""You're in the Parc André-Citroën, opened in 1992 on the Seine. From 1915 this was the site of André Citroën's factory, which produced the Traction Avant among others. When the factory left the Quai de Javel, the city created this 14-hectare park. Look at the big lawn, the two glass greenhouses and the tethered balloon.""",
"""You're in the Parc André-Citroën, on the Seine in the 15th arrondissement.

André Citroën was an engineer. During the First World War he made shells here. Once the war was over he converted his factory to mass-produce cars, American-style. The Quai de Javel became the heart of the brand, and in 1934 it turned out the Traction Avant, one of the most famous cars of its day.

In the 1970s production left Paris. The city bought the land and held a landscape competition. The park opened in 1992: a big lawn open to the river, two glass greenhouses, themed gardens. A tethered balloon takes visitors 150 metres up.

Look at the greenhouses and the balloon."""),

"Les serres d’Auteuil": S(
 "Des serres de 1898 sauvées lors de l'agrandissement de Roland-Garros.",
 "Regardez les grandes serres de verre et de fer du jardin.",
 "Greenhouses from 1898, saved when Roland-Garros expanded.",
 "Look at the garden's great glass and iron greenhouses.",
"""Vous êtes au jardin des serres d'Auteuil. Ses serres de verre et de fer, dessinées en 1898 par l'architecte Jean-Camille Formigé, produisaient les fleurs des parcs de Paris. Menacées par l'agrandissement de Roland-Garros, elles ont été conservées : le court Simonne-Mathieu, ouvert en 2019, est à demi enterré parmi de nouvelles serres. Regardez la grande serre tropicale.""",
"""Vous êtes au jardin des serres d'Auteuil, au bord du bois de Boulogne.

À la fin du XIXe siècle, Paris a besoin de milliers de plantes pour fleurir ses parcs et ses avenues. L'architecte Jean-Camille Formigé dessine en 1898 ces serres de verre et de fer, organisées autour d'un jardin à la française. La plus grande, tropicale, abrite palmiers et bananiers dans une chaleur humide.

Au début des années 2010, le stade de tennis voisin, Roland-Garros, veut s'agrandir sur une partie du jardin. Le projet provoque une longue bataille. Les serres historiques sont finalement préservées. Le nouveau court Simonne-Mathieu, inauguré en 2019, est à demi enterré et entouré de serres neuves.

Regardez la grande serre tropicale, au fond du jardin.""",
"""You're in the Jardin des Serres d'Auteuil. Its glass and iron greenhouses, designed in 1898 by the architect Jean-Camille Formigé, grew the flowers for the city's parks. Threatened by the expansion of Roland-Garros, they were kept: the Simonne-Mathieu court, opened in 2019, sits half sunk among new greenhouses. Look at the big tropical greenhouse.""",
"""You're in the Jardin des Serres d'Auteuil, at the edge of the Bois de Boulogne.

At the end of the 19th century Paris needed thousands of plants to brighten its parks and avenues. In 1898 the architect Jean-Camille Formigé designed these glass and iron greenhouses around a formal French garden. The largest, tropical one holds palms and banana plants in humid heat.

In the early 2010s the neighbouring tennis stadium, Roland-Garros, wanted to expand onto part of the garden. The plan sparked a long battle. The historic greenhouses were saved in the end. The new Simonne-Mathieu court, opened in 2019, is half sunk into the ground and surrounded by new greenhouses.

Look at the big tropical greenhouse at the far end of the garden."""),

"La Maison du Peuple": S(
 "Un marché le jour, une salle de spectacle le soir : un bâtiment-machine.",
 "Regardez le bâtiment d'acier et de verre de la Maison du Peuple, à Clichy.",
 "A market by day, a hall by night: a building that works like a machine.",
 "Look at the steel and glass Maison du Peuple in Clichy.",
"""Vous êtes à Clichy, devant la Maison du Peuple, inaugurée en 1939. Les architectes Eugène Beaudouin et Marcel Lods, avec le constructeur Jean Prouvé, l'ont conçue comme une machine : marché couvert le jour, salle de réunion ou de spectacle le soir, grâce à un toit ouvrant et des planchers mobiles. Regardez sa façade de métal et de verre.""",
"""Vous êtes à Clichy, devant la Maison du Peuple, un bâtiment de métal et de verre inauguré en 1939.

Dans les années 1930, la ville veut à la fois un marché couvert et une salle pour les réunions, le cinéma et les fêtes. Pour ne pas construire deux bâtiments, les architectes Eugène Beaudouin et Marcel Lods s'associent à Jean Prouvé, un ferronnier devenu constructeur, passionné par l'industrie.

Ils imaginent un édifice transformable. Le jour, le rez-de-chaussée accueille les étals du marché. Le soir, un plancher se déplace pour former une salle à l'étage, et une partie du toit peut s'ouvrir sur le ciel. Les panneaux de façade, légers, sont fabriqués en atelier. Le bâtiment est aujourd'hui classé monument historique.

Regardez les panneaux de métal de la façade.""",
"""You're in Clichy, in front of the Maison du Peuple, opened in 1939. The architects Eugène Beaudouin and Marcel Lods, with the builder Jean Prouvé, designed it as a machine: a covered market by day, a meeting or performance hall by night, thanks to an opening roof and movable floors. Look at its metal and glass façade.""",
"""You're in Clichy, in front of the Maison du Peuple, a metal and glass building opened in 1939.

In the 1930s the town wanted both a covered market and a hall for meetings, films and celebrations. Rather than build two buildings, the architects Eugène Beaudouin and Marcel Lods teamed up with Jean Prouvé, a metalworker turned builder with a passion for industry.

They came up with a convertible building. By day the ground floor held the market stalls. In the evening a floor slid into place to form a hall upstairs, and part of the roof could open to the sky. The light façade panels were made in a workshop. The building is now a listed historic monument.

Look at the metal panels of the façade."""),

"Les Deux Magots": S(
 "Le café de Saint-Germain-des-Prés et ses deux statues chinoises.",
 "Regardez la terrasse des Deux Magots, puis les deux statues dans la salle.",
 "The café of Saint-Germain-des-Prés and its two Chinese figures.",
 "Look at the Deux Magots' terrace, then the two statues inside.",
"""Vous êtes place Saint-Germain-des-Prés, devant Les Deux Magots. Le nom vient d'un magasin de nouveautés installé ici au XIXe siècle, orné de deux statuettes chinoises, des « magots », toujours présentes. Devenu café en 1885, il reçoit Verlaine, les surréalistes, Sartre et Beauvoir. Il crée son prix littéraire en 1933. Regardez les deux magots dans la salle.""",
"""Vous êtes place Saint-Germain-des-Prés, devant la terrasse des Deux Magots, face à la plus vieille église de Paris.

Au XIXe siècle, une boutique de nouveautés s'installe ici. Elle vend des soieries et décore sa vitrine de deux statuettes de marchands chinois, qu'on appelle des « magots ». En 1885, le lieu devient un café, qui garde le nom et les statuettes.

Le quartier attire les écrivains. Le poète Paul Verlaine vient ici, puis les surréalistes autour d'André Breton. Après la Seconde Guerre mondiale, Jean-Paul Sartre et Simone de Beauvoir, figures de l'existentialisme, y passent des heures à écrire. En 1933, le café crée son propre prix littéraire, le prix des Deux Magots, toujours décerné.

Regardez les deux magots, en hauteur dans la salle.""",
"""You're on place Saint-Germain-des-Prés, in front of Les Deux Magots. The name comes from a fancy-goods shop here in the 19th century, decorated with two Chinese figurines, "magots", which are still there. A café from 1885, it welcomed Verlaine, the Surrealists, Sartre and Beauvoir. It founded its literary prize in 1933. Look at the two magots inside.""",
"""You're on place Saint-Germain-des-Prés, in front of the terrace of Les Deux Magots, facing the oldest church in Paris.

In the 19th century a fancy-goods shop opened here. It sold silks and decorated its window with two figurines of Chinese merchants, known as "magots". In 1885 the place became a café, which kept the name and the figurines.

The district drew writers. The poet Paul Verlaine came here, then the Surrealists around André Breton. After the Second World War Jean-Paul Sartre and Simone de Beauvoir, leading figures of existentialism, spent hours writing here. In 1933 the café founded its own literary prize, the Prix des Deux Magots, still awarded today.

Look at the two magots, high up in the room."""),

"L’autre Liberté": S(
 "Une petite sœur de la statue de la Liberté, dans le jardin du Luxembourg.",
 "Cherchez la petite statue de la Liberté, côté rue Guynemer.",
 "A little sister of the Statue of Liberty in the Luxembourg Gardens.",
 "Look for the small Statue of Liberty on the rue Guynemer side.",
"""Vous êtes au jardin du Luxembourg, côté rue Guynemer, près d'une petite statue de la Liberté. Elle reprend un modèle en bronze d'Auguste Bartholdi, l'auteur de la grande statue de New York. Installé dans le jardin en 1906, l'original a été mis à l'abri au musée d'Orsay en 2012 et remplacé par une copie. Cherchez-la entre les arbres.""",
"""Vous êtes au jardin du Luxembourg, côté rue Guynemer. Entre les arbres se tient une petite statue de la Liberté.

Auguste Bartholdi est le sculpteur alsacien qui a conçu la statue géante offerte par la France aux États-Unis et inaugurée à New York en 1886. Pour mettre au point son œuvre, il réalise des modèles réduits. L'un d'eux, en bronze, est installé dans le jardin du Luxembourg en 1906.

Pendant un siècle, il reste exposé à la pluie et à la pollution. En 2012, pour le protéger, on le transporte au musée d'Orsay, où on peut toujours le voir. Une copie le remplace ici.

Paris compte plusieurs autres Liberté, dont la plus grande se dresse sur l'île aux Cygnes.

Cherchez la statue, flambeau levé, entre les arbres.""",
"""You're in the Luxembourg Gardens, on the rue Guynemer side, near a small Statue of Liberty. It reproduces a bronze model by Auguste Bartholdi, creator of the great statue in New York. Placed in the garden in 1906, the original was moved to the Musée d'Orsay for safekeeping in 2012 and replaced by a copy. Look for it among the trees.""",
"""You're in the Luxembourg Gardens, on the rue Guynemer side. Among the trees stands a small Statue of Liberty.

Auguste Bartholdi was the Alsatian sculptor who designed the giant statue given by France to the United States and unveiled in New York in 1886. To develop his work, he made scale models. One of them, in bronze, was placed in the Luxembourg Gardens in 1906.

For a century it stood exposed to rain and pollution. In 2012, to protect it, it was moved to the Musée d'Orsay, where it can still be seen. A copy replaced it here.

Paris has several other Liberties; the largest stands on the Île aux Cygnes.

Look for the statue, torch raised, among the trees."""),

"La halle aux bœufs": S(
 "Une halle où l'on vendait des bœufs, devenue lieu d'expositions.",
 "Regardez la Grande Halle de fer et de verre de la Villette.",
 "A hall where cattle were sold, now an exhibition venue.",
 "Look at La Villette's great iron and glass hall.",
"""Vous êtes devant la Grande Halle de la Villette, ouverte en 1867. Sous Napoléon III, le préfet Haussmann regroupe ici les abattoirs et le marché aux bestiaux de Paris. Cette halle de fer et de verre, dessinée par Jules de Mérindol, accueillait les bœufs mis en vente. Le marché ferme dans les années 1970. Regardez la charpente de fonte.""",
"""Vous êtes devant la Grande Halle de la Villette, une immense nef de fer et de verre.

Sous Napoléon III, le préfet Haussmann transforme Paris. Il veut éloigner du centre les abattoirs, sources d'odeurs et de maladies. En 1867, il les regroupe ici, au nord-est de la ville, avec le marché aux bestiaux. Les bêtes arrivent par le train et par le canal de l'Ourcq.

L'architecte Jules de Mérindol dessine cette halle, la plus grande du marché : on y vend les bœufs, par milliers chaque semaine. Pendant un siècle, la Villette vit au rythme de la viande. Le marché ferme dans les années 1970, et le site devient le parc de la Villette, ouvert dans les années 1980. La halle accueille aujourd'hui expositions, salons et concerts.

Regardez la charpente de fonte au-dessus de l'entrée.""",
"""You're in front of the Grande Halle de la Villette, opened in 1867. Under Napoleon III, Prefect Haussmann brought the slaughterhouses and cattle market of Paris together here. This iron and glass hall, designed by Jules de Mérindol, housed the cattle put up for sale. The market closed in the 1970s. Look at the cast-iron framework.""",
"""You're in front of the Grande Halle de la Villette, a huge iron and glass nave.

Under Napoleon III, Prefect Haussmann transformed Paris. He wanted the slaughterhouses, sources of smells and disease, away from the centre. In 1867 he brought them together here, in the north-east of the city, with the cattle market. The animals arrived by train and along the Ourcq canal.

The architect Jules de Mérindol designed this hall, the largest of the market: cattle were sold here, thousands each week. For a century La Villette lived to the rhythm of the meat trade. The market closed in the 1970s, and the site became the Parc de la Villette, opened in the 1980s. Today the hall hosts exhibitions, fairs and concerts.

Look at the cast-iron framework above the entrance."""),

"Les chais de Bercy": S(
 "Les anciens entrepôts du plus grand marché aux vins de Paris.",
 "Regardez les rails dans les pavés de la cour Saint-Émilion.",
 "The old warehouses of Paris's great wine market.",
 "Look at the rails in the cobbles of Cour Saint-Émilion.",
"""Vous êtes cour Saint-Émilion, dans les anciens chais de Bercy. Longtemps hors de Paris, Bercy échappait à l'octroi, la taxe sur les marchandises entrant en ville. Les négociants en vin s'y installent, et au XIXe siècle Bercy devient l'un des plus grands marchés aux vins du monde. Les entrepôts abritent aujourd'hui boutiques et restaurants. Regardez les rails dans les pavés.""",
"""Vous êtes cour Saint-Émilion, au milieu des anciens chais de Bercy.

Jusqu'en 1860, Bercy est un village hors de Paris. Or tout ce qui entre dans la capitale paie une taxe, l'octroi, et le vin plus que tout. Les négociants s'installent donc ici, juste derrière la limite, pour stocker leurs tonneaux sans payer. Les barriques arrivent par la Seine, toute proche.

Au XIXe siècle, Bercy devient l'un des plus grands marchés aux vins du monde : des centaines d'entrepôts, des rues pavées, des voies ferrées pour les wagons. L'activité décline après la Seconde Guerre mondiale. Dans les années 1990, la Ville transforme le quartier : un parc remplace la plupart des chais, et quelques entrepôts restaurés accueillent boutiques et restaurants.

Regardez les rails, encore pris dans les pavés.""",
"""You're on Cour Saint-Émilion, in the old wine warehouses of Bercy. Long outside Paris, Bercy escaped the octroi, the tax on goods entering the city. Wine merchants settled here, and in the 19th century Bercy became one of the world's biggest wine markets. The warehouses now hold shops and restaurants. Look at the rails in the cobbles.""",
"""You're on Cour Saint-Émilion, among the old wine warehouses of Bercy.

Until 1860 Bercy was a village outside Paris. Everything entering the capital paid a tax, the octroi, and wine more than anything. So merchants set up here, just outside the boundary, to store their barrels tax-free. The casks arrived by the Seine, close by.

In the 19th century Bercy became one of the biggest wine markets in the world: hundreds of warehouses, cobbled streets, rail lines for the wagons. Business declined after the Second World War. In the 1990s the city transformed the district: a park replaced most of the warehouses, and a few restored ones now house shops and restaurants.

Look at the rails, still set in the cobbles."""),

"La Cité du monde": S(
 "Des maisons du monde entier pour que les étudiants apprennent à se connaître.",
 "Regardez les maisons des différents pays le long des allées du parc.",
 "Houses from around the world so that students could get to know each other.",
 "Look at the different countries' houses along the park's paths.",
"""Vous êtes à la Cité internationale universitaire, fondée en 1925. Au lendemain de la Première Guerre mondiale, l'idée est de loger ensemble des étudiants du monde entier pour qu'ils apprennent à se connaître. Une quarantaine de maisons, souvent construites par des pays étrangers, se dressent dans le parc. La Fondation suisse est de Le Corbusier. Regardez les maisons le long des allées.""",
"""Vous êtes à la Cité internationale universitaire de Paris, un grand parc planté de maisons d'étudiants.

En 1925, la Première Guerre mondiale est encore dans toutes les mémoires. Le ministre André Honnorat et des mécènes comme Émile Deutsch de la Meurthe ont une idée : faire vivre ensemble des étudiants venus du monde entier, pour qu'en se connaissant ils construisent la paix.

Les maisons se multiplient, souvent financées par des pays étrangers qui y affichent leur architecture : maison du Japon, du Brésil, de la Suède, du Maroc. La Fondation suisse, achevée en 1933, est l'œuvre de Le Corbusier, l'architecte le plus influent du XXe siècle. Aujourd'hui, une quarantaine de maisons accueillent des milliers d'étudiants et de chercheurs.

Regardez les façades différentes le long des allées.""",
"""You're at the Cité internationale universitaire, founded in 1925. Just after the First World War, the idea was to house students from all over the world together so they could get to know each other. Around forty houses, many built by foreign countries, stand in the park. The Swiss Foundation is by Le Corbusier. Look at the houses along the paths.""",
"""You're at the Cité internationale universitaire de Paris, a large park dotted with student houses.

In 1925 the First World War was still fresh in everyone's mind. The minister André Honnorat and patrons such as Émile Deutsch de la Meurthe had an idea: to have students from all over the world live together, so that by getting to know each other they would build peace.

Houses multiplied, many funded by foreign countries that showcased their architecture: the houses of Japan, Brazil, Sweden, Morocco. The Swiss Foundation, finished in 1933, is the work of Le Corbusier, the most influential architect of the 20th century. Today around forty houses take in thousands of students and researchers.

Look at the different façades along the paths."""),

"L’eau qui pétille": S(
 "La première fontaine d'eau pétillante de Paris.",
 "Cherchez la fontaine d'eau pétillante dans le jardin de Reuilly.",
 "The first sparkling-water fountain in Paris.",
 "Look for the sparkling-water fountain in the Jardin de Reuilly.",
"""Vous êtes au jardin de Reuilly, aménagé sur une ancienne gare de marchandises et traversé en hauteur par la Coulée verte. En 2010, Eau de Paris, l'entreprise publique de l'eau, y installe la première fontaine d'eau pétillante de la capitale. L'eau, gazeuse et rafraîchie, est gratuite. Cherchez la fontaine près de la pelouse.""",
"""Vous êtes au jardin de Reuilly, dans le 12e arrondissement.

Au XIXe siècle, une voie ferrée relie la Bastille à Vincennes. Quand elle ferme, en 1969, son tracé est transformé en promenade plantée, la Coulée verte René-Dumont, qui passe ici sur une passerelle au-dessus du jardin. Le jardin lui-même occupe une ancienne gare de marchandises, avec une grande pelouse en creux.

En 2010, Eau de Paris, l'entreprise publique qui fournit l'eau aux Parisiens, y installe une fontaine d'un genre nouveau : elle distribue gratuitement de l'eau rafraîchie, plate ou pétillante. C'est la première de Paris. D'autres ont suivi depuis dans plusieurs arrondissements.

Cherchez la fontaine, et remplissez votre gourde si vous en avez une.""",
"""You're in the Jardin de Reuilly, laid out on a former goods station and crossed overhead by the Coulée verte. In 2010 Eau de Paris, the public water company, installed the capital's first sparkling-water fountain here. The chilled, fizzy water is free. Look for the fountain near the lawn.""",
"""You're in the Jardin de Reuilly, in the 12th arrondissement.

In the 19th century a railway linked the Bastille to Vincennes. When it closed in 1969, its route was turned into a planted walkway, the Coulée verte René-Dumont, which crosses here on a footbridge above the garden. The garden itself occupies a former goods station, with a big sunken lawn.

In 2010 Eau de Paris, the public company that supplies Parisians' water, installed a new kind of fountain here: it gives out chilled water, still or sparkling, for free. It was the first in Paris. Others have since followed in several arrondissements.

Look for the fountain, and fill your bottle if you have one."""),

"Le mur végétal du quai Branly": S(
 "Un mur de plantes sans terre, inventé par un botaniste.",
 "Regardez le mur végétal sur la façade du musée du quai Branly.",
 "A wall of plants with no soil, invented by a botanist.",
 "Look at the green wall on the façade of the Musée du Quai Branly.",
"""Vous êtes quai Branly, devant le mur végétal du musée consacré aux arts d'Afrique, d'Asie, d'Océanie et des Amériques, ouvert en 2006. Il est l'œuvre du botaniste Patrick Blanc, inventeur de ces jardins verticaux. Les plantes poussent sans terre, sur un feutre arrosé en continu. Regardez la façade : ses couleurs changent avec les saisons.""",
"""Vous êtes quai Branly, devant une façade entièrement couverte de plantes.

Patrick Blanc est un botaniste, un spécialiste des plantes. En étudiant les forêts tropicales, il observe des végétaux qui poussent sans terre, sur les falaises et les troncs d'arbres. Il en tire une invention : le mur végétal. Les racines s'accrochent à un feutre synthétique, humidifié en permanence par une eau enrichie en nutriments.

Pour le musée du quai Branly, ouvert en 2006 et consacré aux arts d'Afrique, d'Asie, d'Océanie et des Amériques, il compose ce grand jardin vertical. Des centaines d'espèces venues de plusieurs continents y cohabitent. En 2017, le mur est rénové grâce à une souscription publique.

Regardez la façade de près : chaque saison change ses couleurs.""",
"""You're on the Quai Branly, in front of the green wall of the museum devoted to the arts of Africa, Asia, Oceania and the Americas, opened in 2006. It is the work of the botanist Patrick Blanc, inventor of these vertical gardens. The plants grow without soil, on felt that is constantly watered. Look at the façade: its colours change with the seasons.""",
"""You're on the Quai Branly, in front of a façade entirely covered in plants.

Patrick Blanc is a botanist, a plant specialist. Studying tropical forests, he noticed plants growing without soil, on cliffs and tree trunks. From this he made an invention: the green wall. The roots cling to a synthetic felt kept permanently moist with nutrient-rich water.

For the Musée du Quai Branly, opened in 2006 and devoted to the arts of Africa, Asia, Oceania and the Americas, he created this great vertical garden. Hundreds of species from several continents live side by side. In 2017 the wall was renovated thanks to a public appeal.

Look at the façade up close: each season changes its colours."""),

"L'École militaire": S(
 "L'école des officiers du roi, où Napoléon est entré à 15 ans.",
 "Regardez la façade de l'École militaire, au bout du Champ-de-Mars.",
 "The king's officer school, which Napoleon entered at 15.",
 "Look at the École Militaire's façade at the end of the Champ de Mars.",
"""Vous êtes devant l'École militaire, fondée en 1751 par Louis XV pour former des officiers issus de la petite noblesse. L'architecte Ange-Jacques Gabriel, futur auteur de la place de la Concorde, dessine ses bâtiments face au Champ-de-Mars, alors terrain de manœuvres. En 1784, Napoléon Bonaparte y entre à 15 ans. Regardez le dôme central.""",
"""Vous êtes devant l'École militaire, au bout du Champ-de-Mars.

En 1751, Louis XV fonde une école pour former gratuitement des officiers issus de familles nobles sans fortune. Le projet est soutenu par le financier Joseph Pâris-Duverney et par Madame de Pompadour, favorite du roi. L'architecte Ange-Jacques Gabriel, qui dessinera ensuite la place de la Concorde, construit les bâtiments. Le Champ-de-Mars, devant, sert de terrain de manœuvres.

En octobre 1784, un cadet corse de 15 ans y entre : Napoléon Bonaparte. Il en sort moins d'un an plus tard, sous-lieutenant d'artillerie. L'école forme toujours des officiers aujourd'hui, au sein d'établissements d'enseignement militaire supérieur.

Regardez le dôme et les colonnes de la façade centrale.""",
"""You're in front of the École Militaire, founded in 1751 by Louis XV to train officers from the minor nobility. The architect Ange-Jacques Gabriel, later designer of place de la Concorde, planned its buildings facing the Champ de Mars, then a parade ground. In 1784 Napoleon Bonaparte entered it at 15. Look at the central dome.""",
"""You're in front of the École Militaire, at the end of the Champ de Mars.

In 1751 Louis XV founded a school to train, free of charge, officers from noble families without fortune. The project was backed by the financier Joseph Pâris-Duverney and by Madame de Pompadour, the king's favourite. The architect Ange-Jacques Gabriel, who would go on to design place de la Concorde, built it. The Champ de Mars in front served as a parade ground.

In October 1784 a 15-year-old Corsican cadet entered: Napoleon Bonaparte. He left less than a year later as an artillery second lieutenant. The school still trains officers today, within higher military education establishments.

Look at the dome and columns of the central façade."""),

"La Pagode": S(
 "Une vraie pagode japonaise au fond d'un jardin du 7e arrondissement.",
 "Regardez la Pagode, rue de Babylone, derrière sa grille.",
 "A real Japanese pagoda at the end of a garden in the 7th arrondissement.",
 "Look at La Pagode on rue de Babylone, behind its railings.",
"""Vous êtes rue de Babylone, devant la Pagode. En 1896, François-Émile Morin, l'un des dirigeants du Bon Marché, la fait construire au fond de son jardin par l'architecte Alexandre Marcel, en pleine vogue du Japon. Elle devient un cinéma en 1931, très aimé des cinéphiles, jusqu'à sa fermeture en 2015. Regardez ses toits recourbés derrière la grille.""",
"""Vous êtes rue de Babylone, devant une pagode japonaise, au cœur du 7e arrondissement.

À la fin du XIXe siècle, Paris se passionne pour le Japon, ses estampes et ses objets : c'est le japonisme. En 1896, François-Émile Morin, l'un des dirigeants du grand magasin Le Bon Marché, fait construire ce pavillon au fond de son jardin par l'architecte Alexandre Marcel. Selon la tradition, c'est un cadeau pour son épouse, qui y donne des réceptions.

En 1931, la Pagode devient un cinéma. Pendant des décennies, elle est l'une des salles préférées des cinéphiles parisiens, avec son jardin et sa salle japonaise. Elle ferme en 2015 et fait depuis l'objet d'une restauration.

Regardez les toits recourbés et les décors sculptés, derrière la grille.""",
"""You're on rue de Babylone, in front of La Pagode. In 1896 François-Émile Morin, one of the directors of the Bon Marché, had it built at the end of his garden by the architect Alexandre Marcel, at the height of the craze for Japan. It became a cinema in 1931, much loved by film buffs, until it closed in 2015. Look at its curved roofs behind the railings.""",
"""You're on rue de Babylone, in front of a Japanese pagoda in the heart of the 7th arrondissement.

At the end of the 19th century Paris fell for Japan, its prints and its objects: this was Japonisme. In 1896 François-Émile Morin, one of the directors of the Bon Marché department store, had this pavilion built at the end of his garden by the architect Alexandre Marcel. Tradition says it was a gift for his wife, who held receptions there.

In 1931 La Pagode became a cinema. For decades it was one of Parisian film lovers' favourite venues, with its garden and Japanese hall. It closed in 2015 and has since been under restoration.

Look at the curved roofs and carved decoration behind the railings."""),

"Le Palais de Tokyo": S(
 "Un palais qui a gardé le nom d'une avenue rebaptisée.",
 "Regardez les colonnades du Palais de Tokyo et son parvis vers la Seine.",
 "A palace that kept the name of a renamed avenue.",
 "Look at the Palais de Tokyo's colonnades and its terrace towards the Seine.",
"""Vous êtes devant le Palais de Tokyo, construit pour l'Exposition internationale de 1937. Il doit son nom à l'avenue qui le longeait, alors avenue de Tokio. Après la Seconde Guerre mondiale, l'avenue est rebaptisée avenue de New York, mais le palais garde son nom. Une aile abrite le musée d'Art moderne de Paris, l'autre un centre d'art contemporain. Regardez les colonnades.""",
"""Vous êtes devant le Palais de Tokyo, deux ailes à colonnades qui descendent vers la Seine.

Le bâtiment est construit pour l'Exposition internationale de 1937, une grande foire mondiale consacrée aux arts et aux techniques. Il doit accueillir deux musées d'art moderne, l'un pour l'État, l'autre pour la Ville. On le nomme d'après l'avenue qui le longe, l'avenue de Tokio.

Pendant la Seconde Guerre mondiale, le Japon est allié à l'Allemagne nazie. En 1945, l'avenue est rebaptisée avenue de New York. Le palais, lui, garde son nom. Aujourd'hui, l'aile est abrite le musée d'Art moderne de Paris, et l'aile ouest le Palais de Tokyo, un centre d'art contemporain.

Regardez les colonnades et les bas-reliefs, de part et d'autre du parvis.""",
"""You're in front of the Palais de Tokyo, built for the 1937 International Exhibition. It owes its name to the avenue alongside, then called avenue de Tokio. After the Second World War the avenue was renamed avenue de New York, but the palace kept its name. One wing houses the city's Museum of Modern Art, the other a contemporary art centre. Look at the colonnades.""",
"""You're in front of the Palais de Tokyo, two colonnaded wings stepping down towards the Seine.

The building was put up for the 1937 International Exhibition, a great world fair devoted to arts and technology. It was to house two modern art museums, one for the State and one for the city. It was named after the avenue running beside it, avenue de Tokio.

During the Second World War Japan was allied with Nazi Germany. In 1945 the avenue was renamed avenue de New York. The palace kept its name. Today the east wing houses the Musée d'Art Moderne de Paris, and the west wing the Palais de Tokyo, a contemporary art centre.

Look at the colonnades and reliefs on either side of the terrace."""),

"Les lorettes": S(
 "Une église qui a donné un mot au dictionnaire.",
 "Regardez la façade à colonnes de Notre-Dame-de-Lorette.",
 "A church that gave a word to the dictionary.",
 "Look at the columned façade of Notre-Dame-de-Lorette.",
"""Vous êtes devant Notre-Dame-de-Lorette, église achevée en 1836 par l'architecte Louis-Hippolyte Lebas, au cœur du nouveau quartier de la Nouvelle Athènes. Dans les années 1840, les jeunes femmes entretenues qui logent dans les immeubles neufs alentour sont surnommées les « lorettes », d'après l'église. Le mot est entré dans le dictionnaire. Regardez la façade à colonnes.""",
"""Vous êtes devant Notre-Dame-de-Lorette, une église au fronton soutenu par quatre colonnes, comme un temple antique.

Dans les années 1820, des promoteurs lotissent ce coteau au pied de Montmartre. Le quartier, baptisé la Nouvelle Athènes, attire des artistes et des écrivains. L'architecte Louis-Hippolyte Lebas y construit cette église, achevée en 1836.

Pour remplir les immeubles neufs, encore humides, des propriétaires les louent à bas prix à de jeunes femmes entretenues par de riches amants. Vers 1840, journalistes et chansonniers les surnomment les « lorettes », d'après l'église. Le peintre Gavarni les dessine, les romanciers les mettent en scène, et le mot entre dans le dictionnaire.

Regardez le fronton et ses quatre colonnes.""",
"""You're in front of Notre-Dame-de-Lorette, a church finished in 1836 by the architect Louis-Hippolyte Lebas, in the heart of the new Nouvelle Athènes district. In the 1840s the kept young women living in the new buildings around it were nicknamed "lorettes" after the church. The word entered the dictionary. Look at the columned façade.""",
"""You're in front of Notre-Dame-de-Lorette, a church whose pediment rests on four columns, like an ancient temple.

In the 1820s developers divided up this slope at the foot of Montmartre. The district, named the Nouvelle Athènes, drew artists and writers. The architect Louis-Hippolyte Lebas built this church there, finished in 1836.

To fill the new, still damp buildings, landlords let them cheaply to young women kept by rich lovers. Around 1840 journalists and songwriters nicknamed them "lorettes" after the church. The artist Gavarni drew them, novelists wrote about them, and the word entered the dictionary.

Look at the pediment and its four columns."""),

"L'hôtel Drouot": S(
 "La grande salle des ventes de Paris, ouverte à tous.",
 "Regardez l'entrée de l'hôtel Drouot, rue Drouot.",
 "Paris's great auction house, open to all.",
 "Look at the entrance to the Hôtel Drouot on rue Drouot.",
"""Vous êtes rue Drouot, devant l'hôtel Drouot, la grande salle des ventes aux enchères de Paris depuis 1852. Ses seize salles accueillent de nombreuses maisons de ventes : tableaux, meubles, bijoux, objets de grenier. L'entrée est libre, et les objets sont exposés la veille et le matin des ventes. Regardez l'entrée, et le va-et-vient des déménageurs.""",
"""Vous êtes rue Drouot, devant l'hôtel Drouot, la grande salle des ventes aux enchères de Paris.

Le principe des enchères est simple : un objet est mis en vente, les acheteurs proposent des prix de plus en plus élevés, et le dernier enchérisseur l'emporte. En France, ces ventes sont menées par des commissaires-priseurs, qui adjugent chaque lot d'un coup de marteau.

L'hôtel Drouot ouvre en 1852. Reconstruit dans les années 1970-1980, il compte seize salles où se succèdent de nombreuses maisons de ventes. On y vend des tableaux de maîtres comme des lots de vaisselle. L'entrée est libre : chacun peut venir regarder les objets exposés la veille ou assister à une vente.

Regardez l'entrée, et le va-et-vient des manutentionnaires.""",
"""You're on rue Drouot, in front of the Hôtel Drouot, Paris's great auction house since 1852. Its sixteen rooms host many auction firms: paintings, furniture, jewellery, attic finds. Entry is free, and items are on view the day before and the morning of the sales. Look at the entrance and the comings and goings of the movers.""",
"""You're on rue Drouot, in front of the Hôtel Drouot, Paris's great auction house.

An auction is simple: an object is put up for sale, buyers bid ever higher prices, and the last bidder wins. In France these sales are run by auctioneers called commissaires-priseurs, who knock down each lot with a tap of the hammer.

The Hôtel Drouot opened in 1852. Rebuilt in the 1970s and 1980s, it has sixteen rooms used by many auction houses in turn. Old Master paintings are sold here as well as boxes of crockery. Entry is free: anyone can come to look at the items on view the day before or sit in on a sale.

Look at the entrance and the comings and goings of the porters."""),

"Le Grand Rex": S(
 "Un cinéma Art déco sous un ciel étoilé.",
 "Regardez la tour Art déco du Grand Rex, sur le boulevard Poissonnière.",
 "An Art Deco cinema under a starry sky.",
 "Look at the Grand Rex's Art Deco tower on boulevard Poissonnière.",
"""Vous êtes boulevard Poissonnière, devant le Grand Rex, inauguré le 8 décembre 1932. L'architecte Auguste Bluysen et l'Américain John Eberson y créent une salle « atmosphérique » : un plafond de ciel étoilé et des murs décorés comme une ville méditerranéenne. Avec environ 2 700 places, c'est le plus grand cinéma de Paris. Regardez sa tour Art déco.""",
"""Vous êtes boulevard Poissonnière, devant le Grand Rex, avec sa haute tour Art déco.

Au début des années 1930, le cinéma devient parlant, et les foules se pressent dans des salles toujours plus grandes. L'homme d'affaires Jacques Haïk veut le plus beau cinéma de Paris. Il fait appel à l'architecte Auguste Bluysen et à l'Américain John Eberson, spécialiste des salles « atmosphériques ».

Le principe : donner au spectateur l'impression d'être en plein air. Le plafond figure un ciel nocturne étoilé, et les murs, une ville méditerranéenne avec villas, arcades et palmiers. La salle est inaugurée le 8 décembre 1932. Avec environ 2 700 places, elle reste la plus grande de Paris, et le bâtiment est classé monument historique.

Regardez la tour et l'enseigne lumineuse.""",
"""You're on boulevard Poissonnière, in front of the Grand Rex, opened on 8 December 1932. The architect Auguste Bluysen and the American John Eberson created an "atmospheric" auditorium: a starry-sky ceiling and walls decorated like a Mediterranean town. With about 2,700 seats it is the largest cinema in Paris. Look at its Art Deco tower.""",
"""You're on boulevard Poissonnière, in front of the Grand Rex and its tall Art Deco tower.

In the early 1930s films began to talk, and crowds filled ever larger cinemas. The businessman Jacques Haïk wanted the finest cinema in Paris. He called on the architect Auguste Bluysen and the American John Eberson, a specialist in "atmospheric" auditoriums.

The idea: to make audiences feel they were in the open air. The ceiling shows a starry night sky, and the walls a Mediterranean town with villas, arcades and palm trees. The cinema opened on 8 December 1932. With about 2,700 seats it is still the largest in Paris, and the building is a listed historic monument.

Look at the tower and its illuminated sign."""),

"La Samaritaine": S(
 "Un grand magasin Art nouveau qui porte le nom d'une pompe à eau.",
 "Regardez la façade Art nouveau de la Samaritaine, face au Pont-Neuf.",
 "An Art Nouveau department store named after a water pump.",
 "Look at the Samaritaine's Art Nouveau façade opposite the Pont Neuf.",
"""Vous êtes face au Pont-Neuf, devant la Samaritaine. Ernest Cognacq ouvre ici sa boutique en 1870 et lui donne le nom d'une ancienne pompe à eau installée sous le pont. En 1910, l'architecte Frantz Jourdain lui dessine un magasin Art nouveau de fer et de céramique. Fermée en 2005, la Samaritaine rouvre en 2021. Regardez les céramiques fleuries de la façade.""",
"""Vous êtes face au Pont-Neuf, devant la Samaritaine.

Sous le Pont-Neuf fonctionnait autrefois une pompe qui puisait l'eau de la Seine pour les jardins du Louvre et des Tuileries. Elle était ornée d'une scène de la Samaritaine, la femme qui, dans l'Évangile, donne à boire à Jésus. La pompe disparaît en 1813, mais le nom reste dans les mémoires.

En 1870, Ernest Cognacq, un commerçant parti de rien, ouvre une petite boutique de nouveautés à proximité et la baptise la Samaritaine. Avec son épouse, Marie-Louise Jaÿ, il en fait un grand magasin. En 1910, l'architecte Frantz Jourdain lui donne un bâtiment Art nouveau de fer, de verre et de céramiques. Fermée en 2005 pour des raisons de sécurité, la Samaritaine rouvre en 2021.

Regardez les céramiques fleuries et les lettres de la façade.""",
"""You're opposite the Pont Neuf, in front of the Samaritaine. Ernest Cognacq opened his shop here in 1870 and named it after an old water pump under the bridge. In 1910 the architect Frantz Jourdain designed an Art Nouveau store of iron and ceramics for it. Closed in 2005, the Samaritaine reopened in 2021. Look at the flowered ceramics on the façade.""",
"""You're opposite the Pont Neuf, in front of the Samaritaine.

Beneath the Pont Neuf there once stood a pump that drew water from the Seine for the gardens of the Louvre and the Tuileries. It was decorated with a scene of the Samaritan woman, who in the Gospel gives Jesus water to drink. The pump disappeared in 1813, but the name lived on.

In 1870 Ernest Cognacq, a self-made shopkeeper, opened a small fancy-goods shop nearby and named it the Samaritaine. With his wife, Marie-Louise Jaÿ, he turned it into a department store. In 1910 the architect Frantz Jourdain gave it an Art Nouveau building of iron, glass and ceramics. Closed in 2005 for safety reasons, the Samaritaine reopened in 2021.

Look at the flowered ceramics and the lettering on the façade."""),

"La Maison de Molière": S(
 "La Comédie-Française, née sept ans après la mort de Molière.",
 "Regardez l'entrée de la Comédie-Française, puis la bouche de métro en perles de verre, place Colette.",
 "The Comédie-Française, founded seven years after Molière's death.",
 "Look at the entrance to the Comédie-Française, then the glass-bead metro entrance on place Colette.",
"""Vous êtes place Colette, devant la Comédie-Française, surnommée « la Maison de Molière ». La troupe naît en 1680, quand Louis XIV réunit deux compagnies, dont l'ancienne troupe de Molière, mort sept ans plus tôt. Le théâtre conserve le fauteuil où il joua Le Malade imaginaire en 1673. Regardez aussi la bouche de métro en perles de verre de Jean-Michel Othoniel.""",
"""Vous êtes place Colette, devant la Comédie-Française.

Molière, de son vrai nom Jean-Baptiste Poquelin, est le plus célèbre auteur de comédies françaises : Tartuffe, Le Misanthrope, L'Avare. Il est à la fois auteur, comédien et chef de troupe. Le 17 février 1673, il joue Le Malade imaginaire, se sent mal sur scène et meurt quelques heures plus tard.

Sept ans après, en 1680, Louis XIV fusionne son ancienne troupe avec celle de l'Hôtel de Bourgogne. Ainsi naît la Comédie-Française, la troupe nationale, qui joue toujours le répertoire classique. On l'appelle encore « la Maison de Molière ». Le théâtre conserve le fauteuil dans lequel il joua sa dernière représentation.

Regardez aussi, sur la place, la bouche de métro en perles de verre colorées créée par Jean-Michel Othoniel en 2000.""",
"""You're on place Colette, in front of the Comédie-Française, nicknamed "the House of Molière". The company was born in 1680 when Louis XIV merged two troupes, including Molière's old one; he had died seven years earlier. The theatre keeps the armchair in which he played The Imaginary Invalid in 1673. Also look at Jean-Michel Othoniel's glass-bead metro entrance.""",
"""You're on place Colette, in front of the Comédie-Française.

Molière, whose real name was Jean-Baptiste Poquelin, is France's most famous comic playwright: Tartuffe, The Misanthrope, The Miser. He was writer, actor and head of his company. On 17 February 1673 he played The Imaginary Invalid, was taken ill on stage and died a few hours later.

Seven years later, in 1680, Louis XIV merged his old troupe with that of the Hôtel de Bourgogne. So the Comédie-Française was born, the national theatre company, which still performs the classical repertoire. It is still called "the House of Molière". The theatre keeps the armchair in which he gave his last performance.

On the square, also look at the metro entrance of coloured glass beads created by Jean-Michel Othoniel in 2000."""),

"Le Louxor": S(
 "Un cinéma aux allures de temple égyptien, sauvé de justesse.",
 "Regardez la façade bleu et or du Louxor depuis le terre-plein du boulevard.",
 "A cinema dressed as an Egyptian temple, saved just in time.",
 "Look at the Louxor's blue and gold façade from the central reservation of the boulevard.",
"""Vous êtes boulevard de Magenta, devant le Louxor, cinéma ouvert en 1921 dans un style néo-égyptien : mosaïques, lotus, motifs inspirés des temples du Nil. Fermé en 1983 et longtemps abandonné, il est racheté par la Ville de Paris en 2003, restauré, et rouvre en 2013. Regardez sa façade bleu et or depuis le milieu du boulevard.""",
"""Vous êtes à l'angle des boulevards de Magenta et de la Chapelle, devant le Louxor.

En 1921, l'Égypte ancienne est à la mode, et le cinéma muet attire les foules. L'architecte Henri Zipcy construit ici une salle au décor néo-égyptien : mosaïques bleu et or, fleurs de lotus, disque solaire ailé. L'année suivante, la découverte du tombeau de Toutânkhamon, en 1922, fera encore grandir cette passion.

Le Louxor connaît des décennies de succès, puis décline. La salle ferme en 1983 et reste à l'abandon pendant vingt ans. En 2003, la Ville de Paris la rachète. Après une longue restauration, le Louxor rouvre en 2013 comme cinéma d'art et d'essai, avec son décor retrouvé.

Regardez la façade bleu et or depuis le terre-plein central.""",
"""You're on boulevard de Magenta, in front of the Louxor, a cinema opened in 1921 in Neo-Egyptian style: mosaics, lotus flowers, motifs from the temples of the Nile. Closed in 1983 and long abandoned, it was bought by the City of Paris in 2003, restored and reopened in 2013. Look at its blue and gold façade from the middle of the boulevard.""",
"""You're on the corner of boulevard de Magenta and boulevard de la Chapelle, in front of the Louxor.

In 1921 ancient Egypt was in fashion, and silent films drew the crowds. The architect Henri Zipcy built a cinema here with Neo-Egyptian decoration: blue and gold mosaics, lotus flowers, a winged sun disc. The next year, the discovery of Tutankhamun's tomb in 1922 fuelled the craze even more.

The Louxor enjoyed decades of success, then declined. It closed in 1983 and stood abandoned for twenty years. In 2003 the City of Paris bought it. After a long restoration the Louxor reopened in 2013 as an arthouse cinema, its decoration restored.

Look at the blue and gold façade from the central reservation."""),

"Le canal plonge sous terre": S(
 "Ici, le canal Saint-Martin disparaît sous une voûte jusqu'à la Bastille.",
 "Regardez l'entrée de la voûte où le canal disparaît sous le boulevard.",
 "Here the Canal Saint-Martin disappears under a vault all the way to the Bastille.",
 "Look at the mouth of the vault where the canal disappears under the boulevard.",
"""Vous êtes au bord du canal Saint-Martin, à l'endroit où il disparaît sous terre. Décidé par Napoléon en 1802 et ouvert en 1825, le canal amène l'eau et les bateaux dans Paris. Dans les années 1860, sa partie sud est couverte pour créer le boulevard Richard-Lenoir. Il coule ensuite sous une voûte d'environ deux kilomètres jusqu'à la Bastille. Regardez l'entrée du tunnel.""",
"""Vous êtes au bord du canal Saint-Martin, à l'endroit où l'eau s'engouffre sous une voûte.

En 1802, Napoléon Bonaparte, alors Premier consul, décide d'amener à Paris l'eau de la rivière Ourcq, pour les fontaines et pour la navigation. Le canal Saint-Martin, ouvert en 1825, relie le bassin de la Villette à la Seine. Ses écluses permettent aux bateaux de descendre la pente.

Dans les années 1860, sous Napoléon III, le préfet Haussmann fait couvrir sa partie sud. En surface naît le boulevard Richard-Lenoir, avec ses jardins. Le canal continue dessous, dans une voûte d'environ deux kilomètres percée de puits de lumière, jusqu'à la Bastille. Les bateaux de promenade l'empruntent toujours.

Regardez l'entrée de la voûte, et l'eau qui s'y enfonce.""",
"""You're beside the Canal Saint-Martin, where it disappears underground. Ordered by Napoleon in 1802 and opened in 1825, the canal brought water and boats into Paris. In the 1860s its southern section was covered to create boulevard Richard-Lenoir. It then flows under a vault of about two kilometres to the Bastille. Look at the tunnel entrance.""",
"""You're beside the Canal Saint-Martin, where the water slips under a vault.

In 1802 Napoleon Bonaparte, then First Consul, decided to bring water from the river Ourcq to Paris, for fountains and for shipping. The Canal Saint-Martin, opened in 1825, links the Bassin de la Villette to the Seine. Its locks let boats down the slope.

In the 1860s, under Napoleon III, Prefect Haussmann had its southern section covered. On the surface boulevard Richard-Lenoir was born, with its gardens. The canal carries on below, in a vault of about two kilometres pierced by light shafts, to the Bastille. Tour boats still use it.

Look at the mouth of the vault and the water flowing into it."""),

"Pasteur chez lui": S(
 "Louis Pasteur a vécu et repose dans l'institut qui porte son nom.",
 "Regardez le bâtiment de brique de l'Institut Pasteur, rue du Docteur-Roux.",
 "Louis Pasteur lived and is buried in the institute that bears his name.",
 "Look at the Institut Pasteur's brick building on rue du Docteur-Roux.",
"""Vous êtes rue du Docteur-Roux, devant l'Institut Pasteur, ouvert en 1888. Louis Pasteur, qui a démontré le rôle des microbes et mis au point le vaccin contre la rage, y vit ses dernières années. Après sa mort, en 1895, il est inhumé dans une crypte ornée de mosaïques, sous son ancien appartement, devenu musée. Regardez le bâtiment de brique d'origine.""",
"""Vous êtes rue du Docteur-Roux, devant le bâtiment de brique et de pierre de l'Institut Pasteur.

Louis Pasteur est un chimiste devenu l'un des pères de la médecine moderne. Il montre que de nombreuses maladies sont causées par des microbes, et développe des vaccins. En 1885, il soigne un jeune garçon mordu par un chien enragé, Joseph Meister, avec un vaccin contre la rage. Le succès est mondial.

Une souscription internationale finance alors cet institut, inauguré en 1888, pour soigner la rage et faire de la recherche. Pasteur y habite avec sa famille jusqu'à sa mort, en 1895. Il repose dans une crypte décorée de mosaïques, au rez-de-chaussée, sous son ancien appartement, aujourd'hui musée.

Regardez le bâtiment d'origine, au fond de la cour.""",
"""You're on rue du Docteur-Roux, in front of the Institut Pasteur, opened in 1888. Louis Pasteur, who showed the role of microbes and developed the rabies vaccine, lived his last years here. After his death in 1895 he was buried in a mosaic-decorated crypt beneath his former apartment, now a museum. Look at the original brick building.""",
"""You're on rue du Docteur-Roux, in front of the brick and stone building of the Institut Pasteur.

Louis Pasteur was a chemist who became one of the fathers of modern medicine. He showed that many diseases are caused by microbes, and developed vaccines. In 1885 he treated a young boy bitten by a rabid dog, Joseph Meister, with a rabies vaccine. The success made headlines around the world.

An international subscription then funded this institute, opened in 1888, to treat rabies and carry out research. Pasteur lived here with his family until his death in 1895. He lies in a crypt decorated with mosaics on the ground floor, beneath his former apartment, now a museum.

Look at the original building at the back of the courtyard."""),

"Le Balzac de Rodin": S(
 "Une statue refusée en 1898, devenue un chef-d'œuvre.",
 "Regardez la statue de Balzac au carrefour Vavin, drapée dans sa robe de chambre.",
 "A statue rejected in 1898 that became a masterpiece.",
 "Look at the statue of Balzac at the Vavin crossroads, wrapped in his dressing gown.",
"""Vous êtes au carrefour Vavin, devant le Balzac d'Auguste Rodin. En 1891, la Société des gens de lettres, présidée par Émile Zola, commande au sculpteur un monument au romancier de La Comédie humaine. Rodin présente en 1898 un Balzac massif, drapé dans sa robe de chambre. L'œuvre est refusée. Le bronze n'est installé ici qu'en 1939. Regardez la silhouette.""",
"""Vous êtes au carrefour Vavin, devant une statue haute et sombre : le Balzac de Rodin.

Honoré de Balzac est le grand romancier du XIXe siècle. Dans La Comédie humaine, près d'une centaine de romans, il décrit toute la société de son temps. En 1891, la Société des gens de lettres, présidée par Émile Zola, commande son monument à Auguste Rodin, le sculpteur du Penseur.

Rodin travaille sept ans. Il ne cherche pas la ressemblance, mais la force créatrice de l'écrivain, qui travaillait la nuit vêtu d'une robe de chambre. En 1898, il expose un Balzac massif, enveloppé dans ce vêtement. Le public se moque, et la Société refuse l'œuvre. Rodin la garde chez lui. Le bronze n'est installé ici qu'en 1939, plus de vingt ans après sa mort.

Regardez la tête rejetée en arrière.""",
"""You're at the Vavin crossroads, in front of Auguste Rodin's Balzac. In 1891 the Société des gens de lettres, chaired by Émile Zola, commissioned the sculptor to make a monument to the author of La Comédie humaine. In 1898 Rodin showed a massive Balzac wrapped in his dressing gown. It was rejected. The bronze was only placed here in 1939. Look at the silhouette.""",
"""You're at the Vavin crossroads, in front of a tall, dark statue: Rodin's Balzac.

Honoré de Balzac was the great novelist of the 19th century. In La Comédie humaine, nearly a hundred novels, he portrayed the whole society of his time. In 1891 the Société des gens de lettres, chaired by Émile Zola, commissioned his monument from Auguste Rodin, sculptor of The Thinker.

Rodin worked for seven years. He sought not a likeness but the writer's creative force; Balzac worked at night in a dressing gown. In 1898 he exhibited a massive Balzac wrapped in that garment. The public mocked it, and the Société turned it down. Rodin kept it at home. The bronze was only installed here in 1939, more than twenty years after his death.

Look at the head thrown back."""),

"La chapelle du prince": S(
 "Une chapelle élevée là où l'héritier du trône est mort, puis déplacée.",
 "Regardez la petite chapelle Notre-Dame-de-la-Compassion, près de la porte Maillot.",
 "A chapel built where the heir to the throne died, then moved.",
 "Look at the small Notre-Dame-de-la-Compassion chapel near Porte Maillot.",
"""Vous êtes près de la porte Maillot, devant la chapelle Notre-Dame-de-la-Compassion. Le 13 juillet 1842, Ferdinand-Philippe d'Orléans, fils aîné du roi Louis-Philippe et héritier du trône, meurt ici après une chute de voiture, ses chevaux s'étant emballés. Sa famille fait élever cette chapelle, déplacée de quelques mètres en 1970. Regardez sa façade.""",
"""Vous êtes près de la porte Maillot, devant une petite chapelle de style néo-byzantin.

En 1842, le roi des Français s'appelle Louis-Philippe. Son fils aîné, Ferdinand-Philippe, duc d'Orléans, a 31 ans. Populaire, il doit lui succéder. Le 13 juillet, il se rend en voiture au château de Neuilly quand ses chevaux s'emballent. Il est projeté sur la chaussée, à peu près ici, et meurt quelques heures plus tard.

La famille royale fait construire une chapelle à l'emplacement de l'accident, sur les plans de l'architecte Pierre-François Fontaine. La reine Marie-Amélie y vient prier. Sa mort change l'histoire : six ans plus tard, la monarchie tombe. En 1970, pour bâtir le Palais des Congrès, la chapelle est démontée pierre par pierre et remontée un peu plus loin.

Regardez sa façade et sa coupole.""",
"""You're near Porte Maillot, in front of the Notre-Dame-de-la-Compassion chapel. On 13 July 1842 Ferdinand-Philippe d'Orléans, eldest son of King Louis-Philippe and heir to the throne, died here after a carriage accident when his horses bolted. His family had this chapel built; it was moved a short distance in 1970. Look at its façade.""",
"""You're near Porte Maillot, in front of a small Neo-Byzantine chapel.

In 1842 the King of the French was Louis-Philippe. His eldest son, Ferdinand-Philippe, Duke of Orléans, was 31. Popular, he was to succeed him. On 13 July he was driving to the château de Neuilly when his horses bolted. He was thrown onto the road, roughly here, and died a few hours later.

The royal family had a chapel built where the accident happened, to plans by the architect Pierre-François Fontaine. Queen Marie-Amélie came here to pray. His death changed history: six years later the monarchy fell. In 1970, to build the Palais des Congrès, the chapel was taken down stone by stone and rebuilt a little further away.

Look at its façade and dome."""),

"La villa La Roche": S(
 "Une maison de 1925 qui contient déjà toute l'architecture moderne.",
 "Regardez la villa La Roche, au fond du square du Docteur-Blanche.",
 "A house from 1925 that already contains all of modern architecture.",
 "Look at the Villa La Roche at the end of square du Docteur-Blanche.",
"""Vous êtes square du Docteur-Blanche, devant la villa La Roche, construite de 1923 à 1925 par Le Corbusier et son cousin Pierre Jeanneret pour Raoul La Roche, banquier suisse et collectionneur de peinture moderne. Pilotis, toit-terrasse, fenêtres en longueur : les principes de l'architecture moderne y sont posés. Elle est inscrite au patrimoine mondial depuis 2016. Regardez la galerie courbe.""",
"""Vous êtes au fond du square du Docteur-Blanche, devant une maison blanche aux lignes nettes : la villa La Roche.

Le Corbusier, de son vrai nom Charles-Édouard Jeanneret, est un architecte d'origine suisse. Dans les années 1920, il veut une architecture adaptée à l'âge industriel : simple, lumineuse, débarrassée des ornements. Avec son cousin Pierre Jeanneret, il construit ici, de 1923 à 1925, une maison pour Raoul La Roche, un banquier suisse qui collectionne la peinture cubiste.

On y trouve déjà ce que Le Corbusier appellera ses principes : des pilotis, un toit-terrasse, des fenêtres en longueur, un plan libre. À l'intérieur, une rampe remplace l'escalier dans la galerie de tableaux. La villa est inscrite au patrimoine mondial de l'UNESCO depuis 2016.

Regardez la galerie courbe, posée sur son pilotis.""",
"""You're on square du Docteur-Blanche, in front of the Villa La Roche, built in 1923-1925 by Le Corbusier and his cousin Pierre Jeanneret for Raoul La Roche, a Swiss banker who collected modern painting. Pilotis, roof terrace, ribbon windows: the principles of modern architecture are all here. It has been a World Heritage site since 2016. Look at the curved gallery.""",
"""You're at the end of square du Docteur-Blanche, in front of a white house with clean lines: the Villa La Roche.

Le Corbusier, whose real name was Charles-Édouard Jeanneret, was a Swiss-born architect. In the 1920s he wanted architecture suited to the industrial age: simple, full of light, free of ornament. With his cousin Pierre Jeanneret, he built a house here in 1923-1925 for Raoul La Roche, a Swiss banker who collected Cubist painting.

It already contains what Le Corbusier would call his principles: pilotis, a roof terrace, ribbon windows, a free plan. Inside, a ramp replaces the staircase in the picture gallery. The villa has been a UNESCO World Heritage site since 2016.

Look at the curved gallery, raised on its pillar."""),

"Le Parc des Princes": S(
 "Un ancien vélodrome où arrivait le Tour de France.",
 "Regardez les grandes consoles de béton du Parc des Princes.",
 "A former velodrome where the Tour de France used to finish.",
 "Look at the Parc des Princes' great concrete ribs.",
"""Vous êtes devant le Parc des Princes. Avant le stade du Paris Saint-Germain, il y avait ici un vélodrome, ouvert en 1897. De 1903 à 1967, le Tour de France, la grande course cycliste, s'y termine. Le vélodrome est démoli, et l'architecte Roger Taillibert construit ce stade de béton, inauguré en 1972. Regardez ses grandes consoles, comme des côtes.""",
"""Vous êtes devant le Parc des Princes, à la lisière du bois de Boulogne.

Le nom vient d'un ancien terrain de chasse des princes. En 1897, on y ouvre un vélodrome, une piste pour les courses cyclistes, très populaires à l'époque. En 1903, le journal L'Auto crée le Tour de France, et l'arrivée finale se dispute ici. Pendant plus de soixante ans, les coureurs terminent la course sur cette piste.

En 1967, le vélodrome est démoli pour faire place au boulevard périphérique et à un nouveau stade. L'architecte Roger Taillibert dessine une enceinte de béton portée par une couronne de grandes consoles. Le stade est inauguré en 1972, et devient celui du Paris Saint-Germain. Depuis 1975, le Tour arrive sur les Champs-Élysées.

Regardez les consoles de béton qui font le tour du stade.""",
"""You're in front of the Parc des Princes. Before it was Paris Saint-Germain's stadium, a velodrome opened here in 1897. From 1903 to 1967 the Tour de France, the great cycle race, finished here. The velodrome was demolished, and the architect Roger Taillibert built this concrete stadium, opened in 1972. Look at its great ribs.""",
"""You're in front of the Parc des Princes, at the edge of the Bois de Boulogne.

The name comes from an old hunting ground of the princes. In 1897 a velodrome opened here, a track for cycle races, hugely popular at the time. In 1903 the newspaper L'Auto created the Tour de France, and the final finish was held here. For more than sixty years riders ended the race on this track.

In 1967 the velodrome was demolished to make way for the Boulevard Périphérique and a new stadium. The architect Roger Taillibert designed a concrete bowl carried by a ring of great ribs. The stadium opened in 1972 and became home to Paris Saint-Germain. Since 1975 the Tour has finished on the Champs-Élysées.

Look at the concrete ribs running round the stadium."""),

"La place de Grève": S(
 "Le premier port de Paris, qui a donné le mot « grève ».",
 "Regardez la façade de l'Hôtel de Ville et la grande place devant.",
 "Paris's first port, which gave the word grève, strike.",
 "Look at the Hôtel de Ville's façade and the big square in front of it.",
"""Vous êtes devant l'Hôtel de Ville, sur l'ancienne place de Grève. Une « grève » est une rive de sable et de gravier : ici accostaient les bateaux du premier port de Paris. Les ouvriers sans emploi venaient y attendre l'embauche, d'où l'expression « faire grève ». Pendant des siècles, on y exécutait aussi les condamnés. Regardez la place devant la mairie.""",
"""Vous êtes devant l'Hôtel de Ville, la mairie de Paris, sur la place qu'on appelait autrefois place de Grève.

Au Moyen Âge, la rive descend ici en pente douce vers la Seine. C'est une « grève », une plage de sable et de gravier, idéale pour décharger les bateaux. Le port de Grève devient le plus important de Paris : bois, vin, blé y arrivent. Les marchands s'y organisent, et leur prévôt installe ici la maison de la Ville.

Les ouvriers sans travail viennent sur la place attendre qu'on les embauche. On dit qu'ils « font grève », et le mot prendra plus tard son sens actuel. La place sert aussi aux exécutions publiques : Ravaillac, l'assassin d'Henri IV, y est supplicié en 1610, et la guillotine y est utilisée pour la première fois en avril 1792.

Regardez la place, devant la façade de l'Hôtel de Ville.""",
"""You're in front of the Hôtel de Ville, on the former place de Grève. A grève is a bank of sand and gravel: the boats of Paris's first port landed here. Unemployed workers came here to wait for hiring, hence the French expression faire grève, to strike. For centuries condemned prisoners were also executed here. Look at the square in front of the city hall.""",
"""You're in front of the Hôtel de Ville, Paris's city hall, on the square once called place de Grève.

In the Middle Ages the bank sloped gently down to the Seine here. It was a grève, a beach of sand and gravel, ideal for unloading boats. The port of Grève became the most important in Paris: wood, wine and grain arrived here. The merchants organised themselves, and their provost set up the city's headquarters here.

Unemployed workers came to the square to wait to be hired. They were said to faire grève, and the word later took on its modern meaning of going on strike. The square was also used for public executions: Ravaillac, Henri IV's assassin, was put to death here in 1610, and the guillotine was used for the first time here in April 1792.

Look at the square in front of the Hôtel de Ville's façade."""),

"L'hôtel de Lauzun": S(
 "Baudelaire y a vécu, et le club des Haschischins s'y réunissait.",
 "Regardez la façade de l'hôtel de Lauzun, quai d'Anjou.",
 "Baudelaire lived here, and the Hashish Club met here.",
 "Look at the façade of the Hôtel de Lauzun on quai d'Anjou.",
"""Vous êtes quai d'Anjou, sur l'île Saint-Louis, devant l'hôtel de Lauzun, construit vers 1657. Il porte le nom d'un de ses propriétaires, le duc de Lauzun. Dans les années 1840, le jeune Charles Baudelaire, futur poète des Fleurs du mal, y loue un appartement, et Théophile Gautier y fréquente le « club des Haschischins ». Regardez la façade et ses balcons dorés.""",
"""Vous êtes quai d'Anjou, sur l'île Saint-Louis, devant l'hôtel de Lauzun.

Cet hôtel particulier est construit vers 1657 pour un riche financier. Il prend le nom de l'un de ses propriétaires suivants, Antonin Nompar de Caumont, duc de Lauzun, courtisan célèbre de Louis XIV. Son intérieur, aux plafonds peints et aux boiseries dorées, est l'un des plus riches du XVIIe siècle à Paris.

Au XIXe siècle, le bâtiment est divisé en appartements. En 1843, le jeune Charles Baudelaire, qui deviendra le poète des Fleurs du mal, s'y installe. Le lieu accueille aussi les séances du « club des Haschischins », où des artistes et des écrivains, dont Théophile Gautier, viennent goûter au haschich. L'hôtel appartient aujourd'hui à la Ville de Paris.

Regardez la façade et le balcon doré.""",
"""You're on quai d'Anjou, on the Île Saint-Louis, in front of the Hôtel de Lauzun, built around 1657. It bears the name of one of its owners, the Duke of Lauzun. In the 1840s the young Charles Baudelaire, future poet of Les Fleurs du mal, rented an apartment here, and Théophile Gautier attended the "Hashish Club". Look at the façade and its gilded balconies.""",
"""You're on quai d'Anjou, on the Île Saint-Louis, in front of the Hôtel de Lauzun.

This mansion was built around 1657 for a rich financier. It takes its name from one of its later owners, Antonin Nompar de Caumont, Duke of Lauzun, a famous courtier of Louis XIV. Its interior, with painted ceilings and gilded panelling, is one of the richest of the 17th century in Paris.

In the 19th century the building was divided into apartments. In 1843 the young Charles Baudelaire, who would become the poet of Les Fleurs du mal, moved in. The house also hosted the sessions of the "Hashish Club", where artists and writers, Théophile Gautier among them, came to try hashish. The mansion now belongs to the City of Paris.

Look at the façade and the gilded balcony."""),

"La Cinémathèque": S(
 "Le premier bâtiment parisien de Frank Gehry, devenu maison du cinéma.",
 "Regardez les blocs de pierre de la Cinémathèque, qui semblent glisser.",
 "Frank Gehry's first Paris building, now the home of cinema.",
 "Look at the Cinémathèque's stone blocks, which seem to slide.",
"""Vous êtes à Bercy, devant la Cinémathèque française, installée en 2005 dans un bâtiment de Frank Gehry, l'architecte du musée Guggenheim de Bilbao. Conçu pour l'American Center et ouvert en 1994, il ferme moins de deux ans plus tard. La Cinémathèque, fondée en 1936, y conserve films, costumes et appareils. Regardez les volumes de pierre qui semblent glisser.""",
"""Vous êtes à Bercy, devant un bâtiment aux volumes de pierre qui semblent basculer : la Cinémathèque française.

L'architecte américano-canadien Frank Gehry est célèbre pour ses formes en mouvement, du musée Guggenheim de Bilbao à la Fondation Louis Vuitton. Ce bâtiment est son premier à Paris. Il est conçu pour l'American Center, un centre culturel américain, qui l'inaugure en 1994. Faute de moyens, le centre ferme moins de deux ans plus tard.

En 2005, la Cinémathèque française s'y installe. Fondée en 1936 par Henri Langlois et Georges Franju, elle sauve et conserve les films du monde entier. On y trouve des salles de projection, un musée avec costumes, affiches et caméras anciennes, et une bibliothèque.

Regardez l'angle du bâtiment, où les blocs de pierre semblent glisser.""",
"""You're in Bercy, in front of the Cinémathèque française, housed since 2005 in a building by Frank Gehry, architect of the Guggenheim Museum in Bilbao. Designed for the American Center and opened in 1994, it closed less than two years later. The Cinémathèque, founded in 1936, keeps films, costumes and cameras here. Look at the stone volumes that seem to slide.""",
"""You're in Bercy, in front of a building whose stone volumes seem to tip over: the Cinémathèque française.

The American-Canadian architect Frank Gehry is famous for shapes in motion, from the Guggenheim Museum in Bilbao to the Fondation Louis Vuitton. This building was his first in Paris. It was designed for the American Center, a US cultural centre, which opened it in 1994. Short of funds, the centre closed less than two years later.

In 2005 the Cinémathèque française moved in. Founded in 1936 by Henri Langlois and Georges Franju, it rescues and preserves films from around the world. It has screening rooms, a museum with costumes, posters and old cameras, and a library.

Look at the corner of the building, where the stone blocks seem to slide."""),

"La passerelle Simone-de-Beauvoir": S(
 "Le plus récent pont de Paris, à traverser par le haut ou par le bas.",
 "Regardez les deux courbes qui se croisent au milieu de la passerelle.",
 "The newest bridge in Paris, crossed high or low.",
 "Look at the two curves crossing in the middle of the footbridge.",
"""Vous êtes sur la passerelle Simone-de-Beauvoir, inaugurée en 2006 : le 37e pont de Paris. Réservée aux piétons et aux vélos, elle franchit la Seine d'un seul élan, sans pile dans l'eau. Dessinée par Dietmar Feichtinger, elle associe un arc et une courbe qui se croisent. Elle porte le nom de l'autrice du Deuxième Sexe. Regardez le croisement des deux tabliers.""",
"""Vous êtes sur la passerelle Simone-de-Beauvoir, entre la Bibliothèque nationale et le parc de Bercy.

Inaugurée en 2006, elle est le 37e pont de Paris, le plus récent. L'architecte autrichien Dietmar Feichtinger l'a conçue en forme de lentille : un arc et une chaînette, courbes inverses, se croisent au centre. On peut traverser par le haut ou par le bas. Longue de 304 mètres, elle franchit la Seine sans aucune pile dans l'eau.

Elle porte le nom de Simone de Beauvoir, philosophe et romancière. En 1949, dans Le Deuxième Sexe, elle écrit : « On ne naît pas femme : on le devient. » Le livre devient une référence du féminisme dans le monde entier.

Regardez le point central, où les deux tabliers se croisent.""",
"""You're on the Simone-de-Beauvoir footbridge, opened in 2006: Paris's 37th bridge. Reserved for pedestrians and cyclists, it crosses the Seine in a single span, with no pier in the water. Designed by Dietmar Feichtinger, it combines an arch and a curve that cross each other. It is named after the author of The Second Sex. Look where the two decks cross.""",
"""You're on the Simone-de-Beauvoir footbridge, between the National Library and the Parc de Bercy.

Opened in 2006, it is Paris's 37th bridge, the newest. The Austrian architect Dietmar Feichtinger designed it as a lens: an arch and a hanging curve, opposite shapes, cross in the middle. You can cross high or low. At 304 metres long, it spans the Seine with no pier in the water.

It is named after Simone de Beauvoir, philosopher and novelist. In 1949, in The Second Sex, she wrote: "One is not born, but rather becomes, a woman." The book became a landmark of feminism worldwide.

Look at the middle, where the two decks cross."""),

"L'Institut du monde arabe": S(
 "Une façade de diaphragmes qui s'ouvrent et se ferment avec la lumière.",
 "Regardez la façade sud de l'Institut du monde arabe et ses diaphragmes de métal.",
 "A façade of apertures that open and close with the light.",
 "Look at the south façade of the Institut du Monde Arabe and its metal apertures.",
"""Vous êtes devant l'Institut du monde arabe, centre culturel inauguré en 1987. Jean Nouvel et Architecture-Studio y réinterprètent le moucharabieh, ces grilles ajourées qui filtrent le soleil dans l'architecture arabe. La façade sud compte 240 panneaux de diaphragmes métalliques, conçus pour s'ouvrir ou se fermer selon la lumière. Regardez-les de près.""",
"""Vous êtes devant l'Institut du monde arabe, au bord de la Seine, face à l'île Saint-Louis.

Le centre est créé par la France et une vingtaine de pays arabes pour faire connaître la culture du monde arabe. Il est inauguré en 1987. Le projet est confié à Jean Nouvel, l'un des grands architectes français, avec l'agence Architecture-Studio.

Pour la façade sud, ils réinventent le moucharabieh, ces grilles ajourées qui, dans l'architecture arabe, protègent de la chaleur tout en laissant passer la lumière. Ici, 240 panneaux de verre portent des milliers de diaphragmes métalliques, comme ceux d'un appareil photo. Ils ont été conçus pour s'ouvrir et se fermer selon l'ensoleillement. La terrasse du toit offre une vue sur Notre-Dame.

Regardez de près les motifs géométriques des panneaux.""",
"""You're in front of the Institut du Monde Arabe, a cultural centre opened in 1987. Jean Nouvel and Architecture-Studio reinterpreted the mashrabiya, the latticed screens that filter sunlight in Arab architecture. The south façade has 240 panels of metal apertures, designed to open or close with the light. Look at them up close.""",
"""You're in front of the Institut du Monde Arabe, on the Seine, opposite the Île Saint-Louis.

The centre was created by France and some twenty Arab countries to promote the culture of the Arab world. It opened in 1987. The project went to Jean Nouvel, one of France's great architects, with the firm Architecture-Studio.

For the south façade they reinvented the mashrabiya, the latticed screens that in Arab architecture keep out the heat while letting light through. Here, 240 glass panels carry thousands of metal apertures, like those of a camera. They were designed to open and close with the sunlight. The roof terrace looks out over Notre-Dame.

Look closely at the geometric patterns of the panels."""),

"La gare d'Orsay": S(
 "Le musée d'Orsay était une gare, construite pour 1900.",
 "Regardez les deux grandes horloges de la façade du musée d'Orsay.",
 "The Musée d'Orsay was a railway station, built for 1900.",
 "Look at the two big clocks on the Musée d'Orsay's façade.",
"""Vous êtes devant le musée d'Orsay, qui fut d'abord une gare. La compagnie de chemin de fer Paris-Orléans la fait construire par l'architecte Victor Laloux pour l'Exposition universelle de 1900. Ses quais deviennent trop courts pour les trains modernes, et les grandes lignes la quittent en 1939. Le musée ouvre en 1986. Regardez les grandes horloges de la façade.""",
"""Vous êtes devant le musée d'Orsay, au bord de la Seine, face aux Tuileries.

À la fin du XIXe siècle, la compagnie de chemin de fer Paris-Orléans veut une gare en plein centre de Paris, pour l'Exposition universelle de 1900. Sur l'emplacement de l'ancien palais d'Orsay, brûlé pendant la Commune, l'architecte Victor Laloux construit une gare moderne, électrifiée, cachée derrière une façade de pierre digne d'un palais.

Mais les trains s'allongent, et ses quais deviennent trop courts. À partir de 1939, les grandes lignes partent d'ailleurs. La gare sert de centre d'accueil de prisonniers en 1945, de décor de cinéma, et échappe de peu à la démolition. Elle est transformée en musée de l'art du XIXe siècle, de 1848 à 1914, ouvert en 1986 : Monet, Renoir, Van Gogh.

Regardez les grandes horloges de la façade.""",
"""You're in front of the Musée d'Orsay, which was first a railway station. The Paris-Orléans railway company had it built by the architect Victor Laloux for the 1900 World's Fair. Its platforms became too short for modern trains, and main lines left it in 1939. The museum opened in 1986. Look at the big clocks on the façade.""",
"""You're in front of the Musée d'Orsay, on the Seine, opposite the Tuileries.

At the end of the 19th century the Paris-Orléans railway company wanted a station right in the centre of Paris for the 1900 World's Fair. On the site of the old Palais d'Orsay, burned during the Commune, the architect Victor Laloux built a modern electrified station hidden behind a stone façade worthy of a palace.

But trains grew longer, and its platforms became too short. From 1939 main lines left from elsewhere. The station served as a reception centre for prisoners in 1945 and as a film set, and narrowly escaped demolition. It became the museum of 19th-century art, from 1848 to 1914, opened in 1986: Monet, Renoir, Van Gogh.

Look at the big clocks on the façade."""),

"Le Stade de France": S(
 "Le stade de la victoire française à la Coupe du monde 1998.",
 "Regardez le grand toit ovale du Stade de France.",
 "The stadium of France's 1998 World Cup win.",
 "Look at the Stade de France's great oval roof.",
"""Vous êtes à Saint-Denis, devant le Stade de France, construit pour la Coupe du monde de football de 1998. Le 12 juillet 1998, l'équipe de France y bat le Brésil 3 à 0 en finale, avec deux buts de la tête de Zinédine Zidane, et devient championne du monde pour la première fois. En 2024, le stade a accueilli l'athlétisme olympique. Regardez son toit ovale.""",
"""Vous êtes à Saint-Denis, devant le Stade de France, avec son grand toit ovale suspendu.

En 1992, la France obtient l'organisation de la Coupe du monde de football de 1998. Il faut un grand stade national. On le construit ici, sur d'anciens terrains industriels. Il compte environ 80 000 places, et son toit couvre les tribunes, mais pas la pelouse.

Le 12 juillet 1998, la France y affronte le Brésil en finale. Zinédine Zidane, meneur de jeu de l'équipe, marque deux buts de la tête, et Emmanuel Petit ajoute un troisième. La France gagne 3 à 0 et devient championne du monde pour la première fois. Ce soir-là, des centaines de milliers de personnes fêtent la victoire sur les Champs-Élysées. En 2024, le stade a accueilli l'athlétisme et la cérémonie de clôture des Jeux olympiques.

Regardez le toit ovale, qui semble flotter.""",
"""You're in Saint-Denis, in front of the Stade de France, built for the 1998 football World Cup. On 12 July 1998 France beat Brazil 3-0 here in the final, with two headed goals by Zinédine Zidane, becoming world champions for the first time. In 2024 the stadium hosted the Olympic athletics. Look at its oval roof.""",
"""You're in Saint-Denis, in front of the Stade de France and its great suspended oval roof.

In 1992 France won the right to host the 1998 football World Cup. A large national stadium was needed. It was built here, on former industrial land. It holds about 80,000, and its roof covers the stands but not the pitch.

On 12 July 1998 France met Brazil here in the final. Zinédine Zidane, the team's playmaker, scored two headed goals, and Emmanuel Petit added a third. France won 3-0 and became world champions for the first time. That night hundreds of thousands of people celebrated on the Champs-Élysées. In 2024 the stadium hosted the athletics and the closing ceremony of the Olympic Games.

Look at the oval roof, which seems to float."""),

"Le Triomphe de la République": S(
 "Marianne sur un char tiré par des lions, au milieu de la Nation.",
 "Regardez le grand bronze de Dalou au centre de la place de la Nation.",
 "Marianne on a chariot drawn by lions, in the middle of Nation.",
 "Look at Dalou's great bronze in the centre of place de la Nation.",
"""Vous êtes place de la Nation, devant Le Triomphe de la République d'Aimé-Jules Dalou. Une version en plâtre est installée en 1889 pour le centenaire de la Révolution, puis le bronze en 1899. Marianne, figure de la République, se tient sur un char tiré par des lions, entourée du Travail, de la Justice et de l'Abondance. Regardez le char et ses lions.""",
"""Vous êtes place de la Nation, devant un grand groupe de bronze : Le Triomphe de la République.

En 1879, la Ville de Paris organise un concours pour un monument à la République, encore jeune et fragile. Aimé-Jules Dalou, sculpteur engagé, exilé à Londres après avoir participé à la Commune, propose un projet qui séduit. Il obtient la commande de ce monument pour cette place.

Une version en plâtre est installée en 1889, pour le centenaire de la Révolution. Le bronze définitif est inauguré en 1899. Marianne, la figure qui symbolise la République, se tient debout sur un char tiré par des lions. Autour d'elle, le Génie de la Liberté, le Travail, la Justice et l'Abondance. Autour de la place, les deux hautes colonnes sont des vestiges d'une barrière d'octroi du XVIIIe siècle.

Regardez les lions et le forgeron qui pousse le char.""",
"""You're on place de la Nation, in front of Aimé-Jules Dalou's Triumph of the Republic. A plaster version was set up in 1889 for the centenary of the Revolution, then the bronze in 1899. Marianne, the figure of the Republic, stands on a chariot drawn by lions, surrounded by Labour, Justice and Abundance. Look at the chariot and its lions.""",
"""You're on place de la Nation, in front of a large bronze group: The Triumph of the Republic.

In 1879 the City of Paris held a competition for a monument to the Republic, still young and fragile. Aimé-Jules Dalou, a committed sculptor exiled in London after taking part in the Commune, put forward a design that won people over. He was commissioned to make the monument for this square.

A plaster version was set up in 1889 for the centenary of the Revolution. The final bronze was unveiled in 1899. Marianne, the figure who symbolises the Republic, stands on a chariot drawn by lions. Around her are the Genius of Liberty, Labour, Justice and Abundance. On the edge of the square, the two tall columns are remains of an 18th-century toll barrier.

Look at the lions and the blacksmith pushing the chariot."""),

"La salle Pleyel": S(
 "La salle d'un facteur de pianos, devenue grande scène de Paris.",
 "Regardez la façade Art déco de la salle Pleyel, rue du Faubourg-Saint-Honoré.",
 "A piano maker's hall that became one of Paris's great stages.",
 "Look at the Salle Pleyel's Art Deco façade on rue du Faubourg-Saint-Honoré.",
"""Vous êtes rue du Faubourg-Saint-Honoré, devant la salle Pleyel. La maison Pleyel, célèbre fabricant de pianos dont Chopin jouait les instruments, l'inaugure en 1927, avec une acoustique étudiée par Gustave Lyon. Un incendie la ravage en 1928, puis elle devient pour des décennies la grande salle symphonique de Paris. Regardez la façade Art déco.""",
"""Vous êtes rue du Faubourg-Saint-Honoré, devant la façade Art déco de la salle Pleyel.

Pleyel est une maison de pianos fondée en 1807 par le compositeur Ignace Pleyel. Ses instruments sont très recherchés au XIXe siècle : Frédéric Chopin, le grand pianiste romantique, les préfère à tous les autres et donne ses concerts parisiens dans les salons Pleyel.

En 1927, la maison inaugure ici une grande salle de concert. Son directeur, Gustave Lyon, ingénieur passionné d'acoustique, en a étudié la forme pour que le son porte jusqu'au dernier rang. En 1928, un incendie détruit l'intérieur. La salle est reconstruite et devient pendant des décennies le principal lieu de la musique symphonique à Paris. Elle accueille aujourd'hui surtout des concerts de chanson, de jazz et de musiques actuelles.

Regardez les lettres Art déco au-dessus de l'entrée.""",
"""You're on rue du Faubourg-Saint-Honoré, in front of the Salle Pleyel. The Pleyel firm, the famous piano maker whose instruments Chopin played, opened it in 1927, with acoustics studied by Gustave Lyon. A fire gutted it in 1928, then for decades it became the great symphony hall of Paris. Look at the Art Deco façade.""",
"""You're on rue du Faubourg-Saint-Honoré, in front of the Art Deco façade of the Salle Pleyel.

Pleyel is a piano firm founded in 1807 by the composer Ignace Pleyel. Its instruments were highly prized in the 19th century: Frédéric Chopin, the great Romantic pianist, preferred them to all others and gave his Paris concerts in the Pleyel salons.

In 1927 the firm opened a large concert hall here. Its director, Gustave Lyon, an engineer passionate about acoustics, had studied its shape so that sound would carry to the back row. In 1928 a fire destroyed the interior. The hall was rebuilt and for decades was the main home of symphonic music in Paris. Today it mostly hosts pop, jazz and contemporary music concerts.

Look at the Art Deco lettering above the entrance."""),

"Saint-Philippe-du-Roule": S(
 "Une église en forme de temple, par l'architecte de l'Arc de Triomphe.",
 "Regardez le portique à colonnes de Saint-Philippe-du-Roule.",
 "A church shaped like a temple, by the architect of the Arc de Triomphe.",
 "Look at Saint-Philippe-du-Roule's columned portico.",
"""Vous êtes rue du Faubourg-Saint-Honoré, devant Saint-Philippe-du-Roule, construite de 1774 à 1784 par Jean-François Chalgrin. Inspirée des premières basiliques chrétiennes de Rome, avec son portique à colonnes et sa nef voûtée, elle lance à Paris la mode des églises néoclassiques. Chalgrin dessinera plus tard l'Arc de Triomphe. Regardez le portique.""",
"""Vous êtes rue du Faubourg-Saint-Honoré, devant Saint-Philippe-du-Roule, une église qui ressemble à un temple antique.

Au XVIIIe siècle, les architectes se passionnent pour l'Antiquité, redécouverte grâce aux fouilles de Pompéi et d'Herculanum. C'est le néoclassicisme. Jean-François Chalgrin construit cette église de 1774 à 1784, en s'inspirant des premières basiliques chrétiennes de Rome : un portique à colonnes, une nef simple, une voûte arrondie. L'église sert ensuite de modèle à d'autres à Paris.

Une vingtaine d'années plus tard, Napoléon confie à Chalgrin un chantier beaucoup plus grand : l'Arc de Triomphe de l'Étoile, commencé en 1806. Chalgrin meurt en 1811, bien avant son achèvement.

Regardez le fronton et ses colonnes.""",
"""You're on rue du Faubourg-Saint-Honoré, in front of Saint-Philippe-du-Roule, built in 1774-1784 by Jean-François Chalgrin. Inspired by Rome's early Christian basilicas, with its columned portico and vaulted nave, it launched the fashion for Neoclassical churches in Paris. Chalgrin later designed the Arc de Triomphe. Look at the portico.""",
"""You're on rue du Faubourg-Saint-Honoré, in front of Saint-Philippe-du-Roule, a church that looks like an ancient temple.

In the 18th century architects were fascinated by Antiquity, rediscovered through the excavations of Pompeii and Herculaneum. This was Neoclassicism. Jean-François Chalgrin built this church in 1774-1784, inspired by Rome's early Christian basilicas: a columned portico, a simple nave, a rounded vault. It then served as a model for other churches in Paris.

Some twenty years later Napoleon gave Chalgrin a much bigger project: the Arc de Triomphe de l'Étoile, begun in 1806. Chalgrin died in 1811, long before it was finished.

Look at the pediment and its columns."""),

"Le musée Guimet": S(
 "Les collections d'un industriel lyonnais passionné par les religions d'Asie.",
 "Regardez la rotonde d'entrée du musée Guimet, place d'Iéna.",
 "The collections of a Lyon industrialist fascinated by Asian religions.",
 "Look at the Musée Guimet's entrance rotunda on place d'Iéna.",
"""Vous êtes place d'Iéna, devant le musée Guimet. Émile Guimet, industriel lyonnais passionné par les religions, voyage au Japon, en Chine et en Inde à partir de 1876. Il rapporte des statues et des objets, les expose à Lyon, puis ouvre ce musée à Paris en 1889. Au centre de la place, la statue équestre de George Washington. Regardez la rotonde d'entrée.""",
"""Vous êtes place d'Iéna, devant la rotonde d'entrée du musée Guimet.

Émile Guimet est un industriel de Lyon, fabricant d'un pigment bleu. Il se passionne pour les religions du monde. En 1876, il part au Japon, puis en Chine et en Inde, avec un dessinateur. Il rapporte statues, peintures et objets religieux, et les présente d'abord dans un musée à Lyon.

En 1889, il installe sa collection à Paris, dans ce bâtiment, et l'offre à l'État. Elle s'enrichit au fil des expéditions. Le musée Guimet est aujourd'hui le musée national des arts asiatiques, l'une des plus importantes collections d'art asiatique hors d'Asie, de l'Afghanistan au Japon.

Au milieu de la place se dresse George Washington à cheval, offert en 1900 par des femmes américaines.

Regardez la rotonde d'entrée du musée.""",
"""You're on place d'Iéna, in front of the Musée Guimet. Émile Guimet, a Lyon industrialist fascinated by religion, travelled to Japan, China and India from 1876. He brought back statues and objects, showed them in Lyon, then opened this museum in Paris in 1889. In the middle of the square stands an equestrian statue of George Washington. Look at the entrance rotunda.""",
"""You're on place d'Iéna, in front of the Musée Guimet's entrance rotunda.

Émile Guimet was an industrialist from Lyon who made a blue pigment. He was fascinated by the world's religions. In 1876 he set off for Japan, then China and India, with an artist. He brought back statues, paintings and religious objects, and first displayed them in a museum in Lyon.

In 1889 he moved his collection to Paris, to this building, and gave it to the State. It grew with later expeditions. The Musée Guimet is now the national museum of Asian art, one of the largest collections of Asian art outside Asia, from Afghanistan to Japan.

In the middle of the square stands George Washington on horseback, given in 1900 by American women.

Look at the museum's entrance rotunda."""),

"Le Bon Marché": S(
 "Le premier grand magasin du monde, qui a inspiré Zola.",
 "Regardez la façade et les vitrines du Bon Marché, rue de Sèvres.",
 "The world's first department store, which inspired Zola.",
 "Look at the Bon Marché's façade and windows on rue de Sèvres.",
"""Vous êtes rue de Sèvres, devant le Bon Marché. Au début des années 1850, Aristide et Marguerite Boucicaut font d'une boutique de nouveautés le premier grand magasin moderne : prix affichés, entrée libre, articles repris. Le bâtiment actuel est lancé en 1869. Émile Zola s'en inspire pour Au Bonheur des Dames, en 1883. Regardez les vitrines.""",
"""Vous êtes rue de Sèvres, devant le Bon Marché.

En 1852, Aristide Boucicaut, fils de chapelier normand, s'associe à une petite boutique de tissus et de nouveautés. Avec sa femme Marguerite, il invente une nouvelle façon de vendre : on entre librement, sans obligation d'acheter, les prix sont fixes et affichés, on peut rendre un article. Le magasin propose un choix immense et organise des soldes.

Le succès est foudroyant. En 1869, la construction d'un grand bâtiment commence, agrandi par étapes. Le romancier Émile Zola vient y observer les vendeuses, les clientes, les rayons. Il en tire Au Bonheur des Dames, en 1883. Marguerite Boucicaut, veuve, poursuit l'œuvre et crée des aides pour les employés.

Regardez les vitrines, et la façade à l'angle de la rue de Sèvres.""",
"""You're on rue de Sèvres, in front of the Bon Marché. In the early 1850s Aristide and Marguerite Boucicaut turned a fancy-goods shop into the first modern department store: marked prices, free entry, returns accepted. The present building was begun in 1869. Émile Zola drew on it for The Ladies' Paradise in 1883. Look at the windows.""",
"""You're on rue de Sèvres, in front of the Bon Marché.

In 1852 Aristide Boucicaut, son of a Norman hatter, went into partnership with a small fabric and fancy-goods shop. With his wife Marguerite he invented a new way of selling: you could walk in freely with no obligation to buy, prices were fixed and displayed, and items could be returned. The store offered a huge choice and held sales.

Success was immediate. In 1869 work began on a large building, extended in stages. The novelist Émile Zola came to observe the shop assistants, the customers, the departments. He turned it into The Ladies' Paradise in 1883. Marguerite Boucicaut, widowed, carried on the business and set up benefits for the staff.

Look at the windows and the façade on the corner of rue de Sèvres."""),

"La Monnaie de Paris": S(
 "La plus ancienne institution française, fondée en 864.",
 "Regardez la longue façade de la Monnaie, quai de Conti.",
 "France's oldest institution, founded in 864.",
 "Look at the long façade of the Monnaie on quai de Conti.",
"""Vous êtes quai de Conti, devant la Monnaie de Paris, qui fabrique les pièces françaises. Fondée en 864, c'est la plus ancienne institution française encore en activité. Louis XV lui fait construire ce palais au bord de la Seine, de 1771 à 1775, par l'architecte Jacques-Denis Antoine. Ses ateliers fabriquent toujours médailles et décorations. Regardez la façade.""",
"""Vous êtes quai de Conti, devant la longue façade de la Monnaie de Paris.

En 864, le roi Charles le Chauve, petit-fils de Charlemagne, réorganise la fabrication des pièces dans son royaume par l'édit de Pîtres. La Monnaie de Paris en est issue : c'est la plus ancienne institution française encore en activité.

Au XVIIIe siècle, Louis XV veut lui donner un vrai palais. L'architecte Jacques-Denis Antoine construit ce bâtiment de 1771 à 1775, avec des ateliers où l'on frappe les pièces, et des salons d'apparat. Aujourd'hui, les euros de la vie courante sont produits à Pessac, près de Bordeaux. Les ateliers de Paris fabriquent toujours des médailles, des monnaies de collection et des décorations. Un musée raconte l'histoire de la monnaie.

Regardez la façade et les statues au-dessus de l'entrée.""",
"""You're on quai de Conti, in front of the Monnaie de Paris, which makes France's coins. Founded in 864, it is the oldest French institution still operating. Louis XV had this palace built on the Seine in 1771-1775 by the architect Jacques-Denis Antoine. Its workshops still make medals and decorations. Look at the façade.""",
"""You're on quai de Conti, in front of the long façade of the Monnaie de Paris.

In 864 King Charles the Bald, grandson of Charlemagne, reorganised the minting of coins in his kingdom with the Edict of Pîtres. The Monnaie de Paris grew from it: it is the oldest French institution still in operation.

In the 18th century Louis XV wanted to give it a real palace. The architect Jacques-Denis Antoine built this building in 1771-1775, with workshops for striking coins and state rooms. Today everyday euro coins are made at Pessac, near Bordeaux. The Paris workshops still make medals, collector coins and decorations. A museum tells the history of money.

Look at the façade and the statues above the entrance."""),

"Le musée Grévin": S(
 "Un musée de cire né pour montrer les visages dont parlaient les journaux.",
 "Regardez l'entrée du musée Grévin, boulevard Montmartre.",
 "A waxworks born to show the faces the newspapers talked about.",
 "Look at the entrance to the Musée Grévin on boulevard Montmartre.",
"""Vous êtes boulevard Montmartre, devant le musée Grévin, ouvert en 1882. Le journaliste Arthur Meyer veut montrer au public les visages des personnalités dont parlent les journaux, qui ne publient pas encore de photos. Il s'associe au dessinateur Alfred Grévin pour créer des personnages de cire grandeur nature. Regardez l'entrée du passage Jouffroy.""",
"""Vous êtes boulevard Montmartre, devant l'entrée du musée Grévin.

En 1881, les journaux ne publient pas encore de photographies. Arthur Meyer, directeur du journal Le Gaulois, a une idée : montrer au public, en trois dimensions, les visages des personnalités dont on parle. Il s'associe à Alfred Grévin, caricaturiste et créateur de costumes de théâtre, qui dessine les personnages.

Le musée ouvre en 1882, avec des figures de cire grandeur nature et des scènes d'actualité. Il connaît un succès immédiat et renouvelle sans cesse ses personnages : acteurs, sportifs, chefs d'État. Il abrite aussi un petit théâtre classé et le Palais des Mirages, une salle de miroirs et de lumières venue de l'Exposition universelle de 1900.

Regardez l'entrée et sa marquise.""",
"""You're on boulevard Montmartre, in front of the Musée Grévin, opened in 1882. The journalist Arthur Meyer wanted to show the public the faces of the people in the news, as papers did not yet print photographs. He teamed up with the artist Alfred Grévin to create life-size wax figures. Look at the entrance.""",
"""You're on boulevard Montmartre, in front of the entrance to the Musée Grévin.

In 1881 newspapers did not yet print photographs. Arthur Meyer, director of the paper Le Gaulois, had an idea: to show the public, in three dimensions, the faces of the people everyone was talking about. He teamed up with Alfred Grévin, a cartoonist and theatre costume designer, who drew the figures.

The museum opened in 1882, with life-size wax figures and scenes from the news. It was an instant success and constantly renews its figures: actors, sportspeople, heads of state. It also houses a small listed theatre and the Palais des Mirages, a hall of mirrors and lights from the 1900 World's Fair.

Look at the entrance and its canopy."""),

"L'hôpital Saint-Louis": S(
 "Un hôpital contre la peste, bâti comme la place des Vosges.",
 "Passez le porche et regardez la cour carrée de brique et de pierre.",
 "A plague hospital built like the place des Vosges.",
 "Go through the gateway and look at the square brick and stone courtyard.",
"""Vous êtes devant l'hôpital Saint-Louis, fondé en 1607 par Henri IV pour isoler les malades de la peste, loin du centre. Ses pavillons de brique et de pierre entourent une grande cour carrée, dans le style de la place des Vosges, construite à la même époque. Au XIXe siècle, on y fonde l'une des premières écoles de dermatologie. Passez le porche et regardez la cour.""",
"""Vous êtes devant l'hôpital Saint-Louis, dans le 10e arrondissement.

Au début du XVIIe siècle, la peste revient régulièrement à Paris. Les malades sont soignés à l'Hôtel-Dieu, près de Notre-Dame, et l'épidémie se répand. En 1607, Henri IV décide de construire un hôpital hors de la ville pour les isoler. Il le dédie à Saint Louis, le roi Louis IX, mort de la peste.

Les bâtiments de brique et de pierre, aux toits d'ardoise, entourent une grande cour carrée. Ils ressemblent à la place des Vosges, bâtie à la même époque sous le même roi. Au XIXe siècle, le médecin Jean-Louis Alibert y développe l'étude des maladies de la peau, et Saint-Louis devient un grand centre de dermatologie.

Passez le porche et regardez la cour carrée.""",
"""You're in front of the Hôpital Saint-Louis, founded in 1607 by Henri IV to isolate plague victims away from the centre. Its brick and stone pavilions surround a large square courtyard, in the style of the place des Vosges, built at the same time. In the 19th century one of the first schools of dermatology was founded here. Go through the gateway and look at the courtyard.""",
"""You're in front of the Hôpital Saint-Louis, in the 10th arrondissement.

At the start of the 17th century plague kept returning to Paris. The sick were treated at the Hôtel-Dieu, near Notre-Dame, and the epidemic spread. In 1607 Henri IV decided to build a hospital outside the city to isolate them. He dedicated it to Saint Louis, King Louis IX, who had died of plague.

The brick and stone buildings with slate roofs surround a large square courtyard. They resemble the place des Vosges, built at the same time under the same king. In the 19th century the physician Jean-Louis Alibert developed the study of skin diseases here, and Saint-Louis became a great centre of dermatology.

Go through the gateway and look at the square courtyard."""),

"La Salpêtrière": S(
 "Un hôpital né d'une poudrerie, où Charcot enseigna à Freud.",
 "Regardez le dôme de la chapelle Saint-Louis de la Salpêtrière.",
 "A hospital born of a gunpowder works, where Charcot taught Freud.",
 "Look at the dome of the Salpêtrière's Saint-Louis chapel.",
"""Vous êtes devant la Salpêtrière, qui doit son nom au salpêtre, composant de la poudre à canon fabriqué ici. En 1656, Louis XIV y crée l'Hôpital général pour enfermer pauvres et mendiants. À la fin du XIXe siècle, le médecin Jean-Martin Charcot en fait un centre mondial de la neurologie, et le jeune Sigmund Freud vient suivre ses leçons. Regardez le dôme de la chapelle.""",
"""Vous êtes devant la Salpêtrière, avec sa chapelle à dôme.

Le nom vient du salpêtre, un composant de la poudre à canon, qu'on produisait ici au début du XVIIe siècle. En 1656, Louis XIV crée l'Hôpital général, destiné à enfermer les pauvres, les mendiants et les vagabonds de Paris. La Salpêtrière reçoit surtout des femmes. La chapelle, dessinée par Libéral Bruant, est construite peu après.

Au XIXe siècle, l'hospice devient un hôpital. Le médecin Jean-Martin Charcot y étudie les maladies du système nerveux et fait de la Salpêtrière un centre mondial de la neurologie. Ses leçons publiques attirent des médecins de toute l'Europe. En 1885-1886, un jeune Viennois vient les suivre : Sigmund Freud, futur fondateur de la psychanalyse.

Regardez le dôme de la chapelle.""",
"""You're in front of the Salpêtrière, named after saltpetre, an ingredient of gunpowder made here. In 1656 Louis XIV founded the Hôpital général here to confine the poor and beggars. At the end of the 19th century the physician Jean-Martin Charcot made it a world centre of neurology, and the young Sigmund Freud came to attend his lessons. Look at the chapel dome.""",
"""You're in front of the Salpêtrière and its domed chapel.

The name comes from saltpetre, an ingredient of gunpowder, produced here in the early 17th century. In 1656 Louis XIV founded the Hôpital général, meant to confine the poor, beggars and vagrants of Paris. The Salpêtrière took in mostly women. The chapel, designed by Libéral Bruant, was built soon after.

In the 19th century the poorhouse became a hospital. The physician Jean-Martin Charcot studied diseases of the nervous system here and made the Salpêtrière a world centre of neurology. His public lessons drew doctors from all over Europe. In 1885-1886 a young Viennese came to attend them: Sigmund Freud, future founder of psychoanalysis.

Look at the dome of the chapel."""),

"Les ateliers Vuitton": S(
 "Les ateliers où Louis Vuitton fabriquait ses malles depuis 1859.",
 "Regardez les ateliers et la maison familiale Vuitton, à Asnières.",
 "The workshops where Louis Vuitton made his trunks from 1859.",
 "Look at the Vuitton workshops and family house in Asnières.",
"""Vous êtes à Asnières, devant les ateliers Louis Vuitton. Né dans le Jura, Louis Vuitton arrive à Paris en 1837, à 16 ans, après un long voyage en grande partie à pied. Il devient layetier-emballeur, puis crée sa maison de malles de voyage. En 1859, il installe ici ses ateliers, qui fabriquent toujours des commandes spéciales. Regardez la maison familiale voisine.""",
"""Vous êtes à Asnières, devant les ateliers Louis Vuitton, près de la Seine.

Louis Vuitton naît en 1821 dans le Jura, dans une famille de meuniers. À 13 ans, il quitte la maison. Il rejoint Paris en 1837, après un voyage de plus de 400 kilomètres fait en grande partie à pied. Il y apprend le métier de layetier-emballeur : fabriquer des caisses et emballer les bagages des familles aisées.

En 1854, il ouvre sa propre maison et invente des malles plates, plus faciles à empiler que les malles bombées de l'époque. Le succès oblige à agrandir. En 1859, il installe ses ateliers ici, à Asnières, au bord de la Seine, par où arrive le bois. Sa famille y vit à côté. Les ateliers fabriquent toujours des malles et des commandes spéciales.

Regardez la maison familiale, à côté des ateliers.""",
"""You're in Asnières, in front of the Louis Vuitton workshops. Born in the Jura, Louis Vuitton reached Paris in 1837, aged 16, after a long journey largely on foot. He became a box-maker and packer, then founded his travel-trunk business. In 1859 he set up his workshops here, which still make special orders. Look at the family house next door.""",
"""You're in Asnières, in front of the Louis Vuitton workshops, near the Seine.

Louis Vuitton was born in 1821 in the Jura, into a family of millers. At 13 he left home. He reached Paris in 1837 after a journey of more than 400 kilometres, much of it on foot. There he learned the trade of box-maker and packer: making crates and packing the luggage of wealthy families.

In 1854 he opened his own business and invented flat trunks, easier to stack than the domed trunks of the day. Success meant expanding. In 1859 he set up his workshops here in Asnières, on the Seine, by which the timber arrived. His family lived next door. The workshops still make trunks and special orders.

Look at the family house beside the workshops."""),

"Bicêtre et la guillotine": S(
 "La guillotine a été essayée ici avant sa première exécution.",
 "Regardez les bâtiments anciens de l'hôpital Bicêtre.",
 "The guillotine was tested here before its first execution.",
 "Look at the old buildings of Bicêtre hospital.",
"""Vous êtes au Kremlin-Bicêtre, devant l'hôpital Bicêtre. Fondé au XVIIe siècle pour les soldats invalides, il devient ensuite hospice, prison et asile. En avril 1792, on y essaie sur des cadavres une nouvelle machine censée rendre les exécutions plus rapides : la guillotine. Sa première exécution a lieu à Paris le 25 avril 1792. Regardez les bâtiments anciens.""",
"""Vous êtes au Kremlin-Bicêtre, devant l'hôpital Bicêtre.

Au XVIIe siècle, Louis XIII fait bâtir ici une maison pour les soldats invalides. Sous Louis XIV, le lieu est rattaché à l'Hôpital général : il accueille les pauvres, mais sert aussi de prison et d'asile pour les malades mentaux. C'est à Bicêtre que le médecin Philippe Pinel commence à réformer le traitement des aliénés, à la fin du XVIIIe siècle.

En 1792, en pleine Révolution, l'Assemblée veut une méthode d'exécution identique pour tous, rapide et moins cruelle. Le médecin Antoine Louis conçoit une machine à lame, essayée ici en avril sur des cadavres. Le 25 avril 1792, elle sert pour la première fois place de Grève, à Paris. On l'appellera la guillotine, du nom du docteur Guillotin, qui en avait défendu l'idée.

Regardez les bâtiments anciens de l'hôpital.""",
"""You're in Le Kremlin-Bicêtre, in front of Bicêtre hospital. Founded in the 17th century for disabled soldiers, it later became a poorhouse, prison and asylum. In April 1792 a new machine meant to make executions quicker was tested here on corpses: the guillotine. Its first execution took place in Paris on 25 April 1792. Look at the old buildings.""",
"""You're in Le Kremlin-Bicêtre, in front of Bicêtre hospital.

In the 17th century Louis XIII had a home for disabled soldiers built here. Under Louis XIV the site was joined to the Hôpital général: it took in the poor, but also served as a prison and an asylum for the mentally ill. It was at Bicêtre that the physician Philippe Pinel began reforming the treatment of the insane at the end of the 18th century.

In 1792, in the midst of the Revolution, the Assembly wanted one method of execution for all, quick and less cruel. The physician Antoine Louis designed a bladed machine, tested here in April on corpses. On 25 April 1792 it was used for the first time on place de Grève in Paris. It would be called the guillotine, after Dr Guillotin, who had argued for the idea.

Look at the hospital's old buildings."""),
}
