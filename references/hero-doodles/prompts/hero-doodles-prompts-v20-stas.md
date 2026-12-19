# Hero doodles v20 · Мелкий шрифт

19 декабря 2026 · Рабочая версия для пробного рендера · 13 народов × 2 героя × 4 класса

## 1. Как запускать

Для быстрого старта скопируйте целиком один английский блок из раздела 4. Каждый блок самодостаточен. Русские строки в разделе 3 служат режиссёрскими заметками. Биографии предложены для рисунков и не закрепляют прошлое персонажа за игроком.

| Параметр | Значение |
|---|---|
| Модель и режим из v19 | FLUX.3 Klein, edit |
| Размер | 2048 × 2048 px |
| Prompt expansion | Off |
| Изображение 1 | Белый квадрат без разметки |
| Изображения 2 и 3 | Те же два карандашных рисунка с карты, что в v19. Использовать только как образцы штриха |
| Один вызов | Один герой в четырёх классах на общем листе |
| Нарезка | Четыре квадрата 1024 × 1024 px, границы по x = 1024 и y = 1024 |
| Полная серия | 26 вызовов, 104 фигуры |

Исходные изображения для режима edit в Markdown не встроены. Сохраняйте их порядок между запусками.

| Сетка | Слева | Справа |
|---|---|---|
| Верх | Воин · меч и щит | Жрец · булава, диск и щит |
| Низ | Волшебник · посох и книга | Варвар · двуручный топор |

### Проба перед полной серией

Начните с № 4, 17, 13 и 11. У трактирщицы, аристократа и младшего брата вся история держится на позе. У садовника добавляется венок. Для сравнения с v19 сохраняйте одинаковые референсы и seed, если он доступен.

1. Разрежьте лист и посмотрите на фигуры в фактическом размере интерфейса. Проверьте поля, оружие, рога, хвосты и хват.
2. Прикройте снаряжение. Можно ли узнать одного человека во всех четырёх клетках и сказать, что он сейчас делает?
3. Откройте снаряжение. Узнаётся ли класс без подписи? Особенно проверьте разницу между мечом и булавой.
4. Если теряется характер, усилите один наклон или жест в PERSON. Если теряется оружие, уточните его положение только в соответствующей строке TRADES. При повторной генерации меняйте по одному условию.

## 2. Общие блоки

Порядок сборки — FRAME → HAND → PEOPLE → PERSON → TRADES → STYLE. Для пересборки возьмите английский текст PEOPLE и PERSON из одной карточки. Заголовки блоков в модель не передаются. После изменения карточек обновите и соответствующие копии в разделе 4.

### FRAME

> The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

### HAND

> A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

### TRADES

> Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
>
> Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
>
> Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
>
> Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

### STYLE

> Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.

## 3. Карточки героев

### 1. Human, he

**Паромщик, который всегда ждёт последнего пассажира**

**PEOPLE** — An adult human of middling build, four heads tall, with a prominent nose and ordinary road clothes under the gear.

**PERSON** — A middle-aged man with a square jaw, a brush moustache and wind-combed hair. His feet brace wide apart on an imaginary moving deck. His torso turns back over one planted heel to check who is still coming.

### 2. Human, she

**Одиннадцать лет собиралась в дорогу. Вчера вышла**

**PEOPLE** — An adult human of middling build, four heads tall, with a prominent nose and ordinary road clothes under the gear.

**PERSON** — A young woman with one long braid and a high travelling pack with a pot and rolled blanket strapped firmly on top. She leans forward under the load but cranes her neck up in quiet wonder at something just out of frame.

### 3. Halfling, he

**Повар, который однажды уже пережил осаду**

**PEOPLE** — A grown halfling, two and a half heads tall, round cheeks, thick curls, a stout body and large bare feet with curly hair on top. Clearly adult.

**PERSON** — A middle-aged man with curly sideburns. An upturned cooking pot sits low on his curls, its single long handle sticking out sideways. He peers out from under the rim, knees bent, body already halfway around an unseen corner.

### 4. Halfling, she

**Бывшая хозяйка трактира. Ждёт, когда посетитель сам поймёт, что пора уходить**

**PEOPLE** — A grown halfling, two and a half heads tall, round cheeks, thick curls, a stout body and large bare feet with curly hair on top. Clearly adult.

**PERSON** — A stout middle-aged woman with a broad nose and curls piled into a high bun. Feet planted far apart, elbows out, chin tucked deep. She looks up from under level brows at someone who has just been given a last chance.

### 5. Dwarf, he

**Старый запевала. Сейчас весь зал должен вступить**

**PEOPLE** — A dwarf nearly as wide as tall, two and a half heads high. Thick short limbs, almost no neck, a bulbous nose, heavy brows, stout boots and a low round iron cap.

**PERSON** — An elderly man with a broad moustache and a long beard in two thick plaits. He rocks back on his heels with his chest full of air, chin high and mouth just parting to give the first note.

### 6. Dwarf, she

**Мастер принимает работу. На этот раз работу художника**

**PEOPLE** — A dwarf nearly as wide as tall, two and a half heads high. Thick short limbs, almost no neck, a bulbous nose, heavy brows, stout boots and a low round iron cap.

**PERSON** — A mature woman with a heavy smooth jaw and two precisely even braids. She draws her head back and squints along one shoulder, checking whether the edge of the world is level.

### 7. Gnome, he

**Аукционист заметил, что в дальнем ряду кто-то почесал нос**

**PEOPLE** — A tiny wiry adult gnome, two heads tall below a tall pointed felt cap bent at its tip. Long sharp nose, large ears, short legs and big boots.

**PERSON** — An older man with a swept moustache wider than his face and a shaved chin. Up on his toes, he thrusts his nose forward, one brow cocked in delighted recognition of a bid.

### 8. Gnome, she

**Бывшая канатоходка даже в очереди стоит на канате**

**PEOPLE** — A tiny wiry adult gnome, two heads tall below a tall pointed felt cap bent at its tip. Long sharp nose, large ears, short legs and big boots.

**PERSON** — A narrow-faced woman with short cropped curls. One boot directly in front of the other, heel to toe. She balances with effortless poise, shoulders tilted gently against the lean of her cap.

### 9. Elf, he

**Уже полвека наблюдает за птицами. Взаимно**

**PEOPLE** — A very tall, slender adult elf, six heads tall, with a long neck, narrow face, long limbs and pointed ears extending horizontally well beyond the shoulders. Bare feet.

**PERSON** — An ageless man with slicked-back hair. A single small plump bird perches on the tip of one long ear. He stands perfectly still, eyes softly closed, head held level to give it a steady perch.

### 10. Elf, she

**Переводчица привыкла слушать двоих одновременно**

**PEOPLE** — A very tall, slender adult elf, six heads tall, with a long neck, narrow face, long limbs and pointed ears extending horizontally well beyond the shoulders. Bare feet.

**PERSON** — A mature woman with an angular jaw and hair knotted low at the nape. Her torso addresses one side while her head turns sharply the other way, one long ear leading. Her lips are poised to interrupt.

### 11. Orc, he

**Двадцать лет ухаживал за садом при монастыре. Монастырь закрыли**

**PEOPLE** — A tall heavy orc, six heads tall. A small head set low between massive shoulders, a broad jaw with two lower tusks, long thick arms, a barrel chest and long strong legs.

**PERSON** — A bald middle-aged man wearing a neatly woven wreath of large field daisies. His massive shoulders relax and his head inclines gently to one side. He carries even heavy gear with the care of a gardener handling tender stems.

### 12. Orc, she

**Бывшая грузчица. Груз взяла, ждёт второй**

**PEOPLE** — A tall heavy orc, six heads tall. A small head set low between massive shoulders, a broad jaw with two lower tusks, long thick arms, a barrel chest and long strong legs.

**PERSON** — A muscular older woman with a wide flat nose and close-cropped grey hair. She braces one hip out, drops the opposite shoulder and looks expectantly to the side. Everything she carries seems weightless.

### 13. Goliath, he

**Младший в семье великанов. До сих пор уступает место**

**PEOPLE** — A towering goliath, six heads tall, small head, exceptionally broad round shoulders, massive arms and long heavy legs. Bold dark stripes cross the cheeks and upper arms.

**PERSON** — A bald young man with a soft broad face. He draws his huge elbows inward and bends his knees slightly, making room for someone much smaller. His whole head bows attentively towards them.

### 14. Goliath, she

**Много лет вытаскивала лодки на берег. Ждёт команды тянуть**

**PEOPLE** — A towering goliath, six heads tall, small head, exceptionally broad round shoulders, massive arms and long heavy legs. Bold dark stripes cross the cheeks and upper arms.

**PERSON** — A middle-aged woman with a blunt square jaw and hair in a tight topknot. One foot digs in far ahead of the other. Her long body leans back in a single strong diagonal, watching for a signal.

### 15. Dragonborn, he

**Бывший городской глашатай. Дожидается полной тишины**

**PEOPLE** — A tall broad dragonborn with a long scaled muzzle, short horns swept back, a few curved scale marks and a heavy tail clear of the ground. Five heads tall, hairless and wingless.

**PERSON** — An older male with a deep lower jaw and broad blunt horns. His chest swells, muzzle lifts and tail sweeps back as a counterweight. He surveys the last noisy corner with infinite patience.

### 16. Dragonborn, she

**Выросла в доме с низкими дверями и первой пропускает рога**

**PEOPLE** — A tall broad dragonborn with a long scaled muzzle, short horns swept back, a few curved scale marks and a heavy tail clear of the ground. Five heads tall, hairless and wingless.

**PERSON** — A young adult female with a fine tapered snout and slender swept horns. She ducks her long head forward, one shoulder leading through an imaginary low doorway, eyes looking up to check the clearance.

### 17. Tiefling, he

**Разорившийся аристократ. Ждёт, когда его объявят**

**PEOPLE** — A lean adult tiefling, four and a half heads tall, two long swept-back horns, pointed ears and a long thin tail with a spade tip.

**PERSON** — A middle-aged gentleman with a narrow, precisely trimmed moustache. Heels nearly touching, chin lifted, back impeccably straight. His tail makes one elegant high curve behind him. He awaits his formal introduction in very plain clothes.

### 18. Tiefling, she

**Бывшая нянька. Привыкла, что на неё прыгают с разбегу**

**PEOPLE** — A lean adult tiefling, four and a half heads tall, two long swept-back horns, pointed ears and a long thin tail with a spade tip.

**PERSON** — A sturdy older woman with a short bob and laugh lines. A large blunt wine cork caps each horn. She bends forward at the hips in welcome, her tail curling up behind her, eyes warm and attentive.

### 19. Satyr, he

**Танцмейстер на пенсии. Музыки давно нет, счёт остался**

**PEOPLE** — An adult satyr with a human face, ridged curling goat horns, long ears, curly hair, a short goat tail and shaggy goat legs with backward hocks and bare cloven hooves. Four and a half heads tall.

**PERSON** — An elderly man with a pointed white beard. His weight rests on one hoof, the other pointed delicately outward just above the ground. His upper body stays ceremoniously upright.

### 20. Satyr, she

**Судила деревенские скачки. Считает, что пришли вровень**

**PEOPLE** — An adult satyr with a human face, ridged curling goat horns, long ears, curly hair, a short goat tail and shaggy goat legs with backward hocks and bare cloven hooves. Four and a half heads tall.

**PERSON** — A broad-faced woman with a cropped curly fringe. She pitches forward from the waist with both hooves apart, neck stretched sideways and eyes narrowed at an imaginary finish line.

### 21. Goblin, he

**Судебный пристав. Любит сообщать плохие новости**

**PEOPLE** — A small wiry adult goblin, three heads tall, with bowed legs, huge bat ears, a long pointed nose and a wide mouth. Smooth skin, no horns or tail.

**PERSON** — A meticulously groomed man with a neat side part. He leans forward on the balls of his feet, head tilted in polite professional interest, one corner of his wide mouth lifted ever so slightly.

### 22. Goblin, she

**Билетёрша. Уверена, что за твоей спиной прячется ещё один**

**PEOPLE** — A small wiry adult goblin, three heads tall, with bowed legs, huge bat ears, a long pointed nose and a wide mouth. Smooth skin, no horns or tail.

**PERSON** — An older woman with hair twisted into a tall narrow bun. Her feet stay planted while her entire upper body leans far sideways to peer around someone. One enormous ear dips with her head.

### 23. Hobgoblin, he

**Бывший полковой портной. Сам себе образец идеальной посадки**

**PEOPLE** — A tall lean hobgoblin, five heads tall, with square shoulders, flat nose, heavy jaw, two small lower fangs and large pointed ears swept up and back.

**PERSON** — A middle-aged man with razor-straight whiskers and a severe centre part. He stands at immaculate attention, heels together, elbows precisely tucked, chin pulled back and every seam dead straight.

### 24. Hobgoblin, she

**Дирижёр полкового оркестра за мгновение до первого такта**

**PEOPLE** — A tall lean hobgoblin, five heads tall, with square shoulders, flat nose, heavy jaw, two small lower fangs and large pointed ears swept up and back.

**PERSON** — A mature woman with a long sharp jaw and swept-back cropped hair. She rises slightly onto her toes, one elbow lifted high and eyes fixed on the front row. Her weapon hand is poised to give the downbeat.

### 25. Kobold, he

**Бывший шахтёр. Наверху уже год, солнце всё ещё слишком яркое**

**PEOPLE** — A thin adult kobold three heads tall with a blunt little crocodile snout, two swept-back horns, smooth bare skin, no external ears and a thick tapering tail curled at the tip.

**PERSON** — A wiry male with a long flat muzzle. He tucks his snout down towards his chest, squinting up into the light through two narrow slits. His tail curls close around his boots.

### 26. Kobold, she

**Хозяйка пристани. На солнце смотрит с полным презрением**

**PEOPLE** — A thin adult kobold three heads tall with a blunt little crocodile snout, two swept-back horns, smooth bare skin, no external ears and a thick tapering tail curled at the tip.

**PERSON** — An elderly female with a small triangular kerchief tied under her chin, both horns poking through it, snout bare. Thick upswept cat-eye sunglasses with solid dark lenses. She tilts her muzzle high, one hip relaxed, tail held in a loose confident curl.

## 4. Полные промпты для генерации

### 1. Human, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

An adult human of middling build, four heads tall, with a prominent nose and ordinary road clothes under the gear.

A middle-aged man with a square jaw, a brush moustache and wind-combed hair. His feet brace wide apart on an imaginary moving deck. His torso turns back over one planted heel to check who is still coming.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 2. Human, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

An adult human of middling build, four heads tall, with a prominent nose and ordinary road clothes under the gear.

A young woman with one long braid and a high travelling pack with a pot and rolled blanket strapped firmly on top. She leans forward under the load but cranes her neck up in quiet wonder at something just out of frame.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 3. Halfling, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A grown halfling, two and a half heads tall, round cheeks, thick curls, a stout body and large bare feet with curly hair on top. Clearly adult.

A middle-aged man with curly sideburns. An upturned cooking pot sits low on his curls, its single long handle sticking out sideways. He peers out from under the rim, knees bent, body already halfway around an unseen corner.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 4. Halfling, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A grown halfling, two and a half heads tall, round cheeks, thick curls, a stout body and large bare feet with curly hair on top. Clearly adult.

A stout middle-aged woman with a broad nose and curls piled into a high bun. Feet planted far apart, elbows out, chin tucked deep. She looks up from under level brows at someone who has just been given a last chance.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 5. Dwarf, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A dwarf nearly as wide as tall, two and a half heads high. Thick short limbs, almost no neck, a bulbous nose, heavy brows, stout boots and a low round iron cap.

An elderly man with a broad moustache and a long beard in two thick plaits. He rocks back on his heels with his chest full of air, chin high and mouth just parting to give the first note.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 6. Dwarf, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A dwarf nearly as wide as tall, two and a half heads high. Thick short limbs, almost no neck, a bulbous nose, heavy brows, stout boots and a low round iron cap.

A mature woman with a heavy smooth jaw and two precisely even braids. She draws her head back and squints along one shoulder, checking whether the edge of the world is level.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 7. Gnome, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tiny wiry adult gnome, two heads tall below a tall pointed felt cap bent at its tip. Long sharp nose, large ears, short legs and big boots.

An older man with a swept moustache wider than his face and a shaved chin. Up on his toes, he thrusts his nose forward, one brow cocked in delighted recognition of a bid.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 8. Gnome, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tiny wiry adult gnome, two heads tall below a tall pointed felt cap bent at its tip. Long sharp nose, large ears, short legs and big boots.

A narrow-faced woman with short cropped curls. One boot directly in front of the other, heel to toe. She balances with effortless poise, shoulders tilted gently against the lean of her cap.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 9. Elf, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A very tall, slender adult elf, six heads tall, with a long neck, narrow face, long limbs and pointed ears extending horizontally well beyond the shoulders. Bare feet.

An ageless man with slicked-back hair. A single small plump bird perches on the tip of one long ear. He stands perfectly still, eyes softly closed, head held level to give it a steady perch.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 10. Elf, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A very tall, slender adult elf, six heads tall, with a long neck, narrow face, long limbs and pointed ears extending horizontally well beyond the shoulders. Bare feet.

A mature woman with an angular jaw and hair knotted low at the nape. Her torso addresses one side while her head turns sharply the other way, one long ear leading. Her lips are poised to interrupt.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 11. Orc, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tall heavy orc, six heads tall. A small head set low between massive shoulders, a broad jaw with two lower tusks, long thick arms, a barrel chest and long strong legs.

A bald middle-aged man wearing a neatly woven wreath of large field daisies. His massive shoulders relax and his head inclines gently to one side. He carries even heavy gear with the care of a gardener handling tender stems.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 12. Orc, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tall heavy orc, six heads tall. A small head set low between massive shoulders, a broad jaw with two lower tusks, long thick arms, a barrel chest and long strong legs.

A muscular older woman with a wide flat nose and close-cropped grey hair. She braces one hip out, drops the opposite shoulder and looks expectantly to the side. Everything she carries seems weightless.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 13. Goliath, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A towering goliath, six heads tall, small head, exceptionally broad round shoulders, massive arms and long heavy legs. Bold dark stripes cross the cheeks and upper arms.

A bald young man with a soft broad face. He draws his huge elbows inward and bends his knees slightly, making room for someone much smaller. His whole head bows attentively towards them.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 14. Goliath, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A towering goliath, six heads tall, small head, exceptionally broad round shoulders, massive arms and long heavy legs. Bold dark stripes cross the cheeks and upper arms.

A middle-aged woman with a blunt square jaw and hair in a tight topknot. One foot digs in far ahead of the other. Her long body leans back in a single strong diagonal, watching for a signal.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 15. Dragonborn, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tall broad dragonborn with a long scaled muzzle, short horns swept back, a few curved scale marks and a heavy tail clear of the ground. Five heads tall, hairless and wingless.

An older male with a deep lower jaw and broad blunt horns. His chest swells, muzzle lifts and tail sweeps back as a counterweight. He surveys the last noisy corner with infinite patience.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 16. Dragonborn, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tall broad dragonborn with a long scaled muzzle, short horns swept back, a few curved scale marks and a heavy tail clear of the ground. Five heads tall, hairless and wingless.

A young adult female with a fine tapered snout and slender swept horns. She ducks her long head forward, one shoulder leading through an imaginary low doorway, eyes looking up to check the clearance.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 17. Tiefling, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A lean adult tiefling, four and a half heads tall, two long swept-back horns, pointed ears and a long thin tail with a spade tip.

A middle-aged gentleman with a narrow, precisely trimmed moustache. Heels nearly touching, chin lifted, back impeccably straight. His tail makes one elegant high curve behind him. He awaits his formal introduction in very plain clothes.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 18. Tiefling, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A lean adult tiefling, four and a half heads tall, two long swept-back horns, pointed ears and a long thin tail with a spade tip.

A sturdy older woman with a short bob and laugh lines. A large blunt wine cork caps each horn. She bends forward at the hips in welcome, her tail curling up behind her, eyes warm and attentive.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 19. Satyr, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

An adult satyr with a human face, ridged curling goat horns, long ears, curly hair, a short goat tail and shaggy goat legs with backward hocks and bare cloven hooves. Four and a half heads tall.

An elderly man with a pointed white beard. His weight rests on one hoof, the other pointed delicately outward just above the ground. His upper body stays ceremoniously upright.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 20. Satyr, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

An adult satyr with a human face, ridged curling goat horns, long ears, curly hair, a short goat tail and shaggy goat legs with backward hocks and bare cloven hooves. Four and a half heads tall.

A broad-faced woman with a cropped curly fringe. She pitches forward from the waist with both hooves apart, neck stretched sideways and eyes narrowed at an imaginary finish line.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 21. Goblin, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A small wiry adult goblin, three heads tall, with bowed legs, huge bat ears, a long pointed nose and a wide mouth. Smooth skin, no horns or tail.

A meticulously groomed man with a neat side part. He leans forward on the balls of his feet, head tilted in polite professional interest, one corner of his wide mouth lifted ever so slightly.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 22. Goblin, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A small wiry adult goblin, three heads tall, with bowed legs, huge bat ears, a long pointed nose and a wide mouth. Smooth skin, no horns or tail.

An older woman with hair twisted into a tall narrow bun. Her feet stay planted while her entire upper body leans far sideways to peer around someone. One enormous ear dips with her head.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 23. Hobgoblin, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tall lean hobgoblin, five heads tall, with square shoulders, flat nose, heavy jaw, two small lower fangs and large pointed ears swept up and back.

A middle-aged man with razor-straight whiskers and a severe centre part. He stands at immaculate attention, heels together, elbows precisely tucked, chin pulled back and every seam dead straight.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 24. Hobgoblin, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A tall lean hobgoblin, five heads tall, with square shoulders, flat nose, heavy jaw, two small lower fangs and large pointed ears swept up and back.

A mature woman with a long sharp jaw and swept-back cropped hair. She rises slightly onto her toes, one elbow lifted high and eyes fixed on the front row. Her weapon hand is poised to give the downbeat.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 25. Kobold, he

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A thin adult kobold three heads tall with a blunt little crocodile snout, two swept-back horns, smooth bare skin, no external ears and a thick tapering tail curled at the tip.

A wiry male with a long flat muzzle. He tucks his snout down towards his chest, squinting up into the light through two narrow slits. His tail curls close around his boots.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```

### 26. Kobold, she

```text
The first image is your blank white sheet. The other two images show the pencil hand only. Copy their looseness and economy with a darker heavier line. Leave their objects and people out. Draw four separate full-body sketches in a regular two-by-two grid. One small figure centred in each quadrant, with generous white space on every side and clear white gutters. Show the same adult in four trades, keeping the same face, age, build, personal features and habitual posture throughout.

A small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has strong darks against bare white paper and would still read as a white shape on black, crude and quick, never polished, never a clean cartoon.

A thin adult kobold three heads tall with a blunt little crocodile snout, two swept-back horns, smooth bare skin, no external ears and a thick tapering tail curled at the tip.

An elderly female with a small triangular kerchief tied under her chin, both horns poking through it, snout bare. Thick upswept cat-eye sunglasses with solid dark lenses. She tilts her muzzle high, one hip relaxed, tail held in a loose confident curl.

Top left: fighter in a plain mail shirt, one fist closed around a longsword grip between guard and pommel, plain round wooden shield on the other arm.
Top right: cleric in a plain mail shirt with a round tin disc on a neck cord, one fist gripping the handle of a round-headed mace, plain round wooden shield on the other arm.
Bottom left: wizard in a plain long coat, wooden staff gripped in one hand, thick closed book tucked under the other arm.
Bottom right: barbarian in a rough sleeveless knee-length hide tunic belted with rope, bare arms, one fist gripping the long haft of a greataxe with its blade above the shoulder.

Draw ordinary people in hard times with affection and dignity. Let the same personal habit shape all four silhouettes. Adapt the angle of the gear to the bearer, keeping each trade clear and the face visible. Nobody poses for an audience or plays up a joke. Plain cared-for clothing. Keep only the specified belongings. Show each figure from the front or slight three-quarter view, entirely inside its quadrant from highest tip to feet, including weapons and any tail. Dark graphite on pure white. No colour, lettering, labels, borders, scenery, ground line, cast shadow or paper texture.
```
