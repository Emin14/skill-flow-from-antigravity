# Batch 2: canonical records + isolated Muller 2021 article text

Canonical dataset: /Users/emin/skill-flow-from-antigravity/src/data/oxford_5000.json
Muller raw text: /Users/emin/skill-flow-from-antigravity/tmp/muller_full_text.txt

## 1. planning  (freq 1026, cefr b1)
CANONICAL:
```json
{
 "word": "planning",
 "frequency_rank": 1026,
 "cefr": "b1",
 "phon_br": "/ˈplænɪŋ/",
 "phon_n_am": "/ˈplænɪŋ/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "планирование",
   "examples": [
    {
     "en": "town planning",
     "ru": "градостроительство"
    },
    {
     "en": "Good planning made the trip a success.",
     "ru": "Хорошее планирование сделало поездку успешной"
    }
   ],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE: no standalone headword match in the extracted text (derived/affix form — verify manually with grep on the raw text file).

## 2. professor  (freq 1027, cefr a2)
CANONICAL:
```json
{
 "word": "professor",
 "frequency_rank": 1027,
 "cefr": "a2",
 "phon_br": "/prəˈfesə(r)/",
 "phon_n_am": "/prəˈfesər/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "профессор (университета)",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "преподаватель (университета)",
   "examples": [],
   "register": [
    "американизм"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "исповедующий (религию)",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.630 (end p.630), prev line: 'му как к специалисту', continuation=True
```
professor [prfes] n 1) профессор (университета) 2) амер. преподава тель (университета) 3) исповедую щий (религию) professorate [prfesrt] n 1) про фессорство 2) собир. профессура professorial [prfes:rl] a профес сорский professoriate [prfs:rt] n собир. профессура professorship [prfesp] n профес сорство
```
MECHANICAL FLAGS: [{"word": "professor", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "professor", "path": "meanings[0]", "kind": "empty_examples", "value": "профессор (университета)"}, {"word": "professor", "path": "meanings[1]", "kind": "empty_examples", "value": "преподаватель (университета)"}, {"word": "professor", "path": "meanings[2]", "kind": "empty_examples", "value": "исповедующий (религию)"}]

## 3. sit  (freq 1028, cefr a1)
CANONICAL:
```json
{
 "word": "sit",
 "frequency_rank": 1028,
 "cefr": "a1",
 "phon_br": "/sɪt/",
 "phon_n_am": "/sɪt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "verb",
   "translation": "сидеть",
   "examples": [
    {
     "en": "to sit oneself",
     "ru": "садиться, усаживаться"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "verb",
   "translation": "сажать, усаживать",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "verb",
   "translation": "сидеть на яйцах (о птице)",
   "examples": [],
   "register": []
  },
  {
   "id": 4,
   "partOfSpeech": "verb",
   "translation": "сажать на яйца (птицу)",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 5,
   "partOfSpeech": "verb",
   "translation": "заседать (о суде или парламенте; тж. sit in session)",
   "examples": [],
   "register": []
  },
  {
   "id": 6,
   "partOfSpeech": "verb",
   "translation": "занимать какой-либо пост, быть членом комиссии и т. п",
   "examples": [],
   "register": []
  },
  {
   "id": 7,
   "partOfSpeech": "verb",
   "translation": "позировать",
   "examples": [],
   "register": []
  },
  {
   "id": 8,
   "partOfSpeech": "verb",
   "translation": "оставаться, пребывать (в бездействии)",
   "examples": [
    {
     "en": "the car sits in the garage",
     "ru": "машина стоит в гараже"
    }
   ],
   "register": []
  },
  {
   "id": 9,
   "partOfSpeech": "verb",
   "translation": "находиться, быть расположенным; стоять",
   "examples": [],
   "register": []
  },
  {
   "id": 10,
   "partOfSpeech": "verb",
   "translation": "сидеть (о платье)",
   "examples": [
    {
     "en": "to sit ill on",
     "ru": "плохо сидеть на"
    }
   ],
   "register": []
  },
  {
   "id": 11,
   "partOfSpeech": "verb",
   "translation": "держаться на лошади",
   "examples": [],
   "register": []
  },
  {
   "id": 12,
   "partOfSpeech": "verb",
   "translation": "сидеть с ребёнком, присматривать за ребёнком в отсутствие родителей",
   "examples": [
    {
     "en": "sit in",
     "ru": "сидеть с ребёнком, присматривать за ребёнком в отсутствие родителей"
    }
   ],
   "register": []
  },
  {
   "id": 13,
   "partOfSpeech": "verb",
   "translation": "иметь правильную позицию (о гребце)",
   "examples": [],
   "register": []
  },
  {
   "id": 14,
   "partOfSpeech": "verb",
   "translation": "вмещать; быть рассчитанным на",
   "examples": [
    {
     "en": "the table sits six people",
     "ru": "за столом усаживается шесть человек"
    }
   ],
   "register": []
  },
  {
   "id": 15,
   "partOfSpeech": "verb",
   "translation": "проживать; заседать; сидеть",
   "examples": [],
   "register": [
    "устаревшее"
   ]
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "sit back",
   "partOfSpeech": "verb",
   "translation": "откидываться (на спинку стула и т. п.); бездельничать",
   "examples": [],
   "register": [
    "устаревшее"
   ]
  },
  {
   "id": 2,
   "phrase": "sit down",
   "partOfSpeech": "verb",
   "translation": "садиться; сидеть; сажать, усаживать; приземляться, делать посадку (о самолёте); мириться, терпеть (under)",
   "examples": [],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 3,
   "phrase": "sit in",
   "partOfSpeech": "verb",
   "translation": "участвовать в сидячей забастовке; сидеть с ребёнком, присматривать за ребёнком в отсутствие родителей; наблюдать, присутствовать, участвовать (on)",
   "examples": [],
   "register": []
  },
  {
   "id": 4,
   "phrase": "sit on",
   "partOfSpeech": "verb",
   "translation": "быть членом (комиссии); разбирать (дело); осадить; выбранить",
   "examples": [],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 5,
   "phrase": "sit out",
   "partOfSpeech": "verb",
   "translation": "не участвовать (в танцах и т. п.); высидеть до конца; пересидеть",
   "examples": [],
   "register": []
  },
  {
   "id": 6,
   "phrase": "sit through",
   "partOfSpeech": "verb",
   "translation": "выдержать, высидеть до конца",
   "examples": [],
   "register": []
  },
  {
   "id": 7,
   "phrase": "sit under",
   "partOfSpeech": "verb",
   "translation": "слушать проповеди",
   "examples": [],
   "register": []
  },
  {
   "id": 8,
   "phrase": "sit up",
   "partOfSpeech": "verb",
   "translation": "приподняться, сесть (в постели); сидеть прямо; выпрямиться; не ложиться спать; засиживаться до поздней ночи; бодрствовать; (внезапно) заинтересоваться (or sit up and take notice)",
   "examples": [],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 9,
   "phrase": "to sit in judgement",
   "partOfSpeech": "verb",
   "translation": "осуждать",
   "examples": [],
   "register": []
  },
  {
   "id": 10,
   "phrase": "sit for",
   "partOfSpeech": "phrasal verb",
   "translation": "экзаменоваться",
   "examples": [],
   "register": []
  }
 ],
 "forms": {
  "past_simple": "sat",
  "past_participle": "sat"
 }
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.740 (end p.740), prev line: 'сизифов (труд)', continuation=False
```
sit [st] v (sat) 1) сидеть; to ~ oneself садиться, усаживаться 2) сажать, усаживать 3) сидеть на яйцах (о птице) 4) сажать на яйца (птицу) 5) заседать (о суде или парламенте; тж. ~ in session) 6) занимать ка койл. пост, быть членом комиссии и т. п. 7) позировать 8) оставаться, пребывать (в бездействии); the car ~s in the garage машина стоит в гара же 9) находиться, быть расположен ным; стоять 10) сидеть (о платье); to ~ ill on плохо сидеть на 11) дер жаться на лошади 12) сидеть с ре бёнком, присматривать за ребёнком в отсутствие родителей (тж. ~ in) 13) иметь правильную позицию (о гребце) 14) вмещать; быть рассчи танным на; the table ~s six people за столом усаживается шесть человек 15) уст. проживать ¬ ~ back а) откидываться (на спинку стула и т. п.); б) бездельничать; ~ down а) садиться; б) сидеть; в) сажать, усаживать; г) разг. приземляться, делать посадку (о самолёте); д) ми риться, терпеть (under); to ~ down under insults сносить оскорбления; ~ for а) представлять в парламенте (округ); б): to ~ for an examination экзаменоваться; ~ in а) участвовать в сидячей забастовке; б) сидеть с ре бёнком, присматривать за ребёнком в отсутствие родителей; в) наблю дать, присутствовать, участвовать (on); ~ on а) быть членом (комис сии); б) разбирать (дело); в) разг. осадить; выбранить; ~ out а) не уча ствовать (в танцах и т. п.); б) выси деть до конца; пересидеть; to ~ smb. out пересидеть когол.; ~ through выдержать, высидеть до конца; ~ under слушать проповеди; ~ up а) приподняться, сесть (в постели); б) сидеть прямо; выпрямиться; в) не ложиться спать; засиживаться до поздней ночи; бодрствовать; г) разг. (внезапно) заинтересоваться (тж. ~ up and take notice); to make smb. ~ up расшевелить, встряхнуть когол.; ~ upon = ~ on ♦ to ~ in judgement осуждать; критиковать; to ~ tight твёрдо держаться; не сдавать своих позиций; to ~ loose to не проявлять интереса к чемул.; не обращать внимания на чтол.; to ~ on one's hands а) не аплодировать; воздержи ваться от выражения одобрения; б) бездействовать; сидеть сложа ру ки; to ~ at smb.'s feet быть чьимл. учеником, последователем; учиться у когол. sitcom [] = situation comedy sitdown [stdan] a сидячий; ~ strike сидячая (или итальянская) заба стовка site [sat] 1. n 1) участок (для строи тельства), место (запуска ракеты) и т. п. 2) местоположение, местона хождение 3) информ. сайт, страница в Интернете 2. v 1) располагать 2) выбирать место sitin [stn] n 1) сидячая (или италь янская) забастовка 2) амер. демон страция против расовой дискрими нации (путём занятия мест в кафе и т. п., куда не пускают негров) sitter [st] n 1) тот, кто позирует художнику, фотографу; натурщик 2) = sitterin 3) разг. лёгкая работа, несложное дело 4) наседка sitterin [strn] n приходящая няня sitting [st] 1. pres. p. от sit 2. n 1) сидение; in one ~ в один при сест 2) заседание 3) сеанс (позиро вания и т. п.) 4) высиживание цып лят sittingroom [stru:m] n 1) общая комната в квартире; гостиная 2) ме сто, помещение для сидения situated [stetd] a 1) расположен ный 2) находящийся в определён ных обстоятельствах, условиях; thus ~ в таких обстоятельствах situation [	sten] n 1) местополо жение, место 2) положение, обст
```
MECHANICAL FLAGS: [{"word": "sit", "path": "meanings", "kind": "primary_count", "value": [1, 2, 4]}, {"word": "sit", "path": "meanings[1]", "kind": "empty_examples", "value": "сажать, усаживать"}, {"word": "sit", "path": "meanings[2]", "kind": "empty_examples", "value": "сидеть на яйцах (о птице)"}, {"word": "sit", "path": "meanings[3]", "kind": "empty_examples", "value": "сажать на яйца (птицу)"}, {"word": "sit", "path": "meanings[4]", "kind": "empty_examples", "value": "заседать (о суде или парламенте; тж. sit in session)"}, {"word": "sit", "path": "meanings[5]", "kind": "empty_examples", "value": "занимать какой-либо пост, быть членом комиссии и т. п"}, {"word": "sit", "path": "meanings[6]", "kind": "empty_examples", "value": "позировать"}, {"word": "sit", "path": "meanings[8]", "kind": "empty_examples", "value": "находиться, быть расположенным; стоять"}, {"word": "sit", "path": "meanings[10]", "kind": "empty_examples", "value": "держаться на лошади"}, {"word": "sit", "path": "meanings[12]", "kind": "empty_examples", "value": "иметь правильную позицию (о гребце)"}, {"word": "sit", "path": "meanings[14]", "kind": "empty_examples", "value": "проживать; заседать; сидеть"}, {"word": "sit", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "sit back"}, {"word": "sit", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "sit down"}, {"word": "sit", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "sit in"}, {"word": "sit", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "sit on"}, {"word": "sit", "path": "phrases[4]", "kind": "phrase_empty_examples", "value": "sit out"}, {"word": "sit", "path": "phrases[5]", "kind": "phrase_empty_examples", "value": "sit through"}, {"word": "sit", "path": "phrases[6]", "kind": "phrase_empty_examples", "value": "sit under"}, {"word": "sit", "path": "phrases[7]", "kind": "phrase_empty_examples", "value": "sit up"}, {"word": "sit", "path": "phrases[8]", "kind": "phrase_empty_examples", "value": "to sit in judgement"}, {"word": "sit", "path": "phrases[9].partOfSpeech", "kind": "unknown_pos", "value": "phrasal verb"}, {"word": "sit", "path": "phrases[9]", "kind": "phrase_empty_examples", "value": "sit for"}, {"word": "sit", "path": "meanings[4].translation", "kind": "mixed_latin_in_ru", "value": "заседать (о суде или парламенте; тж. sit in session)"}, {"word": "sit", "path": "phrases[1].translation", "kind": "mixed_latin_in_ru", "value": "садиться; сидеть; сажать, усаживать; приземляться, делать посадку (о самолёте); мириться, терпеть (under)"}, {"word": "sit", "path": "phrases[7].translation", "kind": "mixed_latin_in_ru", "value": "приподняться, сесть (в постели); сидеть прямо; выпрямиться; не ложиться спать; засиживаться до поздней ночи; бодрствовать; (внезапно) заинтересоваться (or sit up and take notice)"}]

## 4. trip  (freq 1029, cefr a1)
CANONICAL:
```json
{
 "word": "trip",
 "frequency_rank": 1029,
 "cefr": "a1",
 "phon_br": "/trɪp/",
 "phon_n_am": "/trɪp/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "путешествие; поездка, экскурсия, рейс",
   "examples": [
    {
     "en": "round trip",
     "ru": "поездка туда и обратно"
    },
    {
     "en": "business trip",
     "ru": "командировка"
    },
    {
     "en": "to take a trip",
     "ru": "съездить"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "спотыкание, падение (зацепившись за что-либо)",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "ложный шаг, ошибка, обмолвка",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "быстрая лёгкая походка, лёгкий шаг",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "подножка",
   "examples": [],
   "register": [
    "спортивное"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "галлюцинирование (под воздействием наркотика)",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "расцепляющее устройство",
   "examples": [],
   "register": [
    "техническое"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "состав (вагонеток)",
   "examples": [],
   "register": [
    "горное дело"
   ],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "идти быстро и легко; бежать вприпрыжку",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "спотыкаться, падать (зацепившись за что-либо); опрокинуть(ся)",
   "examples": [
    {
     "en": "trip over, trip up",
     "ru": "спотыкаться, падать (зацепившись за что-либо); опрокинуть(ся)"
    }
   ],
   "register": [],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "сделать ложный шаг, обмолвиться, ошибиться, споткнуться",
   "examples": [
    {
     "en": "all are apt to trip",
     "ru": "всем свойственно ошибаться"
    }
   ],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "поймать, уличить во лжи и т. п. (часто trip up)",
   "examples": [],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "verb",
   "translation": "запутать, сбить с толку",
   "examples": [
    {
     "en": "to trip (up) a witness by artful questions",
     "ru": "запутать свидетеля хитро поставленными вопросами"
    }
   ],
   "register": [],
   "id": 13
  },
  {
   "partOfSpeech": "verb",
   "translation": "ставить подножку (тж. перен.)",
   "examples": [],
   "register": [],
   "id": 14
  },
  {
   "partOfSpeech": "verb",
   "translation": "отправляться в путешествие, совершать экскурсию",
   "examples": [],
   "register": [
    "устаревшее"
   ],
   "id": 15
  },
  {
   "partOfSpeech": "verb",
   "translation": "галлюцинировать (под воздействием наркотика)",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 16
  },
  {
   "partOfSpeech": "verb",
   "translation": "расцеплять; выключать",
   "examples": [],
   "register": [
    "техническое"
   ],
   "id": 17
  },
  {
   "partOfSpeech": "verb",
   "translation": "выворачивать из грунта (якорь)",
   "examples": [],
   "register": [
    "морской термин"
   ],
   "id": 18
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.846 (end p.846), prev line: 'triolet [tri:\x05let] n стих. триолет', continuation=True
```
trip [trp] 1. n 1) путешествие; поезд ка, экскурсия, рейс; round ~ поездка туда и обратно; business ~ команди ровка; to take a ~ съездить 2) споты кание, падение (зацепившись за чтол.) 3) ложный шаг, ошибка, об молвка 4) быстрая лёгкая походка, лёгкий шаг 5) спорт. подножка 6) галлюцинирование (под воздей ствием наркотика) 7) тех. расцеп ляющее устройство 8) горн. состав (вагонеток) 2. v 1) идти быстро и легко; бежать вприпрыжку 2) спотыкаться, падать (зацепившись за чтол.); опроки нуть(ся) (тж. ~ over, ~ up) 3) сде лать ложный шаг, обмолвиться, ошибиться, споткнуться; all are apt to ~ всем свойственно ошибаться 4) поймать, уличить во лжи и т. п. (часто ~ up) 5) запутать, сбить с толку; to ~ (up) a witness by artful questions запутать свидетеля хитро поставленными вопросами 6) ста вить подножку (тж. перен.) 7) уст. отправляться в путешествие, совер шать экскурсию 8) разг. галлюцини ровать (под воздействием наркоти ка) 9) тех. расцеплять; выключать 10) мор. выворачивать из грунта (якорь) tripartite [trap:tat] a 1) состоящий из трёх частей 2) тройственный, трёхсторонний; ~ conference конфе ренция трёх держав tripe [trap] n 1) рубец (кушанье) 2) разг. дрянь, чушь, чепуха, вздор triphammer [trphæm] n тех. па дающий молот triphibious [trafbs] a происходя щий на земле, на море и в воздухе; ~ warfare война, ведущаяся на суше, на море и в воздухе triphthong [trf] n фон. трифтонг triple [trpl] 1. a тройной; утроенный, T. Alliance ист. Тройственный союз; T. Entente ист. Антанта, Тройствен ное согласие; ~ time муз. трёхдоль ный размер; ~ jump спорт. тройной прыжок 2. v утраивать(ся); to ~ one's efforts утраивать свои усилия triplet [trplt] n 1) тройняшка, близ нец из тройни; pl тройня 2) тройка (три предмета, лица) 3) прос. триплет triplex [trpleks] 1. a 1) тройной; со стоящий из трёх частей 2) тех. строенный; тройного действия 2. n 1) безосколочное стекло, трип лекс 2) муз. трёхдольный размер triplicate 1. n [trplkt] одна из трёх копий; in ~ в трёх экземплярах 2. a [trplkt] 1) составленный в трёх экземплярах 2) тройной 3. v [trplket] 1) составлять в трёх экземплярах 2) утраивать triplication [trplken] n утроение tripod [trapd] n 1) треножник; тре нога; штатив 2) стул, стол на трёх ножках tripodal [trapdl] a треногий tripos [traps] n экзамен на степень бакалавра с отличием (в Кембридже) tripper [trp] n экскурсант, турист tripping [trp] 1. pres. p. от trip 2 2. n 1) лёгкая походка 2) тех. от ключение 3) опрокидывание (ваго нетки) 3. a 1) быстроногий 2) тех. выклю чающий; отключающий trippingly [trpl] adv 1) быстро, живо, ловко 2) бойко, свободно (го ворить) triptych [trptk] n жив. триптих
```
MECHANICAL FLAGS: [{"word": "trip", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "trip", "path": "meanings[1]", "kind": "empty_examples", "value": "спотыкание, падение (зацепившись за что-либо)"}, {"word": "trip", "path": "meanings[2]", "kind": "empty_examples", "value": "ложный шаг, ошибка, обмолвка"}, {"word": "trip", "path": "meanings[3]", "kind": "empty_examples", "value": "быстрая лёгкая походка, лёгкий шаг"}, {"word": "trip", "path": "meanings[4]", "kind": "empty_examples", "value": "подножка"}, {"word": "trip", "path": "meanings[5]", "kind": "empty_examples", "value": "галлюцинирование (под воздействием наркотика)"}, {"word": "trip", "path": "meanings[6]", "kind": "empty_examples", "value": "расцепляющее устройство"}, {"word": "trip", "path": "meanings[7]", "kind": "empty_examples", "value": "состав (вагонеток)"}, {"word": "trip", "path": "meanings[8]", "kind": "empty_examples", "value": "идти быстро и легко; бежать вприпрыжку"}, {"word": "trip", "path": "meanings[11]", "kind": "empty_examples", "value": "поймать, уличить во лжи и т. п. (часто trip up)"}, {"word": "trip", "path": "meanings[13]", "kind": "empty_examples", "value": "ставить подножку (тж. перен.)"}, {"word": "trip", "path": "meanings[14]", "kind": "empty_examples", "value": "отправляться в путешествие, совершать экскурсию"}, {"word": "trip", "path": "meanings[15]", "kind": "empty_examples", "value": "галлюцинировать (под воздействием наркотика)"}, {"word": "trip", "path": "meanings[16]", "kind": "empty_examples", "value": "расцеплять; выключать"}, {"word": "trip", "path": "meanings[17]", "kind": "empty_examples", "value": "выворачивать из грунта (якорь)"}, {"word": "trip", "path": "meanings[11].translation", "kind": "mixed_latin_in_ru", "value": "поймать, уличить во лжи и т. п. (часто trip up)"}]

## 5. associated  (freq 1030, cefr b2)
CANONICAL:
```json
{
 "word": "associated",
 "frequency_rank": 1030,
 "cefr": "b2",
 "phon_br": "/əˈsəʊsieɪtɪd/",
 "phon_n_am": "/əˈsəʊsieɪtɪd/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "связанный; объединённый",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "действующий совместно; взаимодействующий",
   "examples": [
    {
     "en": "associated arms",
     "ru": "взаимодействующие рода войск"
    }
   ],
   "register": [
    "военное"
   ],
   "id": 2,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.53 (end p.53), prev line: 'даризироваться с чемл. [ср. тж. 3)]', continuation=False
```
associated [s etd] 1. p. p. от associate 3 2. a 1) связанный; объединённый 2) действующий совместно; взаимо действующий; ~ arms воен. взаимо действующие рода войск
```
MECHANICAL FLAGS: [{"word": "associated", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "associated", "path": "meanings[0]", "kind": "empty_examples", "value": "связанный; объединённый"}]

## 6. basic  (freq 1031, cefr b1)
CANONICAL:
```json
{
 "word": "basic",
 "frequency_rank": 1031,
 "cefr": "b1",
 "phon_br": "/ˈbeɪsɪk/",
 "phon_n_am": "/ˈbeɪsɪk/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adjective",
   "translation": "основной",
   "examples": [
    {
     "en": "basic principles",
     "ru": "основные принципы"
    },
    {
     "en": "basic industry",
     "ru": "основная отрасль промышленности"
    },
    {
     "en": "basic stock",
     "ru": "основной капитал; тяжёлая промышленность",
     "register": [
      "экономика"
     ]
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "adjective",
   "translation": "основный",
   "examples": [],
   "register": [
    "химия"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.70 (end p.70), prev line: 'трёпку', continuation=True
```
basic [besk] a 1) основной; ~ prin ciples основные принципы; ~ industry а) основная отрасль промышленно сти; б) тяжёлая промышленность; ~ stock эк. основной капитал 2) хим. основный BASIC, Basic [%] n информ. бейсик, язык программирования basically [beskl] adv в своей осно ве; по существу, в основном Basic English [besk l] n лингв. бейсик инглиш (упрощённый англий ский язык из 850 слов, предложенный Ч. Огденом; система обучения этому языку) basicity [besst] n хим. валент ность, основность basics [%%] n pl 1) (the ~) основы 2) предметы первой необходимости basic slag [beskslæ ] n томасшлак (удобрение)
```
SOURCE ARTICLE 2: Muller 2021 PDF p.70 (end p.70), prev line: 'BASIC,', continuation=True
```
Basic [%] n информ. бейсик, язык программирования basically [beskl] adv в своей осно ве; по существу, в основном Basic English [besk l] n лингв. бейсик инглиш (упрощённый англий ский язык из 850 слов, предложенный Ч. Огденом; система обучения этому языку) basicity [besst] n хим. валент ность, основность basics [%%] n pl 1) (the ~) основы 2) предметы первой необходимости basic slag [beskslæ ] n томасшлак (удобрение)
```
MECHANICAL FLAGS: [{"word": "basic", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "basic", "path": "meanings[1]", "kind": "empty_examples", "value": "основный"}]

## 7. captain  (freq 1032, cefr b1)
CANONICAL:
```json
{
 "word": "captain",
 "frequency_rank": 1032,
 "cefr": "b1",
 "phon_br": "/ˈkæptɪn/",
 "phon_n_am": "/ˈkæptɪn/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "руководитель; магнат",
   "examples": [
    {
     "en": "captains of industry",
     "ru": "промышленные магнаты"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "капитан команды",
   "examples": [],
   "register": [
    "спортивное"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "капитан 1 ранга; командир военного корабля; капитан торгового судна",
   "examples": [
    {
     "en": "C. of the Fleet",
     "ru": "начальник снабжения флота (в штабе флагмана)"
    }
   ],
   "register": [
    "морской термин"
   ],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "лётчик гражданской авиации",
   "examples": [],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "капитан; тж. командир роты, эскадрона, батареи",
   "examples": [
    {
     "en": "captain of the day",
     "ru": "дежурный офицер"
    }
   ],
   "register": [
    "американский английский",
    "военное"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "начальник полицейского округа",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "заведующий шахтой; штейгер",
   "examples": [],
   "register": [
    "горное дело"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "староста (в школе)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "метрдотель",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 9
  },
  {
   "partOfSpeech": "noun",
   "translation": "полководец",
   "examples": [],
   "register": [],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "руководить, вести",
   "examples": [],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "быть капитаном корабля",
   "examples": [],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "verb",
   "translation": "быть капитаном спортивной команды",
   "examples": [],
   "register": [],
   "id": 13
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.122 (end p.122), prev line: 'суждения', continuation=True
```
captain [kæptn] 1. n 1) руково дитель; магнат; ~s of industry про мышленные магнаты 2) спорт. ка питан команды 3) мор. капитан 1 ранга; командир военного кораб ля; капитан торгового судна; C. of the Fleet начальник снабжения фло та (в штабе флагмана) 4) лётчик гражданской авиации 5) воен. капи тан; амер. тж. командир роты, эс кадрона, батареи; ~ of the day дежур ный офицер 6) амер. начальник по лицейского округа 7) горн. заведую щий шахтой; штейгер 8) староста (в школе) 9) амер. метрдотель 10) пол ководец 2. v 1) руководить, вести 2) быть ка питаном корабля 3) быть капитаном спортивной команды captaincy [kæptns] n звание капи тана captainship [kæptnp] n 1) = cap taincy 2) искусство полководца
```
MECHANICAL FLAGS: [{"word": "captain", "path": "meanings", "kind": "primary_count", "value": [1, 2, 4]}, {"word": "captain", "path": "meanings[1]", "kind": "empty_examples", "value": "капитан команды"}, {"word": "captain", "path": "meanings[3]", "kind": "empty_examples", "value": "лётчик гражданской авиации"}, {"word": "captain", "path": "meanings[5]", "kind": "empty_examples", "value": "начальник полицейского округа"}, {"word": "captain", "path": "meanings[6]", "kind": "empty_examples", "value": "заведующий шахтой; штейгер"}, {"word": "captain", "path": "meanings[7]", "kind": "empty_examples", "value": "староста (в школе)"}, {"word": "captain", "path": "meanings[8]", "kind": "empty_examples", "value": "метрдотель"}, {"word": "captain", "path": "meanings[9]", "kind": "empty_examples", "value": "полководец"}, {"word": "captain", "path": "meanings[10]", "kind": "empty_examples", "value": "руководить, вести"}, {"word": "captain", "path": "meanings[11]", "kind": "empty_examples", "value": "быть капитаном корабля"}, {"word": "captain", "path": "meanings[12]", "kind": "empty_examples", "value": "быть капитаном спортивной команды"}]

## 8. carry  (freq 1033, cefr a1)
CANONICAL:
```json
{
 "word": "carry",
 "frequency_rank": 1033,
 "cefr": "a1",
 "phon_br": "/ˈkæri/",
 "phon_n_am": "/ˈkæri/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "verb",
   "translation": "везти, перевозить",
   "examples": [
    {
     "en": "to carry hay (corn)",
     "ru": "убирать сено (хлеб)"
    },
    {
     "en": "the wine will not carry well",
     "ru": "это вино портится от перевозки"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "нести, носить, переносить",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "иметь при себе",
   "examples": [
    {
     "en": "to carry a watch",
     "ru": "носить часы"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "доводить",
   "examples": [
    {
     "en": "to carry to extremes",
     "ru": "доводить до крайности"
    },
    {
     "en": "to carry into effect",
     "ru": "приводить в исполнение, осуществлять"
    }
   ],
   "register": [],
   "id": 4,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "влечь за собой",
   "examples": [
    {
     "en": "to carry penalty",
     "ru": "влечь за собой наказание"
    }
   ],
   "register": [],
   "id": 5
  },
  {
   "partOfSpeech": "verb",
   "translation": "приносить (доход, процент)",
   "examples": [],
   "register": [],
   "id": 6
  },
  {
   "partOfSpeech": "verb",
   "translation": "держаться (о поведении; refl.)",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "издавать (газеты, журналы)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "передавать (по, телевидению)",
   "examples": [],
   "register": [
    "радио"
   ],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "торговать, продавать; иметь в продаже",
   "examples": [
    {
     "en": "the store also carries hardware",
     "ru": "магазин торгует также скобяными изделиями"
    }
   ],
   "register": [
    "торговля"
   ],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "достигать; доходить, доноситься; долетать (о снаряде, звуке); попадать в цель",
   "examples": [],
   "register": [],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "добиться; добиться своего",
   "examples": [
    {
     "en": "to carry one's point",
     "ru": "отстоять свою позицию"
    }
   ],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "verb",
   "translation": "увлекать за собой",
   "examples": [
    {
     "en": "he carried his audience with him",
     "ru": "он увлёк слушателей"
    }
   ],
   "register": [],
   "id": 13
  },
  {
   "partOfSpeech": "verb",
   "translation": "брать приступом (крепость и т. п.)",
   "examples": [],
   "register": [],
   "id": 14
  },
  {
   "partOfSpeech": "verb",
   "translation": "победить на выборах (в штате или в округе)",
   "examples": [],
   "register": [
    "американский английский"
   ],
   "id": 15
  },
  {
   "partOfSpeech": "verb",
   "translation": "нести на себе тяжесть, поддерживать (о колоннах и т. п.)",
   "examples": [],
   "register": [],
   "id": 16
  },
  {
   "partOfSpeech": "verb",
   "translation": "проводить; принимать",
   "examples": [
    {
     "en": "the bill was carried",
     "ru": "законопроект был принят"
    }
   ],
   "register": [],
   "id": 17
  },
  {
   "partOfSpeech": "verb",
   "translation": "быть беременной",
   "examples": [],
   "register": [],
   "id": 18
  },
  {
   "partOfSpeech": "verb",
   "translation": "продолжать, удлинять",
   "examples": [],
   "register": [],
   "id": 19
  },
  {
   "partOfSpeech": "verb",
   "translation": "содержать, заключать",
   "examples": [
    {
     "en": "the book carries many tables",
     "ru": "в книге много таблиц"
    },
    {
     "en": "the hospital carries a good staff",
     "ru": "в больнице хороший персонал"
    },
    {
     "en": "to carry conviction",
     "ru": "убеждать, быть убедительным"
    },
    {
     "en": "carry back",
     "ru": "приносить обратно"
    },
    {
     "en": "to carry smb. back",
     "ru": "напоминать кому-либо прошлое"
    },
    {
     "en": "to carry it off splendidly",
     "ru": "великолепно справиться с этим"
    },
    {
     "en": "though frightened he carried it off very well",
     "ru": "хотя он и испугался, но не показал вида"
    },
    {
     "en": "to carry on hostile acts",
     "ru": "совершать враждебные действия"
    },
    {
     "en": "to carry out in(to) practice",
     "ru": "осуществлять, проводить в жизнь"
    },
    {
     "en": "carry forward",
     "ru": "продолжать; вести дальше; переносить на следующую страницу (в бухгалтерской книге)"
    }
   ],
   "register": [
    "бухгалтерия",
    "военное",
    "разговорное"
   ],
   "id": 20
  },
  {
   "partOfSpeech": "noun",
   "translation": "переноска; перевозка",
   "examples": [],
   "register": [],
   "id": 21,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "дальнобойность (орудия); дальность полёта (снаряда; мяча в гольфе)",
   "examples": [],
   "register": [],
   "id": 22,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "положение «на плечо»",
   "examples": [],
   "register": [
    "военное"
   ],
   "id": 23
  },
  {
   "partOfSpeech": "noun",
   "translation": "волок (лодки)",
   "examples": [],
   "register": [],
   "id": 24
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "carry away",
   "partOfSpeech": "verb",
   "translation": "уносить; увлекать; сносить (ветром)",
   "examples": [
    {
     "en": "to get carried away (by)",
     "ru": "увлечься"
    }
   ],
   "register": []
  },
  {
   "id": 2,
   "phrase": "carry back",
   "partOfSpeech": "verb",
   "translation": "приносить обратно",
   "examples": [],
   "register": []
  },
  {
   "id": 3,
   "phrase": "carry forward",
   "partOfSpeech": "verb",
   "translation": "продвигать (дело)",
   "examples": [],
   "register": []
  },
  {
   "id": 4,
   "phrase": "carry off",
   "partOfSpeech": "verb",
   "translation": "уносить, уводить; похищать; захватывать",
   "examples": [],
   "register": []
  },
  {
   "id": 5,
   "phrase": "carry on",
   "partOfSpeech": "verb",
   "translation": "продолжать; вести (дело)",
   "examples": [],
   "register": []
  },
  {
   "id": 6,
   "phrase": "carry out",
   "partOfSpeech": "verb",
   "translation": "доводить до конца; выполнять, проводить",
   "examples": [],
   "register": []
  },
  {
   "id": 7,
   "phrase": "carry over",
   "partOfSpeech": "verb",
   "translation": "перевозить; бухг. переносить в другую графу, на другую страницу, в другую книгу",
   "examples": [],
   "register": []
  },
  {
   "id": 8,
   "phrase": "carry through",
   "partOfSpeech": "verb",
   "translation": "доводить до конца; помогать, поддерживать",
   "examples": [],
   "register": []
  },
  {
   "phrase": "to carry too many guns for one",
   "partOfSpeech": "verb",
   "translation": "оказаться не по силам кому-либо",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "id": 10,
   "phrase": "to carry the war into the enemy's country",
   "partOfSpeech": "verb",
   "translation": "переносить войну на территорию противника; предъявлять встречное обвинение",
   "register": [
    "идиома"
   ],
   "examples": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.125 (end p.125), prev line: '2) карусель', continuation=True
```
carry [kær] 1. v 1) везти, перевозить; to ~ hay (corn) убирать сено (хлеб); the wine will not ~ well это вино портится от перевозки 2) нести, но сить, переносить; to ~ the war into the enemy's country а) переносить войну на территорию противника; б) предъявлять встречное обвине ние 3) иметь при себе; to ~ a watch носить часы 4) доводить; to ~ to extremes доводить до крайности; to ~ into effect приводить в исполне ние, осуществлять 5) влечь за собой; to ~ penalty влечь за собой наказа ние 6) приносить (доход, процент) 7) refl. держаться; вести себя; to ~ oneself erect держаться прямо; to ~ oneself with dignity держаться с дос тоинством 8) издавать (газеты, журналы) 9) передавать (по радио, телевидению) 10) торговать, прода вать; держать; the store also carries hardware магазин торгует также ско бяными изделиями 11) достигать; доходить, доноситься; долетать (о снаряде, звуке); попадать в цель 12) добиться; to ~ one's point от стоять свою позицию; добиться сво его 13) увлекать за собой; he carried his audience with him он увлёк слу шателей 14) брать приступом (кре пость и т. п.) 15) амер. победить на выборах (в штате или в округе) 16) нести на себе тяжесть, поддер живать (о колоннах и т. п.) 17) про водить; принимать; the bill was carried законопроект был принят 18) быть беременной 19) продол жать, удлинять 20) содержать, за ключать; the book carries many tables в книге много таблиц; the hospital carries a good staff в больнице хо роший персонал; to ~ conviction убе ждать, быть убедительным ¬ ~ away а) уносить; б) увлекать; to get carried away (by) увлечься; в) сно сить (ветром); ~ back приносить об ратно; to ~ smb. back напоминать ко мул. прошлое; ~ forward а) продви гать (дело); б) = ~ over б); ~ off а) уносить, уводить; похищать; за хватывать; to ~ off a sentry воен. «снять», захватить часового; б) вы игрывать (приз); в) справиться; пре одолеть; to ~ it off splendidly велико лепно справиться с этим; г) вы держивать; though frightened he carried it off very well хотя он и ис пугался, но не показал вида; ~ on а) продолжать; вести (дело); ~ on! так держать!; продолжайте в том же духе!; to ~ on hostile acts совершать враждебные действия; б) разг. вести себя запальчиво; don't ~ on so! ве ди себя спокойно!, не злись так!; в) разг. флиртовать (with); ~ out а) доводить до конца; выполнять, проводить; to ~ out in(to) practice осуществлять, проводить в жизнь; б) выносить (покойника); ~ over а) перевозить; б) бухг. переносить в другую графу, на другую стра ницу, в другую книгу; ~ through а) доводить до конца; б) помогать, поддерживать ♦ to ~ all (или every thing) before one а) преодолевать все препятствия; б) иметь большой успех; преуспевать; выйти победите лем; взять верх; to ~ weight иметь вес, влияние; to ~ the day одержать победу; to ~ one мат. (держать) один в уме; to ~ too many guns for one оказаться не по силам комул. 2. n 1) переноска; перевозка 2) даль нобойность (орудия); дальность по лёта (снаряда; мяча в гольфе) 3) во ен. положение «на плечо» 4) волок (лодки) carryall [kær :l] n 1) просторный крытый экипаж 2) амер. большой закрытый автомобиль с двумя про дольными скамейками по бокам 3) амер. вещевой мешок; большая сумка carrycot [ɒ] n 
```
SOURCE ARTICLE 2: Muller 2021 PDF p.826 (end p.826), prev line: 'ми из списков разных партий; to', continuation=True
```
carry a ~ провести своих кандидатов; to be ahead of (behind) one's ~ полу чить наибольшее (наименьшее) ко личество голосов по списку своей партии 8) предвыборная платформа политической партии 9) attr. билет ный; ~ scalper (или skinner) амер. разг. спекулянт театральными биле тами; ~ window амер. касса (желез нодорожного, воздушного или авто бусного сообщения) ♦ the ~ то, что надо; that's the ~ как раз то, что нуж но; that's not quite the ~ не совсем то; неправильно; to work one's ~ а) до биваться увольнения из армии, ос вобождения от работы (часто нече стным путём); б) отработать свой проезд на пароходе 2. v 1) прикреплять ярлык 2) амер. снабжать билетами ticket of leave [tktvli:v] n ист. до срочное освобождение заключённого ticketofleave [tktvli:v] a: ~ man (или convict) ист. досрочно осво бождённый
```
MECHANICAL FLAGS: [{"word": "carry", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4, 21, 22]}, {"word": "carry", "path": "meanings[1]", "kind": "empty_examples", "value": "нести, носить, переносить"}, {"word": "carry", "path": "meanings[5]", "kind": "empty_examples", "value": "приносить (доход, процент)"}, {"word": "carry", "path": "meanings[6]", "kind": "empty_examples", "value": "держаться (о поведении; refl.)"}, {"word": "carry", "path": "meanings[7]", "kind": "empty_examples", "value": "издавать (газеты, журналы)"}, {"word": "carry", "path": "meanings[8]", "kind": "empty_examples", "value": "передавать (по, телевидению)"}, {"word": "carry", "path": "meanings[10]", "kind": "empty_examples", "value": "достигать; доходить, доноситься; долетать (о снаряде, звуке); попадать в цель"}, {"word": "carry", "path": "meanings[13]", "kind": "empty_examples", "value": "брать приступом (крепость и т. п.)"}, {"word": "carry", "path": "meanings[14]", "kind": "empty_examples", "value": "победить на выборах (в штате или в округе)"}, {"word": "carry", "path": "meanings[15]", "kind": "empty_examples", "value": "нести на себе тяжесть, поддерживать (о колоннах и т. п.)"}, {"word": "carry", "path": "meanings[17]", "kind": "empty_examples", "value": "быть беременной"}, {"word": "carry", "path": "meanings[18]", "kind": "empty_examples", "value": "продолжать, удлинять"}, {"word": "carry", "path": "meanings[20]", "kind": "empty_examples", "value": "переноска; перевозка"}, {"word": "carry", "path": "meanings[21]", "kind": "empty_examples", "value": "дальнобойность (орудия); дальность полёта (снаряда; мяча в гольфе)"}, {"word": "carry", "path": "meanings[22]", "kind": "empty_examples", "value": "положение «на плечо»"}, {"word": "carry", "path": "meanings[23]", "kind": "empty_examples", "value": "волок (лодки)"}, {"word": "carry", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "carry back"}, {"word": "carry", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "carry forward"}, {"word": "carry", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "carry off"}, {"word": "carry", "path": "phrases[4]", "kind": "phrase_empty_examples", "value": "carry on"}, {"word": "carry", "path": "phrases[5]", "kind": "phrase_empty_examples", "value": "carry out"}, {"word": "carry", "path": "phrases[6]", "kind": "phrase_empty_examples", "value": "carry over"}, {"word": "carry", "path": "phrases[7]", "kind": "phrase_empty_examples", "value": "carry through"}, {"word": "carry", "path": "phrases[8]", "kind": "phrase_empty_examples", "value": "to carry too many guns for one"}, {"word": "carry", "path": "phrases[9]", "kind": "phrase_empty_examples", "value": "to carry the war into the enemy's country"}, {"word": "carry", "path": "meanings[6].translation", "kind": "mixed_latin_in_ru", "value": "держаться (о поведении; refl.)"}]

## 9. crime  (freq 1034, cefr a2)
CANONICAL:
```json
{
 "word": "crime",
 "frequency_rank": 1034,
 "cefr": "a2",
 "phon_br": "/kraɪm/",
 "phon_n_am": "/kraɪm/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "преступление; злодеяние",
   "examples": [
    {
     "en": "crimes against humanity",
     "ru": "преступление против человечности"
    },
    {
     "en": "petty crime",
     "ru": "мелкое хулиганство"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "преступность",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "карать за нарушение устава",
   "examples": [],
   "register": [
    "военное"
   ],
   "id": 3,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.192 (end p.192), prev line: '(восклицание удивления)', continuation=False
```
crime [kram] 1. n 1) преступление; злодеяние; ~s against humanity пре ступление против человечности; petty ~ мелкое хулиганство 2) пре ступность 2. v воен. карать за нарушение ус тава Crimean [kramn] a крымский
```
MECHANICAL FLAGS: [{"word": "crime", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "crime", "path": "meanings[1]", "kind": "empty_examples", "value": "преступность"}, {"word": "crime", "path": "meanings[2]", "kind": "empty_examples", "value": "карать за нарушение устава"}]

## 10. effective  (freq 1035, cefr b1)
CANONICAL:
```json
{
 "word": "effective",
 "frequency_rank": 1035,
 "cefr": "b1",
 "phon_br": "/ɪˈfektɪv/",
 "phon_n_am": "/ɪˈfektɪv/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "действительный, эффективный, результативный",
   "examples": [
    {
     "en": "effective demand",
     "ru": "эк. платёжеспособный спрос"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "эффектный; производящий впечатление, впечатляющий",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "имеющий хождение (о денежных знаках)",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "adjective",
   "translation": "действующий, имеющий силу (о законе и т. п.)",
   "examples": [
    {
     "en": "to become effective",
     "ru": "входить в силу"
    },
    {
     "en": "effective until the end of the month",
     "ru": "действителен только до конца текущего месяца"
    },
    {
     "en": "effective from 22 hours, December 31",
     "ru": "вступающий в силу с десяти часов вечера 31 декабря"
    }
   ],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "adjective",
   "translation": "годный; (полностью) готовый к действию; действующий; эффективный",
   "examples": [
    {
     "en": "effective range",
     "ru": "дальность действительного огня"
    },
    {
     "en": "effective fire",
     "ru": "действительный огонь"
    }
   ],
   "register": [
    "военное"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "adjective",
   "translation": "полезный",
   "examples": [
    {
     "en": "effective area",
     "ru": "рабочая поверхность (площади)"
    },
    {
     "en": "effective head",
     "ru": "гидр. полезный напор"
    }
   ],
   "register": [
    "техническое"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "боец",
   "examples": [],
   "register": [
    "военное"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "при мн. ч.: боевой состав",
   "examples": [],
   "register": [
    "британское"
   ],
   "id": 8
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.266 (end p.266), prev line: 'вать', continuation=True
```
effective [ fekt v] 1. a 1) действи тельный, эффективный, результа тивный; ~ demand эк. платёжеспо собный спрос 2) эффектный; про изводящий впечатление, впечатля ющий 3) имеющий хождение (о де нежных знаках) 4) действующий, имеющий силу (о законе и т. п.); to become ~ входить в силу; ~ from 22 hours, December 31 вступающий в силу с десяти часов вечера 31 декаб ря; ~ until the end of the month дей ствителен только до конца текущего месяца 5) воен. годный; (полностью) готовый к действию; действующий; эффективный; ~ range дальность дей ствительного огня; ~ fire действи тельный огонь 6) тех. полезный; ~ area рабочая поверхность (площа ди); ~ head гидр. полезный напор 2. n 1) воен. боец 2) pl боевой состав
```
MECHANICAL FLAGS: [{"word": "effective", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "effective", "path": "meanings[1]", "kind": "empty_examples", "value": "эффектный; производящий впечатление, впечатляющий"}, {"word": "effective", "path": "meanings[2]", "kind": "empty_examples", "value": "имеющий хождение (о денежных знаках)"}, {"word": "effective", "path": "meanings[6]", "kind": "empty_examples", "value": "боец"}, {"word": "effective", "path": "meanings[7]", "kind": "empty_examples", "value": "при мн. ч.: боевой состав"}]

## 11. explain  (freq 1036, cefr a1)
CANONICAL:
```json
{
 "word": "explain",
 "frequency_rank": 1036,
 "cefr": "a1",
 "phon_br": "/ɪkˈspleɪn/",
 "phon_n_am": "/ɪkˈspleɪn/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "verb",
   "translation": "объяснять, толковать (значение)",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "verb",
   "translation": "оправдывать, объяснять (поведение); представить объяснения (в своё оправдание)",
   "examples": [],
   "register": [],
   "primary": true
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "explain away",
   "partOfSpeech": "verb",
   "translation": "оправдываться",
   "examples": [],
   "register": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.288 (end p.288), prev line: 'чение срока', continuation=True
```
explain [ ksple n] v 1) объяснять, тол ковать (значение) 2) оправдывать, объяснять (поведение); to ~ oneself объясниться; представить объясне ния (в своё оправдание) ¬ ~ away оправдываться explainable [ ksple n	bl] v объясни мый; поддающийся толкованию
```
MECHANICAL FLAGS: [{"word": "explain", "path": "meanings", "kind": "primary_count", "value": [1, 2]}, {"word": "explain", "path": "meanings[0]", "kind": "empty_examples", "value": "объяснять, толковать (значение)"}, {"word": "explain", "path": "meanings[1]", "kind": "empty_examples", "value": "оправдывать, объяснять (поведение); представить объяснения (в своё оправдание)"}, {"word": "explain", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "explain away"}]

## 12. fully  (freq 1037, cefr b2)
CANONICAL:
```json
{
 "word": "fully",
 "frequency_rank": 1037,
 "cefr": "b2",
 "phon_br": "/ˈfʊli/",
 "phon_n_am": "/ˈfʊli/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adverb",
   "translation": "вполне, совершенно, полностью",
   "examples": [
    {
     "en": "fully justified",
     "ru": "вполне оправданный"
    },
    {
     "en": "to eat fully",
     "ru": "есть досыта"
    }
   ],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.334 (end p.334), prev line: 'furious', continuation=True
```
fully [fl] adv вполне, совершенно, полностью; ~ justified вполне оправ данный; to eat ~ есть досыта fullyfashioned [flfænd] a сделан ный точно по фигуре fullyfledged [flfled"d] a 1) вполне оперившийся 2) развившийся, со зревший 3) завершивший подготов ку
```

## 13. highly  (freq 1038, cefr b1)
CANONICAL:
```json
{
 "word": "highly",
 "frequency_rank": 1038,
 "cefr": "b1",
 "phon_br": "/ˈhaɪli/",
 "phon_n_am": "/ˈhaɪli/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "adverb",
   "translation": "очень, весьма, чрезвычайно, сильно",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "adverb",
   "translation": "благоприятно; благосклонно",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "adverb",
   "translation": "высоко",
   "examples": [
    {
     "en": "a highly paid worker",
     "ru": "высокооплачиваемый рабочий"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "adverb",
   "translation": "в роли определения к другому слову",
   "examples": [
    {
     "en": "highly descended",
     "ru": "аристократического происхождения"
    },
    {
     "en": "highly connected",
     "ru": "со связями в верхах, с видными людьми и т. п."
    }
   ],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.383 (end p.383), prev line: 'high living [\x04halv\x0c] = high life', continuation=True
```
highly [hal] adv 1) очень, весьма, чрезвычайно, сильно 2) благоприят но; благосклонно 3) высоко; a ~ paid worker высокооплачиваемый рабо чий 4): ~ descended аристократиче ского происхождения; ~ connected со связями в верхах, с видными людьми и т. п. highminded [hamandd] a 1) бла городный, возвышенный; велико душный 2) уст. гордый, надмен ный highnecked [hanekt] a закрытый (о платье и т. п.)
```
MECHANICAL FLAGS: [{"word": "highly", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "highly", "path": "meanings[0]", "kind": "empty_examples", "value": "очень, весьма, чрезвычайно, сильно"}, {"word": "highly", "path": "meanings[1]", "kind": "empty_examples", "value": "благоприятно; благосклонно"}]

## 14. male  (freq 1039, cefr a2)
CANONICAL:
```json
{
 "word": "male",
 "frequency_rank": 1039,
 "cefr": "a2",
 "phon_br": "/meɪl/",
 "phon_n_am": "/meɪl/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "мужчина",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "самец",
   "examples": [],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "мужской",
   "examples": [
    {
     "en": "male beast",
     "ru": "самец"
    },
    {
     "en": "male bee",
     "ru": "трутень"
    },
    {
     "en": "male cat",
     "ru": "кот"
    },
    {
     "en": "male dog",
     "ru": "кобель"
    },
    {
     "en": "male fern",
     "ru": "мужской папоротник"
    },
    {
     "en": "male pigeon",
     "ru": "голубь-самец"
    }
   ],
   "register": [],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "adjective",
   "translation": "входящий в другую деталь, охватываемый",
   "examples": [
    {
     "en": "male pipe",
     "ru": "вдвинутая труба"
    },
    {
     "en": "male pin",
     "ru": "шип"
    },
    {
     "en": "male screw",
     "ru": "винт"
    },
    {
     "en": "male thread",
     "ru": "наружная резьба"
    }
   ],
   "register": [
    "техническое"
   ],
   "id": 4,
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.489 (end p.489), prev line: 'ская болезнь', continuation=True
```
male [mel] 1. n 1) мужчина 2) самец 2. a 1) мужской; ~ beast самец; ~ bee трутень; ~ cat кот; ~ dog кобель; ~ fern мужской папоротник; ~ pigeon голубьсамец 2) тех. входящий в другую деталь, охватываемый; ~ pipe вдвинутая труба; ~ pin шип; ~ screw винт; ~ thread наружная резьба male [mæl] pref зло; maledictory злоязычный, проклинающий male chauvinist [  !] n сто ронник дискриминации женщин male chauvinist pig [  !"] неодобр. = male chauvinist malediction [mældk n] n проклятие maledictory [mældktr] a зло язычный, проклинающий malefactor [mælfækt] n преступ ник, злодей malefic [mlefk] a книжн. зловред ный; пагубный maleficent [mlefsnt] a книжн. 1) пагубный (to — для); вредонос ный 2) преступный malevolence [mlevlns] n злорад ство; недоброжелательность, злоба malevolent [mlevlnt] a злорад ный, недоброжелательный, злоб ный; ~ fate злая судьба
```
SOURCE ARTICLE 2: Muller 2021 PDF p.935 (end p.935), prev line: 'Maldives [\x04m:ldi:vz] Мальдивы, Мальдивские острова', continuation=True
```
Male [mel] г. Мале Mali [m:l] Мали Malta [m:lt] Мальта Man [mæn] ов Мэн Managua [mnæ w] г. Манагуа Manama [mnæm] г. Манама Manchester [mæntst] г. Манчестер Manhattan [mænhætn] Манхаттан, Манхэттан Manila [mnl] г. Манила Manitoba [mæntb] Манитоба Mannar, Gulf of [ lfvmn:] Манарский залив Maputo [mpu:t] г. Мапуту Margate [m: et] г. Маргит Mariana Isls, Marianas [mær:nalndz, mær:nz] Ма рианские острова Marmara (Marmora), Sea of [si:vm:m	r] Мраморное море Marquesas Isls [m:kezzalndz] Маркизские острова Marseilles [m:se] г. Марсель Marshall Isls [m:lalndz] Маршалловы острова Martinique [m:tni:k] ов Мартиника Maryborough [merbr] г. Мэриборо Maryland [merlnd] Мэриленд Maseru [msru:] г. Масеру Masqat [mskt] = Muscat Massachusetts [mæstu:sts] Массачусетс Mauritania [mrten] Мавритания Mauritius [mrs] Маврикий Mbabane [mb:b:n] г. Мбабане Mecca [mek] г. Мекка Medina [medi:n] г. Медина Mediterranean Sea [medtrennsi:] Средиземное море Mekong [mi:k ] р. Меконг Melanesia [melni:z] Меланезия Melbourn [melb:n] г. Мельбурн Memphis [memfs] г. Мемфис Merioneth(shire) [mern()] Мерионет(шир) Mersey [m:z] р. Мерси Mesopotamia [mesptem] ист. Месопотамия Mexico [meksk] Мексика Mexico (City) [meksk(st)] г. Мехико Mexico, Gulf of [ lfvmeksk] Мексиканский залив Miami [maæm] г. Майами Michigan [m n] Мичиган Michigan, Lake [lekm n] озеро Мичиган Micronesia [" %#] Микронезия Middlesex [mdlseks] Мидлсекс Midlothian [mdln] Мидлотиан Midway [mdwe] ов Мидуэй Milan [mlæn] г. Милан Miletus [mali:ts] ист. г. Милет Milwaukee [mlw:k] г. Милуоки Mindanao [mndna] ов Минданао Minneapolis [mnæp	ls] г. Миннеаполис Minnesota [mnst] Миннесота Minorca [mn:k] ов Менорка Minsk [mnsk] г. Минск Mississippi [mssp] Миссисипи (река и штат) Missouri [mzr] Миссури (река и штат) Mogadishu [m du:] г. Могадишо Moldova [mld!] Молдова Molucca Isls, Moluccas [mlkalndz, mlkz] Мо луккские острова Monaco [mnk] Монако Mongolia [m  l] Монголия Monmouth(shire) [mnm()] Монмут(шир) Monrovia [mnrv] г. Монровия Montana [mntæn] Монтана Mont Blanc [mntbl ] Монблан Monte Carlo [mntk:l] г. МонтеКарло Montevideo [mntvde] г. Монтевидео Montgomery(shire) [mnt m	r()] Монтгомери(шир) Montreal [mntr:l] г. Монреаль Moray [mr] Мори, Мари [см. тж. Elgin(shire)] Morocco [mrk] Марокко Moscow [msk] г. Москва Mosul [msu:l] г. Мосул Mozambique [mz	mbi:k] Мозамбик Munich [mju:nk] г. Мюнхен Murmansk [m:mænsk] г. Мурманск Murray [mr] р. Муррей, Марри Muscat [mskæt] г. Маскат Myanmar [mi:"] Мьянма Mysore [mas:] Майсур Nagasaki [næ s:k] г. Нагасаки Nairn [nen] Нэрн Nairobi [narb] г. Найроби Namibia [nmb] Намибия Nanking [nænk ] г. Нанкин Naples [neplz] г. Неаполь Narvik [n:vk] г. Нарвик Nauru [nru:] Науру N'Djamena [ndmen] г. Нджамена Nebraska [nbræsk] Небраска Neman [nemn] р. Неман Nepal [np:l] Непал Netherlands [nelndz] Нидерланды Neva [nev] р. Нева Nevada [nv:d]
```
MECHANICAL FLAGS: [{"word": "male", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "male", "path": "meanings[0]", "kind": "empty_examples", "value": "мужчина"}, {"word": "male", "path": "meanings[1]", "kind": "empty_examples", "value": "самец"}]

## 15. plant  (freq 1040, cefr a1)
CANONICAL:
```json
{
 "word": "plant",
 "frequency_rank": 1040,
 "cefr": "a1",
 "phon_br": "/plɑːnt/",
 "phon_n_am": "/plænt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "растение; саженец",
   "examples": [
    {
     "en": "in plant",
     "ru": "растущий; в соку"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "урожай",
   "examples": [],
   "register": [
    "собирательное"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "подброшенная улика",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 3,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "поза, позиция",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "verb",
   "translation": "сажать (растения); засаживать ; насаждать (сад)",
   "examples": [],
   "register": [],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "прочно ставить, устанавливать (in, on)",
   "examples": [
    {
     "en": "to plant a standard",
     "ru": "водрузить знамя"
    },
    {
     "en": "to plant oneself",
     "ru": "стать, занять позицию"
    }
   ],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "пускать (рыбу) для разведения",
   "examples": [],
   "register": [],
   "id": 7
  },
  {
   "partOfSpeech": "verb",
   "translation": "ввести (своего человека в организацию); подсадить (осведомителя в тюремную камеру)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "verb",
   "translation": "внушать (мысль)",
   "examples": [],
   "register": [],
   "id": 9
  },
  {
   "partOfSpeech": "verb",
   "translation": "наносить (удар)",
   "examples": [],
   "register": [],
   "id": 10
  },
  {
   "partOfSpeech": "verb",
   "translation": "подбрасывать (инкриминирующие материалы)",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 11
  },
  {
   "partOfSpeech": "verb",
   "translation": "основывать (колонию и т. п.); заселять; поселять",
   "examples": [],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "verb",
   "translation": "хоронить",
   "examples": [],
   "register": [],
   "id": 13
  },
  {
   "partOfSpeech": "verb",
   "translation": "внедрять, насаждать",
   "examples": [],
   "register": [],
   "id": 14
  },
  {
   "partOfSpeech": "verb",
   "translation": "всаживать, втыкать",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 15
  },
  {
   "partOfSpeech": "noun",
   "translation": "завод, фабрика",
   "examples": [
    {
     "en": "plant and equipment",
     "ru": "основной капитал (в промышленности)"
    }
   ],
   "register": [
    "экономика"
   ],
   "id": 16
  },
  {
   "partOfSpeech": "noun",
   "translation": "оборудование, установка; комплект машин",
   "examples": [],
   "register": [],
   "id": 17
  },
  {
   "partOfSpeech": "noun",
   "translation": "агрегат",
   "examples": [],
   "register": [],
   "id": 18
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "plant on",
   "partOfSpeech": "verb",
   "translation": "подсовывать, всучивать",
   "examples": [],
   "register": [
    "разговорное"
   ]
  },
  {
   "id": 2,
   "phrase": "plant out",
   "partOfSpeech": "verb",
   "translation": "высаживать в грунт",
   "examples": [],
   "register": []
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.605 (end p.605), prev line: 'сковыпуклый (о линзе)', continuation=False
```
plant I [pl:nt] 1. n 1) растение; саже нец; in ~ растущий; в соку 2) собир. урожай 3) разг. подброшенная ули ка 4) поза, позиция 2. v 1) сажать (растения); засажи вать (with); насаждать (сад) 2) проч но ставить, устанавливать (in, on); to ~ a standard водрузить знамя; to ~ one self стать, занять позицию 3) пускать (рыбу) для разведения 4) ввести (сво его человека в организацию); подсадить (осведомителя в тюремную камеру) 5) внушать (мысль) 6) наносить (удар) 7) разг. подбрасывать (инкри минирующие материалы) 8) основы вать (колонию и т. п.); заселять; по селять 9) хоронить 10) внедрять, на саждать  (in) 11) всаживать, втыкать ¬ ~ on разг. подсовывать, всучивать; ~ out высаживать в грунт
```
SOURCE ARTICLE 2: Muller 2021 PDF p.605 (end p.605), prev line: '~ out высаживать в грунт', continuation=True
```
plant II [pl:nt] n 1) завод, фабрика; ~ and equipment эк. основной капи тал (в промышленности) 2) обору дование, установка; комплект ма шин 3) агрегат plantain [plæntn] n подорожник plantar [plænt] a анат. подошвен ный plantation [pl:nten] n 1) плантация 2) насаждение 3) ист. колонизация 4) ист. колония 5) attr.: ~ song ист. песнь американских негроврабов planted [pl:ntd] 1. p. p. oт plant I, 2 2. a 1) посаженный, насаженный 2) засаженный 3): ~ informer специ ально подосланный осведомитель planter [pl:nt] n 1) с.х. сажальщик 2) плантатор 3) ящик для комнатных растений; кадка для пальмы 4) с.х. сажалка plantigrade [plæntred] зоол. 1. a стопоходящий 2. n стопоходящее животное plant louse [pl:ntlas] n тля plant pathology [pl:ntpld] n фитопатология
```
MECHANICAL FLAGS: [{"word": "plant", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 5, 6]}, {"word": "plant", "path": "meanings[1]", "kind": "empty_examples", "value": "урожай"}, {"word": "plant", "path": "meanings[2]", "kind": "empty_examples", "value": "подброшенная улика"}, {"word": "plant", "path": "meanings[3]", "kind": "empty_examples", "value": "поза, позиция"}, {"word": "plant", "path": "meanings[4]", "kind": "empty_examples", "value": "сажать (растения); засаживать ; насаждать (сад)"}, {"word": "plant", "path": "meanings[6]", "kind": "empty_examples", "value": "пускать (рыбу) для разведения"}, {"word": "plant", "path": "meanings[7]", "kind": "empty_examples", "value": "ввести (своего человека в организацию); подсадить (осведомителя в тюремную камер"}, {"word": "plant", "path": "meanings[8]", "kind": "empty_examples", "value": "внушать (мысль)"}, {"word": "plant", "path": "meanings[9]", "kind": "empty_examples", "value": "наносить (удар)"}, {"word": "plant", "path": "meanings[10]", "kind": "empty_examples", "value": "подбрасывать (инкриминирующие материалы)"}, {"word": "plant", "path": "meanings[11]", "kind": "empty_examples", "value": "основывать (колонию и т. п.); заселять; поселять"}, {"word": "plant", "path": "meanings[12]", "kind": "empty_examples", "value": "хоронить"}, {"word": "plant", "path": "meanings[13]", "kind": "empty_examples", "value": "внедрять, насаждать"}, {"word": "plant", "path": "meanings[14]", "kind": "empty_examples", "value": "всаживать, втыкать"}, {"word": "plant", "path": "meanings[16]", "kind": "empty_examples", "value": "оборудование, установка; комплект машин"}, {"word": "plant", "path": "meanings[17]", "kind": "empty_examples", "value": "агрегат"}, {"word": "plant", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "plant on"}, {"word": "plant", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "plant out"}]

## 16. reality  (freq 1041, cefr b1)
CANONICAL:
```json
{
 "word": "reality",
 "frequency_rank": 1041,
 "cefr": "b1",
 "phon_br": "/riˈæləti/",
 "phon_n_am": "/riˈæləti/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "действительность, реальность; нечто реальное",
   "examples": [
    {
     "en": "objective reality",
     "ru": "объективная реальность",
     "register": [
      "философия"
     ]
    },
    {
     "en": "in reality",
     "ru": "действительно, фактически, на самом деле"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "истинность; подлинная сущность",
   "examples": [],
   "register": [
    "историческое"
   ],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "реализм",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "неподдельность",
   "examples": [],
   "register": [],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.659 (end p.659), prev line: 'трезвый; ~ politics трезвая политика', continuation=True
```
reality [rælt] n 1) действитель ность, реальность; нечто реальное; objective ~ филос. объективная ре альность; in ~ действительно, фак тически, на самом деле 2) истин ность; подлинная сущность 3) реа лизм 4) неподдельность
```
MECHANICAL FLAGS: [{"word": "reality", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "reality", "path": "meanings[1]", "kind": "empty_examples", "value": "истинность; подлинная сущность"}, {"word": "reality", "path": "meanings[2]", "kind": "empty_examples", "value": "реализм"}, {"word": "reality", "path": "meanings[3]", "kind": "empty_examples", "value": "неподдельность"}]

## 17. spot  (freq 1042, cefr b1)
CANONICAL:
```json
{
 "word": "spot",
 "frequency_rank": 1042,
 "cefr": "b1",
 "phon_br": "/spɒt/",
 "phon_n_am": "/spɑːt/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "пятно; пятнышко; крапинка",
   "examples": [],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "прыщик",
   "examples": [
    {
     "en": "a face covered with spots",
     "ru": "прыщеватое лицо"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "позор, пятно",
   "examples": [
    {
     "en": "without a spot on his reputation",
     "ru": "с незапятнанной репутацией"
    }
   ],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "место",
   "examples": [
    {
     "en": "a retired spot",
     "ru": "уединённое место"
    }
   ],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "noun",
   "translation": "место, должность",
   "examples": [],
   "register": [
    "разговорное"
   ],
   "id": 5
  },
  {
   "partOfSpeech": "noun",
   "translation": "позор, пятно",
   "examples": [
    {
     "en": "without a spot on his reputation",
     "ru": "с незапятнанной репутацией"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 6
  },
  {
   "partOfSpeech": "noun",
   "translation": "небольшое количество (чего-либо)",
   "examples": [
    {
     "en": "how about a spot of lunch?",
     "ru": "не позавтракать ли?"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 7
  },
  {
   "partOfSpeech": "noun",
   "translation": "капля (дождя)",
   "examples": [],
   "register": [],
   "id": 8
  },
  {
   "partOfSpeech": "noun",
   "translation": "глоток",
   "examples": [
    {
     "en": "will you have a spot of whisky?",
     "ru": "хотите немного виски?"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 9
  },
  {
   "partOfSpeech": "noun",
   "translation": "короткая теле- или радиопередача (между основными программами)",
   "examples": [],
   "register": [
    "телевидение",
    "радио"
   ],
   "id": 10
  },
  {
   "partOfSpeech": "noun",
   "translation": "наличный товар (готовый к сдаче)",
   "examples": [],
   "register": [
    "биржевой термин"
   ],
   "id": 11
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: наличный; имеющийся на складе; товар с немедленной сдачей",
   "examples": [
    {
     "en": "spot cash",
     "ru": "наличный расчёт"
    },
    {
     "en": "spot goods",
     "ru": "наличный товар"
    },
    {
     "en": "spot price",
     "ru": "цена при условии немедленной уплаты наличными"
    }
   ],
   "register": [],
   "id": 12
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: местный",
   "examples": [
    {
     "en": "spot broadcasting",
     "ru": "передача местной радиостанции"
    }
   ],
   "register": [
    "радио"
   ],
   "id": 13
  },
  {
   "partOfSpeech": "verb",
   "translation": "увидеть, узнать; определить, опознать",
   "examples": [
    {
     "en": "to spot the cause of the trouble",
     "ru": "определить причину неполадок"
    },
    {
     "en": "to spot the winner",
     "ru": "определить заранее будущего победителя в состязании"
    },
    {
     "en": "I spotted his roguery as soon as I met him",
     "ru": "я догадался о его мошенничестве, как только его увидел"
    }
   ],
   "register": [
    "разговорное"
   ],
   "id": 14,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "определить местонахождение, обнаружить",
   "examples": [],
   "register": [],
   "id": 15,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "пятнать, пачкать, покрывать(ся) пятнами",
   "examples": [
    {
     "en": "this silk spots with water",
     "ru": "на этом шёлке от воды остаются пятна"
    }
   ],
   "register": [],
   "id": 16
  },
  {
   "partOfSpeech": "verb",
   "translation": "пятнать, позорить",
   "examples": [],
   "register": [],
   "id": 17
  },
  {
   "partOfSpeech": "verb",
   "translation": "накрапывать (о дожде)",
   "examples": [
    {
     "en": "it's beginning to spot, it is spotting with rain",
     "ru": "пошёл дождик"
    }
   ],
   "register": [],
   "id": 18,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "выводить пятна",
   "examples": [],
   "register": [],
   "id": 19
  },
  {
   "partOfSpeech": "verb",
   "translation": "корректировать стрельбу",
   "examples": [],
   "register": [
    "военное"
   ],
   "id": 20
  }
 ],
 "phrases": [
  {
   "phrase": "blind spot",
   "partOfSpeech": "noun",
   "translation": "мёртвая точка",
   "examples": [],
   "register": [],
   "id": 1
  },
  {
   "phrase": "on the spot",
   "partOfSpeech": "noun",
   "translation": "на месте (события и т. п.)",
   "examples": [],
   "register": [],
   "id": 2
  },
  {
   "phrase": "to be on the spot",
   "partOfSpeech": "noun",
   "translation": "быть очевидцем",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "phrase": "to act on the spot",
   "partOfSpeech": "noun",
   "translation": "действовать без промедления",
   "examples": [],
   "register": [],
   "id": 4
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.765 (end p.765), prev line: 'щегольской', continuation=True
```
spot [spt] 1. n 1) пятно; пятнышко; крапинка 2) прыщик; a face covered with ~s прыщеватое лицо 3) позор, пятно; without a ~ on his reputation с незапятнанной репутацией 4) мес то; a retired ~ уединённое место 5) разг. место, должность 6) разг. место в списке, программе и т. п. 7) разг. небольшое количество (че гол.); how about a ~ of lunch? не по завтракать ли? 8) капля (дождя) 9) разг. глоток; will you have a ~ of whisky? хотите немного виски? 10) = spotlight 11) pl = ~ goods [см. 12)] 12) attr. наличный; имею щийся на складе; ~ cash наличный расчёт; ~ goods наличный товар; то вар с немедленной сдачей; ~ price цена при условии немедленной уплаты наличными 13) attr. радио местный; ~ broadcasting передача местной радиостанции ♦ blind ~ а) мёртвая точка; б) область, в кото рой данное лицо плохо разбирается; в) радио зона молчания; in a ~ разг. в затруднительном положении; on the ~ а) на месте (события и т. п.); to be on the ~ быть очевидцем; the people on the ~ люди, живущие на месте и знакомые с обстоятельства ми; б) сразу, немедленно; to act on the ~ действовать без промедления; to put smb. on the ~ а) амер. сл. ре шить прикончить когол.; б) поста вить когол. в затруднительное по ложение 2. v 1) разг. увидеть, узнать; опреде лить, опознать; to ~ the cause of the trouble определить причину непола док; to ~ the winner определить зара нее будущего победителя в состяза нии; I ~ted his roguery as soon as I met him я догадался о его мошен ничестве, как только его увидел 2) определить местонахождение, об наружить 3) пятнать, пачкать, по крывать(ся) пятнами; this silk ~s with water на этом шёлке от воды остаются пятна 4) пятнать, позорить 5) накрапывать (о дожде); it's be ginning to ~, it is ~ting with rain пошёл дождик 6) выводить пятна 7) воен. корректировать стрельбу spotless [sptls] a 1) без единого пятнышка 2) безупречный; незапят нанный spotlight [sptlat] 1. n 1) театр. прожектор для подсветки 2) авто подвижная фара ♦ to be in the ~ быть в центре внимания 2. v (spotlit, spotlighted [d]) 1) осве тить 2) поместить в центр внима ния spotlit [sptlt] past и p. p. от spot light 2 spoton [	sptn] a разг. точный, без ошибочный; попадающий в цель spotted [sptd] 1. p. p. от spot 2 2. a 1) пятнистый, крапчатый 2) за пачканный, запятнанный spotted fever [	sptdfi:v] n 1) сып ной тиф 2) цереброспинальный ме нингит spotter [spt] n 1) наблюдатель 2) воен. воздушный наблюдатель; самолёткорректировщик 3) амер. сыщик, детектив spotty [spt] a 1) пятнистый; пёст рый 2) неоднородный 3) прыщева тый
```
MECHANICAL FLAGS: [{"word": "spot", "path": "meanings", "kind": "primary_count", "value": [1, 2, 14, 15, 18]}, {"word": "spot", "path": "meanings[0]", "kind": "empty_examples", "value": "пятно; пятнышко; крапинка"}, {"word": "spot", "path": "meanings[4]", "kind": "empty_examples", "value": "место, должность"}, {"word": "spot", "path": "meanings[5].translation", "kind": "duplicate_translation", "value": "позор, пятно"}, {"word": "spot", "path": "meanings[5].examples[0].en", "kind": "duplicate_example", "value": "without a spot on his reputation"}, {"word": "spot", "path": "meanings[7]", "kind": "empty_examples", "value": "капля (дождя)"}, {"word": "spot", "path": "meanings[9]", "kind": "empty_examples", "value": "короткая теле- или радиопередача (между основными программами)"}, {"word": "spot", "path": "meanings[10]", "kind": "empty_examples", "value": "наличный товар (готовый к сдаче)"}, {"word": "spot", "path": "meanings[14]", "kind": "empty_examples", "value": "определить местонахождение, обнаружить"}, {"word": "spot", "path": "meanings[16]", "kind": "empty_examples", "value": "пятнать, позорить"}, {"word": "spot", "path": "meanings[18]", "kind": "empty_examples", "value": "выводить пятна"}, {"word": "spot", "path": "meanings[19]", "kind": "empty_examples", "value": "корректировать стрельбу"}, {"word": "spot", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "blind spot"}, {"word": "spot", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "on the spot"}, {"word": "spot", "path": "phrases[2]", "kind": "phrase_empty_examples", "value": "to be on the spot"}, {"word": "spot", "path": "phrases[3]", "kind": "phrase_empty_examples", "value": "to act on the spot"}]

## 18. winter  (freq 1043, cefr a1)
CANONICAL:
```json
{
 "word": "winter",
 "frequency_rank": 1043,
 "cefr": "a1",
 "phon_br": "/ˈwɪntə(r)/",
 "phon_n_am": "/ˈwɪntər/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "noun",
   "translation": "зима",
   "examples": [
    {
     "en": "a hard (or severe) winter",
     "ru": "холодная зима"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "год (жизни)",
   "examples": [
    {
     "en": "of fifty winters",
     "ru": "в возрасте пятидесяти лет, пятидесятилетний"
    }
   ],
   "register": [
    "поэтическое"
   ],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: зимний",
   "examples": [],
   "register": [],
   "id": 3
  },
  {
   "partOfSpeech": "noun",
   "translation": "в роли определения: озимый",
   "examples": [],
   "register": [],
   "id": 4
  },
  {
   "partOfSpeech": "verb",
   "translation": "проводить зиму, зимовать",
   "examples": [],
   "register": [],
   "id": 5,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "перезимовать (о растениях)",
   "examples": [],
   "register": [],
   "id": 6,
   "primary": true
  },
  {
   "partOfSpeech": "verb",
   "translation": "содержать зимой (скот и т. п.)",
   "examples": [],
   "register": [],
   "id": 7
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.910 (end p.910), prev line: 'ный, обаятельный', continuation=True
```
winter [wnt] 1. n 1) зима; a hard (или severe) ~ холодная зима 2) поэт. год; of fifty ~s 50летний 3) attr. зимний 4) attr. озимый 2. v 1) проводить зиму, зимовать 2) перезимовать (о растениях) 3) со держать зимой (скот и т. п.) wintercrop [	wntkrp] n с.х. ози мая культура winterer [wntr] n зимовщик wintering [wntr] 1. pres. p. от winter 2 2. n 1) зимовка 2) attr. зимующий winterize [wntraz] v (преим. амер.) приспосабливать к зимним условиям winterkill [wntkl] v амер. погибать в зимних условиях (о растениях) winterly [wntl] = wintry winter quarters [	wntkw:tz] n pl воен. зимние квартиры winter solstice [	+] n астр. зимнее солнцестояние winter sports [	wntsp:ts] n pl зим ние виды спорта wintertide [wnttad] n поэт. зима wintertime [wnttam] n зима
```
MECHANICAL FLAGS: [{"word": "winter", "path": "meanings", "kind": "primary_count", "value": [1, 2, 5, 6]}, {"word": "winter", "path": "meanings[2]", "kind": "empty_examples", "value": "в роли определения: зимний"}, {"word": "winter", "path": "meanings[3]", "kind": "empty_examples", "value": "в роли определения: озимый"}, {"word": "winter", "path": "meanings[4]", "kind": "empty_examples", "value": "проводить зиму, зимовать"}, {"word": "winter", "path": "meanings[5]", "kind": "empty_examples", "value": "перезимовать (о растениях)"}, {"word": "winter", "path": "meanings[6]", "kind": "empty_examples", "value": "содержать зимой (скот и т. п.)"}]

## 19. worse  (freq 1044, cefr a2)
CANONICAL:
```json
{
 "word": "worse",
 "frequency_rank": 1044,
 "cefr": "a2",
 "phon_br": "/wɜːs/",
 "phon_n_am": "/wɜːrs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "partOfSpeech": "adjective",
   "translation": "худший",
   "examples": [
    {
     "en": "he is worse today",
     "ru": "ему сегодня хуже"
    },
    {
     "en": "to be none the worse for smth.",
     "ru": "ничуть не пострадать от чего-либо"
    },
    {
     "en": "he is none the worse for it",
     "ru": "ему хоть бы что"
    }
   ],
   "register": [],
   "id": 1,
   "primary": true
  },
  {
   "partOfSpeech": "adverb",
   "translation": "(сравн. ст. от badly) хуже; сильнее",
   "examples": [
    {
     "en": "none the worse",
     "ru": "ничуть не хуже, ещё лучше"
    },
    {
     "en": "I like him none the worse for being outspoken",
     "ru": "я ещё больше люблю его за искренность"
    }
   ],
   "register": [],
   "id": 2,
   "primary": true
  },
  {
   "partOfSpeech": "noun",
   "translation": "худшее",
   "examples": [],
   "register": [],
   "id": 3,
   "primary": true
  }
 ],
 "phrases": [
  {
   "id": 1,
   "phrase": "to be the worse for wear",
   "partOfSpeech": "verb",
   "translation": "износиться, быть поношенным; истощиться",
   "register": [
    "идиома"
   ],
   "examples": []
  },
  {
   "phrase": "to be worse off",
   "translation": "оказаться в более затруднительном положении",
   "partOfSpeech": "verb",
   "examples": [],
   "register": [],
   "id": 2
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.915 (end p.915), prev line: 'нечего беспокоиться', continuation=True
```
worse [w :s] 1. a (сравн. ст. от bad 1) худший; he is ~ today ему сегодня хуже; to be none the ~ for smth. ни чуть не пострадать от чегол.; he is none the ~ for it a ему хоть бы что; to be the ~ for wear а) износиться, быть поношенным; б) истощиться 2. adv (сравн. ст. от badly) хуже; сильнее; none the ~ ничуть не хуже, ещё лучше; I like him none the ~ for being outspoken я ещё больше люб лю его за искренность ¬ ~ off: to be ~ off оказаться в более затруднитель ном положении 3. n худшее; to go from bad to ~ ста новиться всё хуже и хуже; to have the ~ потерпеть поражение; to put to the ~ нанести поражение; a change (или a turn) for the ~ перемена к худ шему; ~ cannot happen ничего худ шего не может случиться
```
MECHANICAL FLAGS: [{"word": "worse", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3]}, {"word": "worse", "path": "meanings[2]", "kind": "empty_examples", "value": "худшее"}, {"word": "worse", "path": "phrases[0]", "kind": "phrase_empty_examples", "value": "to be the worse for wear"}, {"word": "worse", "path": "phrases[1]", "kind": "phrase_empty_examples", "value": "to be worse off"}, {"word": "worse", "path": "meanings[1].translation", "kind": "mixed_latin_in_ru", "value": "(сравн. ст. от badly) хуже; сильнее"}]

## 20. advice  (freq 1045, cefr a1)
CANONICAL:
```json
{
 "word": "advice",
 "frequency_rank": 1045,
 "cefr": "a1",
 "phon_br": "/ədˈvaɪs/",
 "phon_n_am": "/ədˈvaɪs/",
 "lists": {
  "oxford3000": true
 },
 "meanings": [
  {
   "id": 1,
   "partOfSpeech": "noun",
   "translation": "совет",
   "examples": [
    {
     "en": "to give advice",
     "ru": "советовать"
    },
    {
     "en": "to follow the doctor's advice",
     "ru": "следовать совету врача"
    }
   ],
   "register": [],
   "primary": true
  },
  {
   "id": 2,
   "partOfSpeech": "noun",
   "translation": "консультация (юриста, врача)",
   "examples": [],
   "register": [],
   "primary": true
  },
  {
   "id": 3,
   "partOfSpeech": "noun",
   "translation": "обыкн. при мн. ч.: сообщение",
   "examples": [],
   "register": [
    "британское"
   ],
   "primary": true
  },
  {
   "id": 4,
   "partOfSpeech": "noun",
   "translation": "авизо",
   "examples": [
    {
     "en": "letter of advice",
     "ru": "авизо"
    }
   ],
   "register": [
    "коммерческое"
   ],
   "primary": true
  }
 ]
}
```
SOURCE ARTICLE 1: Muller 2021 PDF p.25 (end p.25), prev line: 'жанием в газете или журнале', continuation=True
```
advice [dvas] n 1) совет; to give ~ со ветовать; to follow the doctor's ~ сле довать совету врача 2) консультация (юриста, врача) 3) (обыкн. pl) сооб щение 4) ком. авизо (тж. letter of ~)
```
MECHANICAL FLAGS: [{"word": "advice", "path": "meanings", "kind": "primary_count", "value": [1, 2, 3, 4]}, {"word": "advice", "path": "meanings[1]", "kind": "empty_examples", "value": "консультация (юриста, врача)"}, {"word": "advice", "path": "meanings[2]", "kind": "empty_examples", "value": "обыкн. при мн. ч.: сообщение"}]
