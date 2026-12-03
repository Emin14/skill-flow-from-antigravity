# Batch 3: canonical records + isolated Muller 2021 article text

Canonical dataset: /Users/emin/skill-flow-from-antigravity/src/data/oxford_5000.json
Muller raw text: /Users/emin/skill-flow-from-antigravity/tmp/muller_full_text.txt

## 1. agreement  (freq 1046, cefr b1)
CANONICAL:
```json
{
 "word": "agreement",
 "frequency_rank": 1046,
 "cefr": "b1",
 "phon_br": "/əˈɡriːmənt/",
 "phon_n_am": "/əˈɡriːmənt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "(взаимное) согласие",
   "examples": [
    {
     "en": "agreement of opinion",
     "ru": "единомыслие"
    },
    {
     "en": "to come to an agreement",
     "ru": "прийти к соглашению"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "договор, соглашение",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "согласование",
   "examples": [],
   "register": [
    "грамматика"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.29 (end p.29), prev line: '2) соответственно', continuation=True
```
agreement [ri:mnt] n 1) (взаим ное) согласие; ~ of opinion единомыс лие; to come to an ~ прийти к со глашению 2) договор, соглашение 3) грам. согласование
```
MECHANICAL FLAGS: [{"word": "agreement", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "agreement", "path": "meanings[1]", "kind": "empty_examples", "value": "договор, соглашение"}, {"word": "agreement", "path": "meanings[2]", "kind": "empty_examples", "value": "согласование"}]

## 2. award  (freq 1047, cefr a2)
CANONICAL:
```json
{
 "word": "award",
 "frequency_rank": 1047,
 "cefr": "a2",
 "phon_br": "/əˈwɔːd/",
 "phon_n_am": "/əˈwɔːrd/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "присуждённое наказание, премия или стипендия",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "решение (судей, арбитров)",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "присуждение (награды, премии)",
   "examples": [
    {
     "en": "award of pension",
     "ru": "назначение пенсии"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "присуждать (что-либо); награждать (чем-либо)",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.59 (end p.59), prev line: '~ горькое разочарование', continuation=True
```
award [w:d] 1. n 1) присуждён ное наказание, премия или стипен дия 2) решение (судей, арбитров) 3) присуждение (награды, премии); ~ of pension назначение пенсии 2. v присуждать (чтол.); награж дать (чемл.) ♦ to ~ a contract сдать подряд на поставку товаров или на производство работ
```
MECHANICAL FLAGS: [{"word": "award", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "award", "path": "meanings[0]", "kind": "empty_examples", "value": "присуждённое наказание, премия или стипендия"}, {"word": "award", "path": "meanings[1]", "kind": "empty_examples", "value": "решение (судей, арбитров)"}, {"word": "award", "path": "meanings[3]", "kind": "empty_examples", "value": "присуждать (что-либо); награждать (чем-либо)"}]

## 3. block  (freq 1048, cefr b1)
CANONICAL:
```json
{
 "word": "block",
 "frequency_rank": 1048,
 "cefr": "b1",
 "phon_br": "/blɒk/",
 "phon_n_am": "/blɑːk/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "чурбан, колода",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "глыба (камня); блок (для стройки)",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "квартал (города); жилищный массив",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "группа, масса однородных предметов",
   "examples": [
    {
     "en": "block of shares",
     "ru": "пакет акций"
    },
    {
     "en": "in block",
     "ru": "всё вместе, целиком"
    }
   ],
   "register": [
    "финансы"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "плаха",
   "examples": [
    {
     "en": "the block",
     "ru": "казнь на плахе"
    }
   ],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "деревянная печатная форма",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "болван, форма (для шляп)",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "блокнот",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "кубик (концентрата)",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: кубики; «строитель» (игрушка)",
   "examples": [],
   "register": [
    "британское"
   ],
   "id": 10
  },
  {
   "partOfSpeech": "noun",
   "translation": "шашка (подрывная, дымовая)",
   "examples": [],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "noun",
   "translation": "преграда; затор (движения)",
   "examples": [],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "noun",
   "translation": "блокировка; блокпост",
   "examples": [],
   "register": [
    "железнодорожное"
   ],
   "id": 13
  },
  {
   "partOfSpeech": "noun",
   "translation": "блок, шкив",
   "examples": [],
   "register": [
    "техническое"
   ],
   "id": 14
  },
  {
   "partOfSpeech": "noun",
   "translation": "целик",
   "examples": [],
   "register": [
    "горное дело"
   ],
   "id": 15
  },
  {
   "partOfSpeech": "noun",
   "translation": "башка",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 16
  },
  {
   "partOfSpeech": "noun",
   "translation": "болван, тупица",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 17,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения к другому слову",
   "examples": [
    {
     "en": "block grant",
     "ru": "единовременная субсидия"
    }
   ],
   "register": [],
   "id": 18
  },
  {
   "partOfSpeech": "verb",
   "translation": "преграждать; задерживать; блокировать (обыкн. block up)",
   "examples": [
    {
     "en": "to block the access",
     "ru": "закрыть доступ"
    }
   ],
   "register": [],
   "id": 19,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "препятствовать, создавать препятствия",
   "examples": [
    {
     "en": "to block progress",
     "ru": "стоять на пути прогресса"
    }
   ],
   "register": [],
   "id": 20,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "набрасывать вчерне, намечать план",
   "examples": [],
   "register": [
    "парламентское"
   ],
   "id": 21
  },
  {
   "partOfSpeech": "verb",
   "translation": "набрасывать вчерне (обыкн. block in, block out)",
   "examples": [],
   "register": [],
   "id": 22
  },
  {
   "partOfSpeech": "verb",
   "translation": "блокировать, задерживать, замораживать",
   "examples": [],
   "register": [
    "финансы"
   ],
   "id": 23
  },
  {
   "partOfSpeech": "verb",
   "translation": "засорять(ся)",
   "examples": [],
   "register": [],
   "id": 24
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "block in (or out)",
   "partOfSpeech": "verb",
   "translation": "набрасывать вчерне, делать набросок",
   "register": [
    "фразовый глагол"
   ],
   "examples": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.88 (end p.89), prev line: 'bloc [bl\x1bk] n блок, объединение', continuation=True
```
block [blk] 1. n 1) чурбан, колода 2) глыба (камня); блок (для строй ки) 3) квартал (города); жилищный массив 4) группа, масса однородных предметов; ~ of shares фин. пакет ак ций; in ~ всё вместе, целиком 5) пла ха; the ~ казнь на плахе 6) деревян ная печатная форма 7) болван, фор ма (для шляп) 8) блокнот 9) ку бик (концентрата) 10) pl кубики; «строитель» (игрушка) 11) шашка (подрывная, дымовая) 12) преграда; затор (движения) 13) ж.д. бло кировка; блокпост 14) тех. блок, шкив 15) горн. целик 16) сл. башка 17) разг. болван, тупица 18) attr.: ~ grant единовременная субсидия 2. v 1) преграждать; задерживать; блокировать (обыкн. ~ up); to ~ the access закрыть доступ 2) препятст вовать, создавать препятствия; to ~ progress стоять на пути прогресса 3) парл. задерживать (прохожде ние законопроекта) 4) набрасывать вчерне (обыкн. ~ in, ~ out) 5) фин. блокировать, задерживать, замора живать 6) засорять(ся) blockade [blked] 1. n 1) блокада; to raise (to run) the ~ снять (прорвать) блокаду 2) амер. затор (движения) 2. v блокировать blockage [blkd] n 1) заграждение; препятствие 2) блокировка blockbooking 75 blow blockbooking [blkbk] n прину дительный ассортимент кинофиль мов, навязываемый кинотеатрам ки нопромышленниками blockbuster [blkbst] n разг. 1) су пербоевик (о фильме); книга, имею щая сногсшибательный успех 2) сверх мощная фугасная бомба block capitals [$!] n pl про писные печатные буквы blocked [blkt] 1. p. p. от block 2 2. a фин. замороженный; блокиро ванный; ~ accounts блокированные счета blockhead [blkhed] n болван blockhouse [blkhas] n 1) стр. сруб 2) уст. блокгауз blockish [blk] a тупой, глупый block letter [blklet] n прописная печатная буква block printing [blkprnt] n ксило графия block signal [blks nl] n ж.д. блок сигнал block vote [+] n представи тельное голосование
```
MECHANICAL FLAGS: [{"word": "block", "path": "meanings", "kind": "primary_count", "value": [1, 2, 17, 19, 20]}, {"word": "block", "path": "meanings[0]", "kind": "empty_examples", "value": "чурбан, колода"}, {"word": "block", "path": "meanings[1]", "kind": "empty_examples", "value": "глыба (камня); блок (для стройки)"}, {"word": "block", "path": "meanings[2]", "kind": "empty_examples", "value": "квартал (города); жилищный массив"}, {"word": "block", "path": "meanings[5]", "kind": "empty_examples", "value": "деревянная печатная форма"}, {"word": "block", "path": "meanings[6]", "kind": "empty_examples", "value": "болван, форма (для шляп)"}, {"word": "block", "path": "meanings[7]", "kind": "empty_examples", "value": "блокнот"}, {"word": "block", "path": "meanings[8]", "kind": "empty_examples", "value": "кубик (концентрата)"}, {"word": "block", "path": "meanings[9]", "kind": "empty_examples", "value": "при мн. ч.: кубики; «строитель» (игрушка)"}, {"word": "block", "path": "meanings[10]", "kind": "empty_examples", "value": "шашка (подрывная, дымовая)"}, {"word": "block", "path": "meanings[11]", "kind": "empty_examples", "value": "преграда; затор (движения)"}, {"word": "block", "path": "meanings[12]", "kind": "empty_examples", "value": "блокировка; блокпост"}, {"word": "block", "path": "meanings[13]", "kind": "empty_examples", "value": "блок, шкив"}, {"word": "block", "path": "meanings[14]", "kind": "empty_examples", "value": "целик"}, {"word": "block", "path": "meanings[15]", "kind": "empty_examples", "value": "башка"}, {"word": "block", "path": "meanings[16]", "kind": "empty_examples", "value": "болван, тупица"}, {"word": "block", "path": "meanings[20]", "kind": "empty_examples", "value": "набрасывать вчерне, намечать план"}, {"word": "block", "path": "meanings[21]", "kind": "empty_examples", "value": "набрасывать вчерне (обыкн. block in, block out)"}, {"word": "block", "path": "meanings[22]", "kind": "empty_examples", "value": "блокировать, задерживать, замораживать"}, {"word": "block", "path": "meanings[23]", "kind": "empty_examples", "value": "засорять(ся)"}, {"word": "block", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "block in (or out)"}, {"word": "block", "path": "meanings[18].translation", "kind": "mixed_latin_in_ru", "value": "преграждать; задерживать; блокировать (обыкн. block up)"}, {"word": "block", "path": "meanings[21].translation", "kind": "mixed_latin_in_ru", "value": "набрасывать вчерне (обыкн. block in, block out)"}]

## 4. broken  (freq 1049, cefr a2)
CANONICAL:
```json
{
 "word": "broken",
 "frequency_rank": 1049,
 "cefr": "a2",
 "phon_br": "/ˈbrəʊkən/",
 "phon_n_am": "/ˈbrəʊkən/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "сломанный, разбитый",
   "examples": [
    {
     "en": "broken stone",
     "ru": "щебень"
    }
   ],
   "register": [
    "жаргон"
   ],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "разорённый, разорившийся",
   "examples": [],
   "register": [],
   "id": 2
  },
  {
   "partOfSpeech": "adjective",
   "translation": "ломаный (о языке)",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "adjective",
   "translation": "прерывистый (о голосе, сне)",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "adjective",
   "translation": "нарушенный (о законе, обещании)",
   "examples": [],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "adjective",
   "translation": "выезженный (о лошади)",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "adjective",
   "translation": "неустойчивый, переменчивый (о погоде)",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "adjective",
   "translation": "ослабленный, подорванный (о здоровье)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "adjective",
   "translation": "сломленный, сокрушённый",
   "examples": [
    {
     "en": "broken spirits",
     "ru": "уныние"
    }
   ],
   "register": [
    "жаргон"
   ],
   "id": 9
  }
 ],
 "phrases": [
  {
   "phrase": "broken money",
   "partOfSpeech": "adjective",
   "translation": "мелкие деньги",
   "examples": [],
   "register": [],
   "id": 1
  }
 ],
 "form_of": {
  "lemma": "break",
  "types": [
   "past_participle"
  ]
 }
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.105 (end p.105), prev line: 'ся 2) уст. распаханный', continuation=True
```
broken [brkn] 1. p. p. от break I, 2 2. a 1) сломанный, разбитый; ~ stone щебень 2) разорённый, разоривший ся 3) ломаный (о языке) 4) преры вистый (о голосе, сне) 5) нарушен ный (о законе, обещании) 6) выез женный (о лошади) 7) неустойчи вый, переменчивый (о погоде) 8) ос лабленный, подорванный (о здо ровье) 9) сломленный, сокрушён ный; ~ spirits уныние ♦ ~ bread (или meat) остатки пищи; ~ tea спитой чай; ~ ground а) пересечённая мест ность; б) вспаханная земля; ~ money мелкие деньги; мелочь; ~ water не спокойное море brokendown [brkndan] a 1) над ломленный, сломленный; разбитый 2) поломанный; вышедший из строя brokenhearted [brknh:td] a убитый горем; с разбитым сердцем brokenly [brknl] adv 1) урывка ми 2) судорожно; отрывисто broken wind [brknwnd] n вет. одышка, запал (у лошади)
```
SOURCE ARTICLE 2: Muller 2021 PDF p.144 (end p.145), prev line: '2) эл. цепь, контур; схема; сеть;', continuation=False
```
broken (или open) ~ разомкнутая цепь; detector ~ детекторная схема 3) юр. выездная сессия суда (тж. ~ court) 4) сеть (театров и т. п.), принадлежащая одному владельцу 5) объезд; to make (или to take) a ~ пойти обходным путём 6) цикл, со вокупность операций 7) кругообо рот 8) длина окружности 9) амер. ассоциация, лига спортивных ко манд 10) attr.: ~ rider амер. разъезд ной священник 2. v обходить вокруг; совершать круг; вращаться circuit breaker 131 circus circuit breaker [s:ktbrek] n эл. ав томатический выключатель; преры ватель
```
MECHANICAL FLAGS: [{"word": "broken", "path": "meanings[1]", "kind": "empty_examples", "value": "разорённый, разорившийся"}, {"word": "broken", "path": "meanings[2]", "kind": "empty_examples", "value": "ломаный (о языке)"}, {"word": "broken", "path": "meanings[3]", "kind": "empty_examples", "value": "прерывистый (о голосе, сне)"}, {"word": "broken", "path": "meanings[4]", "kind": "empty_examples", "value": "нарушенный (о законе, обещании)"}, {"word": "broken", "path": "meanings[5]", "kind": "empty_examples", "value": "выезженный (о лошади)"}, {"word": "broken", "path": "meanings[6]", "kind": "empty_examples", "value": "неустойчивый, переменчивый (о погоде)"}, {"word": "broken", "path": "meanings[7]", "kind": "empty_examples", "value": "ослабленный, подорванный (о здоровье)"}, {"word": "broken", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "broken money"}]

## 5. challenge  (freq 1050, cefr b1)
CANONICAL:
```json
{
 "word": "challenge",
 "frequency_rank": 1050,
 "cefr": "b1",
 "phon_br": "/ˈtʃælɪndʒ/",
 "phon_n_am": "/ˈtʃælɪndʒ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "вызов (на состязание, дуэль и т. п.)",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "сложная задача, проблема",
   "examples": [],
   "register": [
    "жаргон"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "отвод (присяжных)",
   "examples": [
    {
     "en": "peremptory challenge",
     "ru": "отвод без указания причины (в уголовных делах)"
    }
   ],
   "register": [
    "юридическое"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "оклик (часового)",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "опознавательные (сигналы)",
   "examples": [],
   "register": [
    "морской термин"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "verb",
   "translation": "вызывать, бросать вызов",
   "examples": [],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "оспаривать; подвергать сомнению",
   "examples": [
    {
     "en": "to challenge the accuracy of a statement",
     "ru": "оспаривать правильность утверждения"
    }
   ],
   "register": [],
   "id": 7,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "сомневаться, отрицать",
   "examples": [
    {
     "en": "the teacher challenged my knowledge",
     "ru": "учитель усомнился в моих знаниях"
    }
   ],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "окликать (о часовом); спрашивать пароль, пропуск",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "требовать (внимания, уважения и т. п.)",
   "examples": [],
   "register": [],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "давать отвод присяжным",
   "examples": [],
   "register": [
    "юридическое"
   ],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "показывать опознавательные сигналы",
   "examples": [],
   "register": [
    "морской термин"
   ],
   "id": 12
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.133 (end p.134), prev line: 'ковый 2) мед. подагрический', continuation=True
```
challenge [tælnd] 1. n 1) вызов (на состязание, дуэль и т. п.) 2) слож ная задача, проблема 3) юр. отвод (присяжных); peremptory ~ отвод без указания причины (в уголовных challenger 120 change делах) 4) оклик (часового) 5) мор. опознавательные (сигналы) 2. v 1) вызывать, бросать вызов 2) оспаривать; подвергать сомне нию; to ~ the accuracy of a statement оспаривать правильность утвержде ния 3) сомневаться, отрицать; the teacher ~d my knowledge учитель усомнился в моих знаниях 4) окли кать (о часовом); спрашивать па роль, пропуск 5) требовать (внима ния, уважения и т. п.) 6) юр. давать отвод присяжным 7) мор. показы вать опознавательные сигналы challenger [tælnd] n 1) посыла ющий вызов 2) претендент 3) возра жающий против чегол., оспарива ющий чтол.
```
MECHANICAL FLAGS: [{"word": "challenge", "path": "meanings", "kind": "primary_count", "value": [1, 2, 4, 6, 7]}, {"word": "challenge", "path": "meanings[0]", "kind": "empty_examples", "value": "вызов (на состязание, дуэль и т. п.)"}, {"word": "challenge", "path": "meanings[1]", "kind": "empty_examples", "value": "сложная задача, проблема"}, {"word": "challenge", "path": "meanings[3]", "kind": "empty_examples", "value": "оклик (часового)"}, {"word": "challenge", "path": "meanings[4]", "kind": "empty_examples", "value": "опознавательные (сигналы)"}, {"word": "challenge", "path": "meanings[5]", "kind": "empty_examples", "value": "вызывать, бросать вызов"}, {"word": "challenge", "path": "meanings[8]", "kind": "empty_examples", "value": "окликать (о часовом); спрашивать пароль, пропуск"}, {"word": "challenge", "path": "meanings[9]", "kind": "empty_examples", "value": "требовать (внимания, уважения и т. п.)"}, {"word": "challenge", "path": "meanings[10]", "kind": "empty_examples", "value": "давать отвод присяжным"}, {"word": "challenge", "path": "meanings[11]", "kind": "empty_examples", "value": "показывать опознавательные сигналы"}]

## 6. comment  (freq 1051, cefr a2)
CANONICAL:
```json
{
 "word": "comment",
 "frequency_rank": 1051,
 "cefr": "a2",
 "phon_br": "/ˈkɒment/",
 "phon_n_am": "/ˈkɑːment/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "замечание, отзыв",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "толки, суждения",
   "examples": [],
   "register": [
    "собирательное"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "примечание, комментарий",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "делать (критические) замечания; высказывать мнение; комментировать",
   "examples": [
    {
     "en": "to comment on the book",
     "ru": "рецензировать книгу; комментировать книгу"
    }
   ],
   "register": [],
   "id": 4,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.162 (end p.162), prev line: 'ветственный; соразмерный', continuation=True
```
comment [kment] 1. n 1) замечание, отзыв 2) собир. толки, суждения 3) примечание, комментарий 2. v делать (критические) замеча ния; высказывать мнение (on — о); комментировать; to ~ on the book а) рецензировать книгу; б) коммен тировать книгу; it ~s itself это само за себя говорит commentary [kmntr] n 1) ком ментарий; running ~ а) (радио)ре портаж; б) подстрочный коммен тарий 2) кино дикторский текст commentation [kmnten] n 1) ком ментирование; толкование (текста) 2) аннотация commentator [kmntet] n 1) (ра дио)комментатор 2) толкователь
```
MECHANICAL FLAGS: [{"word": "comment", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "comment", "path": "meanings[0]", "kind": "empty_examples", "value": "замечание, отзыв"}, {"word": "comment", "path": "meanings[1]", "kind": "empty_examples", "value": "толки, суждения"}, {"word": "comment", "path": "meanings[2]", "kind": "empty_examples", "value": "примечание, комментарий"}]

## 7. equipment  (freq 1052, cefr a2)
CANONICAL:
```json
{
 "word": "equipment",
 "frequency_rank": 1052,
 "cefr": "a2",
 "phon_br": "/ɪˈkwɪpmənt/",
 "phon_n_am": "/ɪˈkwɪpmənt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "оборудование; оснащение; арматура",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "часто при мн. ч.: материальная часть; боевая техника",
   "examples": [],
   "register": [
    "британское",
    "военное"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "подвижной состав",
   "examples": [],
   "register": [
    "железнодорожное"
   ],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "оборудование, оснащение необходимым оборудованием",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.279 (end p.279), prev line: 'выезд 3) уст. свита', continuation=True
```
equipment [ kw pm	nt] n 1) оборудо вание; оснащение; арматура 2) (час то pl) воен. материальная часть; боевая техника 3) ж.д. подвижной состав 4) оборудование, оснащение необходимым оборудованием
```
MECHANICAL FLAGS: [{"word": "equipment", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "equipment", "path": "meanings[0]", "kind": "empty_examples", "value": "оборудование; оснащение; арматура"}, {"word": "equipment", "path": "meanings[1]", "kind": "empty_examples", "value": "часто при мн. ч.: материальная часть; боевая техника"}, {"word": "equipment", "path": "meanings[2]", "kind": "empty_examples", "value": "подвижной состав"}, {"word": "equipment", "path": "meanings[3]", "kind": "empty_examples", "value": "оборудование, оснащение необходимым оборудованием"}]

## 8. eventually  (freq 1053, cefr b1)
CANONICAL:
```json
{
 "word": "eventually",
 "frequency_rank": 1053,
 "cefr": "b1",
 "phon_br": "/ɪˈventʃuəli/",
 "phon_n_am": "/ɪˈventʃuəli/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adverb",
   "translation": "в конечном счёте, в конце концов; со временем",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.283 (end p.283), prev line: 'ность', continuation=True
```
eventually [ ventl ] adv в конеч ном счёте, в конце концов; со време нем eventuate [ vente t] v книжн. 1) кончаться, разрешаться (in — чемл.) 2) являться результатом, возникать, случаться
```
MECHANICAL FLAGS: [{"word": "eventually", "path": "meanings[0]", "kind": "empty_examples", "value": "в конечном счёте, в конце концов; со временем"}]

## 9. holy  (freq 1054, cefr b2)
CANONICAL:
```json
{
 "word": "holy",
 "frequency_rank": 1054,
 "cefr": "b2",
 "phon_br": "/ˈhəʊli/",
 "phon_n_am": "/ˈhəʊli/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "святыня",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "святилище",
   "examples": [
    {
     "en": "holy of holies",
     "ru": "святая святых"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "священный, святой",
   "examples": [
    {
     "en": "H. Week",
     "ru": "Страстная Неделя"
    },
    {
     "en": "H. Writ",
     "ru": "Священное Писание (Библия)"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "праведный, безгрешный",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.388 (end p.388), prev line: 'одним глотком, сразу, целиком', continuation=True
```
holy [h l] 1. n 1) святыня 2) свя тилище; ~ of holies святая святых 2. a 1) священный, святой; H. Week Страстная Неделя; H. Writ Священ ное Писание (Библия) 2) правед ный, безгрешный Holy Ghost [h l st] = Holy Spirit Holy Land [h llænd] n священная земля Holy Office [h lfs] n ист. святая палата (официальное название ин квизиции) holy order [h l:d] n 1) ранг в церковной иерархии 2) pl церемо ния посвящения в ранг церковной иерархии Holy Spirit [h lsprt] n Святой Дух holystone [h lst n] 1. n мягкий песчаник; пемза 2. v чистить палубу пемзой
```
MECHANICAL FLAGS: [{"word": "holy", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "holy", "path": "meanings[0]", "kind": "empty_examples", "value": "святыня"}, {"word": "holy", "path": "meanings[3]", "kind": "empty_examples", "value": "праведный, безгрешный"}]

## 10. killing  (freq 1055, cefr b1)
CANONICAL:
```json
{
 "word": "killing",
 "frequency_rank": 1055,
 "cefr": "b1",
 "phon_br": "/ˈkɪlɪŋ/",
 "phon_n_am": "/ˈkɪlɪŋ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "убийство",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "убой",
   "examples": [],
   "register": [],
   "id": 2
  },
  {
   "partOfSpeech": "noun",
   "translation": "большая прибыль",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "adjective",
   "translation": "уморительный",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "восхитительный, умопомрачительный",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "убийственный",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "adjective",
   "translation": "смертельный",
   "examples": [],
   "register": [],
   "id": 7
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.446 (end p.446), prev line: 'фин)косатка', continuation=True
```
killing [kl] 1. pres. p. от kill 1 2. n 1) убийство 2) убой 3) разг. большая прибыль 3. a 1) разг. уморительный 2) разг. восхитительный, умопомрачитель ный 3) разг. убийственный 4) смер тельный
```
MECHANICAL FLAGS: [{"word": "killing", "path": "meanings", "kind": "primary_count", "value": [1, 4, 5]}, {"word": "killing", "path": "meanings[0]", "kind": "empty_examples", "value": "убийство"}, {"word": "killing", "path": "meanings[1]", "kind": "empty_examples", "value": "убой"}, {"word": "killing", "path": "meanings[2]", "kind": "empty_examples", "value": "большая прибыль"}, {"word": "killing", "path": "meanings[3]", "kind": "empty_examples", "value": "уморительный"}, {"word": "killing", "path": "meanings[4]", "kind": "empty_examples", "value": "восхитительный, умопомрачительный"}, {"word": "killing", "path": "meanings[5]", "kind": "empty_examples", "value": "убийственный"}, {"word": "killing", "path": "meanings[6]", "kind": "empty_examples", "value": "смертельный"}]

## 11. excuse  (freq 1056, cefr b1)
CANONICAL:
```json
{
 "word": "excuse",
 "frequency_rank": 1056,
 "cefr": "b1",
 "phon_br": "/ɪkˈskjuːs/",
 "phon_n_am": "/ɪkˈskjuːs/",
 "lists": {
  "oxford3000": true,
  "oxford5000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "извинение; оправдание",
   "examples": [
    {
     "en": "to make an excuse",
     "ru": "извиняться, приносить извинения"
    },
    {
     "en": "in excuse of",
     "ru": "в оправдание"
    },
    {
     "en": "a lame excuse",
     "ru": "неубедительное извинение, слабая отговорка"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "предлог, отговорка",
   "examples": [
    {
     "en": "it was only an excuse",
     "ru": "это был только предлог"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "освобождение (от работы, занятий; записка об освобождении)",
   "examples": [],
   "register": []
  },
  {
   "id": 4,
   "partOfSpeech": "verb",
   "translation": "извинять, прощать",
   "examples": [
    {
     "en": "excuse me!",
     "ru": "извините (меня)!"
    },
    {
     "en": "please excuse my delay",
     "ru": "пожалуйста, извините моё опоздание"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 5,
   "partOfSpeech": "verb",
   "translation": "служить оправданием",
   "examples": [
    {
     "en": "nothing can excuse his conduct",
     "ru": "ничто не может служить оправданием его поведению"
    }
   ],
   "register": [
    "жаргон"
   ],
   "primary": true
  },
  {
   "id": 6,
   "partOfSpeech": "verb",
   "translation": "освобождать (от обязанности, присутствия; from — от)",
   "examples": [
    {
     "en": "to excuse smb. from attendance",
     "ru": "освободить кого-либо от присутствия"
    }
   ],
   "register": []
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "excuse me",
   "partOfSpeech": "interjection",
   "translation": "простите, извините (при обращении, возражении)",
   "examples": [],
   "register": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.286 (end p.286), prev line: 'тельный; оправдательный', continuation=True
```
excuse 1. n [ kskju:s] 1) оправдание; in ~ of smth. в оправдание чегол. 2) извинение; ignorance of the law is no ~ незнание закона не может слу жить оправданием 3) отговорка, предлог; a poor ~ неудачная, слабая отговорка; to offer ~s оправдываться 4) освобождение (от обязанностей) 2. v [ kskju:z] 1) находить оправ дание, извинять, прощать; ~ me! извините!, виноват!; ~ my coming late, ~ me for coming late простите меня за опоздание; to ~ oneself изви няться; оправдываться 2) служить оправданием, извинением 3) осво бождать (от работы, обязаннос тей); your attendance today is ~d вы можете сегодня не присутствовать; you're ~d мы вас не задерживаем, можете быть свободны; to ~ from duty воен. освободить от несения службы ♦ ~ me for living! ирон. уж и спросить нельзя! exdirectory [eksd	rektr ] a не вне сённый в телефонную книгу
```
MECHANICAL FLAGS: [{"word": "excuse", "path": "meanings", "kind": "primary_count", "value": [1, 2, 4, 5]}, {"word": "excuse", "path": "meanings[2]", "kind": "empty_examples", "value": "освобождение (от работы, занятий; записка об освобождении)"}, {"word": "excuse", "path": "phrases[0].partOfSpeech", "kind": "unknown_pos", "value": "interjection"}, {"word": "excuse", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "excuse me"}, {"word": "excuse", "path": "meanings[5].translation", "kind": "mixed_latin_in_ru", "value": "освобождать (от обязанности, присутствия; from — от)"}]

## 12. nation  (freq 1056, cefr b1)
CANONICAL:
```json
{
 "word": "nation",
 "frequency_rank": 1056,
 "cefr": "b1",
 "phon_br": "/ˈneɪʃn/",
 "phon_n_am": "/ˈneɪʃn/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "народ, нация; народность",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "государство, страна",
   "examples": [
    {
     "en": "most favoured nation",
     "ru": "страна, пользующаяся статусом наибольшего благоприятствования",
     "register": [
      "коммерческое"
     ]
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "американцы",
   "examples": [
    {
     "en": "the nation",
     "ru": "наша страна, США (тж. this nation)",
     "register": [
      "американизм"
     ]
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: язычники, неевреи",
   "examples": [],
   "register": [
    "библеизм",
    "британское"
   ],
   "primary": true
  },
  {
   "id": 5,
   "partOfSpeech": "noun",
   "translation": "землячество (в средневековом университете)",
   "examples": [],
   "register": [
    "историческое"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.528 (end p.528), prev line: 'nates [ne\x03ti:z] n pl анат. ягодицы', continuation=True
```
nation [nen] n 1) народ, нация; на родность 2) государство, страна; most favoured ~ ком. страна           3): the ~ амер. а) наша страна, США (тж. this ~); б) американцы 4) (the ~s) pl библ. язычники, неевреи 5) ист. земляче ство (в средневековом университете) national [nænl] 1. a 1) нацио нальный, народный; ~ assembly на циональное собрание; ~ economy на родное хозяйство; ~ income нацио нальный доход; ~ minority нацио нальное меньшинство; ~ convention амер. национальный партийный съезд 2) государственный; ~ anthem государственный гимн; ~ bank госу дарственный банк; ~ park амер. за поведник; национальный парк; ~ en terprise государственное предприя тие; ~ forces вооружённые силы страны; N. Service воинская или тру довая повинность; ~ government амер. центральное правительство; ~ team спорт. сборная страны, на циональная сборная 2. n (часто pl) 1) подданный (или гражданин) какогол. государства; enemy ~s подданные враждебного государства 2) соотечественник, со гражданин nationalism [nænlzm] n 1) пат риотизм 2) национализм 3) стрем ление к национальной независимо сти nationalist [nænlst] 1. 1) борец за независимость своей родины 2) на ционалист 2. a 1) национальноосвободитель ный 2) националистический nationalistic [nænlstk] = nationalist 2 nationality [nænælt] n 1) граж данство, подданство 2) националь ность; национальная принадлеж ность 3) нация, народ 4) националь ные черты; национальный хара nationalization [nænlazen] n на ционализация nationalize [nænlaz] v 1) национа лизировать 2) превращать в нацию 3) натурализовать, принимать в под данство nationally [nænl] adv 1) с общена циональной (или общегосударствен ной) точки зрения 2) в нацио нальном духе 3) в масштабе всей страны nationhood [nenhd] n 1) статус госу дарства, государственность 2) статус нации nationwide [nenwad] a 1) общена циональный 2) общенародный, все народный
```
MECHANICAL FLAGS: [{"word": "nation", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 5]}, {"word": "nation", "path": "meanings[0]", "kind": "empty_examples", "value": "народ, нация; народность"}, {"word": "nation", "path": "meanings[3]", "kind": "empty_examples", "value": "при мн. ч.: язычники, неевреи"}, {"word": "nation", "path": "meanings[4]", "kind": "empty_examples", "value": "землячество (в средневековом университете)"}, {"word": "nation", "path": "meanings[2].examples[0].ru", "kind": "mixed_latin_in_ru", "value": "наша страна, США (тж. this nation)"}]

## 13. otherwise  (freq 1057, cefr b2)
CANONICAL:
```json
{
 "word": "otherwise",
 "frequency_rank": 1057,
 "cefr": "b2",
 "phon_br": "/ˈʌðəwaɪz/",
 "phon_n_am": "/ˈʌðərwaɪz/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adverb",
   "translation": "иначе, иным способом; иным образом; по-другому",
   "examples": [
    {
     "en": "unless otherwise qualified",
     "ru": "кроме случаев, оговорённых особо"
    },
    {
     "en": "how could it be otherwise?",
     "ru": "разве могло быть иначе?"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "в других отношениях",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "или же, в противном случае",
   "examples": [
    {
     "en": "go at once, otherwise you will miss your train",
     "ru": "идите немедленно, иначе опоздаете на поезд"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "иной, другой",
   "examples": [
    {
     "en": "tracts agricultural and otherwise",
     "ru": "пахотные и прочие земли"
    }
   ],
   "register": [],
   "id": 4,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.562 (end p.563), prev line: 'в другом месте; в другое место', continuation=True
```
otherwise [waz] 1. adv 1) иначе, иным способом; иным образом; по другому; how could it be ~? разве могло быть иначе?; unless ~ qualified кроме случаев, оговорённых особо 2) в других отношениях 3) или же, в противном случае; go at once, ~ you will miss your train идите немедлен но, иначе опоздаете на поезд 2. a иной, другой; tracts agricultural and ~ пахотные и прочие земли otherwiseminded 549 outbound otherwiseminded [wazmandd] a инакомыслящий
```
MECHANICAL FLAGS: [{"word": "otherwise", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "otherwise", "path": "meanings[1]", "kind": "empty_examples", "value": "в других отношениях"}]

## 14. primary  (freq 1058, cefr b1)
CANONICAL:
```json
{
 "word": "primary",
 "frequency_rank": 1058,
 "cefr": "b1",
 "phon_br": "/ˈpraɪməri/",
 "phon_n_am": "/ˈpraɪmeri/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "что-либо, имеющее первостепенное значение",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "первичные, предварительные выборы, голосование для определения кандидата партии на выборах",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "основной цвет",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "планета, вращающаяся вокруг солнца",
   "examples": [],
   "register": [
    "астрономия"
   ],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "первичная обмотка (трансформатора)",
   "examples": [],
   "register": [
    "электротехника"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "палеозойская эра",
   "examples": [],
   "register": [
    "геология"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "adjective",
   "translation": "основной; важнейший, главный",
   "examples": [
    {
     "en": "primary colours",
     "ru": "основные цвета"
    },
    {
     "en": "the primary planets",
     "ru": "планеты, вращающиеся вокруг солнца"
    },
    {
     "en": "of primary importance",
     "ru": "первостепенной важности"
    },
    {
     "en": "primary needs",
     "ru": "самые насущные потребности"
    },
    {
     "en": "primary right",
     "ru": "приоритет"
    }
   ],
   "register": [],
   "id": 7,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "первоначальный, первичный",
   "examples": [
    {
     "en": "primary school",
     "ru": "общая начальная школа (для детей от 5 до 11 лет)"
    },
    {
     "en": "primary rocks",
     "ru": "первичные породы"
    },
    {
     "en": "primary products",
     "ru": "сырьё"
    },
    {
     "en": "primary producing countries",
     "ru": "страны, производящие сырьё"
    }
   ],
   "register": [
    "геология"
   ],
   "id": 8,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "простейший",
   "examples": [],
   "register": [
    "биологическое",
    "просодия"
   ],
   "id": 9
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.626 (end p.626), prev line: 'зом', continuation=True
```
primary [pramr] 1. n 1) чтол., имею щее первостепенное значение 2) амер. первичные, предварительные выборы, голосование для определения канди дата партии на выборах 3) основной цвет 4) астр. планета, вращающаяся вокруг солнца 5) эл. первичная обмот ка (трансформатора) 6) геол. палео зойская эра 2. a 1) основной; важнейший, глав ный; ~ colours основные цвета; the ~ planets планеты, вращающиеся вок руг солнца; of ~ importance первосте пенной важности; ~ needs самые на сущные потребности; ~ right приори тет 2) первоначальный, первичный; ~ school общая начальная школа (для детей от 5 до 11 лет); ~ rocks геол. первичные породы; ~ products сырьё; ~ producing countries страны, произ водящие сырьё 3) биол. простейший
```
MECHANICAL FLAGS: [{"word": "primary", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 7, 8]}, {"word": "primary", "path": "meanings[0]", "kind": "empty_examples", "value": "что-либо, имеющее первостепенное значение"}, {"word": "primary", "path": "meanings[1]", "kind": "empty_examples", "value": "первичные, предварительные выборы, голосование для определения кандидата партии "}, {"word": "primary", "path": "meanings[2]", "kind": "empty_examples", "value": "основной цвет"}, {"word": "primary", "path": "meanings[3]", "kind": "empty_examples", "value": "планета, вращающаяся вокруг солнца"}, {"word": "primary", "path": "meanings[4]", "kind": "empty_examples", "value": "первичная обмотка (трансформатора)"}, {"word": "primary", "path": "meanings[5]", "kind": "empty_examples", "value": "палеозойская эра"}, {"word": "primary", "path": "meanings[8]", "kind": "empty_examples", "value": "простейший"}]

## 15. purpose  (freq 1059, cefr a2)
CANONICAL:
```json
{
 "word": "purpose",
 "frequency_rank": 1059,
 "cefr": "a2",
 "phon_br": "/ˈpɜːpəs/",
 "phon_n_am": "/ˈpɜːrpəs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "целеустремлённость, воля",
   "examples": [
    {
     "en": "wanting in purpose",
     "ru": "слабовольный, нерешительный"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "результат; успех",
   "examples": [
    {
     "en": "to little purpose",
     "ru": "почти безрезультатно"
    },
    {
     "en": "to no purpose",
     "ru": "напрасно, тщетно"
    },
    {
     "en": "to some purpose",
     "ru": "не без успеха"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "намерение, цель, назначение; к делу",
   "examples": [
    {
     "en": "novel with a purpose",
     "ru": "тенденциозный роман"
    },
    {
     "en": "of set purpose",
     "ru": "с умыслом, предумышленно"
    },
    {
     "en": "on purpose",
     "ru": "нарочно"
    },
    {
     "en": "on purpose to",
     "ru": "с целью"
    },
    {
     "en": "to answer (or to serve) the purpose",
     "ru": "годиться, отвечать цели"
    },
    {
     "en": "to the purpose",
     "ru": "кстати"
    },
    {
     "en": "beside the purpose",
     "ru": "нецелесообразно"
    },
    {
     "en": "sense of purpose",
     "ru": "целеустремлённость"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "verb",
   "translation": "иметь целью; намереваться",
   "examples": [
    {
     "en": "I purpose to go to Moscow",
     "ru": "я намереваюсь отправиться в Москву"
    }
   ],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.641 (end p.641), prev line: 'puss', continuation=True
```
purpose [p	:ps] 1. n 1) целеустрем лённость, воля; wanting in ~ слабо вольный, нерешительный 2) резуль тат; успех; to little ~ почти безре зультатно; to no ~ напрасно, тщетно; to some ~ не без успеха 3) наме рение, цель, назначение; novel with a ~ тенденциозный роман; of set ~ с умыслом, предумышленно; on ~ нарочно; on ~ to... с целью...; to answer (или to serve) the ~ годиться, отвечать цели; to the ~ кстати; к де лу; beside the ~ нецелесообразно; sense of ~ целеустремлённость 2. v иметь целью; намереваться; I ~ to go to Moscow я намереваюсь от правиться в Москву purposeful [p	:psfl] a 1) целеуст ремлённый; имеющий намерение 2) умышленный; преднамеренный 3) полный значения, важный purposeless [p	:psls] a 1) бесцельный; бесполезный 2) непреднамеренный purposely [p	:psl] adv нарочно, с целью; преднамеренно
```
MECHANICAL FLAGS: [{"word": "purpose", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}]

## 16. responsible  (freq 1060, cefr b1)
CANONICAL:
```json
{
 "word": "responsible",
 "frequency_rank": 1060,
 "cefr": "b1",
 "phon_br": "/rɪˈspɒnsəbl/",
 "phon_n_am": "/rɪˈspɑːnsəbl/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adjective",
   "translation": "ответственный, несущий ответственность (to — перед кем-либо)",
   "examples": [
    {
     "en": "to be responsible for smth.",
     "ru": "быть ответственным за что-либо"
    },
    {
     "en": "they are responsible for increased output",
     "ru": "благодаря им был увеличен выпуск продукции"
    },
    {
     "en": "a short circuit was responsible for the fire",
     "ru": "короткое замыкание стало причиной пожара"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "adjective",
   "translation": "надёжный, достойный доверия",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "adjective",
   "translation": "ответственный; важный",
   "examples": [
    {
     "en": "a responsible post",
     "ru": "ответственный пост"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "adjective",
   "translation": "платёжеспособный",
   "examples": [],
   "register": [
    "американизм"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.678 (end p.678), prev line: 'ность', continuation=True
```
responsible [rsp nsbl] a 1) ответ ственный, несущий ответственность (to — перед кемл.); to be ~ for smth. а) быть ответственным за чтол.; б) быть инициатором, автором чегол.; they are ~ for increased output благо даря им был увеличен выпуск про дукции; в) быть причиной чегол.; a short circuit was ~ for the fire корот кое замыкание стало причиной пожара 2) надёжный, достойный до верия 3) ответственный; важный; a ~ post ответственный пост 4) амер. платёжеспособный
```
MECHANICAL FLAGS: [{"word": "responsible", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "responsible", "path": "meanings[1]", "kind": "empty_examples", "value": "надёжный, достойный доверия"}, {"word": "responsible", "path": "meanings[3]", "kind": "empty_examples", "value": "платёжеспособный"}]

## 17. shop  (freq 1061, cefr a1)
CANONICAL:
```json
{
 "word": "shop",
 "frequency_rank": 1061,
 "cefr": "a1",
 "phon_br": "/ʃɒp/",
 "phon_n_am": "/ʃɑːp/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "лавка, магазин",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "мастерская, цех",
   "examples": [
    {
     "en": "closed shop",
     "ru": "предприятие, принимающее на работу только членов профсоюза"
    },
    {
     "en": "open shop",
     "ru": "предприятие, принимающее на работу как членов, так и нечленов профсоюза"
    }
   ],
   "register": [
    "американский английский"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "профессия, занятие; дела, вопросы, темы, связанные с чьей-либо профессией",
   "examples": [
    {
     "en": "to talk shop",
     "ru": "говорить о делах, говорить на узкопрофессиональные темы во время общего разговора (в гостях и т. п.)"
    },
    {
     "en": "stop thinking shop!",
     "ru": "хватит думать о делах (или работе)!"
    }
   ],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "заведение, учреждение, предприятие",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: цеховой",
   "examples": [
    {
     "en": "shop committee",
     "ru": "цеховой комитет"
    },
    {
     "en": "shop chairman",
     "ru": "профсоюзный организатор (на предприятии)"
    }
   ],
   "register": [
    "американский английский"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "verb",
   "translation": "делать покупки (обыкн. to go shopping)",
   "examples": [],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "рассматривать витрины, присматриваться к товарам",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 7,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "сажать в тюрьму",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "донести в полицию (на кого-либо)",
   "examples": [
    {
     "en": "shop around",
     "ru": "искать работу, место"
    }
   ],
   "register": [
    "американский английский",
    "разговорное"
   ],
   "id": 9
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "shop around",
   "partOfSpeech": "verb",
   "translation": "искать работу, место",
   "examples": [],
   "register": [
    "американский английский"
   ]
  },
  {
   "id": 2,
   "phrase": "all over the shop",
   "partOfSpeech": "noun",
   "translation": "разбросанный повсюду, в беспорядке",
   "examples": [],
   "register": []
  },
  {
   "id": 3,
   "phrase": "to shut up shop",
   "partOfSpeech": "verb",
   "translation": "закрыть лавочку",
   "examples": [],
   "register": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.732 (end p.732), prev line: 'shoot\x16out [\x0c&\x18\x1f\x15\x06\x1f] n перестрелка', continuation=True
```
shop [p] 1. n 1) лавка, магазин 2) мастерская, цех; closed ~ амер. предприятие, принимающее на ра боту только членов профсоюза; open ~ амер. предприятие, принима ющее на работу как членов, так и нечленов профсоюза 3) профессия, занятие; дела, вопросы, темы, свя занные с чьейл. профессией; stop thinking ~! хватит думать о делах (или работе)!; to talk ~ говорить о делах, говорить на узкопрофессио нальные темы во время общего раз говора (в гостях и т. п.) 4) разг. за ведение, учреждение, предприятие 5) attr. цеховой; ~ committee цехо вой комитет; ~ chairman амер. проф союзный организатор (на предпри ятии) ♦ all over the ~ разбросанный повсюду, в беспорядке; to come (или to go) to the wrong ~ обратиться не по адресу; to shut up ~ закрыть ла вочку; прекратить деятельность 2. v 1) делать покупки (обыкн. to go ~ping) 2) амер. рассматривать вит рины, присматриваться к товарам 3) разг. сажать в тюрьму 4) разг. донести в полицию (на когол.) ¬ ~ around амер. искать работу, место shopassistant [p	sst nt] n прода вец; продавщица shopboy [pb] n продавец shop floor [	pfl:] n рабочие како гол. предприятия (в противопо ложность дирекции); рядовые чле ны профсоюза shopgirl [p :l] n продавщица shop hours [paz] n pl время рабо ты магазинов shopkeeper [p	ki:p] n лавочник; владелец (небольшого) магазина shoplifter [plft] n магазинный вор shopman [pmn] n 1) продавец 2) лавочник 3) рабочий, мастер по ремонту shopper [p] n покупатель shopping [p] 1. pres. p. от shop 2 2. n посещение магазина с целью по купки (чегол.); to do one's ~ делать покупки shopping centre [p	sent] n тор говый центр shoppy [p] a 1) с большим количе ством магазинов, торговый (о райо не города) 2) разг. профессиональ ный (о разговоре и т. п.) shop steward [	pstju:d] n цеховой староста shopwalker [p	w:k] n дежурный администратор универмага shop window [	pwnd] n витрина ♦ to have everything in the ~, to have all one's goods in the ~ а) быть поверх ностным человеком; б) выставлять всё напоказ
```
MECHANICAL FLAGS: [{"word": "shop", "path": "meanings", "kind": "primary_count", "value": [1, 2, 6, 7]}, {"word": "shop", "path": "meanings[0]", "kind": "empty_examples", "value": "лавка, магазин"}, {"word": "shop", "path": "meanings[3]", "kind": "empty_examples", "value": "заведение, учреждение, предприятие"}, {"word": "shop", "path": "meanings[5]", "kind": "empty_examples", "value": "делать покупки (обыкн. to go shopping)"}, {"word": "shop", "path": "meanings[6]", "kind": "empty_examples", "value": "рассматривать витрины, присматриваться к товарам"}, {"word": "shop", "path": "meanings[7]", "kind": "empty_examples", "value": "сажать в тюрьму"}, {"word": "shop", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "shop around"}, {"word": "shop", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "all over the shop"}, {"word": "shop", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "to shut up shop"}, {"word": "shop", "path": "meanings[5].translation", "kind": "mixed_latin_in_ru", "value": "делать покупки (обыкн. to go shopping)"}]

## 18. sick  (freq 1062, cefr a1)
CANONICAL:
```json
{
 "word": "sick",
 "frequency_rank": 1062,
 "cefr": "a1",
 "phon_br": "/sɪk/",
 "phon_n_am": "/sɪk/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adjective",
   "translation": "predic. чувствующий тошноту",
   "examples": [
    {
     "en": "he is sick",
     "ru": "его тошнит (рвёт)"
    },
    {
     "en": "to feel (or to turn) sick",
     "ru": "испытывать тошноту"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "adjective",
   "translation": "больной",
   "examples": [],
   "register": [
    "американизм"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "adjective",
   "translation": "болезненный; нездоровый",
   "examples": [
    {
     "en": "sick fancies",
     "ru": "болезненные фантазии"
    }
   ],
   "register": []
  },
  {
   "id": 4,
   "partOfSpeech": "adjective",
   "translation": "относящийся к больному; связанный с болезнью",
   "examples": [],
   "register": []
  },
  {
   "id": 5,
   "partOfSpeech": "adjective",
   "translation": "тоскующий (for — почему-либо)",
   "examples": [
    {
     "en": "to be sick at heart",
     "ru": "тосковать"
    }
   ],
   "register": []
  },
  {
   "id": 6,
   "partOfSpeech": "adjective",
   "translation": "пресыщенный; уставший (of — от чего-либо)",
   "examples": [
    {
     "en": "I am sick of waiting",
     "ru": "мне надоело ждать"
    }
   ],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 7,
   "partOfSpeech": "adjective",
   "translation": "раздосадованный",
   "examples": [],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 8,
   "partOfSpeech": "adjective",
   "translation": "мрачный, жуткий",
   "examples": [
    {
     "en": "sick joke",
     "ru": "жестокая шутка"
    }
   ],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 9,
   "partOfSpeech": "adjective",
   "translation": "бледный (о цвете и т. п.); слабый, вялый",
   "examples": [],
   "register": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.736 (end p.736), prev line: '2. n житель Сицилии', continuation=True
```
sick I [sk] a 1) predic. чувствующий тошноту; to feel (или to turn) ~ ис пытывать тошноту; he is ~ его тош нит (рвёт) 2) преим. амер. больной 3) болезненный; нездоровый; ~ fan cies болезненные фантазии 4) отно сящийся к больному; связанный с болезнью 5) тоскующий (for — по чемул.); to be ~ at heart тосковать 6) разг. пресыщенный; уставший (of — от чегол.); I am ~ of waiting мне надоело ждать 7) разг. раздоса дованный 8) разг. мрачный, жуткий; ~ joke жестокая шутка 9) бледный (о цвете и т. п.); слабый, вялый
```
SOURCE ARTICLE 2: Muller 2021 PDF p.736 (end p.736), prev line: '(о цвете и т. п.); слабый, вялый', continuation=True
```
sick II [sk] v натравливать (собаку); ~ him! охот. ату!, возьми его! sick bag [(] n гигиенический пакет в самолёте sick bay [skbe] n корабельный лаза рет sickbed [skbed] n постель больного sick benefit [	skbenft] n пособие по болезни sick call [skk:l] n 1) посещение больного на дому 2) воен. врачеб ный приём больных; посещение са нитарной части sicken [skn] v 1) вызывать тошноту, отвращение 2) чувствовать тошно ту, отвращение 3) заболевать 4) пре сытиться (of) sickener [skn] n 1) разг. то, что вы зывает отвращение, тошноту, раз дражение 2) школ. жарг. зануда sickening [skn] a отвратительный, тошнотворный; a ~ smell тошнотвор ный запах sick flag [skflæ] n карантинный флаг sick headache [sk	hedek] n мигрень sickle [skl] n серп sick leave [skli:v] n отпуск по болезни sick list [sklst] n 1) список больных 2) больничный лист; to be on the ~ не присутствовать по болезни, быть на больничном листе sickly [skl] a 1) болезненный 2) сла бый, бледный 3) нездоровый (о кли мате) 4) сентиментальный, слаща вый 5) тошнотворный sickness [skns] n 1) болезнь 2) тошнота sick pay [skpe] n пособие по болез ни; выплата по больничному листу sickroom [skru:m] n комната боль ного
```
MECHANICAL FLAGS: [{"word": "sick", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "sick", "path": "meanings[1]", "kind": "empty_examples", "value": "больной"}, {"word": "sick", "path": "meanings[3]", "kind": "empty_examples", "value": "относящийся к больному; связанный с болезнью"}, {"word": "sick", "path": "meanings[6]", "kind": "empty_examples", "value": "раздосадованный"}, {"word": "sick", "path": "meanings[8]", "kind": "empty_examples", "value": "бледный (о цвете и т. п.); слабый, вялый"}, {"word": "sick", "path": "meanings[0].translation", "kind": "mixed_latin_in_ru", "value": "predic. чувствующий тошноту"}, {"word": "sick", "path": "meanings[4].translation", "kind": "mixed_latin_in_ru", "value": "тоскующий (for — почему-либо)"}]

## 19. teacher  (freq 1063, cefr a1)
CANONICAL:
```json
{
 "word": "teacher",
 "frequency_rank": 1063,
 "cefr": "a1",
 "phon_br": "/ˈtiːtʃə(r)/",
 "phon_n_am": "/ˈtiːtʃər/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "учитель(ница); преподаватель(ница)",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.812 (end p.812), prev line: 'лежный', continuation=True
```
teacher [ti:t] n учитель(ница); пре подаватель(ница) teachers' college [ti:tzkld] n пе дагогический институт teachin [ti:tn] n лекция, собрание и т. п. (для обсуждения актуаль ных вопросов)
```
MECHANICAL FLAGS: [{"word": "teacher", "path": "meanings[0]", "kind": "empty_examples", "value": "учитель(ница); преподаватель(ница)"}]

## 20. theory  (freq 1064, cefr b1)
CANONICAL:
```json
{
 "word": "theory",
 "frequency_rank": 1064,
 "cefr": "b1",
 "phon_br": "/ˈθɪəri/",
 "phon_n_am": "/ˈθiːəri/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "теория",
   "examples": [
    {
     "en": "number theory",
     "ru": "теория чисел"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "необоснованное предположение",
   "examples": [
    {
     "en": "to have a theory that...",
     "ru": "полагать, что..."
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "теоретические основы, принципы",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.819 (end p.819), prev line: 'theorize [\x10\x0e\x05ra\x0ez] v теоретизировать', continuation=True
```
theory [r] n 1) теория; numbers ~ теория чисел 2) необоснованное предположение; to have a ~ that... полагать, что... 3) теоретические ос новы, принципы
```
MECHANICAL FLAGS: [{"word": "theory", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "theory", "path": "meanings[2]", "kind": "empty_examples", "value": "теоретические основы, принципы"}]
