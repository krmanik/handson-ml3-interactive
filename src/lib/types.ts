// Shared domain types for the course app.

/** One chapter as declared in the manifest (public/chapters/manifest.json). */
export interface ChapterMeta {
  id: string; // e.g. "01"
  title: string;
  /** Paths are relative to /chapters/<id>/ and optional — a chapter may omit any asset. */
  pdf?: string;
  notebook?: string;
  exercises?: string;
  challenges?: string;
  /** Upstream .ipynb filename in ageron/handson-ml3, for external links (Colab/GitHub). */
  notebookFile?: string;
}

// ---- Notebook (.ipynb minimal subset) ----

export type CellType = "code" | "markdown" | "raw";

export interface NotebookCell {
  cell_type: CellType;
  source: string[] | string;
  outputs?: NotebookOutput[];
  execution_count?: number | null;
  metadata?: Record<string, unknown>;
}

export interface NotebookOutput {
  output_type: "stream" | "execute_result" | "display_data" | "error";
  name?: string;
  text?: string[] | string;
  data?: Record<string, string[] | string>;
  ename?: string;
  evalue?: string;
  traceback?: string[];
}

export interface Notebook {
  cells: NotebookCell[];
  metadata?: Record<string, unknown>;
  nbformat?: number;
  nbformat_minor?: number;
}

// ---- Exercises ----

export type ExerciseKind = "mcq" | "fill" | "short";

export interface ExerciseBase {
  id: string;
  kind: ExerciseKind;
  prompt: string;
  /** Optional sub-topic heading used to group questions within a chapter. */
  topic?: string;
}

export interface McqExercise extends ExerciseBase {
  kind: "mcq";
  options: string[];
  answer: number; // index into options
  explanation?: string;
}

export interface FillExercise extends ExerciseBase {
  kind: "fill";
  /** Accepted answers, compared case-insensitively after trim. */
  answers: string[];
  explanation?: string;
}

export interface ShortExercise extends ExerciseBase {
  kind: "short";
  /** Reference/model answer shown after the user reveals it. Not auto-graded. */
  sample: string;
}

export type Exercise = McqExercise | FillExercise | ShortExercise;

// ---- Coding challenges ----

export interface ChallengeTest {
  /** Python expression evaluated after the user's code runs. Must yield True. */
  call: string;
  expected: string; // human-readable expectation, shown only on failure
  hidden?: boolean;
}

export type Difficulty = "Easy" | "Medium" | "Hard";

export interface ChallengeExample {
  input: string;
  output: string;
  explanation?: string;
}

export interface Challenge {
  id: string;
  title: string;
  /** Optional sub-topic heading used to group problems within a chapter. */
  topic?: string;
  /** Markdown description shown in the problem pane (supports $LaTeX$). */
  description: string;
  difficulty?: Difficulty;
  examples?: ChallengeExample[];
  constraints?: string[];
  hints?: string[];
  /** Starter code inserted into the editor. */
  starter: string;
  /** Reference solution, revealed on demand. */
  solution?: string;
  /** Function name the solution must define (used in error messages). */
  entry: string;
  tests: ChallengeTest[];
}

// ---- Persisted progress (IndexedDB) ----

export interface NotebookState {
  /** Per-cell edited source, keyed by cell index. */
  sources: Record<number, string>;
  updatedAt: number;
}

export interface ExerciseState {
  /** Keyed by exercise id -> user's raw response (index as string for mcq). */
  answers: Record<string, string>;
  /** Keyed by exercise id -> whether it was answered correctly. */
  correct: Record<string, boolean>;
  updatedAt: number;
}

export interface ChallengeAttempt {
  ts: number;
  /** How many tests passed in this attempt. */
  passed: number;
  total: number;
  code: string;
}

export interface ChallengeState {
  /** Latest code per challenge id. */
  code: Record<string, string>;
  /** Attempt history per challenge id (most recent last). */
  history: Record<string, ChallengeAttempt[]>;
  updatedAt: number;
}

export interface NotesState {
  markdown: string;
  updatedAt: number;
}

export interface ReadingState {
  /** 1-based last-viewed page in the chapter PDF. */
  page: number;
  scale?: number;
  updatedAt: number;
}

export interface ChapterProgress {
  notebookDone?: boolean;
  exercisesDone?: boolean;
  challengesDone?: boolean;
}
