export type CEFRLevel = 'A1' | 'A2' | 'B1' | 'B2' | 'C1';

export type WordStatus = 'NEW' | 'LEARNING' | 'REVIEW' | 'MASTERED';

export type DictionarySort =
  | 'relevance'
  | 'frequency-asc'
  | 'frequency-desc'
  | 'alphabetical-asc'
  | 'alphabetical-desc'
  | 'level-asc'
  | 'level-desc'
  | 'status';

export type ReviewRating = 'again' | 'hard' | 'good' | 'easy' | 'already_know';

export interface TranslationMeaning {
  partOfSpeech: string;
  meanings: string[];
}

export interface WordForms {
  verbForms?: {
    past?: string;
    pastParticiple?: string;
    thirdPerson?: string;
    ing?: string;
  };
  nounForms?: {
    plural?: string;
  };
  adjectiveForms?: {
    comparative?: string;
    superlative?: string;
  };
}

export interface RelatedWord {
  word: string;
  translation: string;
}

export interface Collocation {
  en: string;
  ru: string;
}

export interface SentenceExample {
  en: string;
  ru: string;
  register?: string;
}

export interface PhraseItem {
  id?: number;
  phrase: string;
  partOfSpeech?: string;
  translation: string;
  register?: string[];
  examples?: SentenceExample[];
}

export interface WordMeaningItem {
  id?: number;
  partOfSpeech: string;
  translation: string;
  primary?: boolean;
  register?: string[];
  synonyms?: string[];
  examples?: SentenceExample[];
  phrases?: PhraseItem[];
}

export interface OxfordWord {
  id: string;
  word: string;
  transcription: string;
  phonBr?: string;
  phonNAm?: string;
  cefrLevel: CEFRLevel;
  frequencyRank: number;
  meanings: WordMeaningItem[];
  /** Необязательная короткая подсказка для запоминания многозначного слова (не значение, не карточка). */
  memoryHint?: string;
  translations: TranslationMeaning[];
  wordForms: WordForms;
  relatedWords?: RelatedWord[];
  wordFamily?: RelatedWord[];
  synonyms?: RelatedWord[];
  antonyms?: RelatedWord[];
  collocations: Collocation[];
  examples: SentenceExample[];
  phrases?: PhraseItem[];
  lists?: {
    oxford3000?: boolean;
    oxford5000?: boolean;
  };
  topics?: string[];
  status?: WordStatus;
  repetitions?: number;
}

export interface EnglishWordProgressItem {
  wordId: string;
  status: WordStatus;
  nextReviewDate: string;
  intervalDays: number;
  easeFactor: number;
  repetitions: number;
  errorCount: number;
  lastReviewedAt: string | null;
}

export interface EnglishWordReviewLogItem {
  id: string;
  wordId: string;
  rating: ReviewRating;
  intervalDays: number;
  createdAt: string;
}

export interface SessionWordCard extends OxfordWord {
  progress?: EnglishWordProgressItem;
  isNew: boolean;
}

export interface LevelProgressItem {
  level: CEFRLevel;
  title: string;
  total: number;
  learned: number;
  mastered: number;
  percent: number;
  isCurrent: boolean;
  isCompleted: boolean;
}

export interface EnglishSessionResponse {
  todayStr: string;
  newWords: SessionWordCard[];
  reviewWords: SessionWordCard[];
  /** Words whose last review happened today, in study order. */
  learnedTodayWords?: SessionWordCard[];
  dailyLearnedCount: number; // How many of today's target words have been learned today (e.g. 2)
  dailyTargetCount: number;  // Today's base quota from settings (e.g. 5)
  /** Extra goal added today by "learn more", on top of `dailyTargetCount`. */
  extraGoalCount?: number;
  /** `dailyTargetCount + extraGoalCount` — the bar the day is measured against. */
  effectiveGoalCount?: number;
  /** Words still needed to reach `effectiveGoalCount`. */
  remainingTodayCount?: number;
  totalLearned: number;
  totalMastered: number;
  /** Words answered «Не помню» and reset: due again as reviews, no progress. */
  totalReset?: number;
  totalWords: number;
  streakDays: number;
  isCompletedToday: boolean;
  levelStats?: Record<CEFRLevel, LevelProgressItem>;
  currentLevel?: CEFRLevel;
}

export interface EnglishSettingsConfig {
  dailyNewWords: number;
  maxReviewsPerDay: number;
  activeLevels: CEFRLevel[];
  autoPronounce: boolean;
  accent: 'us' | 'uk';
}
