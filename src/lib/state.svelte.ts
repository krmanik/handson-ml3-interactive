// Global app state using Svelte 5 runes. Imported by components that need to
// read or drive navigation and per-chapter completion progress.

import type { ChapterMeta, ChapterProgress } from "./types";
import { loadManifest } from "./content";
import { progressStore } from "./db";

export type Tab = "reader" | "notebook" | "exercises" | "challenges" | "notes";

export const TABS: { id: Tab; label: string }[] = [
  { id: "reader", label: "Reader" },
  { id: "notebook", label: "Notebook" },
  { id: "exercises", label: "Exercises" },
  { id: "challenges", label: "Challenges" },
  { id: "notes", label: "Notes" },
];

class AppState {
  chapters = $state<ChapterMeta[]>([]);
  activeChapterId = $state<string | null>(null);
  activeTab = $state<Tab>("reader");
  progress = $state<Record<string, ChapterProgress>>({});
  loaded = $state(false);
  sidebarCollapsed = $state(false);

  get activeChapter(): ChapterMeta | null {
    return this.chapters.find((c) => c.id === this.activeChapterId) ?? null;
  }

  async init() {
    const [chapters, progress] = await Promise.all([
      loadManifest(),
      progressStore.all(),
    ]);
    this.chapters = chapters;
    this.progress = progress;
    this.activeChapterId = chapters[0]?.id ?? null;
    this.loaded = true;
  }

  selectChapter(id: string) {
    this.activeChapterId = id;
    this.activeTab = "reader";
  }

  toggleSidebar() {
    this.sidebarCollapsed = !this.sidebarCollapsed;
  }

  async markDone(chapterId: string, key: keyof ChapterProgress, done = true) {
    const cur = this.progress[chapterId] ?? {};
    const next = { ...cur, [key]: done };
    this.progress = { ...this.progress, [chapterId]: next };
    await progressStore.set(chapterId, next);
  }
}

export const app = new AppState();
