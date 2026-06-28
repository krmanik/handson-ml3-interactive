// Loads chapter assets from /public/chapters at runtime via fetch, so adding a
// new chapter is purely a content change (drop a folder + edit manifest.json).

import type { ChapterMeta, Notebook, Exercise, Challenge } from "./types";

const BASE = `${import.meta.env.BASE_URL}chapters`;

async function fetchJson<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${res.status} fetching ${url}`);
  return res.json() as Promise<T>;
}

export async function loadManifest(): Promise<ChapterMeta[]> {
  return fetchJson<ChapterMeta[]>(`${BASE}/manifest.json`);
}

function assetUrl(chapter: ChapterMeta, file: string): string {
  return `${BASE}/${chapter.id}/${file}`;
}

export function pdfUrl(chapter: ChapterMeta): string | null {
  return chapter.pdf ? assetUrl(chapter, chapter.pdf) : null;
}

export async function loadNotebook(chapter: ChapterMeta): Promise<Notebook | null> {
  if (!chapter.notebook) return null;
  return fetchJson<Notebook>(assetUrl(chapter, chapter.notebook));
}

export async function loadExercises(chapter: ChapterMeta): Promise<Exercise[]> {
  if (!chapter.exercises) return [];
  return fetchJson<Exercise[]>(assetUrl(chapter, chapter.exercises));
}

export async function loadChallenges(chapter: ChapterMeta): Promise<Challenge[]> {
  if (!chapter.challenges) return [];
  return fetchJson<Challenge[]>(assetUrl(chapter, chapter.challenges));
}
