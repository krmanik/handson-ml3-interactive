// Thin IndexedDB layer (via idb) for all persisted course state.
// One database, a few object stores keyed by chapter id.

import { openDB, type DBSchema, type IDBPDatabase } from "idb";
import type {
  NotebookState,
  ExerciseState,
  ChallengeState,
  NotesState,
  ChapterProgress,
  ReadingState,
} from "./types";

interface CourseDB extends DBSchema {
  notebooks: { key: string; value: NotebookState };
  exercises: { key: string; value: ExerciseState };
  challenges: { key: string; value: ChallengeState };
  notes: { key: string; value: NotesState };
  progress: { key: string; value: ChapterProgress };
  reading: { key: string; value: ReadingState };
}

const DB_NAME = "ml-course";
const DB_VERSION = 2;

let dbPromise: Promise<IDBPDatabase<CourseDB>> | null = null;

function db() {
  if (!dbPromise) {
    dbPromise = openDB<CourseDB>(DB_NAME, DB_VERSION, {
      upgrade(database, oldVersion) {
        if (oldVersion < 1) {
          database.createObjectStore("notebooks");
          database.createObjectStore("exercises");
          database.createObjectStore("challenges");
          database.createObjectStore("notes");
          database.createObjectStore("progress");
        }
        if (oldVersion < 2) {
          database.createObjectStore("reading");
        }
      },
    });
  }
  return dbPromise;
}

type StoreName = keyof CourseDB;

async function get<K extends StoreName>(
  store: K,
  key: string,
): Promise<CourseDB[K]["value"] | undefined> {
  return (await db()).get(store as never, key) as Promise<CourseDB[K]["value"] | undefined>;
}

async function put<K extends StoreName>(
  store: K,
  key: string,
  value: CourseDB[K]["value"],
): Promise<void> {
  await (await db()).put(store as never, value as never, key);
}

// ---- Typed accessors per store ----

export const notebookStore = {
  get: (chapterId: string) => get("notebooks", chapterId),
  set: (chapterId: string, v: NotebookState) => put("notebooks", chapterId, v),
};

export const exerciseStore = {
  get: (chapterId: string) => get("exercises", chapterId),
  set: (chapterId: string, v: ExerciseState) => put("exercises", chapterId, v),
};

export const challengeStore = {
  get: (chapterId: string) => get("challenges", chapterId),
  set: (chapterId: string, v: ChallengeState) => put("challenges", chapterId, v),
};

export const notesStore = {
  get: (chapterId: string) => get("notes", chapterId),
  set: (chapterId: string, v: NotesState) => put("notes", chapterId, v),
};

export const readingStore = {
  get: (chapterId: string) => get("reading", chapterId),
  set: (chapterId: string, v: ReadingState) => put("reading", chapterId, v),
};

export const progressStore = {
  get: (chapterId: string) => get("progress", chapterId),
  set: (chapterId: string, v: ChapterProgress) => put("progress", chapterId, v),
  async all(): Promise<Record<string, ChapterProgress>> {
    const d = await db();
    const keys = await d.getAllKeys("progress");
    const vals = await d.getAll("progress");
    const out: Record<string, ChapterProgress> = {};
    keys.forEach((k, i) => (out[k as string] = vals[i]));
    return out;
  },
};

/** Wipe everything — handy for a "reset progress" button. */
export async function clearAll(): Promise<void> {
  const d = await db();
  await Promise.all(
    (["notebooks", "exercises", "challenges", "notes", "progress", "reading"] as StoreName[]).map(
      (s) => d.clear(s as never),
    ),
  );
}
