<script lang="ts">
  import NotebookCell from "./NotebookCell.svelte";
  import PyStatus from "./PyStatus.svelte";
  import { loadNotebook } from "../lib/content";
  import { notebookStore } from "../lib/db";
  import { app } from "../lib/state.svelte";
  import { debounce, joinSource } from "../lib/util";
  import type { ChapterMeta, Notebook } from "../lib/types";

  interface Props {
    chapter: ChapterMeta;
  }
  let { chapter }: Props = $props();

  let nb = $state<Notebook | null>(null);
  let sources = $state<Record<number, string>>({});
  let loading = $state(true);
  let loadError = $state<string | null>(null);

  const persist = debounce((id: string, s: Record<number, string>) => {
    notebookStore.set(id, { sources: s, updatedAt: Date.now() });
  }, 600);

  // Reload whenever the chapter changes.
  $effect(() => {
    const ch = chapter;
    loading = true;
    loadError = null;
    nb = null;
    (async () => {
      try {
        const [notebook, saved] = await Promise.all([
          loadNotebook(ch),
          notebookStore.get(ch.id),
        ]);
        if (chapter.id !== ch.id) return; // chapter switched mid-load
        nb = notebook;
        const init: Record<number, string> = {};
        notebook?.cells.forEach((cell, i) => {
          init[i] = saved?.sources[i] ?? joinSource(cell.source);
        });
        sources = init;
      } catch (e) {
        loadError = e instanceof Error ? e.message : String(e);
      } finally {
        loading = false;
      }
    })();
  });

  function onEdit(index: number, value: string) {
    sources = { ...sources, [index]: value };
    persist(chapter.id, sources);
  }

  function resetEdits() {
    if (!nb) return;
    const init: Record<number, string> = {};
    nb.cells.forEach((cell, i) => (init[i] = joinSource(cell.source)));
    sources = init;
    notebookStore.set(chapter.id, { sources: init, updatedAt: Date.now() });
  }

  const done = $derived(app.progress[chapter.id]?.notebookDone ?? false);
</script>

<div class="flex h-full flex-col">
  <div class="flex items-center gap-3 border-b border-slate-200 bg-white px-4 py-2">
    <PyStatus />
    <div class="ml-auto flex items-center gap-2 text-sm">
      <button class="rounded border border-slate-300 px-2 py-1 hover:bg-slate-50" onclick={resetEdits}>
        Reset cells
      </button>
      <label class="flex items-center gap-1 text-slate-600">
        <input
          type="checkbox"
          checked={done}
          onchange={(e) => app.markDone(chapter.id, "notebookDone", e.currentTarget.checked)}
        />
        Mark complete
      </label>
    </div>
  </div>

  <div class="flex-1 overflow-auto bg-slate-50 px-4 py-4">
    {#if loading}
      <p class="text-sm text-slate-500">Loading notebook…</p>
    {:else if loadError}
      <p class="text-sm text-red-600">Failed to load notebook: {loadError}</p>
    {:else if !nb}
      <p class="text-sm text-slate-500">This chapter has no notebook.</p>
    {:else}
      <div class="mx-auto max-w-4xl space-y-3">
        {#each nb.cells as cell, i (i)}
          <NotebookCell {cell} index={i} bind:source={sources[i]} {onEdit} />
        {/each}
      </div>
    {/if}
  </div>
</div>
