<script lang="ts">
  import { app } from "../lib/state.svelte";
  import { clearAll } from "../lib/db";
  import type { ChapterProgress } from "../lib/types";

  const KEYS: (keyof ChapterProgress)[] = ["notebookDone", "exercisesDone", "challengesDone"];

  function pct(id: string): number {
    const p = app.progress[id] ?? {};
    const done = KEYS.filter((k) => p[k]).length;
    return Math.round((done / KEYS.length) * 100);
  }

  async function resetAll() {
    if (!confirm("Erase all saved progress, notes, and notebook edits?")) return;
    await clearAll();
    app.progress = {};
  }

  const collapsed = $derived(app.sidebarCollapsed);
</script>

<aside
  class="flex h-full shrink-0 flex-col border-r border-slate-200 bg-white transition-all duration-200 {collapsed
    ? 'w-14'
    : 'w-64'}"
>
  <div class="flex items-center gap-2 border-b border-slate-200 px-3 py-4">
    {#if !collapsed}
      <div class="min-w-0 flex-1">
        <h1 class="truncate text-lg font-bold text-slate-800">ML Course</h1>
        <p class="text-xs text-slate-500">Interactive · offline</p>
      </div>
    {/if}
    <button
      class="rounded p-1.5 text-slate-500 hover:bg-slate-100"
      title={collapsed ? "Expand sidebar" : "Collapse sidebar"}
      aria-label="Toggle sidebar"
      onclick={() => app.toggleSidebar()}
    >
      {collapsed ? "»" : "«"}
    </button>
  </div>

  <nav class="flex-1 overflow-auto p-2">
    {#each app.chapters as ch (ch.id)}
      {@const active = ch.id === app.activeChapterId}
      <button
        class="mb-1 w-full rounded-md text-left transition-colors {active
          ? 'bg-blue-50 text-blue-700'
          : 'text-slate-700 hover:bg-slate-50'} {collapsed ? 'px-0 py-2' : 'px-3 py-2'}"
        title={collapsed ? `${ch.id} · ${ch.title}` : undefined}
        onclick={() => app.selectChapter(ch.id)}
      >
        {#if collapsed}
          <div class="flex flex-col items-center gap-1">
            <span class="text-sm font-semibold">{ch.id}</span>
            <span class="h-1 w-7 overflow-hidden rounded bg-slate-100">
              <span class="block h-full bg-emerald-500" style="width:{pct(ch.id)}%"></span>
            </span>
          </div>
        {:else}
          <div class="flex items-center gap-2">
            <span class="text-xs font-semibold text-slate-400">{ch.id}</span>
            <span class="flex-1 text-sm font-medium">{ch.title}</span>
          </div>
          <div class="mt-1.5 h-1 w-full overflow-hidden rounded bg-slate-100">
            <div class="h-full bg-emerald-500" style="width:{pct(ch.id)}%"></div>
          </div>
        {/if}
      </button>
    {/each}
  </nav>

  {#if !collapsed}
    <div class="border-t border-slate-200 p-3">
      <button
        class="w-full rounded border border-slate-300 px-3 py-1.5 text-xs text-slate-600 hover:bg-slate-50"
        onclick={resetAll}
      >
        Reset all progress
      </button>
    </div>
  {/if}
</aside>
